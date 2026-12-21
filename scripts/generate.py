"""Build a self-contained birthday card from a UTF-8 JSON request."""
import argparse
import base64
from datetime import date
from html import escape
from io import BytesIO
import json
from pathlib import Path
import re


def dates(data):
    birth = data['birth']
    monthly = bool(re.fullmatch(r'\d{4}-\d{2}', birth))
    born = date.fromisoformat(birth + '-01' if monthly else birth)
    party = date.fromisoformat(data['party']) if data.get('party') else None
    age = data.get('age')
    if age is not None and (type(age) is not int or age < 0):
        raise ValueError('请提供非负整数周岁')
    if not party:
        year = born.year + age if age is not None else date.today().year
        try:
            party = born.replace(year=year)
        except ValueError:
            raise ValueError('请确认闰日生日在该年的庆生日期') from None
    years = party.year-born.year
    if party < born or (age is not None and age != years):
        raise ValueError('生日日期与周岁不符，请核实')
    return born, party, years, monthly


def photo(path):
    from PIL import Image, ImageOps
    with Image.open(path) as source:
        source.thumbnail((1600, 1600))
        image = ImageOps.exif_transpose(source).convert('RGBA')
        clean = Image.new('RGB', image.size, 'white')
        clean.paste(image, mask=image.getchannel('A'))
        buf = BytesIO()
        clean.save(buf, 'JPEG', quality=89, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def build(data, folder):
    name = data['name'].strip()
    if not name:
        raise ValueError('请提供收件人昵称')
    born, party, age, monthly = dates(data)
    epoch = date(1970, 1, 1)
    personal = dict(name=name, age=age, monthly=monthly, birth=(born-epoch).days*86400000,
                    party=(party-epoch).days*86400000)
    photos = [photo(folder / path) for path in data.get('photos', [])]
    message = data.get('message') or ''
    letter = ''.join('<p>'+escape(line)+'</p>' for line in message.splitlines() if line.strip())
    if letter and data.get('signature'):
        letter += '<div>'+escape(data['signature'])+'</div>'
    values = dict(NAME=escape(name), DATE=f'{party.month} 月' if monthly else f'{party.month} 月 {party.day} 日',
                  LETTER=letter, DATA=json.dumps(personal).replace('<',r'\u003c'),
                  PHOTOS=json.dumps(photos))
    template = Path(__file__).resolve().parents[1] / 'assets' / 'card.html'
    html = re.sub(r'@@([A-Z]+)@@', lambda m: values[m[1]], template.read_text(encoding='utf8'))
    if monthly:
        return html, (data['birth'], party.strftime('%Y-%m'), age, '未指定日', len(photos))
    return html, (born, party, age, (party-born).days, len(photos))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('request', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data = json.loads(args.request.read_text(encoding='utf-8-sig'))
    html, summary = build(data, args.request.parent)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x', encoding='utf8') as f:
        f.write(html)
    print('出生日期、庆生日期、周岁、相隔天数、照片数', *summary)
    print(args.output.resolve())
