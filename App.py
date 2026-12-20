
import streamlit as st
import re
import os
from supabase import create_client
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass



# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Hajj & Umrah Companion AI",
    page_icon="🕋",
    layout="wide"
)

# =====================================
# SUPABASE CONFIGURATION
# =====================================

try:
    SUPABASE_URL = st.secrets.get("SUPABASE_URL", "")
    SUPABASE_KEY = st.secrets.get("SUPABASE_KEY", "")
except Exception:
    SUPABASE_URL = os.getenv("SUPABASE_URL", "")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")


def get_supabase():
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase credentials are missing.")

    return create_client(SUPABASE_URL, SUPABASE_KEY)


# =====================================
# MULTILINGUAL TRANSLATIONS
# =====================================

translations = {
    "English": {
        "welcome": "Welcome to Hajj & Umrah Companion AI",
        "tagline": "Never Get Lost. Never Miss a Step.",
        "login": "Login",
        "register": "Create Account",
        "email": "Email Address",
        "password": "Password",
        "confirm": "Confirm Password",
        "name": "Full Name",
        "country": "Country",
        "phone": "Phone Number",
        "language": "Select Language",
        "dashboard": "Dashboard",
        "logout": "Logout",
        "tracking": "Family Tracking",
        "navigation": "Hajj & Umrah Navigation",
        "hajj": "Hajj Guide",
        "umrah": "Umrah Guide",
        "duas": "Duas & Prayers",
        "assistant": "AI Islamic Assistant",
        "emergency": "Emergency / Lost Person",
        "profile": "My Profile",
        "invalid": "Please enter a valid email.",
        "mismatch": "Passwords do not match.",
        "success": "Login successful!",
        "registered": "Registration successful!"
    },

    "Urdu": {
        "welcome": "حج و عمرہ کمپینین اے آئی میں خوش آمدید",
        "tagline": "راستہ نہ بھولیں، کوئی مرحلہ نہ چھوڑیں",
        "login": "لاگ ان",
        "register": "نیا اکاؤنٹ بنائیں",
        "email": "ای میل ایڈریس",
        "password": "پاس ورڈ",
        "confirm": "پاس ورڈ کی تصدیق",
        "name": "مکمل نام",
        "country": "ملک",
        "phone": "فون نمبر",
        "language": "زبان منتخب کریں",
        "dashboard": "ڈیش بورڈ",
        "logout": "لاگ آؤٹ",
        "tracking": "خاندان کی لوکیشن",
        "navigation": "حج و عمرہ نیویگیشن",
        "hajj": "حج گائیڈ",
        "umrah": "عمرہ گائیڈ",
        "duas": "دعائیں اور اذکار",
        "assistant": "اے آئی اسلامی اسسٹنٹ",
        "emergency": "ایمرجنسی / گمشدہ فرد",
        "profile": "میری پروفائل",
        "invalid": "درست ای میل درج کریں۔",
        "mismatch": "پاس ورڈ ایک جیسے نہیں ہیں۔",
        "success": "لاگ ان کامیاب ہوگیا!",
        "registered": "رجسٹریشن کامیاب ہوگئی!"
    },

    "Persian": {
        "welcome": "به همراه هوشمند حج و عمره خوش آمدید",
        "tagline": "گم نشوید، هیچ مرحله‌ای را از دست ندهید",
        "login": "ورود",
        "register": "ایجاد حساب",
        "email": "ایمیل",
        "password": "رمز عبور",
        "confirm": "تأیید رمز عبور",
        "name": "نام کامل",
        "country": "کشور",
        "phone": "شماره تلفن",
        "language": "انتخاب زبان",
        "dashboard": "داشبورد",
        "logout": "خروج",
        "tracking": "موقعیت خانواده",
        "navigation": "راهنمای حج و عمره",
        "hajj": "راهنمای حج",
        "umrah": "راهنمای عمره",
        "duas": "دعاها و اذکار",
        "assistant": "دستیار هوشمند اسلامی",
        "emergency": "امداد / فرد گمشده",
        "profile": "پروفایل من",
        "invalid": "ایمیل معتبر وارد کنید.",
        "mismatch": "رمزهای عبور یکسان نیستند.",
        "success": "ورود موفقیت‌آمیز بود!",
        "registered": "ثبت‌نام موفقیت‌آمیز بود!"
    },

    "Arabic": {
        "welcome": "مرحباً بكم في رفيق الحج والعمرة الذكي",
        "tagline": "لا تضل الطريق ولا تفوت أي خطوة",
        "login": "تسجيل الدخول",
        "register": "إنشاء حساب",
        "email": "البريد الإلكتروني",
        "password": "كلمة المرور",
        "confirm": "تأكيد كلمة المرور",
        "name": "الاسم الكامل",
        "country": "الدولة",
        "phone": "رقم الهاتف",
        "language": "اختر اللغة",
        "dashboard": "لوحة التحكم",
        "logout": "تسجيل الخروج",
        "tracking": "تتبع أفراد العائلة",
        "navigation": "دليل الحج والعمرة",
        "hajj": "دليل الحج",
        "umrah": "دليل العمرة",
        "duas": "الأدعية والأذكار",
        "assistant": "المساعد الإسلامي الذكي",
        "emergency": "الطوارئ / شخص مفقود",
        "profile": "ملفي الشخصي",
        "invalid": "يرجى إدخال بريد إلكتروني صحيح.",
        "mismatch": "كلمتا المرور غير متطابقتين.",
        "success": "تم تسجيل الدخول بنجاح!",
        "registered": "تم التسجيل بنجاح!"
    }
}


def t(key):
    lang = st.session_state.language
    return translations.get(lang, translations["English"]).get(
        key, translations["English"].get(key, key)
    )


# =====================================
# SESSION STATE
# =====================================

if "language" not in st.session_state:
    st.session_state.language = "English"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "user" not in st.session_state:
    st.session_state.user = None


# =====================================
# PROFESSIONAL UI DESIGN
# =====================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #edf5ed,
        #ffffff,
        #e5f0e7
    );
}

.main .block-container {
    max-width: 1000px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(
        120deg,
        #064e3b,
        #08785a,
        #14532d
    );
    padding: 35px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
}

.hero p {
    color: #e1f5e8;
}

div[data-testid="stForm"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #d8e8d8;
}

.stButton button,
.stFormSubmitButton button {
    background: #08785a;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 42px;
}

[dir="rtl"] {
    direction: rtl;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# APPLICATION HEADER
# =====================================

st.markdown("""
<div class="hero">
    <div style="font-size:55px;">🕋</div>
    <h1>HAJJ & UMRAH COMPANION AI</h1>
    <p>Never Get Lost. Never Miss a Step.</p>
    <p>Smart Pilgrim Tracking | Navigation | AI Guidance</p>
</div>
""", unsafe_allow_html=True)


# =====================================
# LANGUAGE SELECTION
# =====================================

st.selectbox(
    "🌐 Language / زبان / اللغة",
    ["English", "Urdu", "Persian", "Arabic"],
    key="language"
)


# =====================================
# AUTHENTICATION PAGE
# =====================================

if not st.session_state.authenticated:

    login_tab, register_tab = st.tabs([
        t("login"),
        t("register")
    ])

    # LOGIN
    with login_tab:

        st.subheader(t("welcome"))

        with st.form("login_form"):

            email = st.text_input(t("email"))

            password = st.text_input(
                t("password"),
                type="password"
            )

            login = st.form_submit_button(
                t("login"),
                use_container_width=True
            )

            if login:

                if not re.match(
                    r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                    email
                ):
                    st.error(t("invalid"))

                elif not password:
                    st.error(t("password"))

                else:
                    try:
                        supabase = get_supabase()

                        response = supabase.auth.sign_in_with_password({
                            "email": email.strip(),
                            "password": password
                        })

                        st.session_state.user = response.user
                        st.session_state.authenticated = True

                        st.success(t("success"))
                        st.rerun()

                    except Exception:
                        st.error(
                            "Login failed. Check your email and password."
                        )

    # REGISTRATION
    with register_tab:

        st.subheader(t("register"))

        with st.form("register_form"):

            full_name = st.text_input(t("name"))

            email = st.text_input(
                t("email"),
                key="register_email"
            )

            password = st.text_input(
                t("password"),
                type="password",
                key="register_password"
            )

            confirm = st.text_input(
                t("confirm"),
                type="password"
            )

            country = st.text_input(t("country"))

            phone = st.text_input(t("phone"))

            register = st.form_submit_button(
                t("register"),
                use_container_width=True
            )

            if register:

                if not full_name.strip():
                    st.error(t("name"))

                elif not re.match(
                    r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                    email
                ):
                    st.error(t("invalid"))

                elif len(password) < 8:
                    st.error("Password must contain at least 8 characters.")

                elif password != confirm:
                    st.error(t("mismatch"))

                else:

                    try:
                        supabase = get_supabase()

                        response = supabase.auth.sign_up({
                            "email": email.strip(),
                            "password": password,
                            "options": {
                                "data": {
                                    "full_name": full_name,
                                    "country": country,
                                    "phone": phone,
                                    "preferred_language":
                                        st.session_state.language
                                }
                            }
                        })

                        if response.session:

                            st.session_state.user = response.user
                            st.session_state.authenticated = True

                            st.success(t("registered"))
                            st.rerun()

                        else:
                            st.success(
                                "Registration submitted. "
                                "Check your email for confirmation."
                            )

                    except Exception:
                        st.error("Registration failed. Please try again.")


# =====================================
# USER DASHBOARD
# =====================================

else:

    user = st.session_state.user

    st.success(t("success"))

    with st.sidebar:

        st.title("🕋 Hajj Companion")

        if user:
            st.write(user.email)

        pages = [
            "Dashboard",
            "Family Tracking",
            "Hajj & Umrah Navigation",
            "Hajj Guide",
            "Umrah Guide",
            "Duas & Prayers",
            "AI Islamic Assistant",
            "Emergency / Lost Person",
            "My Profile"
        ]

        page = st.radio(
            "Navigation",
            pages
        )

        if st.button(t("logout")):

            try:
                get_supabase().auth.sign_out()
            except Exception:
                pass

            st.session_state.authenticated = False
            st.session_state.user = None

            st.rerun()

    st.title(t("welcome"))

    if page == "Dashboard":

        st.info(
            "Welcome to your Hajj & Umrah Companion AI dashboard."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.success("📍 Family Tracking")
            st.success("🗺️ Hajj & Umrah Navigation")

        with col2:
            st.success("🤲 Duas & Prayers")
            st.success("🤖 AI Islamic Assistant")

    else:

        st.info(
            "This feature will be developed in the next phase."
        )
