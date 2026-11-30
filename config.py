import os
from dotenv import load_dotenv

# .env faylidan o'zgaruvchilarni yuklash
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "9097994538:AAG0MjluSR0LoVP1QsLFlDpXMtPAAWXzQXI")

# Adminlarning Telegram ID raqamlari (vergul bilan bir nechtasini yozish mumkin)
# Masalan: "12345678,87654321"
ADMINS_RAW = os.getenv("ADMINS", "")
ADMINS = [int(admin_id.strip()) for admin_id in ADMINS_RAW.split(",") if admin_id.strip().isdigit()]

# Usta va xizmat ma'lumotlari
USTA_ISMI = os.getenv("USTA_ISMI", "Abdumomin")
USTA_FAMILYASI = os.getenv("USTA_FAMILYASI", "")
TELEFON = os.getenv("TELEFON", "+998 50 525 98 98")
TELEFON_TOZA = os.getenv("TELEFON_TOZA", "+998505259898")
USTA_TG_USERNAME = os.getenv("USTA_TG_USERNAME", "") # masalan: "abdumomin_usta" (@ belgisiz)

MANZIL = os.getenv("MANZIL", "Farg'ona shahar (Mo'ljal: EVES)")
ISH_VAQTI = os.getenv("ISH_VAQTI", "09:00 dan 22:00 gacha")

# Geolokatsiya koordinatalari (Xaritada yuborish uchun)
# Farg'ona shahar EVES mo'ljali atrofidagi koordinatalar
LATITUDE = float(os.getenv("LATITUDE", "40.384218"))
LONGITUDE = float(os.getenv("LONGITUDE", "71.784321"))

XIZMATLAR = (
    "🔧 <b>Bizning xizmatlarimiz:</b>\n\n"
    "• 💻 Kompyuter diagnostikasi (barcha rusumlar)\n"
    "• 🔋 Akkumulyator tekshirish va almashtirish\n"
    "• ⚡ Generator ta'miri va sozlash\n"
    "• 🔄 Starter ta'miri va almashtirish\n"
    "• 🔌 Sim-o'tkazgichlar (provodka) to'liq ta'miri\n"
    "• 💡 Chiroqlar, fara, stop va signal o'rnatish\n"
    "• 📟 Datchiklar nosozligini aniqlash\n"
    "• 🛠 Elektr bilan bog'liq har qanday qiyin nosozliklar"
)

NARXLAR = (
    "💰 <b>Xizmatlar bo'yicha narxlar:</b>\n\n"
    "• Kompyuter diagnostikasi: <b>50 000 so'mdan</b>\n"
    "• Akkumulyator tekshirish: <b>bepul / arzon</b>\n"
    "• Starter va Generator yechib-o'rnatish: <b>kelishilgan holda</b>\n"
    "• Provodka tiklash: <b>nosozlik hajmiga qarab</b>\n\n"
    "<i>Eslatma: Aniq narx avtomobil ko'rib chiqilgach belgilanadi.</i>"
)
