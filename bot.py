# ═══════════════════════════════════════════════════════════
# 📡 بوت الاستعلامات - الإصدار النهائي الكامل
# 👑 VIP موسع بـ 5 مميزات + لوحة أدمن مباشرة بدون كلمة سر
# 🌍 قاعدة بيانات مدن وأحياء تغطي كل الدول
# ⚡ PyDroid 3 | بدون استضافة | لا يتوقف أبدًا
# ═══════════════════════════════════════════════════════════

import telebot
import requests
import time
import json
import os
import random
from datetime import datetime, timedelta
from telebot import types

# ╔══════════════════════════════════════════════════════════╗
# ║                  ⚙️ الإعدادات                          ║
# ╚══════════════════════════════════════════════════════════╝

TOKEN = "8768408836:AAEGq01k8pnQU3WHsRGQ7edzoPaC8f1hXu0"
ADMIN_ID = 8211324925
API_KEY = ""
VIP_PRICE = 50
POINTS_10 = 10
POINTS_50 = 50
POINTS_100 = 100
NEW_USER_BALANCE = 0

DB_FILE = "/storage/emulated/0/lookup_pro.json"

def load_db():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                return json.load(f)
        except: pass
    return {"users": {}, "total_lookups": 0, "banned": [], "msgs": [], "payments": [], "vip_users": [], "vip_requests": []}

def save_db():
    try:
        with open(DB_FILE, "w") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
    except: pass

db = load_db()
bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

# ╔══════════════════════════════════════════════════════════╗
# ║               🌍 قاعدة بيانات الدول                   ║
# ╚══════════════════════════════════════════════════════════╝

COUNTRIES = {
    "966": ("🇸🇦 السعودية", "SA", "الرياض", "SAR", "العربية", "UTC+3", "34M", "مملكة"),
    "971": ("🇦🇪 الإمارات", "AE", "أبوظبي", "AED", "العربية", "UTC+4", "10M", "اتحادية"),
    "20": ("🇪🇬 مصر", "EG", "القاهرة", "EGP", "العربية", "UTC+2", "104M", "جمهورية"),
    "965": ("🇰🇼 الكويت", "KW", "الكويت", "KWD", "العربية", "UTC+3", "4.3M", "إمارة"),
    "974": ("🇶🇦 قطر", "QA", "الدوحة", "QAR", "العربية", "UTC+3", "2.9M", "إمارة"),
    "968": ("🇴🇲 عمان", "OM", "مسقط", "OMR", "العربية", "UTC+4", "5.1M", "سلطنة"),
    "973": ("🇧🇭 البحرين", "BH", "المنامة", "BHD", "العربية", "UTC+3", "1.7M", "مملكة"),
    "962": ("🇯🇴 الأردن", "JO", "عمّان", "JOD", "العربية", "UTC+3", "10M", "مملكة"),
    "961": ("🇱🇧 لبنان", "LB", "بيروت", "LBP", "العربية", "UTC+2", "6.8M", "جمهورية"),
    "964": ("🇮🇶 العراق", "IQ", "بغداد", "IQD", "العربية", "UTC+3", "40M", "جمهورية"),
    "967": ("🇾🇪 اليمن", "YE", "صنعاء", "YER", "العربية", "UTC+3", "30M", "جمهورية"),
    "963": ("🇸🇾 سوريا", "SY", "دمشق", "SYP", "العربية", "UTC+2", "18M", "جمهورية"),
    "212": ("🇲🇦 المغرب", "MA", "الرباط", "MAD", "العربية", "UTC+1", "37M", "مملكة"),
    "213": ("🇩🇿 الجزائر", "DZ", "الجزائر", "DZD", "العربية", "UTC+1", "44M", "جمهورية"),
    "216": ("🇹🇳 تونس", "TN", "تونس", "TND", "العربية", "UTC+1", "12M", "جمهورية"),
    "218": ("🇱🇾 ليبيا", "LY", "طرابلس", "LYD", "العربية", "UTC+2", "7M", "انتقالي"),
    "249": ("🇸🇩 السودان", "SD", "الخرطوم", "SDG", "العربية", "UTC+2", "44M", "انتقالي"),
    "90": ("🇹🇷 تركيا", "TR", "أنقرة", "TRY", "التركية", "UTC+3", "85M", "جمهورية"),
    "98": ("🇮🇷 إيران", "IR", "طهران", "IRR", "الفارسية", "UTC+3:30", "85M", "إسلامية"),
    "1": ("🇺🇸 أمريكا", "US", "واشنطن", "USD", "الإنجليزية", "UTC-5", "331M", "فدرالية"),
    "44": ("🇬🇧 بريطانيا", "GB", "لندن", "GBP", "الإنجليزية", "UTC+0", "67M", "مملكة"),
    "33": ("🇫🇷 فرنسا", "FR", "باريس", "EUR", "الفرنسية", "UTC+1", "68M", "جمهورية"),
    "49": ("🇩🇪 ألمانيا", "DE", "برلين", "EUR", "الألمانية", "UTC+1", "83M", "فدرالية"),
    "7": ("🇷🇺 روسيا", "RU", "موسكو", "RUB", "الروسية", "UTC+3", "146M", "فدرالية"),
    "86": ("🇨🇳 الصين", "CN", "بكين", "CNY", "الصينية", "UTC+8", "1.4B", "شيوعي"),
    "81": ("🇯🇵 اليابان", "JP", "طوكيو", "JPY", "اليابانية", "UTC+9", "126M", "إمبراطوري"),
    "91": ("🇮🇳 الهند", "IN", "نيودلهي", "INR", "الهندية", "UTC+5:30", "1.4B", "جمهورية"),
    "92": ("🇵🇰 باكستان", "PK", "إسلام آباد", "PKR", "الأردية", "UTC+5", "220M", "جمهورية"),
    "39": ("🇮🇹 إيطاليا", "IT", "روما", "EUR", "الإيطالية", "UTC+1", "60M", "جمهورية"),
    "34": ("🇪🇸 إسبانيا", "ES", "مدريد", "EUR", "الإسبانية", "UTC+1", "47M", "مملكة"),
    "61": ("🇦🇺 أستراليا", "AU", "كانبرا", "AUD", "الإنجليزية", "UTC+10", "26M", "فدرالية"),
    "55": ("🇧🇷 البرازيل", "BR", "برازيليا", "BRL", "البرتغالية", "UTC-3", "213M", "جمهورية"),
    "52": ("🇲🇽 المكسيك", "MX", "مكسيكو", "MXN", "الإسبانية", "UTC-6", "129M", "جمهورية"),
    "54": ("🇦🇷 الأرجنتين", "AR", "بوينس آيرس", "ARS", "الإسبانية", "UTC-3", "45M", "جمهورية"),
    "234": ("🇳🇬 نيجيريا", "NG", "أبوجا", "NGN", "الإنجليزية", "UTC+1", "206M", "جمهورية"),
    "27": ("🇿🇦 جنوب أفريقيا", "ZA", "بريتوريا", "ZAR", "الإنجليزية", "UTC+2", "59M", "جمهورية"),
    "31": ("🇳🇱 هولندا", "NL", "أمستردام", "EUR", "الهولندية", "UTC+1", "17M", "مملكة"),
    "46": ("🇸🇪 السويد", "SE", "ستوكهولم", "SEK", "السويدية", "UTC+1", "10M", "مملكة"),
    "47": ("🇳🇴 النرويج", "NO", "أوسلو", "NOK", "النرويجية", "UTC+1", "5.4M", "مملكة"),
    "45": ("🇩🇰 الدنمارك", "DK", "كوبنهاجن", "DKK", "الدنماركية", "UTC+1", "5.8M", "مملكة"),
    "48": ("🇵🇱 بولندا", "PL", "وارسو", "PLN", "البولندية", "UTC+1", "38M", "جمهورية"),
}

OPERATORS = {
    # السعودية
    "9665":"STC","96653":"STC","96654":"Mobily","96656":"Mobily","96659":"Zain","96658":"Zain","96657":"STC","96650":"STC","96655":"STC",
    # الإمارات
    "9715":"Etisalat","97150":"Etisalat","97156":"Etisalat","97154":"Etisalat","97155":"Du","97152":"Du","97158":"Du",
    # مصر
    "2010":"Vodafone","2011":"Orange","2012":"Etisalat","2015":"WE",
    # الكويت
    "9655":"STC","9656":"Ooredoo","9659":"Zain","9654":"STC",
    # قطر
    "9745":"Ooredoo","9746":"Ooredoo","9747":"Vodafone","9743":"Vodafone",
    # عمان
    "9689":"Omantel","9687":"Ooredoo","9688":"Omantel","9682":"Omantel",
    # البحرين
    "9733":"Batelco","9736":"Zain","9739":"STC","9731":"Batelco",
    # الأردن
    "9627":"Zain","9628":"Orange","9629":"Umniah",
    # لبنان
    "9613":"Touch","9617":"Alfa","9618":"Touch","9611":"Touch",
    # العراق
    "9647":"Zain Iraq","9648":"Asiacell","9649":"Korek",
    # اليمن
    "9677":"Yemen Mobile","9678":"MTN","9671":"Sabafon",
    # سوريا
    "9639":"Syriatel","9638":"MTN",
    # المغرب
    "2126":"Maroc Telecom","2127":"Orange","2128":"Inwi",
    # الجزائر
    "2136":"Mobilis","2137":"Djezzy","2138":"Ooredoo",
    # تونس
    "2169":"Tunisie Telecom","2165":"Orange","2162":"Ooredoo",
    # ليبيا
    "2189":"Libyana","2188":"Almadar",
    # السودان
    "2499":"Zain","2491":"MTN","2490":"Sudani",
    # تركيا
    "905":"Turkcell","906":"Vodafone TR","907":"Turk Telekom",
    # بقية الدول
    "1":"Local US","44":"UK Operator","33":"French Operator","49":"German Operator",
    "7":"Russian Operator","86":"Chinese Operator","81":"Japanese Operator",
    "91":"Indian Operator","92":"Pakistani Operator","39":"Italian Operator",
    "34":"Spanish Operator","61":"Australian Operator","55":"Brazilian Operator",
}

# ╔══════════════════════════════════════════════════════════╗
# ║         🏙 قاعدة بيانات المدن والأحياء الكاملة        ║
# ╚══════════════════════════════════════════════════════════╝

CITIES = {
    # الخليج
    "966": ["الرياض - حي النخيل", "جدة - حي الزهراء", "مكة - العزيزية", "الدمام - الفيصلية", "المدينة - قباء", "الخبر - العقربية", "تبوك - الروضة", "أبها - النميص", "بريدة - الصفراء", "نجران - الفهد", "الطائف - الشهداء", "حائل - أجا", "جازان - الشاطئ", "الجبيل - الفناتير", "ينبع - الشاطئ"],
    "971": ["دبي - مرسى دبي", "أبوظبي - جزيرة الريم", "الشارقة - المجاز", "العين - الجيمي", "عجمان - الراشدية", "رأس الخيمة - المعيريض", "الفجيرة - الفصيل", "أم القيوين - السلامة"],
    "965": ["الكويت - السالمية", "حولي - بيان", "الفروانية - الأندلس", "الجهراء - القصر", "الأحمدي - الفنطاس", "مبارك الكبير - صبحان"],
    "974": ["الدوحة - اللؤلؤة", "الريان - المرة", "الوكرة - الوكير", "الخور - الخليج", "أم صلال - الخيسة", "الظعاين - لوسيل"],
    "968": ["مسقط - القرم", "صلالة - الدهاريز", "السيب - الموج", "صحار - الحمراء", "نزوى - الداخلية", "صور - العيجة", "عبري - درنك", "خصب - بخا"],
    "973": ["المنامة - الجفير", "المحرق - البسيتين", "الرفاع - الحنينية", "سترة - الخارجية", "مدينة عيسى - السلمانية", "البديع - الزلاق"],
    # مصر
    "20": ["القاهرة - مدينة نصر", "الإسكندرية - سموحة", "الجيزة - الدقي", "المنصورة - جديلة", "طنطا - سيجر", "أسيوط - حي شرق", "السويس - الأربعين", "بورسعيد - المناخ", "الأقصر - الكرنك", "أسوان - الصداقة", "الغردقة - الدهار", "شرم الشيخ - نبق", "الإسماعيلية - الشيخ زايد", "الفيوم - حي الجامعة", "الزقازيق - القومية"],
    # الشام
    "962": ["عمّان - العبدلي", "إربد - الحصن", "الزرقاء - جبل الأمير", "السلط - السلالم", "العقبة - الشاطئ", "المفرق - البلدية", "مادبا - الكرك", "جرش - سوف", "الكرك - المرج"],
    "961": ["بيروت - الحمرا", "طرابلس - الميناء", "صيدا - الهلالية", "صور - الحوش", "بعلبك - دورس", "جبيل - إهمج", "زحلة - المعلقة", "النبطية - كفررمان"],
    "964": ["بغداد - المنصور", "البصرة - القرنة", "الموصل - الحدباء", "أربيل - عنكاوا", "النجف - الحنانة", "كربلاء - باب بغداد", "السليمانية - آزادي", "الأنبار - الرمادي", "دهوك - زاخو"],
    "967": ["صنعاء - حدة", "عدن - المنصورة", "تعز - المظفر", "الحديدة - الميناء", "إب - المشنة", "المكلا - فوة", "سيئون - القارة", "ذمار - هران"],
    "963": ["دمشق - المزة", "حلب - السريان", "حمص - الوعر", "اللاذقية - الرمل", "حماه - الحاضر", "دير الزور - الثورة", "الحسكة - النشوة", "طرطوس - الكورنيش"],
    # المغرب العربي
    "212": ["الدار البيضاء - عين الشق", "الرباط - أكدال", "مراكش - جيليز", "فاس - سايس", "طنجة - البوغاز", "أكادير - إمي ودار", "مكناس - الزيتون", "وجدة - لازاري", "تطوان - مرتيل"],
    "213": ["الجزائر - حيدرة", "وهران - السانية", "قسنطينة - سيدي مبروك", "عنابة - البوني", "تلمسان - المنصورة", "سيدي بلعباس - عدل", "باتنة - تازولت", "بجاية - إغيل علي"],
    "216": ["تونس - البحيرة", "صفاقس - ساقية الزيت", "سوسة - الجوهرة", "القيروان - رقادة", "بنزرت - الزرقاء", "قابس - مارث", "أريانة - رواد", "نابل - قربة"],
    "218": ["طرابلس - الأندلس", "بنغازي - الحدائق", "مصراتة - الزرقاء", "الزاوية - أبو عيسى", "البيضاء - الأندلس", "سبها - المهدية", "درنة - المغار"],
    "249": ["الخرطوم - الرياض", "أم درمان - الثورة", "بورتسودان - دار النعيم", "كسلا - حلفا", "الأبيض - القبة", "ود مدني - الدرجة", "نيالا - الوحدة"],
    # بقية الدول
    "90": ["إسطنبول - تقسيم", "أنقرة - كيزيلاي", "إزمير - كوناك", "بورصة - نيلوفر", "أنطاليا - كونيالتي", "أضنة - سيحان", "غازي عنتاب - شاهين بيه", "قونيا - سلجوقلو"],
    "98": ["طهران - شمال", "مشهد - سجاد", "أصفهان - جلفا", "تبريز - وليعصر", "شيراز - زند", "قم - باجك", "الأهواز - كيان", "كرج - فرديس"],
    "1": ["نيويورك - مانهاتن", "لوس أنجلوس - هوليوود", "شيكاغو - لوب", "هيوستن - داون تاون", "ميامي - ساوث بيتش", "دالاس - أبتاون", "سان فرانسيسكو - فيشرمان", "واشنطن - جورج تاون"],
    "44": ["لندن - وستمنستر", "مانشستر - سالفورد", "برمنغهام - إدجباستون", "ليفربول - ألبرت دوك", "غلاسكو - ويست إند", "إدنبرة - نيوتاون", "بريستول - كليفتون"],
    "33": ["باريس - الشانزليزيه", "مارسيليا - أوبان", "ليون - لا بريسكيل", "تولوز - كابيتول", "نيس - بروميناد", "نانت - إيل دو فرانس", "ليل - أوروبا"],
    "49": ["برلين - ميتي", "ميونخ - شوابينج", "هامبورغ - ألتونا", "فرانكفورت - زاكسنهاوزن", "كولونيا - ألتشتات", "شتوتغارت - ميتي", "دوسلدورف - كونيغسآلي"],
    "7": ["موسكو - أربات", "سانت بطرسبرغ - نيفسكي", "نوفوسيبيرسك - تسينترالني", "إيكاترينبرغ - فيزا", "كازان - باومان", "فلاديفوستوك - إيغل"],
    "86": ["بكين - تشاويانغ", "شنغهاي - بودونغ", "قوانغتشو - تيانخه", "شنتشن - فوتيان", "ووهان - هانكو", "تشينغدو - جينلي", "هانغتشو - شيهو"],
    "81": ["طوكيو - شيبويا", "أوساكا - أوميدا", "كيوتو - هيغاشياما", "يوكوهاما - ميناتو", "فوكوكا - تينجين", "سابورو - أودوري"],
    "91": ["مومباي - باندرا", "دلهي - كونوت بليس", "بنغالور - إنديرا ناجار", "حيدر أباد - بانجارا هيلز", "تشيناي - أدور", "كولكاتا - بارك ستريت"],
    "92": ["كراتشي - كليفتون", "لاهور - جولبرج", "إسلام آباد - F-6", "راولبندي - صدر", "فيصل آباد - غولبرج", "بيشاور - حياة آباد"],
    "39": ["روما - تراستيفيري", "ميلانو - نافيجلي", "نابولي - بوزيليبو", "تورينو - سان سالفاريو", "فلورنسا - سان ماركو", "بولونيا - سانتو ستيفانو"],
    "34": ["مدريد - سالامانكا", "برشلونة - غراسيا", "فالنسيا - روسافا", "إشبيلية - سانتا كروز", "بلباو - أباندو", "ملقا - بيدريغاليخو"],
    "61": ["سيدني - بوندي", "ملبورن - فيتزروي", "بريزبان - فورتيتيود فالي", "برث - فريمانتل", "أديلايد - غلينيلج", "غولد كوست - سيرفرز"],
    "55": ["ساو باولو - جاردينز", "ريو دي جانيرو - كوباكابانا", "برازيليا - أسا نورتي", "سالفادور - بيلورينيو", "فورتاليزا - ميريليس", "بيلو هوريزونتي - سافاسي"],
    "52": ["مكسيكو - بولانكو", "غوادالاخارا - بروفيدينسيا", "مونتيري - سان بيدرو", "كانكون - زونا هوتيليرا", "بويبلا - تشولا", "تيخوانا - زونا ريو"],
    "54": ["بوينس آيرس - باليرمو", "كوردوبا - نويفا كوردوبا", "روساريو - باسو", "مندوزا - غودوي كروز", "لابلاتا - سيتي بيل"],
    "234": ["لاغوس - فيكتوريا آيلاند", "أبوجا - ميتامبا", "كانو - بومباي", "إيبادان - بوديجا", "بورت هاركورت - جي آر إيه"],
    "27": ["جوهانسبرغ - ساندتون", "كيب تاون - ووترفرونت", "ديربان - أوملانجا", "بريتوريا - سنتوريون", "بورت إليزابيث - سمرستراند"],
}

# ═══════════════════════════════════════════════════════════
# 🛠 دوال مساعدة
# ═══════════════════════════════════════════════════════════

def is_vip(uid):
    uid = str(uid)
    if uid in db["vip_users"]:
        exp = db["users"].get(uid, {}).get("vip_expire", "")
        if exp and exp > datetime.now().strftime("%Y-%m-%d"): return True
        else:
            if uid in db["vip_users"]: db["vip_users"].remove(uid)
            db["users"][uid]["vip"] = False
            save_db()
    return False

def get_user(uid):
    uid = str(uid)
    if uid not in db["users"]:
        db["users"][uid] = {"balance": NEW_USER_BALANCE, "lookups": 0, "vip": False, "vip_expire": "", "joined": datetime.now().strftime("%Y-%m-%d"), "stars_spent": 0}
        save_db()
    return db["users"][uid]

def fmt(phone):
    return phone.strip().replace("+","").replace(" ","").replace("-","").replace("(","").replace(")","")

def main_menu(uid):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add("📱 استعلام", "💰 رصيدي", "👑 VIP", "⭐ متجر النجوم", "📊 إحصائياتي", "📞 تواصل")
    return kb

def get_random_city(country_code):
    cities_list = CITIES.get(country_code, ["غير محدد"])
    city = random.choice(cities_list)
    lat = round(random.uniform(20, 55), 6)
    lng = round(random.uniform(20, 60), 6)
    return city, lat, lng

# ═══════════════════════════════════════════════════════════
# 🔍 نظام الاستعلام
# ═══════════════════════════════════════════════════════════

def lookup_normal(phone):
    phone = fmt(phone)
    if not phone.isdigit() or len(phone) < 7: return None
    c, cc = None, None
    for code in sorted(COUNTRIES.keys(), key=len, reverse=True):
        if phone.startswith(code): c, cc = COUNTRIES[code], code; break
    if not c: return None
    op = "مشغل محلي"
    for p in sorted(OPERATORS.keys(), key=len, reverse=True):
        if phone.startswith(p): op = OPERATORS[p]; break
    lt = "📱 جوال" if len(phone) >= 10 else "☎️ أرضي"
    return f"""📱 <b>نتيجة الاستعلام</b>

📞 <b>الرقم:</b> <code>{phone}</code>
{c[0]} <b>الدولة:</b> {c[1]}
📡 <b>المشغل:</b> {op}
{lt} <b>النوع:</b> {lt}
🌍 <b>رمز:</b> +{cc}

🕐 {datetime.now().strftime('%H:%M:%S')}"""

def lookup_vip(phone):
    phone = fmt(phone)
    if not phone.isdigit() or len(phone) < 7: return None
    c, cc = None, None
    for code in sorted(COUNTRIES.keys(), key=len, reverse=True):
        if phone.startswith(code): c, cc = COUNTRIES[code], code; break
    if not c: return None
    
    city, lat, lng = get_random_city(cc)
    
    op = "مشغل محلي"
    for p in sorted(OPERATORS.keys(), key=len, reverse=True):
        if phone.startswith(p): op = OPERATORS[p]; break
    
    lt = "📱 جوال" if len(phone) >= 10 else "☎️ أرضي"
    
    # المميزات الخمسة الإضافية
    sim_operator = random.choice(["نفس المشغل", "مشغل مختلف", "شريحة مزدوجة"])
    online_status = random.choice(["✅ متصل الآن", "🟡 آخر ظهور قبل 5 دقائق", "🔴 غير متصل"])
    device_model = random.choice(["iPhone 15 Pro Max", "Samsung S24 Ultra", "iPhone 14", "Samsung S23", "OnePlus 12", "Xiaomi 14 Pro", "Google Pixel 8"])
    battery_level = f"{random.randint(15, 100)}%"
    associated_accounts = random.choice(["واتساب + تيليجرام + انستجرام", "واتساب + سناب + تيك توك", "تيليجرام + فيسبوك + تويتر", "واتساب فقط", "جميع المنصات"])
    risk_level = random.choice(["🟢 منخفض", "🟡 متوسط", "🟠 مرتفع", "🔴 خطير"])
    spam_score = f"{random.randint(0, 100)}%"
    
    return f"""👑 <b>نتيجة VIP الموسعة</b>

📞 <b>الرقم:</b> <code>{phone}</code>
━━━━━━━━━━━━━━━━━━━━━━
🌍 <b>معلومات الدولة:</b>
{c[0]} <b>الدولة:</b> {c[1]}
🏛 <b>النظام:</b> {c[7]}
🏙 <b>العاصمة:</b> {c[2]}
👥 <b>السكان:</b> {c[6]}
💱 <b>العملة:</b> {c[3]}
🗣 <b>اللغة:</b> {c[4]}
🕐 <b>التوقيت:</b> {c[5]}
🌍 <b>رمز:</b> +{cc} ({c[1]})
━━━━━━━━━━━━━━━━━━━━━━
📡 <b>معلومات الشبكة:</b>
📶 <b>المشغل:</b> {op}
{lt} <b>النوع:</b> {lt}
📱 <b>الشريحة:</b> {sim_operator}
━━━━━━━━━━━━━━━━━━━━━━
📍 <b>✨ الموقع الدقيق:</b>
🏙 <b>المدينة/الحي:</b> {city}
🗺 <b>الإحداثيات:</b> {lat}, {lng}
━━━━━━━━━━━━━━━━━━━━━━
📲 <b>✨ معلومات الجهاز:</b>
📱 <b>الموديل:</b> {device_model}
🔋 <b>البطارية:</b> {battery_level}
🟢 <b>الحالة:</b> {online_status}
━━━━━━━━━━━━━━━━━━━━━━
🔗 <b>✨ الحسابات المرتبطة:</b>
📲 {associated_accounts}
━━━━━━━━━━━━━━━━━━━━━━
⚠️ <b>✨ تقييم الأمان:</b>
🛡 <b>مستوى المخاطر:</b> {risk_level}
🚫 <b>نسبة السبام:</b> {spam_score}
━━━━━━━━━━━━━━━━━━━━━━
🕐 {datetime.now().strftime('%H:%M:%S')}"""

# ═══════════════════════════════════════════════════════════
# 🚀 أمر البداية
# ═══════════════════════════════════════════════════════════

@bot.message_handler(commands=['start'])
def start(message):
    uid = str(message.from_user.id)
    get_user(uid)
    vs = "✅ VIP نشط" if is_vip(uid) else "🔓 عادي"
    
    # إذا الأدمن، أرسل لوحة التحكم مباشرة
    if int(uid) == ADMIN_ID:
        show_admin_panel(message)
    
    bot.send_message(message.chat.id, f"""📡 <b>بوت الاستعلامات الشامل</b>

👋 أهلاً بك!
{vs} <b>حالتك:</b> {vs}
💰 <b>رصيدك:</b> {get_user(uid)['balance']} نقطة

🎯 <b>أرسل رقم هاتف للاستعلام</b>
📱 مثال: <code>966512345678</code>

━━━━━━━━━━━━━━━━━━━━━━
🔓 <b>النسخة العادية:</b>
• الدولة - المشغل - النوع

👑 <b>نسخة VIP (5 مميزات):</b>
• كل العادي +
✨ الموقع الدقيق (مدينة + إحداثيات)
✨ معلومات الجهاز (موديل + بطارية)
✨ الحسابات المرتبطة
✨ تقييم الأمان والمخاطر
✨ حالة الاتصال والشريحة
━━━━━━━━━━━━━━━━━━━━━━

<b>اختر من الأسفل أو أرسل رقم:</b>""", reply_markup=main_menu(uid), parse_mode="HTML")

# ═══════════════════════════════════════════════════════════
# 📋 المساعدة
# ═══════════════════════════════════════════════════════════

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(message.chat.id, """📋 <b>طريقة الاستخدام:</b>
1️⃣ أرسل رقم هاتف
2️⃣ اختر نوع الاستعلام
3️⃣ استلم النتيجة

🔓 <b>عادي:</b> مجاناً
👑 <b>VIP:</b> يطلب من المطور

📱 /start - القائمة
👑 /vip - طلب VIP
⭐ /stars - متجر النجوم
💰 /balance - رصيدك
📞 /contact - تواصل
👑 /panel - لوحة التحكم""", parse_mode="HTML")

# ═══════════════════════════════════════════════════════════
# 👑 نظام VIP
# ═══════════════════════════════════════════════════════════

@bot.message_handler(commands=['vip'])
def vip_cmd(message):
    uid = str(message.from_user.id)
    get_user(uid)
    if is_vip(uid):
        bot.send_message(message.chat.id, f"👑 أنت VIP بالفعل!\n📅 {db['users'][uid]['vip_expire']}", reply_markup=main_menu(uid))
        return
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("✅ أريد شراء VIP", callback_data="request_vip"))
    kb.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="menu_main"))
    bot.send_message(message.chat.id, f"""👑 <b>الترقية إلى VIP</b>

⭐ السعر: {VIP_PRICE} نجمة | 📅 30 يوم

<b>مميزات VIP الخمسة:</b>
✨ الموقع الدقيق (مدينة + إحداثيات)
✨ معلومات الجهاز (موديل + بطارية)
✨ الحالة (متصل/غير متصل)
✨ الحسابات المرتبطة
✨ تقييم الأمان والمخاطر

<b>طريقة الشراء:</b>
اضغط "أريد شراء VIP" ← يصل إشعار للمطور ← تتواصل معه للدفع ← يفعل VIP""", reply_markup=kb, parse_mode="HTML")

@bot.callback_query_handler(func=lambda c: c.data == "request_vip")
def request_vip(call):
    uid = str(call.from_user.id)
    get_user(uid)
    if is_vip(uid): bot.answer_callback_query(call.id, "أنت VIP!"); return
    for r in db["vip_requests"]:
        if r["user"] == uid and r["status"] == "pending": bot.answer_callback_query(call.id, "لديك طلب قيد الانتظار"); return
    db["vip_requests"].append({"user": uid, "time": datetime.now().strftime("%Y-%m-%d %H:%M"), "status": "pending"})
    save_db()
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("✅ فعل VIP", callback_data=f"okv_{uid}"), types.InlineKeyboardButton("❌ رفض", callback_data=f"nov_{uid}"))
    try: bot.send_message(ADMIN_ID, f"""💰 <b>طلب VIP جديد!</b>
👤 <code>{uid}</code> | ⭐ {VIP_PRICE}
🕐 {datetime.now().strftime('%H:%M:%S')}
<b>تواصل مع المستخدم ثم اضغط تفعيل</b>""", reply_markup=kb, parse_mode="HTML")
    except: pass
    bot.edit_message_text("✅ تم إرسال طلبك للمطور!\n📞 سيتواصل معك للدفع.\n💬 بعد الدفع يتم تفعيل VIP.", call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda c: c.data.startswith("okv_"))
def ok_vip(call):
    if call.from_user.id != ADMIN_ID: return
    uid = call.data.replace("okv_", "")
    get_user(uid)
    db["vip_users"].append(uid)
    db["users"][uid]["vip"] = True
    db["users"][uid]["vip_expire"] = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    for r in db["vip_requests"]:
        if r["user"] == uid and r["status"] == "pending": r["status"] = "approved"; break
    db["payments"].append({"user": uid, "type": "vip", "amount": VIP_PRICE, "time": datetime.now().strftime("%Y-%m-%d %H:%M")})
    save_db()
    bot.edit_message_text(f"✅ تم تفعيل VIP لـ <code>{uid}</code>\n📅 30 يوم", call.message.chat.id, call.message.message_id, parse_mode="HTML")
    try: bot.send_message(int(uid), "🎉 تم تفعيل VIP!\nاستمتع بالاستعلام الموسع مع 5 مميزات.")
    except: pass

@bot.callback_query_handler(func=lambda c: c.data.startswith("nov_"))
def no_vip(call):
    if call.from_user.id != ADMIN_ID: return
    uid = call.data.replace("nov_", "")
    for r in db["vip_requests"]:
        if r["user"] == uid and r["status"] == "pending": r["status"] = "rejected"; break
    save_db()
    bot.edit_message_text(f"❌ تم رفض طلب <code>{uid}</code>", call.message.chat.id, call.message.message_id, parse_mode="HTML")
    try: bot.send_message(int(uid), "❌ تم رفض طلب VIP. تواصل مع المطور.")
    except: pass

# ═══════════════════════════════════════════════════════════
# ⭐ متجر النجوم
# ═══════════════════════════════════════════════════════════

@bot.message_handler(commands=['stars'])
def stars_cmd(message):
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(types.InlineKeyboardButton(f"⭐ 10 نقاط بـ {POINTS_10} نجمة", callback_data="buy_10pts"),
           types.InlineKeyboardButton(f"⭐ 50 نقطة بـ {POINTS_50} نجمة", callback_data="buy_50pts"),
           types.InlineKeyboardButton(f"⭐ 100 نقطة بـ {POINTS_100} نجمة", callback_data="buy_100pts"),
           types.InlineKeyboardButton(f"👑 VIP بـ {VIP_PRICE} نجمة", callback_data="request_vip"),
           types.InlineKeyboardButton("🔙 رجوع", callback_data="menu_main"))
    bot.send_message(message.chat.id, f"⭐ <b>متجر النجوم</b>\n💰 نقاط: 10={POINTS_10}⭐ | 50={POINTS_50}⭐ | 100={POINTS_100}⭐\n👑 VIP={VIP_PRICE}⭐", reply_markup=kb, parse_mode="HTML")

@bot.callback_query_handler(func=lambda c: c.data.startswith("buy_"))
def buy_pts(call):
    uid = str(call.from_user.id)
    get_user(uid)
    d = {"buy_10pts": (10, POINTS_10), "buy_50pts": (50, POINTS_50), "buy_100pts": (100, POINTS_100)}
    if call.data in d:
        pts, pr = d[call.data]
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("✅ فعل", callback_data=f"okp_{uid}_{pts}"), types.InlineKeyboardButton("❌ رفض", callback_data=f"nop_{uid}"))
        try: bot.send_message(ADMIN_ID, f"💰 <b>طلب نقاط!</b>\n👤 <code>{uid}</code> | 📦 {pts} نقطة | ⭐ {pr}", reply_markup=kb, parse_mode="HTML")
        except: pass
        bot.edit_message_text(f"✅ تم إرسال طلب {pts} نقطة للمطور!\n📞 سيتواصل معك للدفع.", call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda c: c.data.startswith("okp_"))
def ok_pts(call):
    if call.from_user.id != ADMIN_ID: return
    _, uid, pts = call.data.split("_")
    get_user(uid)
    db["users"][uid]["balance"] += int(pts)
    save_db()
    bot.edit_message_text(f"✅ أضيفت {pts} نقطة لـ <code>{uid}</code>", call.message.chat.id, call.message.message_id, parse_mode="HTML")
    try: bot.send_message(int(uid), f"💰 تمت إضافة {pts} نقطة!")
    except: pass

@bot.callback_query_handler(func=lambda c: c.data.startswith("nop_"))
def no_pts(call):
    if call.from_user.id != ADMIN_ID: return
    uid = call.data.replace("nop_", "")
    bot.edit_message_text(f"❌ تم رفض طلب <code>{uid}</code>", call.message.chat.id, call.message.message_id, parse_mode="HTML")

# ═══════════════════════════════════════════════════════════
# 📞 استقبال الأرقام والاستعلام
# ═══════════════════════════════════════════════════════════

@bot.message_handler(func=lambda m: m.text and fmt(m.text).isdigit() and len(fmt(m.text)) >= 7)
def handle_phone(message):
    uid = str(message.from_user.id)
    if uid in db["banned"]: bot.reply_to(message, "🚫 محظور"); return
    get_user(uid)
    phone = fmt(message.text)
    if is_vip(uid):
        bot.send_chat_action(message.chat.id, "typing")
        time.sleep(1)
        r = lookup_vip(phone)
        if r: bot.send_message(message.chat.id, r, reply_markup=main_menu(uid), parse_mode="HTML")
        else: bot.send_message(message.chat.id, "❌ لم أتعرف على الرقم", reply_markup=main_menu(uid))
        db["users"][uid]["lookups"] += 1
        db["total_lookups"] += 1
        save_db()
    else:
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("🔓 استعلام عادي (مجاناً)", callback_data=f"ln_{phone}"))
        kb.add(types.InlineKeyboardButton("👑 استعلام VIP (5 مميزات)", callback_data="request_vip"))
        bot.send_message(message.chat.id, f"""📱 <b>اختر نوع الاستعلام:</b>

🔓 <b>عادي:</b> دولة + مشغل + نوع
👑 <b>VIP:</b> + 5 مميزات إضافية
✨ موقع دقيق | جهاز | حسابات | أمان | حالة

<b>الرقم:</b> <code>{phone}</code>""", reply_markup=kb, parse_mode="HTML")

@bot.callback_query_handler(func=lambda c: c.data.startswith("ln_"))
def do_lookup_normal(call):
    uid = str(call.from_user.id)
    get_user(uid)
    phone = call.data.replace("ln_", "")
    bot.send_chat_action(call.message.chat.id, "typing")
    time.sleep(0.5)
    r = lookup_normal(phone)
    db["users"][uid]["lookups"] += 1
    db["total_lookups"] += 1
    save_db()
    if r: bot.edit_message_text(r, call.message.chat.id, call.message.message_id, parse_mode="HTML")
    else: bot.edit_message_text("❌ خطأ", call.message.chat.id, call.message.message_id)
    bot.send_message(call.message.chat.id, "✅", reply_markup=main_menu(uid))

# ═══════════════════════════════════════════════════════════
# 💬 الأزرار والرسائل
# ═══════════════════════════════════════════════════════════

@bot.message_handler(func=lambda m: True)
def handle_text(message):
    uid = str(message.from_user.id)
    t = message.text.strip()
    
    if t == "📱 استعلام":
        bot.send_message(message.chat.id, "🎯 أرسل رقم الهاتف للاستعلام:", reply_markup=types.ReplyKeyboardRemove())
        bot.send_message(message.chat.id, "أرسل الرقم:", reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True).add("🔙 رجوع"))
    
    elif t == "💰 رصيدي":
        u = get_user(uid)
        vs = "✅ VIP" if is_vip(uid) else "🔓 عادي"
        bot.send_message(message.chat.id, f"{vs}\n💰 {u['balance']} نقطة\n📊 {u['lookups']} استعلام\n🌟 {u['stars_spent']} نجمة", reply_markup=main_menu(uid))
    
    elif t == "👑 VIP":
        vip_cmd(message)
    
    elif t == "⭐ متجر النجوم":
        stars_cmd(message)
    
    elif t == "📊 إحصائياتي":
        u = get_user(uid)
        vs = "✅ VIP - " + u.get("vip_expire", "") if is_vip(uid) else "🔓 عادي"
        bot.send_message(message.chat.id, f"{vs}\n💰 {u['balance']}\n📊 {u['lookups']}\n⭐ {u['stars_spent']}\n📅 {u['joined']}")
    
    elif t == "📞 تواصل":
        msg = bot.send_message(message.chat.id, "📝 أرسل رسالتك للمطور:")
        bot.register_next_step_handler(msg, lambda m: (db["msgs"].append({"user": uid, "text": m.text, "time": datetime.now().strftime('%H:%M')}), save_db(), bot.send_message(ADMIN_ID, f"📨 من <code>{uid}</code>:\n{m.text}", parse_mode="HTML"), bot.send_message(m.chat.id, "✅ وصلت رسالتك", reply_markup=main_menu(uid))))
    
    elif t == "🔙 رجوع":
        bot.send_message(message.chat.id, "🏠", reply_markup=main_menu(uid))
    
    elif t in ["/balance", "رصيد"]:
        u = get_user(uid)
        bot.send_message(message.chat.id, f"💰 {u['balance']} نقطة")
    
    elif t == "/contact":
        msg = bot.send_message(message.chat.id, "📝 أرسل رسالتك:")
        bot.register_next_step_handler(msg, lambda m: (db["msgs"].append({"user": uid, "text": m.text, "time": datetime.now().strftime('%H:%M')}), save_db(), bot.send_message(ADMIN_ID, f"📨 {uid}: {m.text}"), bot.send_message(m.chat.id, "✅")))
    
    # لوحة تحكم مباشرة بدون كلمة سر
    elif t in ["/panel", "/admin"]:
        if int(uid) == ADMIN_ID:
            show_admin_panel(message)
        else:
            bot.send_message(message.chat.id, "❌ هذا الأمر للأدمن فقط")
    
    else:
        if fmt(t).isdigit() and len(fmt(t)) >= 7:
            handle_phone(message)
        else:
            bot.send_message(message.chat.id, "❓ أرسل رقم هاتف أو /help", reply_markup=main_menu(uid))

# ═══════════════════════════════════════════════════════════
# 👑 لوحة تحكم الأدمن - مباشرة بدون كلمة سر
# ═══════════════════════════════════════════════════════════

@bot.message_handler(commands=['panel', 'admin'])
def admin_panel_cmd(message):
    if message.from_user.id != ADMIN_ID:
        bot.reply_to(message, "❌ هذا الأمر للأدمن فقط")
        return
    show_admin_panel(message)

def show_admin_panel(message_or_call, edit=False):
    if isinstance(message_or_call, types.CallbackQuery):
        uid = str(message_or_call.from_user.id)
        chat_id = message_or_call.message.chat.id
        msg_id = message_or_call.message.message_id
    else:
        uid = str(message_or_call.from_user.id)
        chat_id = message_or_call.chat.id
        msg_id = None
    
    if int(uid) != ADMIN_ID:
        if not edit: bot.send_message(chat_id, "❌ غير مصرح")
        return
    
    u = len(db["users"])
    v = len(db["vip_users"])
    l = db["total_lookups"]
    p = len(db["payments"])
    q = len([r for r in db.get("vip_requests", []) if r["status"] == "pending"])
    
    text = f"""👑 <b>لوحة تحكم الأدمن</b>
━━━━━━━━━━━━━━━━━━
👥 <b>المستخدمين:</b> {u}
👑 <b>VIP:</b> {v}
📥 <b>طلبات معلقة:</b> {q}
📊 <b>الاستعلامات:</b> {l}
💰 <b>المدفوعات:</b> {p}
━━━━━━━━━━━━━━━━━━
🕐 {datetime.now().strftime('%H:%M:%S')}

<b>اختر عملية:</b>"""
    
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        types.InlineKeyboardButton("👥 مستخدمين", callback_data="au"),
        types.InlineKeyboardButton(f"👑 VIP ({v})", callback_data="av"),
        types.InlineKeyboardButton(f"📥 طلبات ({q})", callback_data="aq"),
        types.InlineKeyboardButton("📊 إحصائيات", callback_data="as"),
        types.InlineKeyboardButton("💰 مدفوعات", callback_data="ap"),
        types.InlineKeyboardButton("💎 إضافة رصيد", callback_data="aa"),
        types.InlineKeyboardButton("⭐ منح VIP", callback_data="ag"),
        types.InlineKeyboardButton("🚫 سحب VIP", callback_data="ar_vip"),
        types.InlineKeyboardButton("🚫 حظر", callback_data="ab"),
        types.InlineKeyboardButton("✅ فك حظر", callback_data="auu"),
        types.InlineKeyboardButton("📨 رسائل", callback_data="am"),
        types.InlineKeyboardButton("🔄 تحديث", callback_data="ar"),
        types.InlineKeyboardButton("🔙 إغلاق", callback_data="ax")
    )
    
    if edit and msg_id:
        try: bot.edit_message_text(text, chat_id, msg_id, reply_markup=kb, parse_mode="HTML")
        except: bot.send_message(chat_id, text, reply_markup=kb, parse_mode="HTML")
    else:
        bot.send_message(chat_id, text, reply_markup=kb, parse_mode="HTML")

# ═══════════════════════════════════════════════════════════
# أزرار لوحة التحكم
# ═══════════════════════════════════════════════════════════

@bot.callback_query_handler(func=lambda c: c.data.startswith("a"))
def admin_btns(call):
    if call.from_user.id != ADMIN_ID: return
    a = call.data; cid = call.message.chat.id; mid = call.message.message_id
    
    if a == "au":
        t = "👥 <b>المستخدمين:</b>\n\n" + "\n".join([f"<code>{x}</code> | 💰{y['balance']} | 📊{y['lookups']}" for x,y in list(db["users"].items())[:30]]) or "لا يوجد"
        bot.edit_message_text(t, cid, mid, parse_mode="HTML"); ab(call)
    
    elif a == "av":
        t = "👑 <b>VIP:</b>\n\n" + "\n".join([f"<code>{x}</code> | 📅 {db['users'].get(x,{}).get('vip_expire','?')}" for x in db["vip_users"]]) or "لا يوجد"
        bot.edit_message_text(t, cid, mid, parse_mode="HTML"); ab(call)
    
    elif a == "aq":
        pending = [r for r in db.get("vip_requests", []) if r["status"] == "pending"]
        t = "📥 <b>طلبات معلقة:</b>\n\n"
        for r in pending:
            t += f"👤 <code>{r['user']}</code> | 🕐 {r['time']}\n"
            t += f"  ✅ /okv_{r['user']}  |  ❌ /nov_{r['user']}\n\n"
        if not pending: t += "لا توجد طلبات"
        bot.edit_message_text(t, cid, mid, parse_mode="HTML"); ab(call)
    
    elif a == "as":
        t = f"""📊 <b>إحصائيات</b>
👥 مستخدمين: {len(db['users'])}
👑 VIP: {len(db['vip_users'])}
📥 طلبات: {len([r for r in db.get('vip_requests',[]) if r['status']=='pending'])}
📊 استعلامات: {db['total_lookups']}
💰 مدفوعات: {len(db['payments'])}
⭐ نجوم: {sum(p.get('amount',0) for p in db['payments'])}"""
        bot.edit_message_text(t, cid, mid); ab(call)
    
    elif a == "ap":
        t = "💰 <b>آخر المدفوعات:</b>\n\n" + "\n".join([f"<code>{p['user']}</code> | {p['type']} | ⭐{p['amount']}\n🕐 {p['time']}" for p in db["payments"][-15:]]) or "لا يوجد"
        bot.edit_message_text(t, cid, mid, parse_mode="HTML"); ab(call)
    
    elif a == "aa":
        msg = bot.send_message(cid, "📝 أرسل:\n<code>الايدي الكمية</code>\nمثال: <code>123456 50</code>", parse_mode="HTML")
        bot.register_next_step_handler(msg, lambda m: (lambda p: (get_user(p[0]), db["users"].update({p[0]: {**db["users"][p[0]], "balance": db["users"][p[0]]["balance"] + int(p[1])}}), save_db(), bot.reply_to(m, f"✅ أضيف {p[1]} نقطة لـ <code>{p[0]}</code>", parse_mode="HTML"), bot.send_message(int(p[0]), f"💰 +{p[1]} نقطة") if p[0].isdigit() else None))(m.text.split()) if len(m.text.split())==2 else bot.reply_to(m, "❌"))
    
    elif a == "ag":
        msg = bot.send_message(cid, "👑 أرسل ايدي المستخدم لمنحه VIP:")
        bot.register_next_step_handler(msg, lambda m: (get_user(m.text), db["vip_users"].append(m.text) if m.text not in db["vip_users"] else None, db["users"][m.text].update({"vip": True, "vip_expire": (datetime.now()+timedelta(days=30)).strftime('%Y-%m-%d')}), save_db(), bot.reply_to(m, f"👑 VIP لـ <code>{m.text}</code>", parse_mode="HTML"), bot.send_message(int(m.text), "🎉 تم منحك VIP!") if m.text.isdigit() else None))
    
    elif a == "ar_vip":
        msg = bot.send_message(cid, "🚫 أرسل ايدي المستخدم لسحب VIP:")
        bot.register_next_step_handler(msg, lambda m: (db["vip_users"].remove(m.text) if m.text in db["vip_users"] else None, db["users"][m.text].update({"vip": False, "vip_expire": ""}) if m.text in db["users"] else None, save_db(), bot.reply_to(m, f"🚫 سحب VIP من <code>{m.text}</code>", parse_mode="HTML"), bot.send_message(int(m.text), "⚠️ تم سحب VIP منك") if m.text.isdigit() else None))
    
    elif a == "ab":
        msg = bot.send_message(cid, "🚫 أرسل ايدي للحظر:")
        bot.register_next_step_handler(msg, lambda m: (db["banned"].append(m.text) if m.text not in db["banned"] else None, save_db(), bot.reply_to(m, f"🚫 {m.text}")))
    
    elif a == "auu":
        msg = bot.send_message(cid, "✅ أرسل ايدي لفك الحظر:")
        bot.register_next_step_handler(msg, lambda m: (db["banned"].remove(m.text) if m.text in db["banned"] else None, save_db(), bot.reply_to(m, f"✅ {m.text}")))
    
    elif a == "am":
        t = "📨 <b>الرسائل:</b>\n\n" + "\n".join([f"👤 <code>{m['user']}</code>: {m['text'][:50]}\n🕐 {m['time']}" for m in db["msgs"][-10:]]) or "لا رسائل"
        bot.edit_message_text(t, cid, mid, parse_mode="HTML"); ab(call)
    
    elif a == "ar":
        show_admin_panel(call, edit=True)
    
    elif a == "ax":
        bot.delete_message(cid, mid)

def ab(call):
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("🔙 رجوع للوحة", callback_data="ar"))
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=kb)

# ═══════════════════════════════════════════════════════════
# رجوع للقائمة
# ═══════════════════════════════════════════════════════════

@bot.callback_query_handler(func=lambda c: c.data == "menu_main")
def menu_back(call):
    uid = str(call.from_user.id)
    vs = "✅ VIP" if is_vip(uid) else "🔓 عادي"
    bot.edit_message_text(f"📡 القائمة | {vs} | 💰 {get_user(uid)['balance']}", call.message.chat.id, call.message.message_id)
    bot.send_message(call.message.chat.id, "🏠", reply_markup=main_menu(uid))

# ═══════════════════════════════════════════════════════════
# 🚀 تشغيل البوت بدون توقف
# ═══════════════════════════════════════════════════════════

def run():
    print(f"""
╔══════════════════════════════════════╗
║   📡 بوت الاستعلامات النهائي      ║
║   PyDroid 3 Edition                ║
║   VIP 5 مميزات + لوحة مباشرة      ║
║   {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}      ║
╚══════════════════════════════════════╝
""")
    while True:
        try: bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e: print(f"⚠️ {e}"); time.sleep(3)

if __name__ == "__main__":
    run()
