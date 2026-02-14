from aiogram import Router,F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states.course import AddCourseState,UpdateCourseState
from filters.role import RoleFilter
from keyboards.inline import course_actions,admin_course_actions
from keyboards.inline import courses_inline

router = Router()


@router.message(F.text==("➕ Kurs qo‘shish"), RoleFilter("admin"))
async def add_course_start(message: Message, state: FSMContext):
    await message.answer("📦 Kurs nomini kiriting:")
    await state.set_state(AddCourseState.name)

@router.message(AddCourseState.name)
async def add_course_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("💰 Narxini kiriting:")
    await state.set_state(AddCourseState.price)

@router.message(AddCourseState.price)
async def add_course_price(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Narx faqat son bo‘lishi kerak")
        return

    await state.update_data(price=int(message.text))
    await message.answer("📝 Tavsifini kiriting:")
    await state.set_state(AddCourseState.description)


@router.message(AddCourseState.description)
async def add_course_finish(message: Message, state: FSMContext, db):
    data = await state.get_data()

    await db.add_course(
        name=data["name"],
        price=data["price"],
        description=message.text
    )
    

    await message.answer("Yangilandi")
    await state.clear()




@router.message(F.text==("📋 Kurslar(Admin)"), RoleFilter("admin"))
async def show_courses(message: Message, db):
    courses = await db.get_courses()

    if not courses:
        await message.answer("📭 Kurslar mavjud emas")
        return

    await message.answer(
        "📦 Kurslar ro‘yxati:",
        reply_markup=courses_inline(courses)
    )

@router.callback_query(lambda c: c.data.startswith("admincourse_"),RoleFilter("admin"))
async def course_detail(callback: CallbackQuery, db):
    course_id = int(callback.data.split("_")[1])

    course = await db.get_course(course_id)

    text = (
        f"📦 {course['name']}\n"
        f"💰 {course['price']} so‘m\n\n"
        f"{course['description']}"
    )

    await callback.message.answer(
        text,
        reply_markup=admin_course_actions(course_id)
    )
    await callback.answer()

@router.callback_query(lambda c: c.data.startswith("admindelete_"),RoleFilter('admin'))
async def delete_course(callback: CallbackQuery, db):
    course_id = int(callback.data.split("_")[1])

    await db.delete_course(course_id)

    await callback.message.edit_text("🗑 Kurs o‘chirildi")
    await callback.answer()




@router.callback_query(F.data.startswith("adminupdate_"), RoleFilter("admin"))
async def add_course_start(call: CallbackQuery, state: FSMContext):
    course_id = int(call.data.split("_")[1])
    await state.update_data(course_id=course_id)
    await call.message.answer("📦 Mahsulot nomini kiriting:")
    await state.set_state(UpdateCourseState.name)

@router.message(UpdateCourseState.name)
async def add_course_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("💰 Narxini kiriting:")
    await state.set_state(UpdateCourseState.price)

@router.message(UpdateCourseState.price)
async def add_course_price(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Narx faqat son bo‘lishi kerak")
        return

    await state.update_data(price=int(message.text))
    await message.answer("📝 Tavsifini kiriting:")
    await state.set_state(UpdateCourseState.description)


@router.message(UpdateCourseState.description)
async def add_course_finish(message: Message, state: FSMContext, db):
    data = await state.get_data()

    await db.update_course(
        name=data["name"],
        price=data["price"],
        description=message.text,
        course_id=data["course_id"]
    )

    await message.answer("Mahsulot yangilandi")
    await state.clear()