import streamlit as st
from datetime import datetime
import time

# ตั้งค่าหน้าเว็บแอป (โหมดมือถือ / อ่านง่าย)
st.set_page_config(
    page_title="สุขกายใจ (SukGaiJai) - แอปดูแลสุขภาวะผู้สูงอายุ",
    page_icon="💙",
    layout="centered"
)

# ตกแต่ง CSS ให้ปุ่มใหญ่ ฟอนต์ใหญ่ อ่านง่ายสำหรับผู้สูงอายุ
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@400;600;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Prompt', sans-serif;
    }
    .stButton > button {
        width: 100%;
        border-radius: 16px;
        font-size: 20px !important;
        font-weight: 700 !important;
        padding: 16px 20px !important;
        margin-bottom: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.08);
    }
    .header-box {
        background: linear-gradient(135deg, #1565C0, #1E88E5);
        color: white;
        padding: 20px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 20px;
    }
    .welcome-card {
        background-color: #E3F2FD;
        border: 2px solid #90CAF9;
        padding: 18px;
        border-radius: 18px;
        margin-bottom: 18px;
    }
    .sos-box {
        background-color: #FFEBEE;
        border: 3px solid #D32F2F;
        padding: 18px;
        border-radius: 18px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# ระบบเก็บข้อมูลผู้ใช้ใน Session State
# ==========================================
if "setup_done" not in st.session_state:
    st.session_state.setup_done = False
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
<div class="header-box">
    <h1 style="margin:0; font-size: 32px;">💙 สุขกายใจ (SukGaiJai)</h1>
    <p style="margin:4px 0 0 0; font-size: 16px;">เว็บแอปพลิเคชันดูแลสุขภาวะผู้สูงอายุ</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# หน้า 0: ตั้งค่าข้อมูลผู้ใช้งานเริ่มต้น
# ==========================================
if not st.session_state.setup_done or st.session_state.page == "setup":
    st.subheader("📝 ตั้งค่าข้อมูลผู้ใช้งานเริ่มต้น")
    st.write("กรอกข้อมูลสั้นๆ เพื่อให้แอปดูแลคุณได้ดียิ่งขึ้นครับ")

    nick = st.text_input("1. ชื่อเล่นของคุณ (เช่น พ่อสมชาย, แม่ศรี):", value=st.session_state.profile["nickname"])
    
    st.write("**2. อายุของคุณ (ปี):**")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("➖ ลด"):
            st.session_state.profile["age"] = max(1, st.session_state.profile["age"] - 1)
            st.rerun()
    with col2:
        st.markdown(f"<h2 style='text-align:center; color:#1565C0;'>{st.session_state.profile['age']} ปี</h2>", unsafe_allow_html=True)
    with col3:
        if st.button("➕ เพิ่ม"):
            st.session_state.profile["age"] += 1
            st.rerun()

    em_name = st.text_input("3. ชื่อญาติ / ผู้ติดต่อฉุกเฉิน:", value=st.session_state.profile["em_name"])
    em_phone = st.text_input("4. เบอร์โทรศัพท์ฉุกเฉิน:", value=st.session_state.profile["em_phone"])

    if st.button("✅ บันทึกและเข้าสู่หน้าหลัก", type="primary"):
        if nick.strip() and em_phone.strip():
            st.session_state.profile["nickname"] = nick.strip()
            st.session_state.profile["em_name"] = em_name.strip() or "ญาติผู้ดูแล"
            st.session_state.profile["em_phone"] = em_phone.strip()
            st.session_state.setup_done = True
            st.session_state.page = "home"
            st.rerun()
        else:
            st.warning("กรุณากรอกชื่อเล่นและเบอร์โทรฉุกเฉินให้ครบถ้วนครับ")

# ==========================================
# หน้า 1: หน้าหลัก (Dashboard)
# ==========================================
elif st.session_state.page == "home":
    p = st.session_state.profile
    st.markdown(f"""
    <div class="welcome-card">
        <h2 style="margin:0; color:#0D47A1;">สวัสดีครับ คุณ{p['nickname']} 👋</h2>
        <p style="margin:5px 0 0 0; font-size:18px; color:#333;">อายุ {p['age']} ปี • วันนี้มาดูแลสุขภาพกันนะครับ</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("⚙️ แก้ไขชื่อ / เบอร์ฉุกเฉิน"):
        st.session_state.page = "setup"
        st.rerun()

    st.divider()

    if st.button("🏃 เริ่มออกกำลังกาย / ยืดเส้น (กายบริหารบนเก้าอี้)", type="primary"):
        st.session_state.page = "workout"
        st.rerun()

    pending_meds = sum(1 for m in st.session_state.meds if not m["taken"])
    if st.button(f"💊 ตารางยา / เตือนกินยา (รอรับประทาน {pending_meds} รายการ)"):
        st.session_state.page = "meds"
        st.rerun()

    if st.button(f"📅 ประวัติ & ปฏิทินสะสมดาว (สำเร็จแล้ว {len(st.session_state.completed_dates)} วัน ⭐)"):
        st.session_state.page = "history"
        st.rerun()

    if st.button("🩺 บันทึกสุขภาพรายวัน (ความดัน, น้ำตาล & น้ำหนักตัว)"):
        st.session_state.page = "health"
        st.rerun()

    rem = st.session_state.reminder
    if st.button(f"⏰ ตั้งค่าการแจ้งเตือน (เวลา {rem['hour']:02d}:{rem['minute']:02d} น.)"):
        st.session_state.page = "reminder"
        st.rerun()

# ==========================================
# หน้า 2: ออกกำลังกายและนับจังหวะ
# ==========================================
elif st.session_state.page == "workout":
    st.subheader("🏃 เลือกท่ากายบริหารบนเก้าอี้")
    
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

    if st.button("▶️ เริ่มนับจังหวะอัตโนมัติ (1 - 10)", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        for i in range(1, 11):
            status_text.markdown(f"<h1 style='text-align:center; color:#2E7D32;'>นับจังหวะที่ : {i} / 10</h1>", unsafe_allow_html=True)
            progress_bar.progress(i * 10)
            time.sleep(1.2)
        st.balloons()
        st.success(f"🎉 ครบ 10 ครั้งแล้ว เยี่ยมมากครับคุณ{st.session_state.profile['nickname']}!")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("✅ ออกกำลังกายเสร็จแล้ว"):
            today = datetime.now().day
            if today not in st.session_state.completed_dates:
                st.session_state.completed_dates.append(today)
                st.session_state.completed_dates.sort()
            st.success("บันทึกความสำเร็จลงปฏิทินเรียบร้อย!")
            time.sleep(1)
            st.session_state.page = "home"
            st.rerun()
    with col_b:
        if st.button("⏹ หยุดและบันทึกผล"):
            today = datetime.now().day
            if today not in st.session_state.completed_dates:
                st.session_state.completed_dates.append(today)
                st.session_state.completed_dates.sort()
            st.info("บันทึกสถิติการออกกำลังกายเรียบร้อย พักผ่อนได้เลยครับ")
            time.sleep(1)
            st.session_state.page = "home"
            st.rerun()

    if st.button("⬅ กลับหน้าหลัก"):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 3: ตารางยา / เตือนกินยา
# ==========================================
elif st.session_state.page == "meds":
    st.subheader("💊 ตารางยา / เตือนกินยา")
    
    with st.form("add_med_form", clear_on_submit=True):
        new_med = st.text_input("เพิ่มรายการยาใหม่ (เช่น ยาหลังอาหารกลางวัน):")
        med_time = st.text_input("เวลาทานยา:", value="12:30 น.")
        if st.form_submit_button("➕ เพิ่มรายการยา"):
            if new_med.strip():
                st.session_state.meds.append({"name": new_med.strip(), "time": med_time, "taken": False})
                st.rerun()

    for idx, med in enumerate(st.session_state.meds):
        checked = st.checkbox(f"{med['name']} ({med['time']})", value=med["taken"], key=f"med_{idx}")
        st.session_state.meds[idx]["taken"] = checked

    if st.button("⬅ กลับหน้าหลัก"):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 4: ประวัติ & ปฏิทินสะสมดาว
# ==========================================
elif st.session_state.page == "history":
    st.subheader("📅 ประวัติ & ปฏิทินความสำเร็จประจำเดือน")
    
    # แสดงตารางปฏิทิน 7 คอลัมน์
    cols = st.columns(7)
    for d in range(1, 32):
        col = cols[(d - 1) % 7]
        if d in st.session_state.completed_dates:
            col.success(f"**{d}✓**")
        else:
            col.markdown(f"<div style='text-align:center; padding:8px; background:#F1F5F9; border-radius:8px; margin-bottom:5px;'>{d}</div>", unsafe_allow_html=True)

    stars = "⭐" * min(5, len(st.session_state.completed_dates))
    st.success(f"🏆 เดือนนี้คุณ{st.session_state.profile['nickname']} ออกกำลังกายสำเร็จแล้ว **{len(st.session_state.completed_dates)} วัน** ({stars})")
    
    latest = st.session_state.health_logs[0]
    st.info(f"🩺 **ค่าสุขภาพล่าสุด:** ความดัน {latest['sys']}/{latest['dia']} mmHg | น้ำตาล {latest['sugar']} mg/dL | น้ำหนัก {latest['weight']} kg")

    if st.button("⬅ กลับหน้าหลัก"):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 5: บันทึกสุขภาพรายวัน (ปุ่ม +/-)
# ==========================================
elif st.session_state.page == "health":
    st.subheader("🩺 บันทึกสุขภาพรายวัน")
    
    sys_val = st.number_input("ความดันโลหิต - ตัวบน (mmHg):", min_value=70, max_value=250, value=120, step=5)
    dia_val = st.number_input("ความดันโลหิต - ตัวล่าง (mmHg):", min_value=40, max_value=150, value=80, step=5)
    sugar_val = st.number_input("ระดับน้ำตาลในเลือด (mg/dL):", min_value=50, max_value=400, value=105, step=5)
    weight_val = st.number_input("น้ำหนักตัว (kg):", min_value=30.0, max_value=150.0, value=65.0, step=0.5)

    if st.button("💾 บันทึกและประเมินผลสุขภาพ", type="primary"):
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

    if st.button("⬅ กลับหน้าหลัก"):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# หน้า 6: ตั้งค่าการแจ้งเตือน
# ==========================================
elif st.session_state.page == "reminder":
    st.subheader("⏰ ตั้งค่าเวลาเตือนขยับร่างกาย")
    
    c1, c2 = st.columns(2)
    with c1:
        h = st.number_input("ชั่วโมง (0-23):", min_value=0, max_value=23, value=st.session_state.reminder["hour"], step=1)
    with c2:
        m = st.number_input("นาที (0-59):", min_value=0, max_value=59, value=st.session_state.reminder["minute"], step=5)

    if st.button("🔔 ทดสอบการแจ้งเตือน"):
        st.toast(f"⏰ ได้เวลา {h:02d}:{m:02d} น. แล้ว! มาลุกขึ้นยืดเส้นกันครับคุณ{st.session_state.profile['nickname']}", icon="💪")
        st.info(f"🔔 **ตัวอย่างข้อความเตือน:** สวัสดีครับคุณ{st.session_state.profile['nickname']} ได้เวลา {h:02d}:{m:02d} น. แล้ว มายืดเส้นยืดสายบนเก้าอี้กันสัก 5 นาทีนะครับ")

    if st.button("💾 บันทึกการตั้งค่าเวลา", type="primary"):
        st.session_state.reminder["hour"] = h
        st.session_state.reminder["minute"] = m
        st.success(f"บันทึกเวลาแจ้งเตือน {h:02d}:{m:02d} น. เรียบร้อยครับ")
        time.sleep(1)
        st.session_state.page = "home"
        st.rerun()

    if st.button("⬅ กลับหน้าหลัก"):
        st.session_state.page = "home"
        st.rerun()

# ==========================================
# แถบฉุกเฉิน SOS ด้านล่างสุด (แสดงทุกหน้าหลังตั้งค่าเสร็จ)
# ==========================================
if st.session_state.setup_done:
    st.markdown("---")
    with st.expander("🚨 กดขอความช่วยเหลือฉุกเฉิน (SOS)", expanded=False):
        p = st.session_state.profile
        st.markdown(f"""
        <div class="sos-box">
            <h3 style="color:#C62828; margin-top:0;">⚠️ ยืนยันการแจ้งเหตุฉุกเฉิน</h3>
            <p style="font-size:18px;"><b>ผู้ขอความช่วยเหลือ:</b> คุณ{p['nickname']} (อายุ {p['age']} ปี)</p>
            <p style="font-size:18px;"><b>ผู้ติดต่อฉุกเฉิน:</b> {p['em_name']}</p>
            <p style="font-size:20px; color:#D32F2F;"><b>เบอร์โทร:</b> {p['em_phone']} | <b>สายด่วนแพทย์:</b> 1669</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📞 ยืนยัน! โทรออกและส่งพิกัด GPS ทันที", type="primary"):
            st.error(f"🚨 กำลังโทรหา {p['em_name']} ({p['em_phone']}) และส่งพิกัด GPS ของคุณ{p['nickname']} แล้วครับ!")