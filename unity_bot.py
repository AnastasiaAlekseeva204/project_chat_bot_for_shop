import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import types, F


# Загружаем переменные из файла .env
load_dotenv()

# Достаем токен
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_URL = "https://t.me/@Unitybukhara" # Ссылка на менеджера для заказов

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Клавиатура главного меню
def main_kb():
    builder = ReplyKeyboardBuilder()
    builder.button(text="💨 Каталог")
    builder.button(text="🔥 Новинки")
    builder.button(text="📍 Где мы?")
    builder.button(text="👨‍💻 Написать менеджеру")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def catalog_kb():
    builder = InlineKeyboardBuilder()
    
    # Исправлена опечатка buttom -> button
    builder.button(text="💨 Табак для кальяна", callback_data="cat_tobacco")
    builder.button(text="🔥 Угли", callback_data="cat_hardware")
    builder.button(text="🔌 Аксессуары", callback_data="cat_acsessuar")
    builder.button(text="🏺 Кальяны (аппараты)", callback_data="cat_apparat")
    
    # adjust(1) делает кнопки в один ряд (друг под другом)
    builder.adjust(1)
    return builder.as_markup()

@dp.message(Command("start"))
async def start(message: types.Message):
    # Проверка возраста (упрощенно)
    kb = InlineKeyboardBuilder()
    kb.button(text="Мне есть 18 лет ✅", callback_data="verify_ok")
    kb.button(text="Мне нет 18 лет ❌", callback_data="verify_no")
    
    await message.answer(
        f"Добро пожаловать в **Unity Hookah Shop**! 💨\n\n"
        "Для доступа к ассортименту подтвердите свой возраст.",
        reply_markup=kb.as_markup(),
        parse_mode="Markdown"
    )

@dp.callback_query(F.data == "verify_ok")
async def verified(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.message.answer(
        "Рады видеть тебя! Выбирай нужный раздел в меню ниже 👇",
        reply_markup=main_kb()
    )

@dp.callback_query(F.data == "verify_no")
async def denied(callback: types.CallbackQuery):
    await callback.message.edit_text("Извини, наш контент только для взрослых. Приходи, когда подрастешь! 🔞")

@dp.message(F.text == "💨 Каталог")
async def show_catalog(message: types.Message):
    await message.answer("Выберите интересующую категорию:", reply_markup=catalog_kb())

@dp.message(F.text == "📍 Где мы?")
async def location(message: types.Message):
    # Создаем кнопку-ссылку
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🗺 Открыть карту", url="https://yandex.uz/maps/-/CPB57HJb")]
    ])
    
    await message.answer(
        "Мы находимся по адресу: улица Садриддина Айни 7/2\n"
        "Часы работы: 10:00 - 22:00",
        reply_markup=kb
    )

@dp.message(F.text == "👨‍💻 Написать менеджеру")
async def contact_admin(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.button(text="Связаться с менеджером", url=ADMIN_URL)
    await message.answer("Есть вопросы по наличию или хочешь сделать заказ? Жми кнопку:", reply_markup=kb.as_markup())

# Пример обработки категории каталога
@dp.callback_query(F.data.startswith("cat_"))
async def category_click(callback: types.CallbackQuery):
    cat = callback.data.split("_")[1]
    # Здесь можно добавить логику вывода конкретных товаров
    await callback.message.answer(f"Вы выбрали раздел: {cat}. \n\nАктуальное наличие уточняйте у менеджера или следите за постами в @unityhookahshop")
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())