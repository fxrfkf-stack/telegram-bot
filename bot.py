


from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import asyncio
import os

TOKEN = "8339434465:AAFpslabYZhhtRguUhWhLjzXGh0WxYpQHTc"
ADMIN_ID = 7862748452  # o'z ID'ingizni kiriting

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

GROUPS_FILE = "groups.txt"
AD_FILE = "ad_text.txt"

RUNNING = False   # avtomatik reklama holati

# Fayllarni tayyorlash
for file in [GROUPS_FILE, AD_FILE]:
    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8") as f:
            if file == AD_FILE:
                f.write("📢 Toshkentga Andijonga reklama! 👨‍💻")


# === Guruhga qo‘shilganda saqlash ===
@dp.message_handler(content_types=types.ContentType.NEW_CHAT_MEMBERS)
async def added_to_group(message: types.Message):
    for new_member in message.new_chat_members:
        if new_member.id == (await bot.me).id:
            chat_id = str(message.chat.id)
            title = message.chat.title

            with open(GROUPS_FILE, "r", encoding="utf-8") as f:
                groups = [line.strip() for line in f if line.strip()]

            if chat_id not in groups:
                with open(GROUPS_FILE, "a", encoding="utf-8") as f:
                    f.write(chat_id + "\n")

            await message.answer(f"✅ Bot guruhga qo‘shildi: {title}\n🆔 ID: {chat_id}")


# === /start ===
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "👋 Salom! Men avtomatik reklama tarqatuvchi botman.\n\n"
        "🧭 Buyruqlar:\n"
        "/set_ad - reklama matnini o‘zgartirish\n"
        "/send - hozir reklama yuborish bu shart emas pastdagi asosiy\n"
        "/start_ad - avtomatik reklama boshlash\n"
        "/stop_ad - avtomatik reklama to‘xtatish"
    )


# === Reklama matnini o‘zgartirish ===
@dp.message_handler(commands=['set_ad'])
async def set_ad(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        return await message.answer("❌ Sizda ruxsat yo‘q olish uchun +998938702557 raqamiga tel qiling batafsil malumotni bilib oling!.")

    ad_text = message.text.replace("/set_ad", "").strip()
    if not ad_text:
        return await message.answer("✏️ Yangi reklama matnini kiriting.\nMisol:\n`/set_ad Shu yozuv tarqatiladi!`", parse_mode="Markdown")

    with open(AD_FILE, "w", encoding="utf-8") as f:
        f.write(ad_text)

    await message.answer(f"✅ Reklama matni yangilandi:\n\n{ad_text}")


# === Qo‘lda reklama yuborish ===
@dp.message_handler(commands=['send'])
async def send_once(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        return await message.answer("❌ Ruxsat yo‘q.")

    with open(AD_FILE, "r", encoding="utf-8") as f:
        ad_text = f.read()

    with open(GROUPS_FILE, "r", encoding="utf-8") as f:
        groups = [line.strip() for line in f if line.strip()]

    if not groups:
        return await message.answer("⚠️ Hozircha guruhlar yo‘q guruhga qoshing!.")

    sent = 0
    for gid in groups:
        try:
            await bot.send_message(int(gid), ad_text)
            sent += 1
            await asyncio.sleep(2)
        except Exception as e:
            print(f"Xatolik: {e}")

    await message.answer(f"✅ Reklama {sent} ta guruhga yuborildi.")


# === Avtomatik reklama funksiyasi ===
async def auto_send():
    global RUNNING
    while RUNNING:
        with open(AD_FILE, "r", encoding="utf-8") as f:
            ad_text = f.read()

        with open(GROUPS_FILE, "r", encoding="utf-8") as f:
            groups = [line.strip() for line in f if line.strip()]

        for gid in groups:
            try:
                await bot.send_message(int(gid), ad_text)
                await asyncio.sleep(2)
            except Exception as e:
                print(f"Xatolik: {e}")
        await asyncio.sleep(120)


# === Avtomatik reklama boshqaruvi ===
@dp.message_handler(commands=['start_ad'])
async def start_auto(message: types.Message):
    global RUNNING
    if message.from_user.id != ADMIN_ID:
        return await message.answer("❌ Sizda ruxsat yo‘q.")
    if RUNNING:
        return await message.answer("⚙️ Avtomatik reklama allaqachon ishlayapti.")

    RUNNING = True
    asyncio.create_task(auto_send())
    await message.answer("🚀 Avtomatik reklama tarqatish boshlandi!")


@dp.message_handler(commands=['stop_ad'])
async def stop_auto(message: types.Message):
    global RUNNING
    if message.from_user.id != ADMIN_ID:
        return

    RUNNING = False
    await message.answer("🛑 Avtomatik reklama to‘xtatildi.")


# === Ishga tushirish ===
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)


from flask import Flask
import threading

app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host="0.0.0.0", port=10000)

threading.Thread(target=run).start()
