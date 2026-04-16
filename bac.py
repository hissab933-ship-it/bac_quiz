import streamlit as st
import random

# إعدادات الصفحة
st.set_page_config(page_title="تحدي تواريخ البكالوريا 2026", page_icon="🎯", layout="centered")

# تنسيق CSS احترافي
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5em;
        background-color: #2ecc71;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #27ae60;
        border: 2px solid white;
    }
    .main {
        background-color: #f5f7f9;
    }
    .question-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# قائمة التواريخ الموسعة (يمكنك إضافة المزيد بسهولة)
if 'data' not in st.session_state:
    st.session_state.data = [
        {"event": "اندلاع الثورة التحريرية", "date": "1 نوفمبر 1954"},
        {"event": "مشروع مارشال", "date": "5 جوان 1947"},
        {"event": "هجومات الشمال القسنطيني", "date": "20 أوت 1955"},
        {"event": "مؤتمر الصومام", "date": "20 أوت 1956"},
        {"event": "تأسيس الحكومة المؤقتة", "date": "19 سبتمبر 1958"},
        {"event": "مظاهرات الشعب الجزائري", "date": "11 ديسمبر 1960"},
        {"event": "وقف إطلاق النار (عيد النصر)", "date": "19 مارس 1962"},
        {"event": "استقلال الجزائر", "date": "5 جويلية 1962"},
        {"event": "تأسيس هيئة الأمم المتحدة", "date": "24 أكتوبر 1945"},
        {"event": "مبدأ ترومان", "date": "12 مارس 1947"}
    ]

# إدارة حالة الأسئلة
if 'current_question' not in st.session_state:
    st.session_state.current_question = random.choice(st.session_state.data)
    st.session_state.score = 0

def next_question():
    st.session_state.current_question = random.choice(st.session_state.data)

# واجهة المستخدم
st.markdown("<h1 style='text-align: center; color: #2c3e50;'>🎯 تحدي التواريخ الذكي</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center;'>نقاطك الحالية: <b>{st.session_state.score}</b></p>", unsafe_allow_html=True)

st.markdown(f"""
    <div class="question-box">
        <h3>ما هو تاريخ حدث:</h3>
        <h2 style="color: #e67e22;">{st.session_state.current_question['event']}؟</h2>
    </div>
""", unsafe_allow_html=True)

# توليد خيارات عشوائية (الإجابة الصحيحة + إجابتين خاطئتين)
correct_date = st.session_state.current_question['date']
other_dates = [d['date'] for d in st.session_state.data if d['date'] != correct_date]
options = random.sample(other_dates, 2) + [correct_date]
random.shuffle(options)

# عرض الأزرار
for option in options:
    if st.button(option):
        if option == correct_date:
            st.success("إجابة صحيحة! أحسنت")
            st.session_state.score += 1
            next_question()
            st.rerun()
        else:
            st.error("إجابة خاطئة، حاول مرة أخرى!")

if st.button("تغيير السؤال 🔄"):
    next_question()