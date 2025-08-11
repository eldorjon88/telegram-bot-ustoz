from telegram import ReplyKeyboardMarkup, KeyboardButton
import json
import os

DB_FILE = "db.json"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"users": {}}

def save_db(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def start_handler(update, context):
    first_name = update.message.from_user.first_name
    update.message.reply_text(f"Assalomu alaykum, {first_name}! 👋 Botga xush kelibsiz.")

    kb = [["🇺🇿 O'zbekcha", "🇬🇧 English"]]
    update.message.reply_text(
        "Iltimos, tilni tanlang:",
        reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=True)
    )

def language_handler(update, context):
    user_id = str(update.message.from_user.id)
    lang = update.message.text

    if lang == "🇬🇧 English":
        update.message.reply_text(
            "Boshqatdan /start bosib O'zbek tilini tanla.\n"
            "Sen O'zbeksen axir...#"
        )
        return

    db = load_db()
    db["users"][user_id] = {"lang": lang}
    save_db(db)

    update.message.reply_text("Iltimos ro'yxatdan o'tish uchun, ism va familiyangizni kiriting:")
    context.user_data["step"] = "name"

def registration_steps(update, context):
    user_id = str(update.message.from_user.id)
    db = load_db()
    step = context.user_data.get("step")

    if step == "name":
        db["users"][user_id]["full_name"] = update.message.text
        save_db(db)

        kb = [["Erkak", "Ayol"]]
        update.message.reply_text(
            "Jinsingizni tanlang:",
            reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=True)
        )
        context.user_data["step"] = "gender"

    elif step == "gender":
        db["users"][user_id]["gender"] = update.message.text
        save_db(db)

        kb = [
            ["Toshkent", "Samarqand"],
            ["Buxoro", "Andijon"],
            ["Namangan", "Farg'ona"],
            ["Qashqadaryo", "Xorazm"]
        ]
        update.message.reply_text(
            "Shahringizni tanlang:",
            reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=True)
        )
        context.user_data["step"] = "city"

    elif step == "city":
        db["users"][user_id]["city"] = update.message.text
        save_db(db)

        kb = [[KeyboardButton("Telefon raqamni yuborish", request_contact=True)]]
        update.message.reply_text(
            "Telefon raqamingizni yuboring:",
            reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=True)
        )
        context.user_data["step"] = "phone"

def contact_handler(update, context):
    user_id = str(update.message.from_user.id)
    contact = update.message.contact

    db = load_db()
    db["users"][user_id]["phone"] = contact.phone_number
    save_db(db)

    update.message.reply_text("Ro'yxatdan o'tdingiz.")
    context.user_data.clear()
