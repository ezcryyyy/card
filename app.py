import streamlit as st
import random
import os

# ตั้งค่าหน้าตาของเว็บให้รองรับมือถือและเป็นธีม Dark Mode
st.set_page_config(page_title="NotniamBro! dammm", layout="centered", initial_sidebar_state="collapsed")

# CSS ตกแต่งสไตล์ดาร์กมินิมอลและจัดแต่งปุ่มการ์ด
st.markdown("""
    <style>
    .main { background-color: #1c1e24; color: #f1f2f6; }
    div.stButton > button:first-child {
        font-size: 24px !important;
        height: 150px !important;
        width: 100% !important;
        border-radius: 15px !important;
    }
    .big-question {
        font-size: 32px !important;
        font-weight: bold;
        text-align: center;
        background-color: #242831;
        padding: 40px;
        border-radius: 15px;
        border: 2px solid #4c566a;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 📌 รายชื่อหมวดหมู่
categories = {
    "🌱 Life": "Card_Life.txt",
    "🔞 18+": "Card_18Plus.txt",
    "😂 Funny": "Card_Funny.txt",
    "🧐 Trivia": "Card_Trivia.txt",
    "💬 Deep Talk": "Card_DeepTalk.txt",
    "🔀 Mixed": "Card_Mixed.txt"
}

# กำหนดสีและการ์ด 3 ใบ
card_configs = [
    {"label": "🌸  A  🌸", "bg": "#2d1f2d"}, 
    {"label": "🌿  B  🌿", "bg": "#1e2d24"}, 
    {"label": "💧  C  💧", "bg": "#1f273d"}  
]

# --- ระบบ Session State (จำสถานะเกม) ---
if "cards" not in st.session_state:
    st.session_state.cards = []
if "display_pool" not in st.session_state:
    st.session_state.display_pool = ["", "", ""]
if "current_category" not in st.session_state:
    st.session_state.current_category = "🔀 Mixed"
if "selected_question" not in st.session_state:
    st.session_state.selected_question = "เลือกการ์ดด้านล่างเพื่อเริ่มสนุกกันเลย!"
if "active_answer" not in st.session_state:
    st.session_state.active_answer = ""
if "reveal" not in st.session_state:
    st.session_state.reveal = False

def load_category(cat_name):
    st.session_state.current_category = cat_name
    filename = categories[cat_name]
    
    # จำลองข้อมูลกรณีไม่มีไฟล์ text เพื่อให้รันบนเว็บง่ายๆ
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
        cards = list(dict.fromkeys(lines))
    else:
        # ตัวอย่างคำถาม Sample ในกรณีที่ยังไม่ได้อัปโหลดไฟล์ข้อความขึ้นเว็บ
        cards = [f"คำถามจำลองของ {cat_name} ข้อที่ 1 // เฉลย 1", 
                 f"คำถามจำลองของ {cat_name} ข้อที่ 2 // เฉลย 2", 
                 f"คำถามจำลองของ {cat_name} ข้อที่ 3 // เฉลย 3"]
        
    random.shuffle(cards)
    st.session_state.cards = cards
    next_round()

def next_round():
    if len(st.session_state.cards) >= 3:
        st.session_state.display_pool = [st.session_state.cards.pop(0) for _ in range(3)]
    else:
        st.write("🎉 เล่นครบทุกคำถามแล้ว! ระบบกำลังรีเซ็ต...")
        load_category(st.session_state.current_category)
    st.session_state.selected_question = "🍭 เลือกการ์ดคำถามด้านล่างได้เลย!"
    st.session_state.active_answer = ""
    st.session_state.reveal = False

# --- ส่วนแสดงผลบนหน้าจอ (UI) ---
st.title("💓Eiei-by.niamGPT")

# แถวปุ่มเลือกหมวดหมู่
cat_cols = st.columns(3)
for idx, cat_name in enumerate(categories.keys()):
    with cat_cols[idx % 3]:
        if st.button(cat_name):
            load_category(cat_name)

st.write(f"📂 **หมวดหมู่ปัจจุบัน:** {st.session_state.current_category} | เหลือในกอง {len(st.session_state.cards)} ข้อ")

# กล่องข้อความคำถามหลัก
st.markdown(f'<div class="big-question">{st.session_state.selected_question}</div>', unsafe_allow_html=True)

# แสดงเฉลย (เฉพาะหมวด Trivia และเมื่อกดดู)
if "Trivia" in st.session_state.current_category and st.session_state.active_answer:
    if st.button("💡 REVEAL TRIVIA ANSWER (เฉลยคำตอบ)"):
        st.session_state.reveal = True
    if st.session_state.reveal:
        st.success(f"⭐ เฉลยคำตอบ: {st.session_state.active_answer}")

# ปุ่มการ์ด 3 ใบให้เลือกกด
card_cols = st.columns(3)
for i in range(3):
    with card_cols[i]:
        if st.button(card_configs[i]["label"], key=f"card_{i}"):
            raw_text = st.session_state.display_pool[i]
            if "//" in raw_text:
                q, a = raw_text.split("//")
            else:
                q, a = raw_text, "ไม่มีเฉลยจ้า"
            st.session_state.selected_question = q
            st.session_state.active_answer = a
            st.rerun()

st.markdown("---")
if st.button("NEXT ROUND ➔", type="primary"):
    next_round()
    st.rerun()