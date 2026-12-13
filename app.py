import streamlit as st
from datetime import datetime
import time

# ตั้งค่าหน้าเว็บแอป
st.set_page_config(
    page_title="สุขกายใจ (SukGaiJai) - แอปดูแลสุขภาวะผู้สูงอายุ",
    page_icon="💙",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CSS อัปเกรด UI แบบสมบูรณ์: ไล่สีปุ่มสวยสดใส ตัวอักษรคมชัด 100%
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@400;500;600;700&display=swap');

    /* บังคับพื้นหลังสว่างสบายตา */
    .stApp {
        background-color: #EEF2F6 !important;
        font-family: 'Prompt', sans-serif !important;
    }
    html, body, [class*="css"] {
        font-family: 'Prompt', sans-serif !important;
    }

    /* กรอบหน้าจอมือถือตรงกลาง */
    .block-container {
        max-width: 480px !important;
        background-color: #FFFFFF !important;
        padding: 1.5rem 1.3rem 2.5rem 1.3rem !important;
        margin-top: 1rem !important;
        margin-bottom: 2rem !important;
        border-radius: 32px !important;
        box-shadow: 0 12px 35px rgba(15, 23, 42, 0.08) !important;
        border: 1px solid #E2E8F0 !important;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* ส่วนหัวแอปด้านบน (บังคับตัวหนังสือสีขาว 100%) */
    .app-header {
        background: linear-gradient(135deg, #1E40AF 0%, #2563EB 100%) !important;
        padding: 20px 20px !important;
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
        line-height: 1.3 !important;
    }
    .app-header-sub {
        color: #DBEAFE !important;
        font-size: 15px !important;
        margin: 4px 0 0 0 !important;
    }

    /* การ์ดทักทายผู้ใช้ */
    .welcome-card {
        background: linear-gradient(135deg, #F0F9FF 0%, #ECFDF5 100%) !important;
        border: 2px solid #BAE6FD !important;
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
        color: #475569 !important;
        font-size: 17px !important;
        margin: 6px 0 0 0 !important;
    }

    /* ตกแต่งปุ่มกดพื้นฐานทั้งหมดให้เป็นทรงการ์ดโค้งมน */
    div[data-testid="stButton"] > button {
        width: 100% !important;
        border-radius: 22px !important;
        padding: 18px 20px !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08) !important;
        transition: transform 0.12s ease, box-shadow 0.12s ease !important;
        min-height: 74px !important;
        white-space: pre-line !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    div[data-testid="stButton"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.14) !important;
    }
    div[data-testid="stButton"] > button p {
        font-size: 18px !important;
        font-weight: 600 !important;
        line-height: 1.45 !important;
        margin: 0 !important;
    }

    /* =======================================================
       แยกสีปุ่มแต่ละเมนูตามลำดับบนหน้าจอ (สวยสดใสเหมือน Base44)
       ======================================================= */
    
    /* ปุ่มที่ 1: ปุ่มแก้ไขข้อมูล (สีเทาอ่อน ตัวอักษรเข้ม) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(3) button {
        background: #F1F5F9 !important;
        border: 1.5px solid #CBD5E1 !important;
        min-height: 50px !important;
        padding: 10px 16px !important;
        justify-content: center !important;
        text-align: center !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(3) button p {
        color: #334155 !important;
        font-size: 16px !important;
    }

    /* ปุ่มที่ 2: เริ่มออกกำลังกาย (สีเขียวมรกต ตัวอักษรขาว) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(4) button {
        background: linear-gradient(135deg, #059669, #10B981) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(4) button p {
        color: #FFFFFF !important;
    }

    /* ปุ่มที่ 3: ตารางยา / เตือนกินยา (สีชมพูบานเย็น ตัวอักษรขาว) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(5) button {
        background: linear-gradient(135deg, #DB2777, #EC4899) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(5) button p {
        color: #FFFFFF !important;
    }

    /* ปุ่มที่ 4: ประวัติ & สะสมดาว (สีส้มสด ตัวอักษรขาว) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(6) button {
        background: linear-gradient(135deg, #EA580C, #F97316) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(6) button p {
        color: #FFFFFF !important;
    }

    /* ปุ่มที่ 5: บันทึกสุขภาพรายวัน (สีเหลืองทอง ตัวอักษรดำเข้มอ่านง่าย) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(7) button {
        background: linear-gradient(135deg, #FBBF24, #F59E0B) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(7) button p {
        color: #1E293B !important;
    }

    /* ปุ่มที่ 6: ตั้งค่าการแจ้งเตือน (สีฟ้าสดใส ตัวอักษรขาว) */
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(8) button {
        background: linear-gradient(135deg, #0284C7, #0EA5E9) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):nth-of-type(8) button p {
        color: #FFFFFF !important;
    }

    /* ปุ่มสุดท้ายเสมอ: ปุ่มฉุกเฉิน SOS หรือปุ่มย้อนกลับ */
    div[data-testid="stVerticalBlock"] > div:has(button):last-of-type button {
        background: linear-gradient(135deg, #DC2626, #EF4444) !important;
        justify-content: center !important;
        text-align: center !important;
        margin-top: 10px !important;
        box-shadow: 0 6px 18px rgba(220, 38, 38, 0.35) !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(button):last-of-type button p {
        color: #FFFFFF !important;
        font-size: 21px !important;
        font-weight: 700 !important;
    }

    /* กล่อง SOS */
    .sos-box {
        background-color: #FEF2F2 !important;
        border: 3px solid #EF4444 !important;
        padding: 20px !important;
        border-radius: 22px !important;
        margin-bottom: 16px !important;
    }
    .sos-box p, .sos-box h2 {
        color: #1E293B !important;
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

# แถบหัวข้อหลักด้านบน
st.markdown("""
<div class="app-header">
    <div class="app-header-title">💙 สุขกายใจ (SukGaiJai)</div>
    <div class="app-header-sub">เว็บแอปพลิเคชันดูแลสุขภาวะผู้สูงอายุ</div>
</div>
""", unsafe_allow_html=True)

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

    if st.button("⚙️ แก้ไขชื่อ / อายุ / เบอร์ฉุกเฉิน", use_container_width=True):
        st.session_state.page = "setup"
        st.rerun()

    if st.button("🏃 เริ่มออกกำลังกาย / ยืดเส้น\nกายบริหารบนเก้าอี้ ปลอดภัย ไม่ล้ม", use_container_width=True):
        st.session_state.page = "workout"
        st.rerun()

    pending_meds = sum(1 for m in st.session_state.meds if not m["taken"])
    med_sub = f"รอรับประทาน {pending_meds} รายการ" if pending_meds > 0 else "รับประทานครบแล้ววันนี้ ✓"
    if st.button(f"💊 ตารางยา / เตือนกินยา\n{med_sub}", use_container_width=True):
        st.session_state.page = "meds"
        st.rerun()

    if st.button(f"📅 ประวัติ & สะสมดาว\nเดือนนี้สำเร็จแล้ว: {len(st.session_state.completed_dates)} วัน ⭐", use_container_width=True):
        st.session_state.page = "history"
        st.rerun()

    if st.button("🩺 บันทึกสุขภาพรายวัน\nความดันโลหิต, น้ำตาล & น้ำหนักตัว", use_container_width=True):
        st.session_state.page = "health"
        st.rerun()

    rem = st.session_state.reminder
    if st.button(f"⏰ ตั้งค่าการแจ้งเตือน\nเตือนขยับร่างกาย (เวลา {rem['hour']:02d}:{rem['minute']:02d} น.)", use_container_width=True):
        st.session_state.page = "reminder"
        st.rerun()

    st.markdown("<p style='text-align:center; color:#64748B; font-size:15px; margin-top:10px;'>ออกกำลังกายวันละนิด สุขภาพดีขึ้นทุกวัน 💙</p>", unsafe_allow_html=True)

# ==========================================
# หน้า 0: ตั้งค่าข้อมูลผู้ใช้งาน
# ==========================================
elif st.session_state.page == "setup":
    st.markdown("<h3 style='color:#1E293B;'>📝 ตั้งค่าข้อมูลผู้ใช้งาน</h3>", unsafe_allow_html=True)
    nick = st.text_input("1. ชื่อเล่นของคุณ:", value=st.session_state.profile["nickname"])
    
    st.markdown("<b style='color:#1E293B;'>2. อายุของคุณ (ปี):</b>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c1:
        if st.button("➖", use_container_width=True):
            st.session_state.profile["age"] = max(1, st.session_state.profile["age"] - 1)
            st.rerun()
    with c2:
        st.markdown(f"<h2 style='text-align:center; color:#1D4ED8; margin:8px 0;'>{st.session_state.profile['age']} ปี</h2>", unsafe_allow_html=True)
    with c3:
        if st.button("➕", use_container_width=True):
            st.session_state.profile["age"] += 1
            st.rerun()

    em_name = st.text_input("3. ชื่อญาติ / ผู้ติดต่อฉุกเฉิน:", value=st.session_state.profile["em_name"])
    em_phone = st.text_input("4. เบอร์โทรศัพท์ฉุกเฉิน:", value=st.session_state.profile["em_phone"])

    if st.button("✅ บันทึกและกลับหน้าหลัก", use_container_width=True):
        if nick.strip() and em_phone.strip():
            st.session_state.profile["nickname"] = nick.strip()
            st.session_state.profile["em_name"] = em_name.strip() or "ญาติผู้ดูแล"
            st.session_state.profile["em_phone"] = em_phone.strip()
            st.session_state.page = "home"
            st.rerun()
        else:
            st.warning("กรุณากรอกชื่อเล่นและเบอร์โทรฉุกเฉินให้ครบครับ")

# ==========================================
# หน้า 2: ออกกำลังกายและนับจังหวะ
# ==========================================
elif st.session_state.page == "workout":
    st.markdown("<h3 style='color:#059669;'>🏃 กายบริหารบนเก้าอี้</h3>", unsafe_allow_html=True)
    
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

    st.info(f"**วิธีทำ:** {guides[exercise]}")

    if st.button("▶️ เริ่มนับจังหวะอัตโนมัติ (1 - 10)", use_container_width=True):
        progress_bar = st.progress(0)
        status_text = st.empty()
        for i in range(1, 11):
            status_text.markdown(f"<h1 style='text-align:center; color:#059669; font-size:36px;'>จังหวะที่ : {i} / 10</h1>", unsafe_allow_html=True)
            progress_bar.progress(i * 10)
            time.sleep(1.2)
        st.balloons()
        st.success(f"🎉 ครบ 10 ครั้งแล้ว เยี่ยมมากครับคุณ{st.session_state.profile['nickname']}!")

    if st.button("✅ ออกกำลังกายเสร็จแล้ว (Complete)", use_container_width=True):
        today = datetime.now().day
        if today not in st.session_state.completed_dates:
            st.session_state.completed_dates.append(today)
            st.session_state.completed_dates.sort()
        st.success("บันทึกความสำเร็จลงปฏิทินเรียบร้อย!")
        time.sleep(1)
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 3: ตารางยา / เตือนกินยา
# ==========================================
elif st.session_state.page == "meds":
    st.markdown("<h3 style='color:#DB2777;'>💊 ตารางยา / เตือนกินยา</h3>", unsafe_allow_html=True)
    
    with st.form("add_med_form", clear_on_submit=True):
        new_med = st.text_input("เพิ่มรายการยาใหม่:")
        med_time = st.text_input("เวลาทานยา:", value="12:30 น.")
        if st.form_submit_button("➕ เพิ่มรายการยา", use_container_width=True):
            if new_med.strip():
                st.session_state.meds.append({"name": new_med.strip(), "time": med_time, "taken": False})
                st.rerun()

    for idx, med in enumerate(st.session_state.meds):
        checked = st.checkbox(f"**{med['name']}** ({med['time']})", value=med["taken"], key=f"med_{idx}")
        st.session_state.meds[idx]["taken"] = checked

    if st.button("⬅ กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 4: ประวัติ & ปฏิทินสะสมดาว
# ==========================================
elif st.session_state.page == "history":
    st.markdown("<h3 style='color:#EA580C;'>📅 ประวัติ & ปฏิทินความสำเร็จ</h3>", unsafe_allow_html=True)
    
    cols = st.columns(7)
    for d in range(1, 32):
        col = cols[(d - 1) % 7]
        if d in st.session_state.completed_dates:
            col.markdown(f"<div style='text-align:center; padding:8px 2px; background:#10B981; color:white; font-weight:bold; border-radius:10px; margin-bottom:6px;'>{d}✓</div>", unsafe_allow_html=True)
        else:
            col.markdown(f"<div style='text-align:center; padding:8px 2px; background:#F1F5F9; color:#334155; border-radius:10px; margin-bottom:6px;'>{d}</div>", unsafe_allow_html=True)

    stars = "⭐" * min(5, len(st.session_state.completed_dates))
    st.success(f"🏆 เดือนนี้สำเร็จแล้ว **{len(st.session_state.completed_dates)} วัน** ({stars})")
    
    latest = st.session_state.health_logs[0]
    st.info(f"🩺 **ค่าสุขภาพล่าสุด:** ความดัน {latest['sys']}/{latest['dia']} | น้ำตาล {latest['sugar']} | น้ำหนัก {latest['weight']} กก.")

    if st.button("⬅ กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 5: บันทึกสุขภาพรายวัน
# ==========================================
elif st.session_state.page == "health":
    st.markdown("<h3 style='color:#D97706;'>🩺 บันทึกสุขภาพรายวัน</h3>", unsafe_allow_html=True)
    
    sys_val = st.number_input("ความดันโลหิต - ตัวบน (mmHg):", min_value=70, max_value=250, value=120, step=5)
    dia_val = st.number_input("ความดันโลหิต - ตัวล่าง (mmHg):", min_value=40, max_value=150, value=80, step=5)
    sugar_val = st.number_input("ระดับน้ำตาลในเลือด (mg/dL):", min_value=50, max_value=400, value=105, step=5)
    weight_val = st.number_input("น้ำหนักตัว (kg):", min_value=30.0, max_value=150.0, value=65.0, step=0.5)

    if st.button("💾 บันทึกและประเมินผลสุขภาพ", use_container_width=True):
        if sys_val >= 140 or dia_val >= 90 or sugar_val >= 126:
            status = "⚠️ ค่าค่อนข้างสูง ควรนั่งพักและปรึกษาแพทย์"
            st.warning(status)
        else:
            status = "✅ เกณฑ์ปกติ สุขภาพแข็งแรงดีครับ"
            st.success(status)
        
        now_str = datetime.now().strftime("วันนี้ %H:%M")
        st.session_state.health_logs.insert(0, {
            "time": now_str, "sys": sys_val, "dia": dia_val, "sugar": sugar_val, "weight": weight_val, "status": status
        })

    if st.button("⬅ กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 6: ตั้งค่าการแจ้งเตือน
# ==========================================
elif st.session_state.page == "reminder":
    st.markdown("<h3 style='color:#0284C7;'>⏰ ตั้งเวลาเตือนขยับร่างกาย</h3>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        h = st.number_input("ชั่วโมง (0-23):", min_value=0, max_value=23, value=st.session_state.reminder["hour"], step=1)
    with c2:
        m = st.number_input("นาที (0-59):", min_value=0, max_value=59, value=st.session_state.reminder["minute"], step=5)

    if st.button("🔔 ทดสอบการแจ้งเตือน", use_container_width=True):
        st.info(f"🔔 **แจ้งเตือน:** สวัสดีครับคุณ{st.session_state.profile['nickname']} ได้เวลา {h:02d}:{m:02d} น. แล้ว มายืดเส้นยืดสายบนเก้าอี้กันนะครับ")

    if st.button("💾 บันทึกการตั้งค่าเวลา", use_container_width=True):
        st.session_state.reminder["hour"] = h
        st.session_state.reminder["minute"] = m
        st.success(f"บันทึกเวลา {h:02d}:{m:02d} น. เรียบร้อยครับ")
        time.sleep(1)
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 7: หน้ายืนยันฉุกเฉิน SOS
# ==========================================
elif st.session_state.page == "sos":
    p = st.session_state.profile
    st.markdown(f"""
    <div class="sos-box">
        <h2 style="color:#DC2626 !important; margin-top:0; text-align:center;">⚠️ ยืนยันการแจ้งเหตุฉุกเฉิน</h2>
        <p style="font-size:18px;"><b>ผู้ขอความช่วยเหลือ:</b> คุณ{p['nickname']} (อายุ {p['age']} ปี)</p>
        <p style="font-size:18px;"><b>ผู้ติดต่อฉุกเฉิน:</b> {p['em_name']}</p>
        <p style="font-size:20px; color:#DC2626 !important;"><b>เบอร์โทร:</b> {p['em_phone']} | <b>สายด่วน:</b> 1669</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("📞 ยืนยัน! โทรออกและส่งพิกัด GPS ทันที", use_container_width=True):
        st.error(f"🚨 กำลังโทรหา {p['em_name']} ({p['em_phone']}) และส่งพิกัด GPS ของคุณ{p['nickname']} แล้วครับ!")

    if st.button("❌ ยกเลิก / กลับหน้าหลัก", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# ปุ่มฉุกเฉิน SOS สีแดงเด่นชัดด้านล่างสุดทุกหน้า
# ==========================================
if st.session_state.page == "home":
    if st.button("🚨 ฉุกเฉิน / SOS", use_container_width=True):
        st.session_state.page = "sos"
        st.rerun()
