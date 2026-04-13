import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.types import FSInputFile  
import keyboard 
from datetime import datetime

TOKEN = "8545497569:AAEiEkPxQeUNMG_wMFHm8SH0fUTAGEjcGRo"

dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"㋡  Hello, {html.bold(message.from_user.full_name)}!\n📍 location: /location\n📞 phone number: /number")



@dp.message(Command("uzb"))
async def comman_uzb(message: Message):
    await message.answer("Uzbekiston viloyatlari.", reply_markup= keyboard.uzb_info_btn)

@dp.callback_query()
async def get_uzb(call: CallbackQuery):
    await call.answer()
    data = call.data
    if data == "navoiy":
        img_url_file = FSInputFile("images/navoiy.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Karmana, Konimex, Navbahor, Nurota, Qiziltepa, Xatirchi, Zarafshon")

    elif data == "toshkent":
       img_url_file = FSInputFile("images/toshkent.jpg")
       await call.message.answer_photo(photo=img_url_file,  caption="Bekobod, Boka, Bostonliq, Chinoz, Ohangaron, Oqqorgon, Parkent, Piskent, Quyi Chirchiq, Yangiyol, Yuqori, Chirchiq, Zangiota")

    elif data == "andijon":
        img_url_file = FSInputFile("images/andijon.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Andijon, Asaka, Baliqchi, Boz, Buloqboshi, Izboskan, Jalaquduq, Marhamat, Oltinkol, Paxtaobod, Shahrixon, Ulugnor, Xojaobod")

    elif data == "fargona":
        img_url_file = FSInputFile("images/fargona.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Bagdod, Beshariq, Buvayda, Dangara, Fargona, Furqat, Oltiariq, Qoshtepa, Quva, Rishton, Sox, Toshloq, Uchkoprik, Yozyovon")

    elif data == "namangan":
        img_url_file = FSInputFile("images/namangan.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Chortoq, Chust, Kosonso, Mingbuloq, Namangan, Norin, Pop, Toraqorgon, Uchqorgon, Uychi, Yangiqorgon")

    elif data == "samarqand":
        img_url_file = FSInputFile("images/samarqand.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Bulungur, Ishtixon, Jomboy, Kattaqorgon, Narpay, Nurobod, Oqdaryo, Paxtachi, Payariq, Pastdargom, Qoshrabot, Samarqand, Toyloq, Urgut")

    elif data == "buxoro":
        img_url_file = FSInputFile("images/buxoro.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Buxoro, Gijduvon, Jondor, Kogon, Olot, Peshku, Qorakol, Qorovulbozor, Romitan, Shofirkon, Vobkent")

    elif data == "xorazm":
        img_url_file = FSInputFile("images/xorazm.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Bogot, Gurlan, Hazorasp, Xonqa, Qoshkopir, Shovot, Urganch, Xiva, Yangiariq, Yangibozor")

    elif data == "qashqadaryo":
        img_url_file = FSInputFile("images/qashqadaryo.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Chiroqchi, Dehqonobod, Guzor, Kasbi, Kitob, Koson, Mirishkor, Muborak, Nishon, Qamashi, Qarshi, Shahrisabz, Yakkabog")

    elif data == "surxondaryo":
        img_url_file = FSInputFile("images/surxondaryo.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Angor, Bandixon, Boysun, Denov, Jarqorgon, Muzrabot, Oltinsoy, Qiziriq, Qumqorgon, Sariosiyo, Sherobod, Shorchi, Termiz, Uzun")

    elif data == "jizzax":
        img_url_file = FSInputFile("images/jizzax.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Arnasoy, Baxmal, Dostlik, Forish, Gallaorol, Jizzax, Mirzachol, Paxtakor, Yangiobod, Zafarobod, Zarbdor")

    elif data == "sirdaryo":
        img_url_file = FSInputFile("images/sirdaryo.jpg")
        await call.message.answer_photo(photo=img_url_file, caption="Boyovut, Guliston, Mirzaobod, Oqoltin, Sardoba, Sayxunobod, Sirdaryo, Xovos")

    else:
        await call.answer("Xatolik ❌", show_alert=True)




@dp.message()
async def get_text(message:Message):
    txt = message.text
    if txt == "hello":
        await message.answer("Yooo buddy wassup, what's your name")
    elif txt == "hi":
        await message.answer("Hello man")
    elif txt == "Ali":
        await message.answer("Nice to meet you Ali")
    elif txt == "How it is going":
        await message.answer("All of them is good")
    elif txt == "bro":
        await message.answer("How are u bro")
    elif txt == "help":
        await message.answer("How can I help")
    elif txt == "thank you":
        await message.answer("Not at all")
    elif txt == "bye":
        await message.answer("See you soon")
    elif txt == "name":
        await message.answer(f"Your name is : {message.from_user.full_name}")
    elif txt == "time":
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        await message.answer(f"Current time: {current_time}")
    elif txt == "date":
        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")
        await message.answer(f"Current date: {current_date}")
    elif txt == "joke":
        await message.answer("Teacher: Why are you late?\nStudent: Because of the sign.\nTeacher: What sign?\nStudent: The one that says “School Ahead, Go Slow!” 😂")
    elif txt == "python":
        await message.answer("Python is a popular programming language known for its simplicity and readability. It is widely used in web development, data analysis, artificial intelligence, and automation.")
    elif txt == "aiogram":
        await message.answer("Aiogram is a modern Python framework used for building Telegram bots with asynchronous programming. It allows developers to handle messages, commands, and callbacks efficiently using clean and structured code.")
    elif txt == "telegram":
        await message.answer("Telegram is a popular messaging app known for its speed, security, and cloud-based features. It allows users to send messages, share media, and create channels or bots for communication and automation.")
    elif txt == "who is made you?":
        await message.answer("The best of the best human his name is Doniyor Raximov and he is intelegent person.")
    elif txt == "what you can":
        await message.answer("I can talk abaut the regions and destricts.")
    elif txt == "programmer":
        await message.answer("Our programmer is Doniyor.")
    else:
        await message.answer("I don't under stand you..")

@dp.message()
async def echo_handler(message: Message) -> None:
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Nice try!")

async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())