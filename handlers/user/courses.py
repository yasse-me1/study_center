from aiogram import Router
from aiogram.types import Message, CallbackQuery
from keyboards.inline import courses_inline,course_actions
from filters.role import RoleFilter

router = Router()

@router.message(lambda msg: msg.text == "Kurslar")
async def show_courses(message: Message, db):
    courses = await db.get_courses()
    await message.answer(
        "Kurslar:",
        reply_markup=courses_inline(courses)
    )


@router.callback_query(lambda c: c.data.startswith("admincourse_"),RoleFilter("user"))
async def course_detail(callback: CallbackQuery,db):
    course_id = int(callback.data.split("_")[1])

    course = await db.get_course(course_id)

    text = (
        f"📦 {course['name']}\n"
        f"💰 {course['price']} so‘m\n\n"
        f"{course['description']}"
    )
    await callback.message.answer(text,reply_markup=course_actions(course_id))
    await callback.answer()