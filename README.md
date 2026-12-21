# 时光蛋糕派对 🎂

一个可由 AI Agent 调用的互动生日贺卡技能。只需**收件人昵称和阳历出生年月**，就能生成一个带生日歌的 HTML 文件。生日信和照片都可选。

倒计时跨过零点，祝福语汇成三层蛋糕。左右滑动可以旋转，向上拉动文字后松手会回弹。点按吹灭蜡烛，或在支持的浏览器里开启麦克风吹气。烟花绽放后，可以拆信、下滑看照片。

## 直接发给 AI Agent

把下面这段话发给能访问仓库、读写文件并运行 Python 的 AI Agent，换掉示例中的昵称和出生年月即可。

> 请使用 https://github.com/hansu90/guoba-birthday-card 中的 guoba-birthday-card 技能，读取 SKILL.md，按说明为小满制作生日贺卡。小满出生于 2001 年 7 月。请交付可下载的 HTML 文件。

要加照片，直接在对话中附上。想自己写信，可以接着写「生日信请原样使用以下文字」并贴上正文。蛋糕上的祝福语已内置。

## 安装与兼容性

- **支持 Agent Skills 的工具**可[下载仓库 ZIP](https://github.com/hansu90/guoba-birthday-card/archive/refs/heads/main.zip)，解压后将包含 [SKILL.md](SKILL.md) 的目录命名为 `guoba-birthday-card`，放入该工具的技能目录。保留 `scripts/` 和 `assets/` 的相对位置。
- **能运行命令的其他 Agent** 可克隆仓库，按下方命令执行。生成过程无需模型 API 密钥。仅能文字聊天的工具需要借助外部 Python 环境。
- 运行环境为 Python 3.10 或更高版本。只有添加照片时才需安装 Pillow，使用 `python -m pip install Pillow`。

## 命令行生成

```sh
git clone https://github.com/hansu90/guoba-birthday-card.git
cd guoba-birthday-card
```

在仓库根目录创建 UTF-8 编码的 `request.json`。以下最简示例可以直接运行。

```json
{"name":"小满","birth":"2001-07"}
```

```sh
python scripts/generate.py request.json outputs/card.html
```

默认按今年的生日计算周岁。提供具体出生日可显示成长天数。想附上信件和照片时，可以把输入换成下面的格式。照片路径相对于 JSON 文件，按数组顺序展示。

```json
{
  "name": "小满",
  "birth": "2001-07-08",
  "message": "小满，生日快乐！\n今天最大的一块蛋糕留给你。",
  "photos": ["旅行.jpg", "合照.png"]
}
```

用浏览器打开生成的 HTML。再次生成请换一个输出文件名。文件中已包含音乐、生日资料和所选照片，可以离线打开。分享时请把整个文件私发给收件人，避免将原始照片、输入文件或成品提交到公开仓库。
