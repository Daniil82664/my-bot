import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "9267601880:AAET36BSBkGBRXiZgwclUXKZbypp2l6vZ-w"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="🛍 Каталог")],
        [types.KeyboardButton(text="📞 О нас")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer("Привет! Я твой первый бот, запущенный прямо со смартфона!", reply_markup=keyboard)

@dp.message(lambda message: message.text == "🛍 Каталог")
async def catalog(message: types.Message):
    await message.answer("Здесь скоро появятся наши лучшие товары!")

@dp.message(lambda message: message.text == "📞 О нас")
async def about(message: types.Message):
    await message.answer("Мы работаем 24/7 и принимаем заказы прямо в Telegram.")

async def main():
    print("Бот успешно запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "ВАШ_ТОКЕН_СЮДА"
ADMIN_ID = 123456789  # Вставьте сюда цифры вашего ID без кавычек

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="🛍 Каталог товаров")],
        [types.KeyboardButton(text="📞 Контакты")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer("Добро пожаловать в магазин! Выберите раздел:", reply_markup=keyboard)

@dp.message(F.text == "🛍 Каталог товаров")
async def show_catalog(message: types.Message):
    kb1 = InlineKeyboardBuilder()
    kb1.button(text="💳 Купить за 2 500 ₽", callback_data="buy_1")
    await message.answer(
        "👟 **Кроссовки Urban Run**\nРазмеры: 40–45\nЦена: 2 500 ₽",
        reply_markup=kb1.as_markup(),
        parse_mode="Markdown"
    )

    kb2 = InlineKeyboardBuilder()
    kb2.button(text="💳 Купить за 1 200 ₽", callback_data="buy_2")
    await message.answer(
        "🎒 **Рюкзак City Pack**\nВлагозащитный, 20 л\nЦена: 1 200 ₽",
        reply_markup=kb2.as_markup(),
        parse_mode="Markdown"
    )

@dp.message(F.text == "📞 Контакты")
async def show_contacts(message: types.Message):
    await message.answer("Доставка 2–4 дня. По вопросам: @ваш_юзернейм")

@dp.callback_query(F.data.startswith("buy_"))
async def process_buy(callback: types.CallbackQuery):
    product = "Кроссовки Urban Run (2 500 ₽)" if callback.data == "buy_1" else "Рюкзак City Pack (1 200 ₽)"
    user = callback.from_user
    username = f"@{user.username}" if user.username else f"ID: {user.id}"

    # Отправляем уведомление о заказе вам
    await bot.send_message(
        ADMIN_ID,
        f"🔔 **Новый заказ!**\nТовар: {product}\nПокупатель: {user.full_name} ({username})",
        parse_mode="Markdown"
    )

    # Отвечаем покупателю
    await callback.message.answer(f"✅ Заявка на **{product}** принята! Менеджер скоро свяжется.", parse_mode="Markdown")
    await callback.answer()

async def main():
    print("Магазин успешно запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
