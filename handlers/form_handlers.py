from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

import config
from utils.notifier import notify_admin

router = Router()


# Состояния формы
class RequestForm(StatesGroup):
    name = State()
    phone = State()
    text = State()


# Команда "Оставить заявку"
@router.message(F.text == "Оставить заявку")
async def start_form(message: Message, state: FSMContext):
    await state.set_state(RequestForm.name)
    await message.answer("Введите ваше имя:")


@router.message(RequestForm.name)
async def form_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(RequestForm.phone)
    await message.answer("Введите номер телефона:")


@router.message(RequestForm.phone)
async def form_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await state.set_state(RequestForm.text)
    await message.answer("Опишите вашу заявку:")


@router.message(RequestForm.text)
async def form_text(message: Message, state: FSMContext):
    await state.update_data(text=message.text)
    data = await state.get_data()

    # Уведомление админу
    await notify_admin(
        f"📩 Новая заявка:\n\n"
        f"👤 Имя: {data['name']}\n"
        f"📱 Телефон: {data['phone']}\n"
        f"✏️ Текст: {data['text']}"
    )

    await message.answer("Спасибо! Ваша заявка отправлена администратору.")
    await state.clear()
