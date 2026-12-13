import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import winsound  # สำหรับเสียงนับจังหวะ (มีใน Windows ไม่ต้องลงเพิ่ม)
import threading

class SukGaiJaiProApp:
    def __init__(self, root):
        self.root = root
        self.root.title("สุขกายใจ (SukGaiJai) - แอปพลิเคชันดูแลสุขภาวะผู้สูงอายุ")
        self.root.geometry("520x820")
        self.root.configure(bg="#FFFFFF")

        # ข้อมูลจำลองในระบบ
        self.workout_days = ["จันทร์", "พุธ", "ศุกร์"]
        self.health_logs = [
            {"time": "เมื่อวาน 08:30", "sys": 122, "dia": 78, "sugar": 102, "weight": 64.5, "status": "ปกติ"}
        ]
        self.emergency_contact = {"name": "ลูกชาย (สมศักดิ์)", "phone": "089-123-4567"}

        # ส่วนหัว (Header)
        self.header = tk.Frame(self.root, bg="#1565C0", height=85)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        tk.Label(
            self.header, text="💙 สุขกายใจ (SukGaiJai)", 
            font=("Tahoma", 24, "bold"), bg="#1565C0", fg="white"
        ).pack(expand=True)

        # พื้นที่เนื้อหาหลัก
        self.content_frame = tk.Frame(self.root, bg="#FFFFFF")
        self.content_frame.pack(fill="both", expand=True, padx=25, pady=15)

        # ปุ่มฉุกเฉิน SOS ด้านล่างสุด (ใหญ่พิเศษ เห็นชัดทุกหน้า)
        self.sos_frame = tk.Frame(self.root, bg="#FFFFFF", pady=12)
        self.sos_frame.pack(fill="x", side="bottom", padx=25)

        tk.Button(
            self.sos_frame, text="🚨 กดขอความช่วยเหลือฉุกเฉิน (SOS)", 
            font=("Tahoma", 20, "bold"), bg="#D32F2F", fg="white",
            activebackground="#B71C1C", activeforeground="white",
            height=2, bd=4, relief="raised", command=self.show_sos_screen
        ).pack(fill="x")

        self.show_home_screen()

    def play_beep(self, freq=800, duration=200):
        threading.Thread(target=lambda: winsound.Beep(freq, duration), daemon=True).start()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # ==========================================
    # 1. หน้าจอหลัก (Home Screen)
    # ==========================================
    def show_home_screen(self):
        self.clear_content()
        
        # กล่องทักทาย
        welcome_box = tk.Frame(self.content_frame, bg="#E3F2FD", bd=2, relief="groove", pady=12)
        welcome_box.pack(fill="x", pady=(0, 15))
        tk.Label(
            welcome_box, text="สวัสดีครับ คุณพ่อสมชาย", 
            font=("Tahoma", 22, "bold"), bg="#E3F2FD", fg="#0D47A1"
        ).pack()
        tk.Label(
            welcome_box, text="เลือกเมนูที่ต้องการด้านล่างได้เลยครับ", 
            font=("Tahoma", 16), bg="#E3F2FD", fg="#333333"
        ).pack()

        menus = [
            ("🏃 1. เริ่มออกกำลังกาย / ยืดเส้น", "ท่าบริหารบนเก้าอี้ ปลอดภัย ไม่ล้ม", "#2E7D32", "white", self.show_category_screen),
            ("🩺 2. บันทึกค่าสุขภาพรายวัน", "กดปุ่มง่ายๆ ไม่ต้องพิมพ์ตัวเลข", "#F9A825", "black", self.show_health_log_screen),
            ("📅 3. ประวัติการดูแลสุขภาพ", f"สัปดาห์นี้ออกกำลังกายแล้ว {len(self.workout_days)} วัน", "#EF6C00", "white", self.show_history_screen),
        ]

        for title, subtitle, bg_col, fg_col, cmd in menus:
            btn = tk.Button(
                self.content_frame, text=f"{title}\n({subtitle})", 
                font=("Tahoma", 18, "bold"), bg=bg_col, fg=fg_col,
                height=3, bd=3, relief="raised", command=lambda c=cmd: [self.play_beep(600, 100), c()]
            )
            btn.pack(fill="x", pady=8)

    # ==========================================
    # 2. หน้าเลือกหมวดหมู่กายบริหาร (Categories)
    # ==========================================
    def show_category_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="เลือกท่ากายบริหารที่ต้องการ", 
            font=("Tahoma", 22, "bold"), bg="#FFFFFF", fg="#1B5E20"
        ).pack(pady=(0, 15))

        categories = [
            ("🪑 กายบริหารบนเก้าอี้", "นั่งหลังตรง ยกแขน-เหยียดขา ป้องกันข้อติด", "#388E3C", 
             "นั่งหลังตรงชิดพนักพิง ค่อยๆ ยกแขนทั้งสองข้างขึ้นเหนือศีรษะช้าๆ พร้อมหายใจเข้าลึกๆ"),
            ("🙆 ยืดเหยียดกล้ามเนื้อคอและไหล่", "หมุนไหล่ เอียงคอช้าๆ แก้ปวดเมื่อย", "#0288D1", 
             "นั่งตัวตรง ค่อยๆ เอียงศีรษะไปทางซ้ายค้างไว้ 5 วินาที แล้วสลับไปทางขวาช้าๆ"),
            ("🧍 ฝึกการทรงตัวเบื้องต้น", "จับพนักเก้าอี้ ยืนเขย่งปลายเท้าช้าๆ", "#7B1FA2", 
             "ใช้มือสองข้างจับพนักเก้าอี้ให้มั่นคง ค่อยๆ เขย่งส้นเท้าขึ้นช้าๆ เพื่อฝึกกำลังขา")
        ]

        for name, desc, color, guide in categories:
            tk.Button(
                self.content_frame, text=f"{name}\n{desc}", 
                font=("Tahoma", 17, "bold"), bg=color, fg="white",
                height=3, bd=3, command=lambda n=name, g=guide: [self.play_beep(700, 100), self.show_workout_player(n, g)]
            ).pack(fill="x", pady=8)

        self.create_back_button()

    # ==========================================
    # 3. หน้าเล่นวิดีโอและนับจังหวะ (Workout Player)
    # ==========================================
    def show_workout_player(self, title, guide_text):
        self.clear_content()
        tk.Label(
            self.content_frame, text=title, 
            font=("Tahoma", 20, "bold"), bg="#FFFFFF", fg="#1B5E20"
        ).pack(pady=5)

        # กรอบแสดงท่าทางและตัวนับขนาดใหญ่
        screen_box = tk.Frame(self.content_frame, bg="#263238", bd=4, relief="sunken", height=250)
        screen_box.pack(fill="x", pady=10)
        screen_box.pack_propagate(False)

        self.guide_label = tk.Label(
            screen_box, text=f"วิธีทำ:\n{guide_text}", 
            font=("Tahoma", 16), bg="#263238", fg="#FFFFFF", wraplength=430, justify="center"
        )
        self.guide_label.pack(pady=(15, 5))

        self.count_var = tk.StringVar(value="กดปุ่มสีฟ้าด้านล่างเพื่อเริ่ม")
        tk.Label(
            screen_box, textvariable=self.count_var, font=("Tahoma", 24, "bold"),
            bg="#263238", fg="#FFEB3B"
        ).pack(expand=True)

        self.is_running = False
        self.counter = 0

        def toggle_play():
            if not self.is_running:
                self.is_running = True
                btn_play.config(text="⏸ หยุดพักชั่วคราว", bg="#F57C00")
                run_counter()
            else:
                self.is_running = False
                btn_play.config(text="▶ ทำต่อ", bg="#1976D2")

        def run_counter():
            if self.is_running:
                self.counter += 1
                if self.counter <= 10:
                    self.play_beep(900, 150)
                    self.count_var.set(f"นับจังหวะที่ : {self.counter} / 10")
                    self.root.after(1800, run_counter) # นับช้าๆ ทุก 1.8 วินาที เหมาะกับผู้สูงอายุ
                else:
                    self.is_running = False
                    self.play_beep(1200, 400)
                    self.count_var.set("🎉 ครบ 10 ครั้งแล้ว เยี่ยมมากครับ!")
                    btn_play.config(text="🔄 เริ่มนับใหม่อีกครั้ง", bg="#1976D2")
                    self.counter = 0

        def finish_workout():
            self.is_running = False
            self.play_beep(1000, 300)
            if "วันนี้" not in self.workout_days:
                self.workout_days.append("วันนี้")
            messagebox.showinfo("บันทึกสำเร็จ", "เก่งมากครับ! บันทึกการออกกำลังกายวันนี้เรียบร้อยแล้ว 🎉")
            self.show_home_screen()

        btn_play = tk.Button(
            self.content_frame, text="▶ เริ่มนับจังหวะ (มีเสียงเตือน)", font=("Tahoma", 18, "bold"),
            bg="#1976D2", fg="white", height=2, command=toggle_play
        )
        btn_play.pack(fill="x", pady=6)

        tk.Button(
            self.content_frame, text="✅ ออกกำลังกายเสร็จแล้ว (บันทึกผล)", font=("Tahoma", 18, "bold"),
            bg="#2E7D32", fg="white", height=2, command=finish_workout
        ).pack(fill="x", pady=6)

        self.create_back_button(stop_timer=True)

    # ==========================================
    # 4. หน้าบันทึกสุขภาพแบบปุ่มกด +/- (ไม่ต้องพิมพ์)
    # ==========================================
    def show_health_log_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="บันทึกค่าสุขภาพ (กดปุ่ม + หรือ -)", 
            font=("Tahoma", 20, "bold"), bg="#FFFFFF", fg="#333333"
        ).pack(pady=(0, 10))

        # ตัวแปรเก็บค่าสุขภาพ
        self.sys_val = tk.IntVar(value=120)   # ความดันตัวบน
        self.dia_val = tk.IntVar(value=80)    # ความดันตัวล่าง
        self.sugar_val = tk.IntVar(value=100) # น้ำตาล

        def create_stepper(parent, label, var, step, unit):
            frame = tk.Frame(parent, bg="#F5F5F5", bd=2, relief="groove", pady=8, padx=10)
            frame.pack(fill="x", pady=6)
            
            tk.Label(frame, text=f"{label} ({unit})", font=("Tahoma", 16, "bold"), bg="#F5F5F5").pack()
            
            ctrl = tk.Frame(frame, bg="#F5F5F5")
            ctrl.pack(pady=4)

            tk.Button(
                ctrl, text="➖ ลด", font=("Tahoma", 16, "bold"), bg="#E53935", fg="white", width=6,
                command=lambda: [self.play_beep(500, 80), var.set(var.get() - step)]
            ).pack(side="left", padx=10)

            tk.Label(
                ctrl, textvariable=var, font=("Tahoma", 24, "bold"), bg="white", fg="#1565C0",
                width=5, bd=2, relief="sunken"
            ).pack(side="left", padx=10)

            tk.Button(
                ctrl, text="➕ เพิ่ม", font=("Tahoma", 16, "bold"), bg="#43A047", fg="white", width=6,
                command=lambda: [self.play_beep(700, 80), var.set(var.get() + step)]
            ).pack(side="left", padx=10)

        create_stepper(self.content_frame, "ความดันโลหิต (ตัวบน)", self.sys_val, 5, "mmHg")
        create_stepper(self.content_frame, "ความดันโลหิต (ตัวล่าง)", self.dia_val, 5, "mmHg")
        create_stepper(self.content_frame, "ระดับน้ำตาลในเลือด", self.sugar_val, 5, "mg/dL")

        def save_and_analyze():
            sys_v = self.sys_val.get()
            dia_v = self.dia_val.get()
            sug_v = self.sugar_val.get()

            # ระบบประเมินผลสุขภาพเบื้องต้นอัตโนมัติ
            if sys_v >= 140 or dia_v >= 90 or sug_v >= 126:
                status = "⚠️ ค่าค่อนข้างสูง ควรนั่งพักและปรึกษาแพทย์"
            else:
                status = "✅ เกณฑ์ปกติ สุขภาพแข็งแรงดีครับ"

            now = datetime.now().strftime("วันนี้ %H:%M")
            self.health_logs.insert(0, {"time": now, "sys": sys_v, "dia": dia_v, "sugar": sug_v, "status": status})
            self.play_beep(1000, 250)
            messagebox.showinfo("ผลการประเมินสุขภาพ", f"บันทึกเรียบร้อย!\n\nความดัน: {sys_v}/{dia_v} mmHg\nน้ำตาล: {sug_v} mg/dL\n\nคำแนะนำ:\n{status}")
            self.show_home_screen()

        tk.Button(
            self.content_frame, text="💾 บันทึกและประเมินผลสุขภาพ", font=("Tahoma", 18, "bold"),
            bg="#2E7D32", fg="white", height=2, command=save_and_analyze
        ).pack(fill="x", pady=(12, 5))

        self.create_back_button()

    # ==========================================
    # 5. หน้าประวัติการออกกำลังกายและสุขภาพ (History)
    # ==========================================
    def show_history_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="ประวัติการดูแลสุขภาพของคุณ", 
            font=("Tahoma", 20, "bold"), bg="#FFFFFF", fg="#E65100"
        ).pack(pady=(0, 10))

        # ส่วนที่ 1: สรุปการออกกำลังกาย
        ex_box = tk.Frame(self.content_frame, bg="#FFF3E0", bd=2, relief="groove", padx=10, pady=10)
        ex_box.pack(fill="x", pady=5)
        tk.Label(ex_box, text="🏃 การออกกำลังกายสัปดาห์นี้:", font=("Tahoma", 16, "bold"), bg="#FFF3E0").pack(anchor="w")
        days_str = " , ".join(self.workout_days)
        tk.Label(ex_box, text=f"สำเร็จ {len(self.workout_days)} วัน ({days_str})", font=("Tahoma", 16), bg="#FFF3E0", fg="#2E7D32").pack(anchor="w", pady=3)

        # ส่วนที่ 2: ประวัติค่าสุขภาพล่าสุด
        hp_box = tk.Frame(self.content_frame, bg="#E8F5E9", bd=2, relief="groove", padx=10, pady=10)
        hp_box.pack(fill="x", pady=10)
        tk.Label(hp_box, text="🩺 ผลตรวจสุขภาพล่าสุด:", font=("Tahoma", 16, "bold"), bg="#E8F5E9").pack(anchor="w")
        
        latest = self.health_logs[0]
        info = f"เวลา: {latest['time']}\nความดัน: {latest['sys']}/{latest['dia']} | น้ำตาล: {latest['sugar']}\nผลประเมิน: {latest['status']}"
        tk.Label(hp_box, text=info, font=("Tahoma", 15), bg="#E8F5E9", justify="left").pack(anchor="w", pady=5)

        self.create_back_button()

    # ==========================================
    # 6. หน้ายืนยันแจ้งเหตุฉุกเฉิน (SOS Screen)
    # ==========================================
    def show_sos_screen(self):
        self.clear_content()
        self.play_beep(1500, 400)
        
        alert_box = tk.Frame(self.content_frame, bg="#FFEBEE", bd=4, relief="solid", padx=15, pady=15)
        alert_box.pack(fill="both", expand=True, pady=5)

        tk.Label(
            alert_box, text="⚠️ ยืนยันการแจ้งเหตุฉุกเฉิน", 
            font=("Tahoma", 22, "bold"), bg="#FFEBEE", fg="#C62828"
        ).pack(pady=10)

        contact_info = f"ผู้ติดต่อฉุกเฉิน: {self.emergency_contact['name']}\nเบอร์โทร: {self.emergency_contact['phone']}\nสายด่วนแพทย์ฉุกเฉิน: 1669"
        tk.Label(
            alert_box, text=contact_info, 
            font=("Tahoma", 17, "bold"), bg="white", fg="#333333", bd=2, relief="groove", padx=15, pady=10
        ).pack(fill="x", pady=10)

        tk.Button(
            alert_box, text="📞 ยืนยัน! โทรออกและส่งพิกัด GPS ทันที", font=("Tahoma", 18, "bold"),
            bg="#D32F2F", fg="white", height=2,
            command=lambda: [self.play_beep(1800, 600), messagebox.showwarning("กำลังติดต่อฉุกเฉิน", f"กำลังโทรหา {self.emergency_contact['name']} และส่งพิกัด GPS ปัจจุบันแล้วครับ!")]
        ).pack(fill="x", pady=10)

        tk.Button(
            alert_box, text="❌ ยกเลิก (กดผิด / กลับหน้าหลัก)", font=("Tahoma", 17, "bold"),
            bg="#FFFFFF", fg="#333333", height=2, bd=2, command=self.show_home_screen
        ).pack(fill="x", pady=5)

    def create_back_button(self, stop_timer=False):
        def go_back():
            if stop_timer:
                self.is_running = False
            self.play_beep(500, 80)
            self.show_home_screen()

        tk.Button(
            self.content_frame, text="⬅ กลับหน้าหลัก", font=("Tahoma", 18, "bold"),
            bg="#757575", fg="white", height=2, command=go_back
        ).pack(fill="x", side="bottom", pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = SukGaiJaiProApp(root)
    root.mainloop()
