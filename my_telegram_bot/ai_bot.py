import telebot
import requests
import json
from io import BytesIO

BOT_TOKEN = "8587805845:AAHJdbFYmWiW6SxvWH_1ShVJK8ejLVS1E-E"
HF_API_KEY = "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"

bot = telebot.TeleBot(BOT_TOKEN)

# TEXT MODEL
TEXT_MODEL = "google/flan-t5-large"
# IMAGE MODEL
IMAGE_MODEL = "stabilityai/stable-diffusion-2"

headers = {"Authorization": f"Bearer {HF_API_KEY}"}


def ai_text(prompt):
    url = f"https://api-inference.huggingface.co/models/{TEXT_MODEL}"
    payload = {"inputs": prompt}
    response = requests.post(url, headers=headers, json=payload)
    try:
        return response.json()[0]["generated_text"]
    except:
        return "Something went wrong. Try again!"


def ai_image(prompt):
    url = f"https://api-inference.huggingface.co/models/{IMAGE_MODEL}"
    payload = {"inputs": prompt}
    response = requests.post(url, headers=headers, json=payload)
    return response.content


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Hello! 🤖\nI can chat and generate images.\n\n"
        "**Use:**\n"
        "`/img your prompt` → AI Image\n"
        "Just send text → AI Chat",
        parse_mode="Markdown"
    )


# Image generation handler
@bot.message_handler(commands=['img'])
def generate_image(message):
    prompt = message.text.replace("/img", "").strip()

    if prompt == "":
        bot.reply_to(message, "Please type something after /img.\nExample: `/img a cute robot`")
        return

    bot.send_message(message.chat.id, "⏳ Generating image... please wait (6–10 sec)…")

    img_bytes = ai_image(prompt)
    bot.send_photo(message.chat.id, img_bytes, caption=f"🎨 Prompt: {prompt}")


# Text chat handler
@bot.message_handler(func=lambda message: True)
def text_ai(message):
    reply = ai_text(message.text)
    bot.send_message(message.chat.id, reply)


bot.polling()
