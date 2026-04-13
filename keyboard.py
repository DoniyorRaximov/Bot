from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton



uzb_info_btn = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Navoiy", callback_data="navoiy"), InlineKeyboardButton(text="Toshkent", callback_data="toshkent"), InlineKeyboardButton(text="Andijon", callback_data="andijon")],
        [InlineKeyboardButton(text="Buxoro", callback_data="buxoro"), InlineKeyboardButton(text="Fargona", callback_data="fargona"), InlineKeyboardButton(text="Jizzax", callback_data="jizzax")],
        [InlineKeyboardButton(text="Namangan", callback_data="namangan"), InlineKeyboardButton(text="Qashqadaryo", callback_data="qashqadaryo"), InlineKeyboardButton(text="Samarqand", callback_data="samarqand")],
        [InlineKeyboardButton(text="Sirdaryo", callback_data="sirdaryo"), InlineKeyboardButton(text="Surxondaryo", callback_data="surxondaryo"), InlineKeyboardButton(text="Xorazm", callback_data="xorazm")]
    ]
)