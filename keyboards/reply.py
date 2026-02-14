from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def user_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Kurslar")],
            [KeyboardButton(text="📦 Yozilgan Kurslarim")],
            [KeyboardButton(text="👤 Profil")],
            [KeyboardButton(text="🖥 Saytga O'tish")]
        ],
        resize_keyboard=True
    )


def admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Kurslar")],
            [KeyboardButton(text="👤 Profil")],
            [KeyboardButton(text="👑 Admin panel")],
            [KeyboardButton(text="🖥 Saytga O'tish")]
        ],
        resize_keyboard=True
    )

def admin_panel_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Kurs qo‘shish")],
            [KeyboardButton(text="Kurslar")],
            [KeyboardButton(text="👥 Userlar")],
            [KeyboardButton(text="⬅️ Orqaga")],
            [KeyboardButton(text="🖥 Saytga O'tish")]
        ],
        resize_keyboard=True
    )