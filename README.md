# 🤖 Telegram Image Generator Bot

This is a simple Telegram bot that generates images from text prompts.

## 🚀 Features

* Generate images from text (`/gen`)
* Repeat last request (`/again`)
* Cancel input (`/cancel`)
* Help command (`/help`)
* Shows typing status while generating
* Deletes temporary files after sending

## 🛠 Technologies

* Python
* telebot (pyTelegramBotAPI)
* requests
* image API (pollinations)

## 📌 Commands

* `/start` — start bot
* `/gen` — generate image
* `/again` — repeat last image
* `/cancel` — cancel input
* `/help` — instructions

## ⚙️ How it works

1. User sends `/gen`
2. Bot asks for a prompt
3. Bot sends request to API
4. Bot returns generated image

## ▶️ Run locally

```bash
pip install pyTelegramBotAPI requests
python bot.py
```

## 🔑 Setup

Create a `config.py` file:

```python
TOKEN = "YOUR_BOT_TOKEN"
```

## 📷 Example

User: /gen
User: cat in space
Bot: (sends generated image)

---

Made for learning purposes 🎓
