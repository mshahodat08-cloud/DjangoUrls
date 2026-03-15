import asyncio
import google.generativeai as genai
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

# 🔑 O'z kalitlaringiz
TELEGRAM_TOKEN = "7836416133:AAENa9hoX8FV1WZ-MEdjdRC7KbLjsT0q-UM"
GEMINI_API_KEY = "AIzaSyD6pLjb_C_SFHYFxpS-gf7w72pGQpBFN2Q"

# Gemini sozlash
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

# Bot va Dispatcher yaratish
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()


# /start bosganda
@dp.message(CommandStart())
async def start(message: Message):
    ism = message.from_user.first_name
    await message.answer(
        f"Salom, {ism}! 👋\n"
        f"Men Gemini AI bilan ishlaydigan botman.\n"
        f"Menga istalgan savol yozing, javob beraman! 🤖"
    )


# /help bosganda
@dp.message(Command("help"))
async def help(message: Message):
    await message.answer(
        "📚 Yordam:\n\n"
        "Shunchaki xabar yozing — Gemini javob beradi!\n\n"
        "Masalan:\n"
        "• 'Python nima?'\n"
        "• 'Menga tort resepti ber'\n"
        "• 'Ingliz tilini qanday o'rganaman?'"
    )


# Oddiy xabar kelganda — Gemini ga yuborish
@dp.message(F.text)
async def gemini_javob(message: Message):
    role = """
    Men sening yordamchingman senga nima mavzu qiziq bolsa sozlashing mumkun."""

    foydalanuvchi_xabari = role + "\n\n" + message.text

    # "Yozmoqda..." ko'rsatish
    await bot.send_chat_action(message.chat.id, action="kutub turing")

    try:
        # Gemini dan javob olish
        natija = model.generate_content(foydalanuvchi_xabari)
        javob = natija.text
        await message.answer(javob)

    except Exception as xato:
        await message.answer(f"Xatolik yuz berdi 😔\n{xato}")


# Botni ishga tushirish
async def main():
    print("Bot ishlamoqda... ✅")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())