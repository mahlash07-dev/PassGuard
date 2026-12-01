import streamlit as st
from core.generator import generate_password
from core.analyzer import analyze_password, is_valid_password
from core.recommendations import translate_problems

st.set_page_config(page_title="PassGuard", page_icon="🛡️", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;800&display=swap');
    html, body, [class*="css"], .stMarkdown, button {
        font-family: 'Vazirmatn', sans-serif !important;
    }
    #MainMenu, footer, header {visibility: hidden;}
    .stMarkdown {direction: rtl; text-align: right;}
    .stTextInput input {direction: ltr; text-align: left;}

    .hero {
        background: linear-gradient(135deg, #111B3A 0%, #1B2F6B 100%);
        border: 1px solid #2F6BFF55;
        border-radius: 18px;
        padding: 28px;
        text-align: center;
        margin-bottom: 24px;
    }
    .hero h1 {margin: 0; font-size: 2.2rem; color: #FFFFFF;}
    .hero h1 span {color: #4D8DFF;}
    .hero p {margin: 8px 0 0; color: #B8C4E8;}

    .stButton > button {
        background: #2F6BFF;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.4rem;
        font-weight: 600;
    }
    .stButton > button:hover {background: #4D8DFF; color: white;}
    </style>
    <div class="hero">
        <h1>🛡️ Pass<span>Guard</span></h1>
        <p>ارزیابی و آموزش امنیت رمز عبور</p>
    </div>
    """,
    unsafe_allow_html=True,
)

LEVELS = {
    "weak": ("ضعیف", "#FF4D4D", 0.25),
    "normal": ("متوسط", "#FFA640", 0.5),
    "good": ("خوب", "#4D8DFF", 0.75),
    "strong": ("قوی", "#2ECC71", 1.0),
}

tab1, tab2, tab3 = st.tabs(["تحلیل رمز", "تولید رمز", "آموزش"])

with tab1:
    pw = st.text_input("رمز عبور را وارد کن", type="password")
    st.caption("رمز فقط روی همین دستگاه بررسی می‌شود و جایی ذخیره یا ارسال نمی‌شود.")
    if pw:
        if not is_valid_password(pw):
            st.error("رمز فقط باید شامل حروف انگلیسی، اعداد و نمادها باشد. لطفاً کیبورد را روی انگلیسی بگذار.")
        else:
            result = analyze_password(pw)
            name, color, fraction = LEVELS[result["level"]]
            st.markdown(
                f"<h3 style='color:{color}'>سطح امنیت: {name}</h3>",
                unsafe_allow_html=True,
            )
            st.progress(fraction)
            if result["problems"]:
                st.write("مشکلات پیدا شده:")
                for message in translate_problems(result["problems"]):
                    st.write("• " + message)
            else:
                st.success("هیچ مشکلی پیدا نشد.")

with tab2:
    length = st.slider("طول رمز", min_value=8, max_value=64, value=16)
    col1, col2 = st.columns(2)
    with col1:
        use_lower = st.checkbox("حروف کوچک (a-z)", value=True)
        use_upper = st.checkbox("حروف بزرگ (A-Z)", value=True)
    with col2:
        use_digits = st.checkbox("اعداد (0-9)", value=True)
        use_symbols = st.checkbox("نمادها (!@#$)", value=True)

    if st.button("تولید رمز"):
        try:
            password = generate_password(
                length=length,
                use_lower=use_lower,
                use_upper=use_upper,
                use_digits=use_digits,
                use_symbols=use_symbols,
            )
            st.code(password, language=None)
            st.caption("با آیکون کپی گوشه کادر، رمز را کپی کن.")
        except ValueError as e:
            st.error(str(e))

with tab3:
    st.info("بخش آموزشی بعداً ساخته می‌شود.")