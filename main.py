import os
import telebot
import yt_dlp

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Instagram linkini yuboring, yuklab beraman.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    url = message.text
    if "instagram.com" in url:
        msg = bot.reply_to(message, "Yuklanmoqda... ⏳")
        try:
            ydl_opts = {'format': 'best', 'outtmpl': 'video.mp4', 'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            with open('video.mp4', 'rb') as video:
                bot.send_video(message.chat.id, video, caption="Tayyor! ✅")
            
            bot.delete_message(message.chat.id, msg.message_id)
            os.remove('video.mp4')
        except Exception as e:
            bot.reply_to(message, f"Xatolik: {str(e)}")
    else:
        bot.reply_to(message, "Bu Instagram linki emas.")

bot.infinity_polling()
