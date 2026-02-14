from aiogram import Router
from aiogram.types import Message
from keyboards.reply import admin_panel_menu
router = Router()


@router.message(lambda msg: msg.text == "📦 Yozilgan Kurslarim")
async def my_orders(message: Message, db):
    await message.answer("Sizning yozilgan kurslaringiz:")

@router.message(lambda msg: msg.text == "🖥 Saytga O'tish")
async def my_orders(message: Message, db):
    await message.answer("Sayt Linki: ")
    
@router.message(lambda msg: msg.text == "👤 Profil")
async def profile(message: Message, db):
    user = await db.get_user_by_telegram_id(message.from_user.id)
    await message.answer(
        f"👤 Profil\n\n"
        f"Ism: {user['full_name']}\n"
        f"Telefon: {user['phone']}\n"
        f"Role: {user['role']}"
    )


@router.message(lambda msg: msg.text == "👑 Admin panel")
async def admin_panel_handler(message: Message, db):
    role = await db.get_user_role(message.from_user.id)

    if role and role.lower() == "admin":
        await message.answer(
            "👑 Admin panelga xush kelibsiz! Quyidagi bo‘limlardan foydalanishingiz mumkin:",
            reply_markup=admin_panel_menu()
        )
    else:
        await message.answer(
            "❌ Sizda admin huquqi yo‘q!"
        )
