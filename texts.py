# Diagnostika 98 — Ko'p tillilik lug'ati (O'zbekcha & Ruscha)

TEXTS = {
    "uz": {
        "welcome": (
            "Assalomu alaykum, <b>{name}</b>! 👋\n\n"
            "<b>«Diagnostika 98»</b> — Avtoelektrik usta xizmatining rasmiy botiga xush kelibsiz!\n\n"
            "Kerakli bo'limni tanlang 👇"
        ),
        "choose_lang": "Tilni tanlang / Выберите язык:",
        "lang_changed": "✅ Til muvaffaqiyatli o'zgartirildi: <b>O'zbekcha</b> 🇺🇿",
        
        # Tugmalar
        "btn_booking": "📝 Navbatga yozilish",
        "btn_services": "🔧 Xizmatlar",
        "btn_prices": "💰 Narxlar",
        "btn_address": "📍 Manzil",
        "btn_hours": "🕒 Ish vaqti",
        "btn_contact": "📞 Bog'lanish",
        "btn_my_apps": "📋 Mening arizalarim",
        "btn_seasonal": "🎁 Mavsumiy tavsiyalar & Aksiyalar",
        "btn_lang": "🌐 Tilni o'zgartirish",
        "btn_admin": "⚙️ Admin panel",
        "btn_cancel": "❌ Bekor qilish",
        "btn_send_phone": "📱 Telefon raqamni ulashish",
        
        # Xizmatlar umumiy ko'rinishi
        "services_main": (
            "🔧 <b>«Diagnostika 98» xizmatlari turlari:</b>\n\n"
            "1️⃣ <b>Diagnostika va elektronika:</b>\n"
            "Kompyuter diagnostikasi, ECU («miya»), datchiklar, immobilayzer, Airbag.\n\n"
            "2️⃣ <b>Elektr ta'minoti va dvigatelni ishga tushirish:</b>\n"
            "Akkumulyator, generator, starter, o't oldirish (zajiganiye), benzonasos.\n\n"
            "3️⃣ <b>Simlar, yoritish va salon jihozlari:</b>\n"
            "Provodka, saqlagichlar, faralar/LED, asboblar paneli, pechka, oynalar.\n\n"
            "4️⃣ <b>Qo'shimcha jihozlar va xavfsizlik:</b>\n"
            "Magicar/Starline, Android monitor, avtoakustika, kameralar, videoregistrator.\n\n"
            "5️⃣ <b>Yo'lga chiqish (vizov) va favqulodda yordam:</b>\n"
            "Yo'lda qolgan mashinaga borish, prikurit qilish, blokirovkani ochish.\n\n"
            "<i>Batafsil ma'lumot olish uchun quyidagi bo'limlardan birini tanlang:</i>"
        ),

        # Xizmatlar kategoriyalari bo'yicha batafsil
        "service_cat_1": (
            "1️⃣ <b>Diagnostika va elektron boshqaruv tizimlari:</b>\n\n"
            "• 💻 <b>Kompyuter diagnostikasi:</b> Maxsus zamonaviy skanerlar orqali avtomobilning barcha elektron tizimlaridagi xatoliklarni o'qish va tozalash.\n\n"
            "• 🧠 <b>Elektron boshqaruv blokini (ECU / «miya») ta'mirlash:</b> Bloklarning kuygan qismlarini tiklash, dasturini yangilash (proshivka) va moslashtirish (adaptatsiya).\n\n"
            "• 📟 <b>Datchiklarni tekshirish va almashtirish:</b> Dvigatel, ABS, havo o'lchagich (DMRV), kislorod (lyambda-zond), tirsakli val va harorat datchiklarini sozlash.\n\n"
            "• 🔑 <b>Immobilayzer va kalitlar bilan ishlash:</b> Yo'qolgan kalitlarni tizimdan o'chirish, yangi chipli kalitlarni dasturlash va blokirovkani ochish.\n\n"
            "• 🛡 <b>SRS Airbag tizimi:</b> Avariyadan so'ng xavfsizlik yostiqchalari blokidagi «Crash Data» xatoliklarini tozalash va tizimni tiklash."
        ),

        "service_cat_2": (
            "2️⃣ <b>Elektr ta'minoti va dvigatelni ishga tushirish:</b>\n\n"
            "• 🔋 <b>Akkumulyator (AKB) xizmati:</b> Quvvat darajasini o'lchash, klemmalarni tozalash, almashtirish va tizimda «tok oqishi» (utechka) bor-yo'qligini aniqlash.\n\n"
            "• ⚡ <b>Generatorni ta'mirlash:</b> Tok ishlab chiqaruvchi generatorni yechish, podshipnik, cho'tka (shchetka), diod ko'prigi va rele-regulyatorini almashtirish.\n\n"
            "• 🔄 <b>Starterni ta'mirlash:</b> Dvigatelni yurgizuvchi starterni qismlarga ajratish, bendiks, vtulka va tortuvchi relesini (vtyagivayushiy) tuzatish.\n\n"
            "• 🔥 <b>O't oldirish tizimi (zajiganiye):</b> Svechalar, yuqori kuchlanishli simlar va o't oldirish g'altaklarini (katushka) tekshirish hamda almashtirish.\n\n"
            "• ⛽ <b>Yonilg'i nasosi (benzonasos) elektr qismi:</b> Nasosga kelayotgan tokni tekshirish, relesini almashtirish va nasos motorini yangilash."
        ),

        "service_cat_3": (
            "3️⃣ <b>Simlar, yoritish va salon jihozlari:</b>\n\n"
            "• 🔌 <b>Elektr simlarini (provodka) tiklash:</b> Qisqa tutashuvlarni topish, chirigan yoki kuygan simlarni almashtirish va sifatli izolyatsiya qilish.\n\n"
            "• 🧯 <b>Saqlagichlar (predoxranitel) va relelar bloki:</b> Kuygan saqlagichlarni almashtirish va nosoz relelarni tuzatish.\n\n"
            "• 💡 <b>Tashqi yoritish tizimi:</b> Yaqin va uzoq faralar, tumanga qarshi chiroqlar (PTF), burilish va stop signallarini ta'mirlash, LED va ksenon lampalar o'rnatish.\n\n"
            "• 🎛 <b>Ichki yoritish va asboblar paneli:</b> Salon chiroqlari, spidometr, taxometr va boshqa ko'rsatkichlar paneli (shchitok priborov) yoritishini hamda strelkalarini tuzatish.\n\n"
            "• 🪟 <b>Oyna va o'rindiq tizimlari:</b> Elektr oyna ko'targichlar, oyna tozalagichlar (dvornik), o'rindiq va yon oynalar isitgichlarini ta'mirlash.\n\n"
            "• ❄️ <b>Isitish va sovutish tizimi:</b> Pechka ventilyatori motori, radiator sovutish ventilyatori va konditsioner kompressorining elektr ulanishlarini sozlash."
        ),

        "service_cat_4": (
            "4️⃣ <b>Qo'shimcha jihozlar va xavfsizlik tizimlari:</b>\n\n"
            "• 🚨 <b>Qo'riqlash tizimlari:</b> Avtomobil signalizatsiyasi (MagicCar, StarLine va boshqalar), markaziy qulf (sentrozamok) va masofadan o't oldirish (avtozapusk) o'rnatish.\n\n"
            "• 🔊 <b>Audio va multimedia tizimlari:</b> Magnitola, Android monitorlar, kuchaytirgich (usilitel), sabvufer va karnaylarni professional ulash.\n\n"
            "• 📹 <b>Parkovka va kuzatuv jihozlari:</b> Orqa va old kameralar, 360 darajali kamera tizimi, parktroniklar va videoregistratorlarni o'rnatish.\n\n"
            "• 📡 <b>Qo'shimcha aksessuarlar:</b> GPS-trekerlar, qo'shimcha ovoz signallari (klakson), shuningdek, tirkama (pritsep) uchun elektr rozetkalarini ulash."
        ),

        "service_cat_5": (
            "5️⃣ <b>Yo'lga chiqish (vizov) va favqulodda yordam xizmatlari:</b>\n\n"
            "• 🛟 <b>Yo'lda qolgan avtomobilga borish (vizov):</b> Mashina yo'lda yoki uyda o't olmay qolganida joyiga borib diagnostika qilish va elektr nosozliklarini tuzatish.\n\n"
            "• ⚡ <b>Akkumulyatorni «prikurit» qilish:</b> Quvvati tugagan akkumulyatorga tok berib, mashinani xavfsiz harakatlanish holatiga keltirish.\n\n"
            "• 🔓 <b>Bloklangan signalizatsiya yoki kalitni ochish/yurgizish:</b> Pult ishlamay qolganda, blokirovka yoqilganda yoki kalit tizimida uzilish bo'lganda mashinani o't oldirish.\n\n"
            "• ⚠️ <b>Qisqa tutashuv yoki kuygan simni bartaraf etish:</b> Sim yonishi, saqlagich kuyishi yoki generator/starter nosozligida mashinani xavfsiz holatga keltirish."
        ),

        # Narxlar
        "prices": (
            "💰 <b>Xizmatlar bo'yicha narxlar:</b>\n\n"
            "• 💻 <b>Kompyuter diagnostikasi:</b> 50 000 so'mdan\n"
            "• 🔋 <b>Akkumulyator va zaryadkasi tekshiruvi:</b> bepul / arzon\n"
            "• ⚡ <b>Generator va Starter ta'miri:</b> 80 000 so'mdan\n"
            "• 🔌 <b>Provodka va simlar ta'miri:</b> nosozlik hajmiga qarab\n"
            "• 🚨 <b>Signalizatsiya / Android monitor o'rnatish:</b> 100 000 so'mdan\n"
            "• 🛟 <b>Yo'lga chiqish (vizov xizmati):</b> masofaga qarab kelishiladi\n\n"
            "<i>Eslatma: Aniq narx nosozlik ko'rib chiqilgach belgilanadi.</i>"
        ),
        
        # Ish vaqti
        "hours": (
            "🕒 <b>Ish vaqti:</b>\n\n"
            "🗓 Har kuni: <b>{hours}</b>\n\n"
            "Dam olish kunlarisiz xizmat ko'rsatamiz."
        ),
        
        # Manzil
        "address": (
            "📍 <b>Bizning manzil:</b>\n\n"
            "{address}\n\n"
            "Savollar bo'lsa yoki ustaxonani topishda qiynalsangiz qo'ng'iroq qiling:\n<b>{phone}</b>"
        ),
        
        # Bog'lanish
        "contact": (
            "📞 <b>Usta bilan bog'lanish:</b>\n\n"
            "👤 Usta: <b>{master}</b>\n"
            "📱 Telefon: <b>{phone}</b>\n\n"
            "To'g'ridan-to'g'ri qo'ng'iroq qilishingiz yoki vizov chaqirishingiz mumkin."
        ),
        "btn_call": "📞 Qo'ng'iroq qilish ({phone})",
        "btn_tg": "💬 Telegram orqali yozish",
        
        # Mavsumiy eslatmalar & Aksiyalar
        "seasonal": (
            "🎁 <b>«Diagnostika 98» dan foydali tavsiyalar va aksiyalar:</b>\n\n"
            "❄️ <b>Qishki mavsum bo'yicha muhim tavsiyalar:</b>\n"
            "1. <b>Akkumulyator:</b> Sovuq havoda akkumulyator quvvati 40-50% gacha pasayadi. Zichligi va kuchlanishini oldindan tekshirtiring.\n"
            "2. <b>Generator zaryadi:</b> Qishda chiroqlar, pechka va oyna qizdirgichlar doim yonib turgani sababli generatorga yuklama 2 barobar ortadi.\n"
            "3. <b>Starter:</b> Dvigatel moyi quyuqlashishi hisobiga starterning qiynalmasligi uchun uning cho'tka va vtulkalari soz bo'lishi shart.\n\n"
            "🎉 <b>Hozirgi aksiya:</b>\n"
            "Kompyuter diagnostikasi qildirgan har bir haydovchiga <b>akkumulyator va generator zaryadi BEPUL</b> tekshirib beriladi!"
        ),
        
        # Navbatga yozilish (Booking)
        "step_name": (
            "✍️ <b>Navbatga yozilish:</b>\n\n"
            "1-qadam: Iltimos, <b>ismingizni</b> kiriting:"
        ),
        "step_phone": (
            "Rahmat, <b>{name}</b>!\n\n"
            "2-qadam: Bog'lanish uchun <b>telefon raqamingizni</b> yuboring:\n"
            "<i>(Quyidagi tugmani bosing yoki raqamingizni yozib qoldiring)</i>"
        ),
        "step_car": "3-qadam: <b>Avtomobilingiz rusumini</b> tanlang yoki yozing:",
        "step_problem": (
            "4-qadam: <b>Qanday nosozlik kuzatilmoqda?</b>\n\n"
            "<i>Masalan: Starter aylanmayapti, generator zaryad bermayapti, chiroqlar yonmayapti, kompyuter tekshirish kerak va h.k.</i>"
        ),
        "step_time": (
            "5-qadam: <b>Ustaxonaga qaysi vaqtda kelmoqchisiz?</b>\n\n"
            "<i>Masalan: Bugun soat 15:00 da, ertaga 10:00 da yoki iloji boricha tezroq.</i>"
        ),
        "booking_success": (
            "✅ <b>Arizangiz muvaffaqiyatli qabul qilindi! (Ariza #{app_id})</b>\n\n"
            "👤 <b>Ism:</b> {name}\n"
            "📞 <b>Telefon:</b> {phone}\n"
            "🚗 <b>Avtomobil:</b> {car}\n"
            "⚠️ <b>Nosozlik:</b> {problem}\n"
            "🕒 <b>Kelish vaqti:</b> {time}\n\n"
            "Tez orada usta arizangizni ko'rib chiqadi va siz bilan bog'lanadi. Rahmat!"
        ),
        
        # Arizalar holati
        "no_apps": "Sizda hali arizalar mavjud emas.\n\nNavbatga yozilish uchun <b>«📝 Navbatga yozilish»</b> tugmasini bosing.",
        "my_apps_header": "📋 <b>Sizning so'nggi arizalaringiz:</b>\n\n",
        "app_status_accepted": "✅ Sizning #{app_id}-sonli arizangiz usta tomonidan <b>QABUL QILINDI</b>! Belgilangan vaqtda ustaxonada kutamiz.",
        "app_status_rejected": "❌ Sizning #{app_id}-sonli arizangiz bekor qilindi. Batafsil ma'lumot uchun usta bilan bog'laning: {phone}",
        "app_status_done": "🏁 Sizning #{app_id}-sonli arizangiz bo'yicha xizmat ko'rsatildi. Xizmatimizdan foydalanganingiz uchun rahmat!",
        
        "cancelled": "Asosiy menyuga qaytdingiz.",
        "unknown": "Savolingiz yoki murojaatingiz uchun rahmat!\n\nMenyudagi kerakli tugmalardan foydalaning 👇"
    },
    
    "ru": {
        "welcome": (
            "Здравствуйте, <b>{name}</b>! 👋\n\n"
            "Добро пожаловать в официальный бот автоэлектрика <b>«Diagnostika 98»</b>!\n\n"
            "Выберите нужный раздел ниже 👇"
        ),
        "choose_lang": "Выберите язык / Tilni tanlang:",
        "lang_changed": "✅ Язык успешно изменён: <b>Русский</b> 🇷🇺",
        
        # Кнопки
        "btn_booking": "📝 Записаться в очередь",
        "btn_services": "🔧 Услуги",
        "btn_prices": "💰 Цены",
        "btn_address": "📍 Адрес",
        "btn_hours": "🕒 Время работы",
        "btn_contact": "📞 Контакты",
        "btn_my_apps": "📋 Мои заявки",
        "btn_seasonal": "🎁 Сезонные советы & Акции",
        "btn_lang": "🌐 Сменить язык",
        "btn_admin": "⚙️ Панель админа",
        "btn_cancel": "❌ Отмена",
        "btn_send_phone": "📱 Поделиться контактом",
        
        # Услуги - общий обзор
        "services_main": (
            "🔧 <b>Виды услуг автоэлектрика «Diagnostika 98»:</b>\n\n"
            "1️⃣ <b>Диагностика и электронные системы:</b>\n"
            "Компьютерная диагностика, ЭБУ («мозги»), датчики, иммобилайзер, Airbag.\n\n"
            "2️⃣ <b>Электропитание и запуск двигателя:</b>\n"
            "Аккумуляторы, генераторы, стартеры, система зажигания, бензонасос.\n\n"
            "3️⃣ <b>Проводка, освещение и салон:</b>\n"
            "Проводка, блок предохранителей, фары/LED, щиток приборов, печка, стеклоподъемники.\n\n"
            "4️⃣ <b>Дополнительное оборудование и безопасность:</b>\n"
            "Magicar/Starline, Android-мониторы, автозвук, камеры, видеорегистраторы.\n\n"
            "5️⃣ <b>Выездные услуги (Вызов) и экстренная помощь:</b>\n"
            "Выезд на место, прикуривание АКБ, разблокировка сигнализации.\n\n"
            "<i>Выберите категорию ниже для подробного описания:</i>"
        ),

        # Подробные категории
        "service_cat_1": (
            "1️⃣ <b>Диагностика и электронные системы управления:</b>\n\n"
            "• 💻 <b>Компьютерная диагностика:</b> Считывание и сброс ошибок всех электронных систем автомобиля современными сканерами.\n\n"
            "• 🧠 <b>Ремонт электронных блоков управления (ЭБУ / «мозги»):</b> Восстановление выгоревших элементов, обновление прошивки и адаптация.\n\n"
            "• 📟 <b>Проверка и замена датчиков:</b> ДВС, ABS, ДМРВ (расходомер воздуха), лямбда-зонд, датчик коленвала и температуры.\n\n"
            "• 🔑 <b>Иммобилайзер и ключи:</b> Удаление утерянных ключей из памяти, программирование чип-ключей и разблокировка.\n\n"
            "• 🛡 <b>Система SRS Airbag:</b> Удаление ошибок «Crash Data» после ДТП и полное восстановление подушек безопасности."
        ),

        "service_cat_2": (
            "2️⃣ <b>Электропитание и запуск двигателя:</b>\n\n"
            "• 🔋 <b>Обслуживание аккумуляторов (АКБ):</b> Замер емкости, очистка клемм, замена и поиск утечек тока в сети автомобиля.\n\n"
            "• ⚡ <b>Ремонт генераторов:</b> Снятие и дефектовка, замена подшипников, щеток, диодного моста и реле-регулятора.\n\n"
            "• 🔄 <b>Ремонт стартеров:</b> Переборка стартера, замена бендикса, втулок и втягивающего реле.\n\n"
            "• 🔥 <b>Система зажигания:</b> Проверка и замена свечей, высоковольтных проводов и катушек зажигания.\n\n"
            "• ⛽ <b>Электрика бензонасоса:</b> Проверка питания насоса, замена реле и моторчика бензонасоса."
        ),

        "service_cat_3": (
            "3️⃣ <b>Проводка, освещение и салонное оборудование:</b>\n\n"
            "• 🔌 <b>Восстановление электропроводки:</b> Поиск коротких замыканий, замена оплавленных и сгнивших проводов, изоляция.\n\n"
            "• 🧯 <b>Предохранители и блок реле:</b> Замена сгоревших предохранителей и ремонт силовых реле.\n\n"
            "• 💡 <b>Внешнее освещение:</b> Ремонт фар ближнего/дальнего света, ПТФ, поворотников, стоп-сигналов, установка LED и ксенона.\n\n"
            "• 🎛 <b>Салонное освещение и щиток приборов:</b> Подсветка панели, ремонт спидометра, тахометра и стрелочных указателей.\n\n"
            "• 🪟 <b>Стеклоподъемники и обогрев:</b> Ремонт электростеклоподъемников, дворников, подогрева сидений и зеркал.\n\n"
            "• ❄️ <b>Отопление и кондиционирование:</b> Ремонт моторчика печки, вентилятора радиатора и цепей кондиционера."
        ),

        "service_cat_4": (
            "4️⃣ <b>Дополнительное оборудование и безопасность:</b>\n\n"
            "• 🚨 <b>Охранные комплексы:</b> Установка сигнализаций (Magicar, Starline и др.), центрального замка и автозапуска.\n\n"
            "• 🔊 <b>Аудио и мультимедиа:</b> Профессиональная установка магнитол, Android-мониторов, усилителей, сабвуферов и динамиков.\n\n"
            "• 📹 <b>Парковочные системы:</b> Установка камер заднего и переднего вида, систем кругового обзора 360°, парктроников и регистраторов.\n\n"
            "• 📡 <b>Дополнительные аксессуары:</b> Установка GPS-трекеров, мощных клаксонов и проводки для прицепа."
        ),

        "service_cat_5": (
            "5️⃣ <b>Выездная помощь (Вызов) и экстренные услуги:</b>\n\n"
            "• 🛟 <b>Выезд к неисправному автомобилю:</b> Выезд на дорогу или к дому, компьютерная диагностика и ремонт электрики на месте.\n\n"
            "• ⚡ <b>Прикуривание аккумулятора:</b> Быстрый и безопасный запуск двигателя бустером при разряженном АКБ.\n\n"
            "• 🔓 <b>Разблокировка сигнализации / ключей:</b> Запуск авто при блокировке сигнализацией или сбое чип-ключа.\n\n"
            "• ⚠️ <b>Срочное устранение замыкания:</b> Временное устранение опасных замыканий для возможности доехать до сервиса."
        ),

        # Цены
        "prices": (
            "💰 <b>Цены на услуги:</b>\n\n"
            "• 💻 <b>Компьютерная диагностика:</b> от 50 000 сум\n"
            "• 🔋 <b>Проверка АКБ и зарядки:</b> бесплатно / недорого\n"
            "• ⚡ <b>Ремонт стартера и генератора:</b> от 80 000 сум\n"
            "• 🔌 <b>Ремонт электропроводки:</b> в зависимости от сложности\n"
            "• 🚨 <b>Установка сигнализации / Android:</b> от 100 000 сум\n"
            "• 🛟 <b>Выездные услуги (Вызов):</b> по договоренности\n\n"
            "<i>Примечание: Точная цена определяется мастером после осмотра.</i>"
        ),
        
        # Время работы
        "hours": (
            "🕒 <b>Режим работы:</b>\n\n"
            "🗓 Ежедневно: <b>{hours}</b>\n\n"
            "Работаем без выходных для вашего удобства."
        ),
        
        # Адрес
        "address": (
            "📍 <b>Наш адрес:</b>\n\n"
            "{address}\n\n"
            "Если возникнут вопросы или трудности с поиском, звоните мастеру:\n<b>{phone}</b>"
        ),
        
        # Контакты
        "contact": (
            "📞 <b>Контакты мастера:</b>\n\n"
            "👤 Мастер: <b>{master}</b>\n"
            "📱 Телефон: <b>{phone}</b>\n\n"
            "Вы можете позвонить мастеру напрямую или заказать выездную помощь."
        ),
        "btn_call": "📞 Позвонить ({phone})",
        "btn_tg": "💬 Написать в Telegram",
        
        # Сезонные советы & Акции
        "seasonal": (
            "🎁 <b>Полезные советы и акции от «Diagnostika 98»:</b>\n\n"
            "❄️ <b>Важные советы в зимний период:</b>\n"
            "1. <b>Аккумулятор:</b> На холоде емкость АКБ падает на 40-50%. Заранее проверьте плотность и уровень заряда.\n"
            "2. <b>Зарядка генератора:</b> Зимой печка, фары и обогрев стекол работают постоянно, нагрузка на генератор возрастает в 2 раза.\n"
            "3. <b>Стартер:</b> Из-за густого масла двигателю тяжелее запуститься. Втулки и щетки стартера должны быть в отличном состоянии.\n\n"
            "🎉 <b>Действующая акция:</b>\n"
            "При прохождении компьютерной диагностики — <b>проверка аккумулятора и генератора БЕСПЛАТНО</b>!"
        ),
        
        # Запись
        "step_name": (
            "✍️ <b>Запись в очередь:</b>\n\n"
            "Шаг 1: Пожалуйста, введите ваше <b>имя</b>:"
        ),
        "step_phone": (
            "Спасибо, <b>{name}</b>!\n\n"
            "Шаг 2: Отправьте ваш <b>номер телефона</b> для связи:\n"
            "<i>(Нажмите кнопку ниже или напишите номер)</i>"
        ),
        "step_car": "Шаг 3: Выберите или напишите <b>модель вашего авто</b>:",
        "step_problem": (
            "Шаг 4: <b>Какая неисправность наблюдается?</b>\n\n"
            "<i>Например: Стартер не крутит, генератор не дает заряд, не горят фары, нужна диагностика и т.д.</i>"
        ),
        "step_time": (
            "Шаг 5: <b>В какое время вам удобно подъехать?</b>\n\n"
            "<i>Например: Сегодня в 15:00, завтра к 10:00 или как можно скорее.</i>"
        ),
        "booking_success": (
            "✅ <b>Ваша заявка успешно принята! (Заявка #{app_id})</b>\n\n"
            "👤 <b>Имя:</b> {name}\n"
            "📞 <b>Телефон:</b> {phone}\n"
            "🚗 <b>Автомобиль:</b> {car}\n"
            "⚠️ <b>Проблема:</b> {problem}\n"
            "🕒 <b>Удобное время:</b> {time}\n\n"
            "Мастер скоро рассмотрит заявку и свяжется с вами. Спасибо!"
        ),
        
        # Статусы
        "no_apps": "У вас пока нет заявок.\n\nЧтобы записаться, нажмите <b>«📝 Записаться в очередь»</b>.",
        "my_apps_header": "📋 <b>Ваши последние заявки:</b>\n\n",
        "app_status_accepted": "✅ Ваша заявка #{app_id} <b>ПРИНЯТА</b> мастером! Ждем вас в назначенное время.",
        "app_status_rejected": "❌ Ваша заявка #{app_id} отклонена. Для подробностей свяжитесь с мастером: {phone}",
        "app_status_done": "🏁 Работа по вашей заявке #{app_id} выполнена. Спасибо, что обратились к нам!",
        
        "cancelled": "Вы вернулись в главное меню.",
        "unknown": "Спасибо за ваше обращение!\n\nПожалуйста, воспользуйтесь кнопками меню ниже 👇"
    }
}

def get_text(key: str, lang: str = "uz", **kwargs) -> str:
    lang_dict = TEXTS.get(lang, TEXTS["uz"])
    template = lang_dict.get(key, TEXTS["uz"].get(key, ""))
    if kwargs:
        try:
            return template.format(**kwargs)
        except Exception:
            return template
    return template
