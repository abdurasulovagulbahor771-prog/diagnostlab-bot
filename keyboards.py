from telebot import types
from texts import get_text

def main_menu(lang: str = "uz", is_admin: bool = False):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.row(types.KeyboardButton(get_text("btn_booking", lang)))
    kb.row(types.KeyboardButton(get_text("btn_services", lang)), types.KeyboardButton(get_text("btn_prices", lang)))
    kb.row(types.KeyboardButton(get_text("btn_address", lang)), types.KeyboardButton(get_text("btn_hours", lang)))
    kb.row(types.KeyboardButton(get_text("btn_contact", lang)), types.KeyboardButton(get_text("btn_my_apps", lang)))
    kb.row(types.KeyboardButton(get_text("btn_seasonal", lang)), types.KeyboardButton(get_text("btn_lang", lang)))
    if is_admin:
        kb.row(types.KeyboardButton(get_text("btn_admin", lang)))
    return kb

def lang_inline_keyboard():
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        types.InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="setlang_uz"),
        types.InlineKeyboardButton("🇷🇺 Русский", callback_data="setlang_ru")
    )
    return kb

def cancel_keyboard(lang: str = "uz"):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton(get_text("btn_cancel", lang)))
    return kb

def phone_keyboard(lang: str = "uz"):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_contact = types.KeyboardButton(get_text("btn_send_phone", lang), request_contact=True)
    btn_cancel = types.KeyboardButton(get_text("btn_cancel", lang))
    kb.add(btn_contact)
    kb.add(btn_cancel)
    return kb

def car_models_keyboard(lang: str = "uz"):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    kb.add(
        types.KeyboardButton("Cobalt"),
        types.KeyboardButton("Gentra / Lacetti"),
        types.KeyboardButton("Nexia 1/2/3")
    )
    kb.add(
        types.KeyboardButton("Tracker"),
        types.KeyboardButton("Onix"),
        types.KeyboardButton("Spark")
    )
    other_label = "Boshqa rusum" if lang == "uz" else "Другая марка"
    kb.add(
        types.KeyboardButton("Damas / Labo"),
        types.KeyboardButton("Malibu"),
        types.KeyboardButton(other_label)
    )
    kb.row(types.KeyboardButton(get_text("btn_cancel", lang)))
    return kb

def contact_inline_keyboard(phone_clean: str, tg_username: str = "", lang: str = "uz"):
    kb = types.InlineKeyboardMarkup(row_width=1)
    if tg_username:
        kb.add(types.InlineKeyboardButton(get_text("btn_tg", lang), url=f"https://t.me/{tg_username.lstrip('@')}"))
    else:
        # Telegram raqam orqali to'g'ridan-to'g'ri usta bilan chat ochish
        clean = phone_clean.replace(" ", "").replace("-", "")
        if not clean.startswith("+"):
            clean = "+" + clean
        kb.add(types.InlineKeyboardButton(get_text("btn_tg", lang), url=f"https://t.me/{clean}"))
    return kb

def appointment_admin_keyboard(app_id: int):
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        types.InlineKeyboardButton("✅ Qabul qilish", callback_data=f"status_accept_{app_id}"),
        types.InlineKeyboardButton("❌ Rad etish", callback_data=f"status_reject_{app_id}")
    )
    kb.add(
        types.InlineKeyboardButton("🏁 Bajarildi", callback_data=f"status_done_{app_id}")
    )
    return kb

def services_categories_inline(lang: str = "uz"):
    kb = types.InlineKeyboardMarkup(row_width=1)
    if lang == "uz":
        kb.add(
            types.InlineKeyboardButton("1️⃣ Diagnostika va elektronika (ECU)", callback_data="srvcat_1"),
            types.InlineKeyboardButton("2️⃣ Elektr ta'minoti, Starter va Generator", callback_data="srvcat_2"),
            types.InlineKeyboardButton("3️⃣ Simlar (provodka), Yoritish va Salon", callback_data="srvcat_3"),
            types.InlineKeyboardButton("4️⃣ Qo'shimcha jihozlar va Signalizatsiya", callback_data="srvcat_4"),
            types.InlineKeyboardButton("5️⃣ 🛟 Yo'lga chiqish (Vizov) xizmati", callback_data="srvcat_5")
        )
    else:
        kb.add(
            types.InlineKeyboardButton("1️⃣ Диагностика и электроника (ЭБУ)", callback_data="srvcat_1"),
            types.InlineKeyboardButton("2️⃣ Электропитание, Стартер и Генератор", callback_data="srvcat_2"),
            types.InlineKeyboardButton("3️⃣ Проводка, Освещение и Салон", callback_data="srvcat_3"),
            types.InlineKeyboardButton("4️⃣ Допоборудование и Сигнализация", callback_data="srvcat_4"),
            types.InlineKeyboardButton("5️⃣ 🛟 Выездная помощь (Вызов)", callback_data="srvcat_5")
        )
    return kb

def service_detail_inline(lang: str = "uz"):
    kb = types.InlineKeyboardMarkup(row_width=1)
    book_label = "📝 Ushbu xizmatga yozilish" if lang == "uz" else "📝 Записаться на эту услугу"
    back_label = "🔙 Barcha xizmatlarga qaytish" if lang == "uz" else "🔙 Назад ко всем услугам"
    kb.add(
        types.InlineKeyboardButton(book_label, callback_data="srv_book"),
        types.InlineKeyboardButton(back_label, callback_data="srv_back")
    )
    return kb

def admin_panel_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(types.KeyboardButton("📊 Statistika"), types.KeyboardButton("📝 So'nggi arizalar"))
    kb.add(types.KeyboardButton("❄️ Qishki eslatma tarqatish"), types.KeyboardButton("📢 O'z xabaringizni tarqatish"))
    kb.add(types.KeyboardButton("🔙 Bosh menyuga qaytish"))
    return kb
