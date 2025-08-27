from aiogram import Bot, Dispatcher
import asyncio



bot = Bot("8493581134:AAHoMidStdgVWwc0LY1MkKjzXISKPielUNc")
dp = Dispatcher()


if __name__ == '__main__':
    print("BOT ISHGA TUSHDI !!")
    asyncio.run(dp.start_polling(bot))