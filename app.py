import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
import time
import asyncio
import edge_tts
import base64

# ตั้งค่าหน้าเว็บแอป
st.set_page_config(
    page_title="สุขกายใจ (SukGaiJai) - แอปดูแลสุขภาวะผู้สูงอายุ",
    page_icon="💙",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# ฟังก์ชันสร้างเสียงพูด AI ภาษาไทยที่เป็นธรรมชาติ (เสียงคุณเปรมวดี)
# ==========================================
async def _generate_voice(text, voice="th-TH-PremwadeeNeural", rate="-8%"):
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    audio_bytes = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return audio_bytes

@st.cache_data(show_spinner=False)
def get_thai_audio_base64(text):
    try:
        audio_data = asyncio.run(_generate_voice(text))
        return base64.b64encode(audio_data).decode()
    except Exception:
        return None

def speak_thai(text):
    clean_text = text.replace('"', '').replace("'", "").replace("\n", " ")
    b64 = get_thai_audio_base64(clean_text)
    if b64:
        # เล่นเสียง AI Neural แบบซ่อนตัวเล่น (Autoplay)
        components.html(
            f"""
            <audio autoplay>
                <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
            """,
            height=0,
            width=0,
        )
    else:
        # ระบบสำรอง: ใช้เสียงของเบราว์เซอร์หากเน็ตช้า
        components.html(
            f"""
            <script>
                if ('speechSynthesis' in window) {{
                    window.speechSynthesis.cancel();
                    const msg = new SpeechSynthesisUtterance("{clean_text}");
                    msg.lang = 'th-TH';
                    msg.rate = 0.9;
                    window.speechSynthesis.speak(msg);
                }}
            </script>
            """,
            height=0,
            width=0,
        )

# ==========================================
# CSS สำหรับผู้สูงอายุ: ธีมสว่าง 100% คมชัดทุกกล่อง
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@500;600;700&family=Sarabun:wght@400;600;700&display=swap');

    :root {
        color-scheme: light !important;
    }

    .stApp {
        background-color: #E2E8F0 !important;
        font-family: 'Sarabun', sans-serif !important;
    }

    .block-container {
        max-width: 500px !important;
        background-color: #FFFFFF !important;
        padding: 1.5rem 1.4rem 2.5rem 1.4rem !important;
        margin-top: 1rem !important;
        margin-bottom: 2rem !important;
        border-radius: 30px !important;
        box-shadow: 0 12px 35px rgba(15, 23, 42, 0.1) !important;
        border: 1px solid #CBD5E1 !important;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    h1, h2, h3, .app-header-title, .welcome-title {
        font-family: 'Prompt', sans-serif !important;
    }
    p, span, label, div, input, button {
        font-family: 'Sarabun', sans-serif !important;
    }

    /* หัวข้อของ Input / Radio / Checkbox สีดำเข้มตัวใหญ่ */
    label[data-testid="stWidgetLabel"] p,
    div[data-testid="stRadio"] label p,
    div[data-testid="stCheckbox"] label p,
    .stMarkdown p {
        color: #0F172A !important;
        font-size: 19px !important;
        font-weight: 700 !important;
        line-height: 1.5 !important;
    }

    /* ช่องกรอกข้อความสีขาวขอบเทาเข้ม ตัวหนังสือสีดำสนิท */
    div[data-baseweb="input"], div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 2px solid #64748B !important;
        border-radius: 16px !important;
    }
    div[data-baseweb="input"] input {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        font-size: 20px !important;
        font-weight: 700 !important;
        padding: 12px 14px !important;
    }

    /* ช่องตัวเลข +/- สีขาวตัวใหญ่ */
    div[data-testid="stNumberInput"] > div {
        background-color: #FFFFFF !important;
        border: 2px solid #64748B !important;
        border-radius: 16px !important;
    }
    div[data-testid="stNumberInput"] input {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        font-size: 24px !important;
        font-weight: 700 !important;
    }
    div[data-testid="stNumberInput"] button {
        background-color: #E2E8F0 !important;
        color: #0F172A !important;
        width: 48px !important;
    }

    /* Radio & Checkbox เป็นกล่องอ่านง่าย */
    div[data-testid="stRadio"] > div[role="radiogroup"] > label,
    div[data-testid="stCheckbox"] > label {
        background-color: #F8FAFC !important;
        border: 2px solid #CBD5E1 !important;
        padding: 14px 16px !important;
        border-radius: 16px !important;
        margin-bottom: 8px !important;
    }

    /* ล้างสีดำด้านในกล่องแจ้งเตือน st.info / st.success / st.warning ทั้งหมด */
    div[data-testid="stAlert"],
    div[data-testid="stAlert"] > div {
        background-color: #EFF6FF !important;
        color: #1E3A8A !important;
        border-radius: 18px !important;
    }
    div[data-testid="stAlert"] {
        border: 2px solid #3B82F6 !important;
        padding: 14px !important;
    }
    div[data-testid="stAlert"] p {
        color: #1E3A8A !important;
        font-size: 18px !important;
        font-weight: 700 !important;
    }

    /* ส่วนหัวแอปด้านบน */
    .app-header {
        background: linear-gradient(135deg, #1E40AF 0%, #2563EB 100%) !important;
        padding: 20px !important;
        border-radius: 24px !important;
        text-align: center !important;
        margin-bottom: 16px !important;
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25) !important;
    }
    .app-header-title {
        color: #FFFFFF !important;
        font-size: 28px !important;
        font-weight: 700 !important;
        margin: 0 !important;
    }
    .app-header-sub {
        color: #DBEAFE !important;
        font-size: 16px !important;
        margin: 4px 0 0 0 !important;
    }

    /* การ์ดทักทายผู้ใช้ */
    .welcome-card {
        background: linear-gradient(135deg, #F0F9FF 0%, #ECFDF5 100%) !important;
        border: 2px solid #93C5FD !important;
        padding: 18px 20px !important;
        border-radius: 22px !important;
        margin-bottom: 12px !important;
    }
    .welcome-title {
        color: #0F172A !important;
        font-size: 24px !important;
        font-weight: 700 !important;
        margin: 0 !important;
    }
    .welcome-sub {
        color: #334155 !important;
        font-size: 18px !important;
        font-weight: 600 !important;
        margin: 6px 0 0 0 !important;
    }

    /* โครงสร้างพื้นฐานของปุ่มทั้งหมด */
    div[data-testid="stButton"] > button,
    div[data-testid="stFormSubmitButton"] > button {
        width: 100% !important;
        border-radius: 22px !important;
        padding: 16px 18px !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1) !important;
        min-height: 72px !important;
        white-space: pre-line !important;
    }
    div[data-testid="stButton"] > button p,
    div[data-testid="stFormSubmitButton"] > button p {
        font-family: 'Prompt', sans-serif !important;
        font-size: 19px !important;
        font-weight: 600 !important;
        line-height: 1.45 !important;
        margin: 0 !important;
    }

    button[kind="primary"] {
        background: linear-gradient(135deg, #059669, #10B981) !important;
    }
    button[kind="primary"] p {
        color: #FFFFFF !important;
    }
    button[kind="secondary"] {
        background: #475569 !important;
    }
    button[kind="secondary"] p {
        color: #FFFFFF !important;
    }

    /* =================================================================
       สีปุ่มเฉพาะจุด
       ================================================================= */
    /* ปุ่มอ่านให้ฟัง (สีเขียวมิ้นต์อ่อน ตัวหนังสือเขียวเข้ม) */
    .st-key-btn_speak button {
        background: #ECFDF5 !important;
        border: 2px solid #10B981 !important;
        min-height: 54px !important;
        padding: 10px 16px !important;
    }
    .st-key-btn_speak button p {
        color: #065F46 !important;
        font-size: 18px !important;
    }

    /* ปุ่มแก้ไขข้อมูล */
    .st-key-btn_edit button {
        background: #F1F5F9 !important;
        border: 2px solid #CBD5E1 !important;
        min-height: 52px !important;
        padding: 10px 16px !important;
    }
    .st-key-btn_edit button p {
        color: #0F172A !important;
        font-size: 17px !important;
    }

    /* ปุ่ม 1: เริ่มออกกำลังกาย (สีเขียวมรกต) */
    .st-key-btn_workout button {
        background: linear-gradient(135deg, #059669, #10B981) !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    .st-key-btn_workout button p { color: #FFFFFF !important; }

    /* ปุ่ม 2: ตารางยา / เตือนกินยา (สีชมพูบานเย็น) */
    .st-key-btn_meds button {
        background: linear-gradient(135deg, #DB2777, #EC4899) !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    .st-key-btn_meds button p { color: #FFFFFF !important; }

    /* ปุ่ม 3: ประวัติ & สะสมดาว (สีส้มสด) */
    .st-key-btn_history button {
        background: linear-gradient(135deg, #EA580C, #F97316) !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    .st-key-btn_history button p { color: #FFFFFF !important; }

    /* ปุ่ม 4: บันทึกสุขภาพรายวัน (สีเหลืองทอง ตัวหนังสือดำ) */
    .st-key-btn_health button {
        background: linear-gradient(135deg, #FBBF24, #F59E0B) !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    .st-key-btn_health button p { color: #0F172A !important; }

    /* ปุ่ม 5: ตั้งค่าการแจ้งเตือน (สีฟ้าสดใส) */
    .st-key-btn_reminder button {
        background: linear-gradient(135deg, #0284C7, #0EA5E9) !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    .st-key-btn_reminder button p { color: #FFFFFF !important; }

    /* ปุ่ม 6: ฉุกเฉิน / SOS (สีแดงสด) */
    .st-key-btn_sos button, .st-key-btn_sos_confirm button {
        background: linear-gradient(135deg, #DC2626, #EF4444) !important;
        margin-top: 8px !important;
        box-shadow: 0 6px 18px rgba(220, 38, 38, 0.35) !important;
    }
    .st-key-btn_sos button p, .st-key-btn_sos_confirm button p {
        color: #FFFFFF !important;
        font-size: 21px !important;
        font-weight: 700 !important;
    }

    /* ปุ่มลด/เพิ่มอายุในหน้าตั้งค่า */
    .st-key-btn_age_minus button { background: #EF4444 !important; min-height: 58px !important; }
    .st-key-btn_age_minus button p { color: #FFFFFF !important; font-size: 24px !important; }
    .st-key-btn_age_plus button { background: #10B981 !important; min-height: 58px !important; }
    .st-key-btn_age_plus button p { color: #FFFFFF !important; font-size: 24px !important; }

    /* กล่อง SOS */
    .sos-box {
        background-color: #FEF2F2 !important;
        border: 3px solid #DC2626 !important;
        padding: 20px !important;
        border-radius: 22px !important;
        margin-bottom: 16px !important;
    }
    .sos-box p, .sos-box h2 {
        color: #0F172A !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# ระบบเก็บข้อมูลใน Session State
# ==========================================
if "profile" not in st.session_state:
    st.session_state.profile = {
        "nickname": "พ่อสมชาย",
        "age": 65,
        "em_name": "ลูกชาย (สมศักดิ์)",
        "em_phone": "089-123-4567"
    }
if "page" not in st.session_state:
    st.session_state.page = "home"
if "completed_dates" not in st.session_state:
    st.session_state.completed_dates = [3, 5, 8, 12]
if "health_logs" not in st.session_state:
    st.session_state.health_logs = [
        {"time": "เมื่อวาน 08:30", "sys": 120, "dia": 80, "sugar": 105, "weight": 65.0, "status": "✅ เกณฑ์ปกติ สุขภาพแข็งแรงดีครับ"}
    ]
if "meds" not in st.session_state:
    st.session_state.meds = [
        {"name": "ยาลดความดัน (หลังอาหารเช้า)", "time": "08:00 น.", "taken": False},
        {"name": "วิตามินบำรุงกระดูก (หลังอาหารเย็น)", "time": "18:30 น.", "taken": False}
    ]
if "reminder" not in st.session_state:
    st.session_state.reminder = {"hour": 9, "minute": 0}
if "voice_msg" not in st.session_state:
    st.session_state.voice_msg = ""

# สั่งพูดเสียงภาษาไทยหากมีคิวเสียงค้างอยู่
if st.session_state.voice_msg:
    speak_thai(st.session_state.voice_msg)
    st.session_state.voice_msg = ""

# แถบหัวข้อหลักด้านบน
st.markdown("""
<div class="app-header">
    <div class="app-header-title">💙 สุขกายใจ (SukGaiJai)</div>
    <div class="app-header-sub">เว็บแอปพลิเคชันดูแลสุขภาวะผู้สูงอายุ</div>
</div>
""", unsafe_allow_html=True)

# ปุ่มอ่านออกเสียงให้ฟังด้านบนทุกหน้า
voice_guides = {
    "home": f"สวัสดีครับ คุณ{st.session_state.profile['nickname']} เลือกเมนูที่ต้องการได้เลยครับ สีเขียวเริ่มออกกำลังกาย สีชมพูตารางกินยา สีส้มประวัติสะสมดาว สีเหลืองบันทึกสุขภาพ สีฟ้าตั้งเวลาเตือน และสีแดงด้านล่างสุดสำหรับขอความช่วยเหลือฉุกเฉินครับ",
    "setup": "หน้าตั้งค่าข้อมูลผู้ใช้งาน กรอกชื่อเล่น อายุ และเบอร์โทรศัพท์ฉุกเฉิน แล้วกดปุ่มสีเขียวด้านล่างครับ",
    "workout": "หน้ากายบริหารบนเก้าอี้ เลือกท่าที่ต้องการฝึก แล้วกดปุ่มสีเขียวเพื่อเริ่มนับจังหวะ 1 ถึง 10 ครับ",
    "meds": "หน้าตารางยาและเตือนกินยา กดติ๊กถูกในช่องสี่เหลี่ยมเมื่อรับประทานยาเรียบร้อยแล้วครับ",
    "history": f"หน้าประวัติและความสำเร็จ เดือนนี้คุณ{st.session_state.profile['nickname']} ออกกำลังกายสำเร็จแล้ว {len(st.session_state.completed_dates)} วัน เยี่ยมมากครับ",
    "health": "หน้าบันทึกสุขภาพรายวัน กดปุ่มบวกหรือลบเพื่อใส่ค่าความดัน น้ำตาล และน้ำหนักตัวครับ",
    "reminder": "หน้าตั้งเวลาเตือนขยับร่างกาย ตั้งชั่วโมงและนาทีที่ต้องการ แล้วกดบันทึกครับ",
    "sos": f"หน้ายืนยันแจ้งเหตุฉุกเฉิน กดปุ่มสีแดงเพื่อโทรหา {st.session_state.profile['em_name']} ทันทีครับ"
}

if st.button("🔊 อ่านหน้านี้ให้ฟัง (เสียงภาษาไทย)", key="btn_speak", use_container_width=True):
    speak_thai(voice_guides.get(st.session_state.page, "ยินดีต้อนรับสู่แอปสุขกายใจครับ"))

st.write("")

# ==========================================
# หน้า 1: หน้าหลัก (Dashboard)
# ==========================================
if st.session_state.page == "home":
    p = st.session_state.profile
    st.markdown(f"""
    <div class="welcome-card">
        <div class="welcome-title">สวัสดีครับ คุณ{p['nickname']} 👋</div>
        <div class="welcome-sub">อายุ {p['age']} ปี • วันนี้มาดูแลสุขภาพกันนะครับ</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("⚙️ แก้ไขชื่อ / อายุ / เบอร์ฉุกเฉิน", key="btn_edit", use_container_width=True):
        st.session_state.page = "setup"
        st.rerun()

    if st.button("🏃 เริ่มออกกำลังกาย / ยืดเส้น\nกายบริหารบนเก้าอี้ ปลอดภัย ไม่ล้ม", key="btn_workout", use_container_width=True):
        st.session_state.voice_msg = "เลือกท่ากายบริหารบนเก้าอี้ที่ต้องการฝึกได้เลยครับ"
        st.session_state.page = "workout"
        st.rerun()

    pending_meds = sum(1 for m in st.session_state.meds if not m["taken"])
    med_sub = f"รอรับประทาน {pending_meds} รายการ" if pending_meds > 0 else "รับประทานครบแล้ววันนี้ ✓"
    if st.button(f"💊 ตารางยา / เตือนกินยา\n{med_sub}", key="btn_meds", use_container_width=True):
        st.session_state.voice_msg = "หน้าตารางยาและเตือนกินยาครับ"
        st.session_state.page = "meds"
        st.rerun()

    if st.button(f"📅 ประวัติ & สะสมดาว\nเดือนนี้สำเร็จแล้ว: {len(st.session_state.completed_dates)} วัน ⭐", key="btn_history", use_container_width=True):
        st.session_state.voice_msg = f"เดือนนี้คุณ{p['nickname']} ออกกำลังกายสำเร็จแล้ว {len(st.session_state.completed_dates)} วันครับ"
        st.session_state.page = "history"
        st.rerun()

    if st.button("🩺 บันทึกสุขภาพรายวัน\nความดันโลหิต, น้ำตาล & น้ำหนักตัว", key="btn_health", use_container_width=True):
        st.session_state.voice_msg = "หน้าบันทึกค่าความดันโลหิต น้ำตาล และน้ำหนักตัวครับ"
        st.session_state.page = "health"
        st.rerun()

    rem = st.session_state.reminder
    if st.button(f"⏰ ตั้งค่าการแจ้งเตือน\nเตือนขยับร่างกาย (เวลา {rem['hour']:02d}:{rem['minute']:02d} น.)", key="btn_reminder", use_container_width=True):
        st.session_state.voice_msg = "หน้าตั้งเวลาเตือนขยับร่างกายครับ"
        st.session_state.page = "reminder"
        st.rerun()

    if st.button("🚨 ฉุกเฉิน / SOS", key="btn_sos", use_container_width=True):
        st.session_state.voice_msg = f"หน้ายืนยันการโทรฉุกเฉินหา {p['em_name']} ครับ"
        st.session_state.page = "sos"
        st.rerun()

    st.markdown("<p style='text-align:center; color:#475569; font-size:16px; margin-top:10px;'>ออกกำลังกายวันละนิด สุขภาพดีขึ้นทุกวัน 💙</p>", unsafe_allow_html=True)

# ==========================================
# หน้า 0: ตั้งค่าข้อมูลผู้ใช้งาน
# ==========================================
elif st.session_state.page == "setup":
    st.markdown("<h3 style='color:#0F172A; font-size:24px;'>📝 ตั้งค่าข้อมูลผู้ใช้งาน</h3>", unsafe_allow_html=True)
    nick = st.text_input("1. ชื่อเล่นของคุณ:", value=st.session_state.profile["nickname"])
    
    st.markdown("<p style='color:#0F172A; font-size:19px; font-weight:700; margin-bottom:4px;'>2. อายุของคุณ (ปี):</p>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1.2, 1.6, 1.2])
    with c1:
        if st.button("➖", key="btn_age_minus", use_container_width=True):
            st.session_state.profile["age"] = max(1, st.session_state.profile["age"] - 1)
            st.rerun()
    with c2:
        st.markdown(f"<h2 style='text-align:center; color:#1D4ED8; margin:12px 0; font-size:30px;'>{st.session_state.profile['age']} ปี</h2>", unsafe_allow_html=True)
    with c3:
        if st.button("➕", key="btn_age_plus", use_container_width=True):
            st.session_state.profile["age"] += 1
            st.rerun()

    em_name = st.text_input("3. ชื่อญาติ / ผู้ติดต่อฉุกเฉิน:", value=st.session_state.profile["em_name"])
    em_phone = st.text_input("4. เบอร์โทรศัพท์ฉุกเฉิน:", value=st.session_state.profile["em_phone"])

    st.write("")
    if st.button("✅ บันทึกและกลับหน้าหลัก", type="primary", use_container_width=True):
        if nick.strip() and em_phone.strip():
            st.session_state.profile["nickname"] = nick.strip()
            st.session_state.profile["em_name"] = em_name.strip() or "ญาติผู้ดูแล"
            st.session_state.profile["em_phone"] = em_phone.strip()
            st.session_state.voice_msg = f"บันทึกข้อมูลคุณ{nick.strip()} เรียบร้อยครับ"
            st.session_state.page = "home"
            st.rerun()
        else:
            st.warning("กรุณากรอกชื่อเล่นและเบอร์โทรฉุกเฉินให้ครบครับ")

# ==========================================
# หน้า 2: ออกกำลังกายและนับจังหวะ
# ==========================================
elif st.session_state.page == "workout":
    st.markdown("<h3 style='color:#059669; font-size:24px;'>🏃 กายบริหารบนเก้าอี้</h3>", unsafe_allow_html=True)
    
    exercise = st.radio(
        "เลือกท่าที่ต้องการฝึก:",
        [
            "🪑 ท่าที่ 1: ยกแขนเหนือศีรษะ (ป้องกันข้อไหล่ติด)",
            "🙆 ท่าที่ 2: เอียงคอซ้าย-ขวาช้าๆ (คลายปวดเมื่อยบ่า)",
            "🦵 ท่าที่ 3: นั่งเหยียดขาตรงสลับข้าง (เพิ่มกำลังข้อเข่า)"
        ]
    )

    guides = {
        "🪑 ท่าที่ 1: ยกแขนเหนือศีรษะ (ป้องกันข้อไหล่ติด)": "นั่งหลังตรงชิดพนักพิง ค่อยๆ ยกแขนทั้งสองข้างขึ้นเหนือศีรษะช้าๆ พร้อมหายใจเข้าลึกๆ แล้วเอาลงช้าๆ",
        "🙆 ท่าที่ 2: เอียงคอซ้าย-ขวาช้าๆ (คลายปวดเมื่อยบ่า)": "นั่งตัวตรง ค่อยๆ เอียงศีรษะไปทางซ้ายค้างไว้ 3 วินาที แล้วสลับไปทางขวาช้าๆ",
        "🦵 ท่าที่ 3: นั่งเหยียดขาตรงสลับข้าง (เพิ่มกำลังข้อเข่า)": "นั่งจับขอบเก้าอี้ให้มั่นคง ค่อยๆ เหยียดขาขวาตรงขนานกับพื้น ค้างไว้ 3 วินาที แล้วสลับข้างซ้าย"
    }

    st.info(f"💡 วิธีทำ: {guides[exercise]}")

    if st.button("▶️ เริ่มนับจังหวะอัตโนมัติ (1 - 10)", type="primary", use_container_width=True):
        speak_thai(f"เริ่มนับจังหวะช้าๆ นะครับ {guides[exercise]}")
        time.sleep(2)
        progress_bar = st.progress(0)
        status_text = st.empty()
        for i in range(1, 11):
            status_text.markdown(f"<h1 style='text-align:center; color:#059669; font-size:38px;'>จังหวะที่ : {i} / 10</h1>", unsafe_allow_html=True)
            progress_bar.progress(i * 10)
            speak_thai(str(i))
            time.sleep(1.5)
        st.balloons()
        speak_thai(f"ครบ 10 ครั้งแล้ว เยี่ยมมากครับคุณ{st.session_state.profile['nickname']}")
        st.success(f"🎉 ครบ 10 ครั้งแล้ว เยี่ยมมากครับคุณ{st.session_state.profile['nickname']}!")

    if st.button("✅ ออกกำลังกายเสร็จแล้ว (บันทึกผล)", type="primary", use_container_width=True):
        today = datetime.now().day
        if today not in st.session_state.completed_dates:
            st.session_state.completed_dates.append(today)
            st.session_state.completed_dates.sort()
        st.session_state.voice_msg = f"บันทึกการออกกำลังกายเรียบร้อยแล้ว เก่งมากครับคุณ{st.session_state.profile['nickname']}"
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 3: ตารางยา / เตือนกินยา
# ==========================================
elif st.session_state.page == "meds":
    st.markdown("<h3 style='color:#DB2777; font-size:24px;'>💊 ตารางยา / เตือนกินยา</h3>", unsafe_allow_html=True)
    
    with st.form("add_med_form", clear_on_submit=True):
        new_med = st.text_input("เพิ่มรายการยาใหม่ (พิมพ์ชื่อยา):")
        med_time = st.text_input("เวลาทานยา:", value="12:30 น.")
        if st.form_submit_button("➕ เพิ่มรายการยา", type="primary", use_container_width=True):
            if new_med.strip():
                st.session_state.meds.append({"name": new_med.strip(), "time": med_time, "taken": False})
                st.session_state.voice_msg = f"เพิ่มรายการ {new_med.strip()} เรียบร้อยครับ"
                st.rerun()

    st.markdown("<p style='color:#0F172A; font-size:19px; font-weight:700; margin-top:10px;'>รายการยาของคุณ (กดติ๊กถูกเมื่อทานแล้ว):</p>", unsafe_allow_html=True)
    for idx, med in enumerate(st.session_state.meds):
        checked = st.checkbox(f"{med['name']} ({med['time']})", value=med["taken"], key=f"med_{idx}")
        st.session_state.meds[idx]["taken"] = checked

    st.write("")
    if st.button("⬅ กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 4: ประวัติ & ปฏิทินสะสมดาว
# ==========================================
elif st.session_state.page == "history":
    st.markdown("<h3 style='color:#EA580C; font-size:24px;'>📅 ประวัติ & ปฏิทินความสำเร็จ</h3>", unsafe_allow_html=True)
    
    cols = st.columns(7)
    for d in range(1, 32):
        col = cols[(d - 1) % 7]
        if d in st.session_state.completed_dates:
            col.markdown(f"<div style='text-align:center; padding:10px 2px; background:#059669; color:#FFFFFF; font-size:17px; font-weight:bold; border-radius:12px; margin-bottom:6px;'>{d}✓</div>", unsafe_allow_html=True)
        else:
            col.markdown(f"<div style='text-align:center; padding:10px 2px; background:#F1F5F9; color:#0F172A; font-size:17px; font-weight:600; border:1px solid #CBD5E1; border-radius:12px; margin-bottom:6px;'>{d}</div>", unsafe_allow_html=True)

    stars = "⭐" * min(5, len(st.session_state.completed_dates))
    st.success(f"🏆 เดือนนี้สำเร็จแล้ว {len(st.session_state.completed_dates)} วัน ({stars})")
    
    latest = st.session_state.health_logs[0]
    st.info(f"🩺 ค่าสุขภาพล่าสุด: ความดัน {latest['sys']}/{latest['dia']} | น้ำตาล {latest['sugar']} | น้ำหนัก {latest['weight']} กก.")

    if st.button("⬅ กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 5: บันทึกสุขภาพรายวัน
# ==========================================
elif st.session_state.page == "health":
    st.markdown("<h3 style='color:#D97706; font-size:24px;'>🩺 บันทึกสุขภาพรายวัน</h3>", unsafe_allow_html=True)
    
    sys_val = st.number_input("1. ความดันโลหิต - ตัวบน (mmHg):", min_value=70, max_value=250, value=120, step=5)
    dia_val = st.number_input("2. ความดันโลหิต - ตัวล่าง (mmHg):", min_value=40, max_value=150, value=80, step=5)
    sugar_val = st.number_input("3. ระดับน้ำตาลในเลือด (mg/dL):", min_value=50, max_value=400, value=105, step=5)
    weight_val = st.number_input("4. น้ำหนักตัว (kg):", min_value=30.0, max_value=150.0, value=65.0, step=0.5)

    st.write("")
    if st.button("💾 บันทึกและประเมินผลสุขภาพ", type="primary", use_container_width=True):
        if sys_val >= 140 or dia_val >= 90 or sugar_val >= 126:
            status = "⚠️ ค่าค่อนข้างสูง ควรนั่งพักและปรึกษาแพทย์"
            st.warning(status)
            speak_thai("ค่าค่อนข้างสูง ควรนั่งพักและปรึกษาแพทย์นะครับ")
        else:
            status = "✅ เกณฑ์ปกติ สุขภาพแข็งแรงดีครับ"
            st.success(status)
            speak_thai("บันทึกเรียบร้อย ค่าสุขภาพอยู่ในเกณฑ์ปกติ แข็งแรงดีครับ")
        
        now_str = datetime.now().strftime("วันนี้ %H:%M")
        st.session_state.health_logs.insert(0, {
            "time": now_str, "sys": sys_val, "dia": dia_val, "sugar": sugar_val, "weight": weight_val, "status": status
        })

    if st.button("⬅ กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 6: ตั้งค่าการแจ้งเตือน
# ==========================================
elif st.session_state.page == "reminder":
    st.markdown("<h3 style='color:#0284C7; font-size:24px;'>⏰ ตั้งเวลาเตือนขยับร่างกาย</h3>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        h = st.number_input("ชั่วโมง (0-23):", min_value=0, max_value=23, value=st.session_state.reminder["hour"], step=1)
    with c2:
        m = st.number_input("นาที (0-59):", min_value=0, max_value=59, value=st.session_state.reminder["minute"], step=5)

    st.write("")
    if st.button("🔔 ทดสอบเสียงและข้อความแจ้งเตือน", type="secondary", use_container_width=True):
        msg = f"สวัสดีครับคุณ{st.session_state.profile['nickname']} ได้เวลา {h:02d} นาฬิกา {m:02d} นาที แล้ว มายืดเส้นยืดสายบนเก้าอี้กันนะครับ"
        speak_thai(msg)
        st.info(f"🔔 แจ้งเตือน: {msg}")

    if st.button("💾 บันทึกการตั้งค่าเวลา", type="primary", use_container_width=True):
        st.session_state.reminder["hour"] = h
        st.session_state.reminder["minute"] = m
        st.session_state.voice_msg = f"บันทึกเวลาแจ้งเตือน {h:02d} นาฬิกา {m:02d} นาที เรียบร้อยครับ"
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 7: หน้ายืนยันฉุกเฉิน SOS
# ==========================================
elif st.session_state.page == "sos":
    p = st.session_state.profile
    st.markdown(f"""
    <div class="sos-box">
        <h2 style="color:#DC2626 !important; margin-top:0; text-align:center; font-size:24px;">⚠️ ยืนยันการแจ้งเหตุฉุกเฉิน</h2>
        <p style="font-size:20px; color:#0F172A !important;"><b>ผู้ขอความช่วยเหลือ:</b> คุณ{p['nickname']} (อายุ {p['age']} ปี)</p>
        <p style="font-size:20px; color:#0F172A !important;"><b>ผู้ติดต่อฉุกเฉิน:</b> {p['em_name']}</p>
        <p style="font-size:22px; color:#DC2626 !important;"><b>เบอร์โทร:</b> {p['em_phone']} | <b>สายด่วน:</b> 1669</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("📞 ยืนยัน! โทรออกและส่งพิกัด GPS ทันที", key="btn_sos_confirm", use_container_width=True):
        speak_thai(f"กำลังโทรหา {p['em_name']} และส่งพิกัดตำแหน่งของคุณ{p['nickname']} แล้วครับ")
        st.error(f"🚨 กำลังโทรหา {p['em_name']} ({p['em_phone']}) และส่งพิกัด GPS ของคุณ{p['nickname']} แล้วครับ!")

    if st.button("❌ ยกเลิก / กลับหน้าหลัก", type="secondary", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()
