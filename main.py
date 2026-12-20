import asyncio
import json
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = 5844980534
FAYL = "kinolar.json"

bot = Bot(token=TOKEN)
dp = Dispatcher()


def yuklash():
    if os.path.exists(FAYL):
        with open(FAYL, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def saqlash(data):
    with open(FAYL, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Salom! Kino kodini yozing, men kinoni yuboraman.")


@dp.message(F.video & (F.from_user.id == ADMIN_ID))
async def kino_qosh(message: Message):
    data = yuklash()
    kod = str(len(data) + 1)
    data[kod] = {
        "file_id": message.video.file_id,
        "nom": message.caption or "Nomsiz kino",
    }
    saqlash(data)
    await message.answer(f"Kino qo'shildi. Kodi: {kod}")


@dp.message(F.text)
async def kod_bilan(message: Message):
    data = yuklash()
    kod = message.text.strip()
    if kod in data:
        kino = data[kod]
        await message.answer_video(kino["file_id"], caption=kino["nom"])
    else:
        await message.answer("Bunday kodli kino topilmadi.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
