from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def courses_inline(courses):
    keyboard = []

    for course in courses:
        keyboard.append([
            InlineKeyboardButton(
                text=f"{course['name']} - {course['price']} so'm",
                callback_data=f"admincourse_{course['id']}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def users_inline(users):
    keyboard = []

    for user in users:
        keyboard.append([
            InlineKeyboardButton(
                text=f"{user['full_name']} ({user['role']})",
                callback_data=f"user_{user['telegram_id']}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def role_inline(telegram_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👑 Admin",
                    callback_data=f"setrole_admin_{telegram_id}"
                ),
                InlineKeyboardButton(
                    text="👤 User",
                    callback_data=f"setrole_user_{telegram_id}"
                )
            ]
        ]
    )

def admin_course_actions(course_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✏️ Update",
                    callback_data=f"adminupdate_{course_id}"
                ),
                InlineKeyboardButton(
                    text="🗑 Delete",
                    callback_data=f"admindelete_{course_id}"
                )
            ]
        ]
    )

def course_actions(course_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Kursga yozilish",
                    callback_data=f"kursga_{course_id}"
                )
                
            ]
        ]
    )


