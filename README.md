# 时光蛋糕派对 🎂

一个 Codex 技能，用收件人昵称和阳历出生年月生成一张独立的 HTML 生日贺卡。可以附一封生日信和多张照片。

打开贺卡后，点击开始播放《祝你生日快乐》。零点倒计时结束后，祝福语会围成三层蛋糕。左右滑动旋转，上下拖动拉扯文字，长按让祝福散开。可以点按吹灭蜡烛，也可以在支持的浏览器里授权麦克风吹气。烟花之后，收件人可以读信、下滑看照片。

## 在 Codex 中使用

将本仓库克隆到 Codex 技能目录。已设置 CODEX_HOME 时使用其下的 skills 文件夹，默认位置如下。

```sh
git clone https://github.com/hansu90/birthday-card.git ~/.codex/skills/birthday-card
```

需要 Python 3.10 或更高版本。要添加照片，先运行 `python -m pip install Pillow`。重新启动 Codex 后，在对话中输入以下内容，并按需附上照片。

> $birthday-card 帮我做一张贺卡。收件人叫小满，2001 年 7 月出生。

默认按今年生日计算周岁。提供具体出生日可展示成长天数。蛋糕上的祝福语已内置。省略生日信和照片时，贺卡在烟花后结束。

## 直接生成 HTML

在仓库目录创建 request.json。以下示例中 message 和 photos 都可省略。照片路径相对于 JSON 文件，顺序就是展示顺序。

```json
{
  "name": "小满",
  "birth": "2001-07-08",
  "message": "小满，生日快乐！\n今天最大的一块蛋糕留给你。",
  "photos": ["旅行.jpg", "合照.png"]
}
```

```sh
python scripts/generate.py request.json outputs/card.html
```

用浏览器打开生成的 HTML。再次制作时请换一个输出文件名。分享时发送整个 HTML 文件即可。照片、信件和出生信息均包含在文件中，请只发给预期收件人。请勿将私人输入或生成的贺卡提交到仓库。
