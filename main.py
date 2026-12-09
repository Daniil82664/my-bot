import os
import asyncio
from aiohttp import web
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "9267601880:AAGVTFQlFxegbJlKpF-9v_5ioK_GWs0IRLc"
ADMIN_ID = 7079177364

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
    kb1.button(text="💳 Купить за 2 500 ₽", callback_data="buy_sneakers")
    await message.answer(
        "👟 **Кроссовки Urban Run**\nРазмеры: 40–45\nЦена: 2 500 ₽",
        reply_markup=kb1.as_markup(),
        parse_mode="Markdown"
    )

    kb2 = InlineKeyboardBuilder()
    kb2.button(text="💳 Купить за 1 200 ₽", callback_data="buy_backpack")
    await message.answer(
        "🎒 **Рюкзак City Pack**\nВлагозащитный, 20 л\nЦена: 1 200 ₽",
        reply_markup=kb2.as_markup(),
        parse_mode="Markdown"
    )

@dp.message(F.text == "📞 Контакты")
async def show_contacts(message: types.Message):
    await message.answer("Доставка 2–4 дня. По вопросам: @твой_ник")

@dp.callback_query(F.data.startswith("buy_"))
async def process_buy(callback: types.CallbackQuery):
    product = "Кроссовки Urban Run (2 500 ₽)" if callback.data == "buy_sneakers" else "Рюкзак City Pack (1 200 ₽)"
    user = callback.from_user
    username = f"@{user.username}" if user.username else user.full_name

    await bot.send_message(
        ADMIN_ID,
        f"🔔 **Новый заказ!**\nТовар: {product}\nПокупатель: {username}",
        parse_mode="Markdown"
    )

    await callback.message.answer(f"✅ Заявка на **{product}** принята! Скоро свяжемся с вами.", parse_mode="Markdown")
    await callback.answer()

# Мини-сервер для Render и UptimeRobot
async def health_check(request):
    return web.Response(text="Bot is alive!")

async def main():
    app = web.Application()
    app.router.add_get("/", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

    print("Магазин и веб-сервер успешно запущены!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
