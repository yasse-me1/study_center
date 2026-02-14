from aiogram.fsm.state import StatesGroup, State

class AddCourseState(StatesGroup):
    name = State()
    price = State()
    description = State()


class UpdateCourseState(StatesGroup):
    product_id=State()
    name = State()
    price = State()
    description = State()