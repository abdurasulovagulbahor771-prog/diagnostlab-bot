import logging
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot import types
from datetime import datetime

import config
import database
import keyboards
from texts import get_text

# Render bepul Web Service uchun mini veb-server (port tinglash uchun)
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Diagnostika 98 Telegram Bot is running!")

    def log_message(self, format, *args):
        pass  # Konsolga ortiqcha so'rov loglarini chiqarmaslik uchun

def start_health_check_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()

# Orqa fonda portni tinglashni boshlaymiz
threading.Thread(target=start_health_check_server, daemon=True).start()

# Render uyqu rejimiga (sleep) ketib qolmasligi uchun har 10 daqiqada o'zini-o'zi uyg'otib turish
def keep_alive_ping():
    import time
    import urllib.request
    url = "https://diagnostlab-bot.onrender.com"
    while True:
        time.sleep(600)  # Har 10 daqiqada (600 soniya)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "KeepAliveBot/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                pass
        except Exception as e:
            pass

threading.Thread(target=keep_alive_ping, daemon=True).start()

# Logging sozlash
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

bot = telebot.TeleBot(config.BOT_TOKEN, parse_mode="HTML")

# Ma'lumotlar bazasini ishga tushirish
database.init_db()

# Telegram rasmiy Menyu (Menu) tugmasiga buyruqlarni o'rnatish
def setup_bot_commands():
    try:
        commands_uz = [
            types.BotCommand("start", "🚀 Asosiy menyu / Botni yangilash"),
            types.BotCommand("lang", "🌐 Tilni o'zgartirish / Сменить язык"),
            types.BotCommand("myid", "🆔 Mening Telegram ID raqamim")
        ]
        bot.set_my_commands(commands_uz)

        commands_ru = [
            types.BotCommand("start", "🚀 Главное меню / Перезапуск"),
            types.BotCommand("lang", "🌐 Сменить язык / Tilni o'zgartirish"),
            types.BotCommand("myid", "🆔 Мой Telegram ID")
        ]
        bot.set_my_commands(commands_ru, language_code="ru")
    except Exception as e:
        logger.error(f"Buyruqlarni o'rnatishda xatolik: {e}")

setup_bot_commands()

# Vaqtinchalik sessiyalar
booking_sessions = {}
broadcast_sessions = {}

def is_admin(user_id: int) -> bool:
    return user_id in config.ADMINS

def get_status_badge(status: str, lang: str = "uz") -> str:
    badges = {
        "uz": {
            "yangi": "🟡 Yangi (ko'rib chiqilmoqda)",
            "qabul_qilindi": "🟢 Qabul qilindi",
            "bekor_qilindi": "🔴 Bekor qilindi",
            "yakunlandi": "🏁 Bajarildi"
        },
        "ru": {
            "yangi": "🟡 Новая (на рассмотрении)",
            "qabul_qilindi": "🟢 Принята",
            "bekor_qilindi": "🔴 Отклонена",
            "yakunlandi": "🏁 Выполнена"
        }
    }
    lang_badges = badges.get(lang, badges["uz"])
    return lang_badges.get(status, status)

# ==================== BUYRUQLAR (COMMANDS) ====================

@bot.message_handler(commands=["start"])
def cmd_start(message: types.Message):
    user = message.from_user
    database.add_or_update_user(
        user_id=user.id,
        full_name=user.full_name,
        username=user.username
    )
    lang = database.get_user_lang(user.id)
    admin_flag = is_admin(user.id)
    
    welcome_text = get_text("welcome", lang, name=user.first_name)
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=keyboards.main_menu(lang, admin_flag)
    )

@bot.message_handler(commands=["lang", "language"])
def cmd_lang(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    bot.send_message(
        message.chat.id,
        get_text("choose_lang", lang),
        reply_markup=keyboards.lang_inline_keyboard()
    )

@bot.message_handler(commands=["myid"])
def cmd_myid(message: types.Message):
    user_id = message.from_user.id
    admin_status = "✅ Ha, siz adminsiz." if is_admin(user_id) else "❌ Yo'q, siz hozircha oddiy foydalanuvchisiz."
    text = (
        f"🆔 Sizning Telegram ID raqamingiz:\n<code>{user_id}</code>\n\n"
        f"Adminlik holati: {admin_status}\n\n"
        f"<i>Eslatma: Agar bot egasi bo'lsangiz, ushbu ID raqamni <code>.env</code> faylidagi <code>ADMINS</code> parametriga kiriting.</i>"
    )
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=["admin"])
def cmd_admin(message: types.Message):
    if not is_admin(message.from_user.id):
        bot.send_message(message.chat.id, "⛔ Bu bo'lim faqat adminlar uchun mo'ljallangan.")
        return
    bot.send_message(
        message.chat.id,
        "⚙️ <b>Admin boshqaruv paneliga xush kelibsiz!</b>\n\nQuyidagi amallardan birini tanlang:",
        reply_markup=keyboards.admin_panel_keyboard()
    )

# ==================== TIL O'ZGARTIRISH (CALLBACK) ====================

@bot.callback_query_handler(func=lambda call: call.data.startswith("setlang_"))
def handle_set_lang(call: types.CallbackQuery):
    selected_lang = call.data.split("_")[1] # "uz" or "ru"
    database.set_user_lang(call.from_user.id, selected_lang)
    
    bot.answer_callback_query(call.id)
    
    # Xabarni yangilash
    confirm_text = get_text("lang_changed", selected_lang)
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=confirm_text
    )
    # Yangi tildagi menyuni yuborish
    bot.send_message(
        call.message.chat.id,
        get_text("welcome", selected_lang, name=call.from_user.first_name),
        reply_markup=keyboards.main_menu(selected_lang, is_admin(call.from_user.id))
    )

# ==================== BEKOR QILISH ====================

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Bekor qilish", "Отмена", "Bosh menyuga"]))
def handle_cancel(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if user_id in booking_sessions:
        del booking_sessions[user_id]
    if user_id in broadcast_sessions:
        del broadcast_sessions[user_id]
        
    bot.send_message(
        message.chat.id,
        get_text("cancelled", lang),
        reply_markup=keyboards.main_menu(lang, is_admin(user_id))
    )

# ==================== ASOSIY MENYU BO'LIMLARI ====================

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Xizmat", "Услуги"]))
def handle_services(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        get_text("services_main", lang),
        reply_markup=keyboards.services_categories_inline(lang)
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("srvcat_"))
def handle_service_category(call: types.CallbackQuery):
    cat_num = call.data.split("_")[1]
    lang = database.get_user_lang(call.from_user.id)
    text = get_text(f"service_cat_{cat_num}", lang)
    bot.answer_callback_query(call.id)
    try:
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            reply_markup=keyboards.service_detail_inline(lang)
        )
    except Exception as e:
        logger.error(f"Xizmat tafsilotini ko'rsatishda xato: {e}")

@bot.callback_query_handler(func=lambda call: call.data == "srv_back")
def handle_service_back(call: types.CallbackQuery):
    lang = database.get_user_lang(call.from_user.id)
    bot.answer_callback_query(call.id)
    try:
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=get_text("services_main", lang),
            reply_markup=keyboards.services_categories_inline(lang)
        )
    except Exception as e:
        logger.error(f"Xizmatlar menyusiga qaytishda xato: {e}")

@bot.callback_query_handler(func=lambda call: call.data == "srv_book")
def handle_service_book(call: types.CallbackQuery):
    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    lang = database.get_user_lang(user_id)
    booking_sessions[user_id] = {"lang": lang}
    
    msg = bot.send_message(
        call.message.chat.id,
        get_text("step_name", lang),
        reply_markup=keyboards.cancel_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_name)

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Narx", "Цен"]))
def handle_prices(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(message.chat.id, get_text("prices", lang, phone=config.TELEFON))

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Ish vaqti", "Время работы"]))
def handle_working_hours(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(message.chat.id, get_text("hours", lang, hours=config.ISH_VAQTI))

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Manzil", "Адрес"]))
def handle_address(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        get_text("address", lang, address=config.MANZIL, phone=config.TELEFON)
    )

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Bog", "bog", "Kontakt", "kontakt"]))
def handle_contact(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        get_text("contact", lang, master=config.USTA_ISMI, phone=config.TELEFON),
        reply_markup=keyboards.contact_inline_keyboard(config.TELEFON_TOZA, config.USTA_TG_USERNAME, lang)
    )

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Mavsumiy", "Сезонные", "Aksiyalar", "Акции"]))
def handle_seasonal(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(message.chat.id, get_text("seasonal", lang))

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Tilni", "Сменить язык", "Язык"]))
def handle_change_lang(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        get_text("choose_lang", lang),
        reply_markup=keyboards.lang_inline_keyboard()
    )

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Mening arizalarim", "Мои заявки"]))
def handle_my_appointments(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    apps = database.get_user_appointments(user_id, limit=5)
    
    if not apps:
        bot.send_message(
            message.chat.id,
            get_text("no_apps", lang),
            reply_markup=keyboards.main_menu(lang, is_admin(user_id))
        )
        return
        
    text = get_text("my_apps_header", lang)
    for app in apps:
        badge = get_status_badge(app["status"], lang)
        text += (
            f"🔹 <b>#{app['id']}</b> ({app['created_at'][:16]})\n"
            f"🚗 {app['car_model']}\n"
            f"⚠️ {app['problem']}\n"
            f"🕒 {app['preferred_time']}\n"
            f"📌 {badge}\n\n"
        )
    bot.send_message(message.chat.id, text)

# ==================== NAVBATGA YOZILISH (BOOKING FLOW) ====================

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Navbat", "Записаться", "Запись"]))
def start_booking(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    booking_sessions[user_id] = {"lang": lang}
    
    msg = bot.send_message(
        message.chat.id,
        get_text("step_name", lang),
        reply_markup=keyboards.cancel_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_name)

def step_name(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return

    name = message.text.strip() if message.text else ""
    if not name or len(name) < 2:
        err = "Iltimos, ismingizni to'g'ri kiriting:" if lang == "uz" else "Пожалуйста, введите ваше имя правильно:"
        msg = bot.send_message(message.chat.id, err)
        bot.register_next_step_handler(msg, step_name)
        return
        
    booking_sessions[user_id]["name"] = name
    
    msg = bot.send_message(
        message.chat.id,
        get_text("step_phone", lang, name=name),
        reply_markup=keyboards.phone_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_phone)

def step_phone(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return

    phone = None
    if message.contact:
        phone = message.contact.phone_number
        if not phone.startswith("+"):
            phone = "+" + phone
    elif message.text:
        phone = message.text.strip()
        
    if not phone or len(phone) < 7:
        err = ("Iltimos, telefon raqamingizni to'g'ri kiriting:" if lang == "uz" 
               else "Пожалуйста, введите номер телефона правильно:")
        msg = bot.send_message(message.chat.id, err, reply_markup=keyboards.phone_keyboard(lang))
        bot.register_next_step_handler(msg, step_phone)
        return
        
    booking_sessions[user_id]["phone"] = phone
    database.add_or_update_user(
        user_id=user_id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
        phone=phone
    )
    
    msg = bot.send_message(
        message.chat.id,
        get_text("step_car", lang),
        reply_markup=keyboards.car_models_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_car)

def step_car(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return

    car_model = message.text.strip() if message.text else ""
    if not car_model:
        err = "Iltimos, mashina rusumini tanlang:" if lang == "uz" else "Пожалуйста, выберите модель автомобиля:"
        msg = bot.send_message(message.chat.id, err)
        bot.register_next_step_handler(msg, step_car)
        return
        
    booking_sessions[user_id]["car_model"] = car_model
    
    msg = bot.send_message(
        message.chat.id,
        get_text("step_problem", lang),
        reply_markup=keyboards.cancel_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_problem)

def step_problem(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return

    problem = message.text.strip() if message.text else ""
    if not problem:
        err = "Iltimos, nosozlik haqida yozing:" if lang == "uz" else "Пожалуйста, опишите неисправность:"
        msg = bot.send_message(message.chat.id, err)
        bot.register_next_step_handler(msg, step_problem)
        return
        
    booking_sessions[user_id]["problem"] = problem
    
    msg = bot.send_message(
        message.chat.id,
        get_text("step_time", lang),
        reply_markup=keyboards.cancel_keyboard(lang)
    )
    bot.register_next_step_handler(msg, step_preferred_time)

def step_preferred_time(message: types.Message):
    user_id = message.from_user.id
    lang = database.get_user_lang(user_id)
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return

    preferred_time = message.text.strip() if message.text else ""
    if not preferred_time:
        err = "Iltimos, qulay vaqtni yozing:" if lang == "uz" else "Пожалуйста, укажите удобное время:"
        msg = bot.send_message(message.chat.id, err)
        bot.register_next_step_handler(msg, step_preferred_time)
        return
        
    booking_sessions[user_id]["preferred_time"] = preferred_time
    session = booking_sessions[user_id]
    
    app_id = database.save_appointment(
        user_id=user_id,
        name=session["name"],
        phone=session["phone"],
        car_model=session["car_model"],
        problem=session["problem"],
        preferred_time=session["preferred_time"]
    )
    
    del booking_sessions[user_id]
    
    success_text = get_text(
        "booking_success", lang,
        app_id=app_id,
        name=session["name"],
        phone=session["phone"],
        car=session["car_model"],
        problem=session["problem"],
        time=session["preferred_time"]
    )
    bot.send_message(
        message.chat.id,
        success_text,
        reply_markup=keyboards.main_menu(lang, is_admin(user_id))
    )
    
    notify_admins_new_appointment(app_id, session, user_id, lang)

def notify_admins_new_appointment(app_id: int, data: dict, client_id: int, client_lang: str):
    lang_flag = "🇺🇿 O'zbekcha" if client_lang == "uz" else "🇷🇺 Русский"
    admin_text = (
        f"🔔 <b>YANGI ARIZA! (#{app_id})</b>\n\n"
        f"👤 <b>Mijoz:</b> {data['name']}\n"
        f"📞 <b>Telefon:</b> <code>{data['phone']}</code>\n"
        f"🚗 <b>Mashina:</b> {data['car_model']}\n"
        f"⚠️ <b>Muammo:</b> {data['problem']}\n"
        f"🕒 <b>Kelish vaqti:</b> {data['preferred_time']}\n"
        f"🌐 <b>Mijoz tili:</b> {lang_flag}\n"
        f"🆔 <b>Telegram ID:</b> <code>{client_id}</code>\n"
        f"📅 <b>Sana:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )
    
    for admin_id in config.ADMINS:
        try:
            bot.send_message(
                admin_id,
                admin_text,
                reply_markup=keyboards.appointment_admin_keyboard(app_id)
            )
        except Exception as e:
            logger.error(f"Adminga ({admin_id}) xabar yuborishda xatolik: {e}")

# ==================== CALLBACK (ADMIN HOLATNI O'ZGARTIRISH) ====================

@bot.callback_query_handler(func=lambda call: call.data.startswith("status_"))
def handle_status_change(call: types.CallbackQuery):
    if not is_admin(call.from_user.id):
        bot.answer_callback_query(call.id, "Siz admin emassiz!", show_alert=True)
        return
        
    parts = call.data.split("_")
    action = parts[1]  # accept, reject, done
    app_id = int(parts[2])
    
    app = database.get_appointment(app_id)
    if not app:
        bot.answer_callback_query(call.id, "Ariza topilmadi!", show_alert=True)
        return
        
    status_map = {
        "accept": ("qabul_qilindi", "🟢 Qabul qilindi"),
        "reject": ("bekor_qilindi", "🔴 Bekor qilindi"),
        "done": ("yakunlandi", "🏁 Bajarildi")
    }
    
    new_status, status_label = status_map.get(action, ("yangi", "🟡 Yangi"))
    database.update_appointment_status(app_id, new_status)
    bot.answer_callback_query(call.id, f"Ariza #{app_id}: {status_label}")
    
    try:
        updated_text = call.message.text + f"\n\n<b>Holat:</b> {status_label} (Admin: {call.from_user.first_name})"
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=updated_text,
            reply_markup=keyboards.appointment_admin_keyboard(app_id)
        )
    except Exception as e:
        logger.error(f"Xabarni yangilashda xato: {e}")
        
    # Mijozga uning o'z tilida xabar yuborish
    client_id = app["user_id"]
    client_lang = database.get_user_lang(client_id)
    
    msg_key_map = {
        "accept": "app_status_accepted",
        "reject": "app_status_rejected",
        "done": "app_status_done"
    }
    key = msg_key_map.get(action)
    if key:
        client_text = get_text(key, client_lang, app_id=app_id, phone=config.TELEFON)
        try:
            bot.send_message(client_id, client_text)
        except Exception as e:
            logger.error(f"Mijozga ({client_id}) xabar yetkazilmadi: {e}")

# ==================== ADMIN PANEL ====================

@bot.message_handler(func=lambda m: m.text and any(k in m.text for k in ["Admin panel", "Панель админа"]))
def handle_admin_panel(message: types.Message):
    if not is_admin(message.from_user.id):
        return
    bot.send_message(
        message.chat.id,
        "⚙️ <b>Admin boshqaruv paneli</b>\n\nQuyidagi amallardan birini tanlang:",
        reply_markup=keyboards.admin_panel_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "📊 Statistika")
def handle_admin_stats(message: types.Message):
    if not is_admin(message.from_user.id):
        return
    stats = database.get_stats()
    text = (
        "📊 <b>Bot statistikasi:</b>\n\n"
        f"👥 Jami foydalanuvchilar: <b>{stats['total_users']} ta</b>\n"
        f"📝 Jami arizalar: <b>{stats['total_apps']} ta</b>\n"
        f"🟡 Yangi arizalar: <b>{stats['new_apps']} ta</b>\n"
        f"📅 Bugungi arizalar: <b>{stats['today_apps']} ta</b>"
    )
    bot.send_message(message.chat.id, text)

@bot.message_handler(func=lambda m: m.text == "📝 So'nggi arizalar")
def handle_recent_orders(message: types.Message):
    if not is_admin(message.from_user.id):
        return
    apps = database.get_recent_appointments(limit=5)
    if not apps:
        bot.send_message(message.chat.id, "Arizalar mavjud emas.")
        return
        
    for app in apps:
        badge = get_status_badge(app["status"], "uz")
        text = (
            f"🔹 <b>Ariza #{app['id']}</b> ({app['created_at'][:16]})\n"
            f"👤 <b>Mijoz:</b> {app['name']}\n"
            f"📞 <b>Telefon:</b> <code>{app['phone']}</code>\n"
            f"🚗 <b>Mashina:</b> {app['car_model']}\n"
            f"⚠️ <b>Muammo:</b> {app['problem']}\n"
            f"🕒 <b>Kelish vaqti:</b> {app['preferred_time']}\n"
            f"📌 <b>Holat:</b> {badge}"
        )
        bot.send_message(
            message.chat.id,
            text,
            reply_markup=keyboards.appointment_admin_keyboard(app["id"])
        )

# Mavsumiy xabarnoma (Smart Rassilka: O'zbeklarga o'zbekcha, Ruslarga ruscha)
@bot.message_handler(func=lambda m: m.text == "❄️ Qishki eslatma tarqatish")
def handle_seasonal_broadcast(message: types.Message):
    if not is_admin(message.from_user.id):
        return
        
    users = database.get_users_by_lang()
    total = len(users)
    if total == 0:
        bot.send_message(message.chat.id, "Foydalanuvchilar mavjud emas.")
        return

    bot.send_message(
        message.chat.id,
        f"⏳ Barcha foydalanuvchilarga ({total} ta) qishki mavsumiy tavsiyalar o'z tillarida tarqatilmoqda..."
    )
    
    success = 0
    failed = 0
    
    for row in users:
        uid = row["user_id"]
        ulang = row["lang"] or "uz"
        msg_text = get_text("seasonal", ulang)
        try:
            bot.send_message(uid, msg_text)
            success += 1
        except Exception:
            failed += 1
            
    bot.send_message(
        message.chat.id,
        f"📢 <b>Qishki eslatma tarqatish yakunlandi!</b>\n\n"
        f"✅ Muvaffaqiyatli yetkazildi: <b>{success} ta</b>\n"
        f"❌ Yetib bormadi (bloklaganlar): <b>{failed} ta</b>",
        reply_markup=keyboards.admin_panel_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "📢 O'z xabaringizni tarqatish")
def handle_custom_broadcast(message: types.Message):
    if not is_admin(message.from_user.id):
        return
    msg = bot.send_message(
        message.chat.id,
        "📢 Barcha bot a'zolariga yuboriladigan xabarni (matn, rasm yoki e'lon) yuboring:",
        reply_markup=keyboards.cancel_keyboard("uz")
    )
    bot.register_next_step_handler(msg, step_broadcast_send)

def step_broadcast_send(message: types.Message):
    user_id = message.from_user.id
    if message.text in ["❌ Bekor qilish", "❌ Отмена"]:
        handle_cancel(message)
        return
        
    user_ids = database.get_all_user_ids()
    total = len(user_ids)
    success = 0
    failed = 0
    
    bot.send_message(
        message.chat.id,
        f"⏳ Xabar tarqatish boshlandi... (Jami: {total} ta)"
    )
    
    for uid in user_ids:
        try:
            bot.copy_message(chat_id=uid, from_chat_id=message.chat.id, message_id=message.message_id)
            success += 1
        except Exception:
            failed += 1
            
    bot.send_message(
        message.chat.id,
        f"📢 <b>Xabar tarqatish yakunlandi!</b>\n\n"
        f"✅ Yetib bordi: {success} ta\n"
        f"❌ Yetib bormadi: {failed} ta",
        reply_markup=keyboards.admin_panel_keyboard()
    )

# ==================== NOMA'LUM XABARLAR ====================

@bot.message_handler(func=lambda m: True)
def handle_unknown(message: types.Message):
    lang = database.get_user_lang(message.from_user.id)
    bot.send_message(
        message.chat.id,
        get_text("unknown", lang),
        reply_markup=keyboards.main_menu(lang, is_admin(message.from_user.id))
    )

if __name__ == "__main__":
    print("=" * 40)
    print("🚀 Diagnostika 98 Telegram boti ishga tushdi...")
    print(f"👤 Usta: {config.USTA_ISMI} ({config.TELEFON})")
    print(f"📍 Manzil: {config.MANZIL}")
    print(f"👑 Adminlar soni: {len(config.ADMINS)}")
    print("=" * 40)
    
    try:
        bot.infinity_polling(skip_pending=True)
    except Exception as e:
        logger.exception(f"Bot to'xtab qoldi: {e}")
