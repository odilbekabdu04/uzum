# """
# ================================================================================
#                     DOMALAGA JAVOB BERISH UCHUN KONSPEKT
# ================================================================================

# 1. Matnli Fieldlar (Text Fields)
#  matnli ma'lumotlar hajmi va vazifasiga qarab ajratiladi:
# - CharField: Xotiradan aniq joy band qiladigan qisqa matnlar uchun. max_length bu kod majburiy
#   argumenti majburiy, chunki u ma'lumotlar bazasida VARCHAR turini yaratadi.
# - TextField: Uzunligi va hajmi oldindan noma'lum bo'lgan katta matnlar (maqolalar,
#   kommentlar) uchun. Ma'lumotlar bazasida TEXT turiga mos keladi.
# - SlugField: Bu ham matn, lekin maxsus maqsadli — maqola sarlavhasini URL-manzilga
#   moslab, chiziqchalar bilan yozish uchun (SEO-friendly URL). Masalan: python-darslari-1.

# 2. Raqamli Fieldlar (Numeric Fields)
# Bu yerda domla sizdan "Qaysi birini qachon ishlatish kerak?" deb nozik savol so'rashi mumkin:
# - IntegerField: Oddiy butun sonlar uchun (+/- 2 milliard gacha).
# - BigIntegerField: Juda katta butun sonlar, masalan, Telegram foydalanuvchi ID-lari
#   yoki saytdagi ko'rishlar soni uchun.
# - PositiveIntegerField: Manfiy bo'lishi mumkin bo'lmagan sonlar (tovar soni, layklar).
# - FloatField va DecimalField farqi (Eng muhim savol!):
#   * FloatField kompyuter xotirasida taqribiy hisoblanadi (suzuvchi nuqtali).
#     Ilmiy hisob-kitoblar yoki koordinatalar uchun yaxshi.
#   * DecimalField esa mutloq aniqlikni ta'minlaydi. Shuning uchun pul, balans va
#     to'lov tizimlarida faqat DecimalField ishlatiladi. max_digits (jami nechta raqam
#     sig'ishi) va decimal_places (verguldan keyingi raqamlar soni) parametrlari majburiy.

# 3. Mantiqiy va Vaqt Fieldlari (Boolean & Date/Time)
# - BooleanField: Ha yoki Yo'q (True/False) qiymat qabul qiladi. default=True yoki False
#   berish orqali boshlang'ich holatni belgilaymiz.
# - DateField (sana) va TimeField (vaqt) alohida ishlatiladi.
# - DateTimeField (Sana + Vaqt): Bu yerda ikkita sehrli parametr bor, buni domla yaxshi ko'radi:
#   * auto_now_add=True — Obyekt bazaga birinchi marta yaratilib qo'shilayotganda
#     vaqtni avtomatik yozadi (created_at uchun).
#   * auto_now=True — Obyekt har safar o'zgartirilganda (update bo'lganda)
#     vaqtni yangilaydi (updated_at uchun).

# 4. Maxsus va Maxfiy Fieldlar (Specialized Fields)
# - EmailField va URLField: Aslida bular ham CharField, lekin Django bularga ichki
#   Validation (tekshiruv) o'rnatgan. Ya'ni ichida @ belgisi bo'lmasa yoki URL noto'g'ri bo'lsa,
#   Django bazaga saqlashga yo'l qo'ymaydi.
# - UUIDField: Id-larni 1, 2, 3 kabi ketma-ket (sequential) emas, universal unikal
#   36 talik harf va raqam aralash kod qilib beradi (uuid.uuid4).
#   Afzalligi: Tashqaridan xakerlar ID-ni taxmin qilib ma'lumotlarni o'g'irlay olmaydi.
# - JSONField: Baza ichida strukturasiz, dinamik ma'lumotlarni (masalan, foydalanuvchi
#   sozlamalarini) kalit-qiymat shaklida saqlash uchun qulay.

# 5. Fayllar bilan ishlash (Media Fields)
# - FileField va ImageField: Fayl va rasmlarni bazaning o'ziga emas, serverning diskiga
#   (upload_to papkasiga) yuklaydi. Bazada esa faqat o'sha faylning yo'li (path) saqlanadi.
# - Eslatma: ImageField ishlashi uchun Python-da Pillow kutubxonasi o'rnatilgan bo'lishi shart.

# 6. Bog'lanishlar (Relationships) — Eng muhim qism!
# Buni tushuntirayotganda hayotiy misollar keltiring:
# - ForeignKey (Many-to-One / Ko'pga-bir):
#   Tushuntirish: Ko'p obyekt bitta obyektga bog'lanadi. Masalan, bitta muallif (Author)
#   ko'plab maqolalar yozishi mumkin. Lekin maqola faqat bitta muallifga tegishli bo'ladi.
# - OneToOneField (Birga-bir):
#   Tushuntirish: Bir obyektga faqat bitta obyekt mos keladi. Masalan, bitta User
#   faqat bitta Profile (qo'shimcha ma'lumotlar paneli)ga ega bo'lishi mumkin.
# - ManyToManyField (Ko'pga-ko'p):
#   Tushuntirish: Ikki tomondan ham cheklov yo'q. Masalan, bitta maqolada ko'p Tag (teglar)
#   bo'lishi mumkin, va bitta teg ko'plab maqolalarga yopishtirilishi mumkin.

# 💡 on_delete=models.CASCADE nima?
# Domla buni aniq so'raydi. Aytingki: "Agar asosiy obyekt (masalan, Foydalanuvchi) o'chib ketsa,
# unga bog'langan hamma maqolalar ham avtomatik ravishda bazadan o'chib ketishini ta'minlaydi."

# 7. Senior-level Maslahatlar
# - Statuslar (Draft, Published, Rejected) uchun shunchaki string emas, models.TextChoices
#   klassidan foydalanish xatoliklarni oldini oladi.
# - Katta loyihalarda tezkor qidiruv uchun model ichida Meta klass ochib, indexes yozish kerak.
# """


# """
# ================================================================================
#           DJANGO vs NODE.JS vs PHP — SOLISHTIRISH VA TUSHUNTIRISH
# ================================================================================

# [ QISQA FARQLAR JADVALI ]
# --------------------------------------------------------------------------------
# Texnologiya  |  Til          |  Kuchli tomoni
# --------------------------------------------------------------------------------
# Django       |  Python       |  Tez development, clean architecture, yuqori xavfsizlik
# PHP          |  PHP          |  Hosting oson/arzon, WordPress ecosystem, oson start
# Node.js      |  JavaScript   |  Realtime, websocket, frontend bilan bir xil til
# --------------------------------------------------------------------------------

# 1. DJANGO NIMA BILAN KUCHLI?
# Django — katta, tartibli va "hamma narsa ichida" (Batteries-included) frameworkdir.
# ✅ Admin panel tayyor (kod yozmasdan bazani boshqarish mumkin)
# ✅ ORM juda kuchli va xavfsiz
# ✅ Xavfsizlik (Security) built-in (ichiga o'rnatilgan)
# ✅ Clean architecture (kodni chalkashtirib yuborish qiyin)
# ✅ AI/ML (Sun'iy intellekt va Data Science) bilan integratsiya a'lo darajada
# ❌ Kamchiligi: Realtime (jonli) aloqada Node.js'dan biroz sustroq, operativ xotirani (RAM) ko'proq yeydi.
# 🔥 Ideal loyihalar: CRM, ERP, Marketplace, Dashboard, AI platformalar, SaaS, Telegram bot backend.

# 2. PHP NIMA BILAN KUCHLI?
# PHP — veb olamining eng faxriy va keng tarqalgan tili.
# ✅ Hosting juda arzon va deyarli har qanday shared-hostingda muammosiz ishlaydi
# ✅ WordPress ekotizimi gigant (dunyo saytlarining katta qismi shunda)
# ✅ Laravel frameworki zamonaviy va juda kuchli
# ❌ Kamchiligi: Eski kodlar (legacy) tartibsiz bo'lishi mumkin, arxitektura nazorati sustroq.
# 🔥 Ideal loyihalar: Korporativ veb-saytlar, CMS (Kontentni boshqarish tizimlari), Bloglar, Arzon byudjetli loyihalar.

# 3. NODE.JS NIMA BILAN KUCHLI?
# Node.js — asinxron va hodisalarga asoslangan (Event-driven) muhit.
# ✅ Realtime (jonli) tizimlar uchun o'ta tezkor
# ✅ Websocket bilan ishlash juda qulay
# ✅ Frontend va Backend bitta tilda (JavaScript) bo'ladi
# ❌ Kamchiligi: Katta loyihalarda arxitektura buzilib ketishi oson, og'ir matematik hisob-kitoblarga (CPU-heavy task) mos kelmaydi.
# 🔥 Ideal loyihalar: Chat dasturlari, Live notification, Multiplayer o'yinlar, Striming xizmatlari.

# --------------------------------------------------------------------------------
# [ PERFORMANCE COMPARISON / YULDUZLI REYTING ]
# --------------------------------------------------------------------------------
# Xususiyati          | Django      | Node.js     | PHP
# --------------------------------------------------------------------------------
# Development speed   | ⭐⭐⭐⭐⭐   | ⭐⭐⭐       | ⭐⭐⭐⭐
# Realtime            | ⭐⭐        | ⭐⭐⭐⭐⭐   | ⭐
# Security            | ⭐⭐⭐⭐⭐   | ⭐⭐⭐       | ⭐⭐⭐
# Scalability         | ⭐⭐⭐⭐     | ⭐⭐⭐⭐⭐   | ⭐⭐⭐
# Clean architecture  | ⭐⭐⭐⭐⭐   | ⭐⭐⭐       | ⭐⭐⭐
# Hosting tejamkorligi| ⭐⭐⭐       | ⭐⭐⭐⭐     | ⭐⭐⭐⭐⭐
# Learning curve      | ⭐⭐⭐⭐     | ⭐⭐⭐       | ⭐⭐⭐⭐

# --------------------------------------------------------------------------------
# [ KATTA KOMPANIYALAR QAYSISINI ISHLATADI? ]
# - Django (Python): Instagram, Spotify, Dropbox
# - Node.js (JS): Netflix, Uber, PayPal
# - PHP: Facebook (boshlang'ich arxitektura), Wikipedia, WordPress tizimlari
# ================================================================================
# """

# # Domlaga qiyosiy xulosani dasturiy kod orqali ko'rsatish paneli:

# class TechnologyChooser:
#     def __init__(self, project_requirement):
#         """Loyiha talablarini qabul qiluvchi konstruktor"""
#         self.requirement = project_requirement.lower()

#     def get_best_choice(self):
#         """Talabga qarab eng to'g'ri texnologiyani tanlab beruvchi algoritm"""
#         if "clean code" in self.requirement or "ai" in self.requirement or "crm" in self.requirement:
#             return {
#                 "Technology": "Django (Python)",
#                 "Reason": "Clean architecture, built-in security, and perfect AI/ML integration."
#             }
#         elif "chat" in self.requirement or "realtime" in self.requirement or "websocket" in self.requirement:
#             return {
#                 "Technology": "Node.js (JavaScript)",
#                 "Reason": "Asynchronous non-blocking I/O, ideal for live data and web sockets."
#             }
#         elif "cheap hosting" in self.requirement or "wordpress" in self.requirement or "freelance" in self.requirement:
#             return {
#                 "Technology": "PHP (Laravel / CMS)",
#                 "Reason": "Unbeatable hosting prices, massive WordPress ecosystem, quick for small business."
#             }
#         else:
#             return {
#                 "Technology": "Django",
#                 "Reason": "Default secure choice for general robust web development."
#             }

# # Dasturni ishlatib ko'rish (Test):
# if __name__ == "__main__":
#     # Loyihamiz talabini yozamiz:
#     my_project_needs = "I want a clean code architecture with AI integration"

#     # Tanlov obyektini yaratamiz
#     chooser = TechnologyChooser(my_project_needs)
#     decision = chooser.get_best_choice()

#     # Natijani terminalga chiqaramiz
#     print("\n--- DOMA UCHUN TEXNOLOGIYA TANLOVI NATIJASI ---")
#     print(f"Kiritilgan talab: '{my_project_needs}'")
#     print(f"Tavsiya etilgan texnologiya: {decision['Technology']}")
#     print(f"Sababi: {decision['Reason']}")
#     print("-----------------------------------------------\n")









# {% include "navbar.html"%}      {% block content %}             {% endblock %}
# {% include "footer.html"%}      ```

# {% include "..." %}: Bu buyruq ko‘rsatilgan fayl ichidagi kodni aynan shu yerga "nusxalab" qo‘yadi. Navigatsiya va footer har bir sahifada bir xil bo‘lishi kerakligi uchun ularni alohida fayllarga ajratib, kerakli joyda chaqirib olish qulay.
# {% block content %}: Bu "konteyner" vazifasini bajaradi. Bu yerda sahifaning o‘ziga xos asosiy mazmuni (matnlar, rasmlar, formalar) joylashadi.

# ---

# ### 2. Alohida sahifa (Masalan: `index.html` yoki `about.html`)
# Ikkinchi kod qismi esa birinchi qolipga asoslanib, uning ichini to‘ldiradi.

# ```html
# {% extends "base.html" %}      {% block content %}            {% endblock %}                 ```

# * **`{% extends "base.html" %}`**: Bu juda muhim buyruq. U sahifaga: *"Sen o‘zingni noldan yozma, balki 'base.html' qolipini ol va uning ichiga o‘zgaruvchan qismlarni qo‘shib chiq"* deydi.
# * **`{% block content %} ... {% endblock %}`**: Siz o‘z sahifangizdagi kodlarni mana shu ikki blok orasiga yozasiz. Natijada brauzerda `base.html`dagi navbar, footer va siz yozgan `content` birlashib, bitta butun sahifa bo‘lib ko‘rinadi.

# ---

# ### Domlaga aytish uchun qisqacha xulosa:

# > "Bu kodlar **'Template Inheritance'** (Shablonlar merosxo‘rligi) texnologiyasi hisoblanadi.
# > 1.  **`include`**: Takrorlanadigan qismlarni (header, footer) har bir sahifaga alohida yozmaslik uchun chaqirib oladi.
# > 2.  **`extends` va `block`**: Saytning umumiy dizaynini `base.html` faylida saqlab, har bir sahifaning o‘ziga xos mazmunini `block` ichiga dinamik tarzda joylashtirish imkonini beradi. Bu esa kodni qisqartiradi va uni boshqarishni osonlashtiradi."

# Bu uslub dasturlashda **DRY (Don't Repeat Yourself - O‘zingni takrorlama)** tamoyiliga amal qilish uchun eng yaxshi yechimdir.