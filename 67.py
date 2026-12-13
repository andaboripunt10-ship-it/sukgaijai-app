import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class SukGaiJaiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("สุขกายใจ (SukGaiJai) - แอปพลิเคชันดูแลสุขภาวะผู้สูงอายุ")
        self.root.geometry("420x720")
        self.root.configure(bg="#F5F7FA")

        # เก็บข้อมูลจำลอง (ประวัติการออกกำลังกาย & ค่าสุขภาพ)
        self.workout_days = ["จันทร์", "พุธ", "ศุกร์"]
        self.health_logs = []

        # ส่วนหัว (Header) แสดงทุกหน้าจอ
        self.header = tk.Frame(self.root, bg="#2196F3", height=70)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        tk.Label(
            self.header, text="สุขกายใจ (SukGaiJai)", 
            font=("Tahoma", 20, "bold"), bg="#2196F3", fg="white"
        ).pack(expand=True)

        # พื้นที่เนื้อหาหลัก (เปลี่ยนไปตามหน้าจอ)
        self.content_frame = tk.Frame(self.root, bg="#F5F7FA")
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=15)

        # ปุ่มฉุกเฉิน SOS ด้านล่างสุด (แสดงทุกหน้าจอ)
        self.sos_frame = tk.Frame(self.root, bg="#F5F7FA", pady=10)
        self.sos_frame.pack(fill="x", side="bottom", padx=20)

        tk.Button(
            self.sos_frame, text="🚨 ฉุกเฉิน / SOS", 
            font=("Tahoma", 18, "bold"), bg="#D32F2F", fg="white",
            activebackground="#B71C1C", activeforeground="white",
            height=2, command=self.show_sos_screen
        ).pack(fill="x")

        # เริ่มต้นที่หน้าจอหลัก
        self.show_home_screen()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # 1. หน้าจอหลัก (Home Screen)
    def show_home_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="สวัสดีครับ, ยินดีต้อนรับ", 
            font=("Tahoma", 20, "bold"), bg="#F5F7FA", fg="#333333"
        ).pack(pady=(5, 15))

        menus = [
            ("🏃 เริ่มออกกำลังกาย\n(กายบริหารบนเก้าอี้ / ยืดเส้น)", "#4CAF50", self.show_workout_screen),
            ("📅 ประวัติของฉัน\n(สำเร็จสัปดาห์นี้: " + str(len(self.workout_days)) + " วัน)", "#FF9800", self.show_history_screen),
            ("🩺 บันทึกสุขภาพ\n(ความดันโลหิต & น้ำตาล)", "#FBC02D", self.show_health_log_screen),
        ]

        for text, color, cmd in menus:
            fg_color = "black" if color == "#FBC02D" else "white"
            tk.Button(
                self.content_frame, text=text, font=("Tahoma", 16, "bold"),
                bg=color, fg=fg_color, height=3, relief="raised", bd=2,
                command=cmd
            ).pack(fill="x", pady=8)

    # 2. หน้าจอวิดีโอออกกำลังกาย (Workout Player)
    def show_workout_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="กายบริหารบนเก้าอี้ & ยืดเส้น", 
            font=("Tahoma", 18, "bold"), bg="#F5F7FA", fg="#2E7D32"
        ).pack(pady=5)

        # จำลองหน้าจอวิดีโอ + ตัวนับจังหวะ
        video_box = tk.Frame(self.content_frame, bg="#263238", height=200)
        video_box.pack(fill="x", pady=10)
        video_box.pack_propagate(False)

        self.count_var = tk.StringVar(value="กด 'เริ่มนับจังหวะ' เพื่อบริหาร")
        tk.Label(
            video_box, textvariable=self.count_var, font=("Tahoma", 16, "bold"),
            bg="#263238", fg="#FFEB3B", wraplength=340
        ).pack(expand=True)

        self.is_running = False
        self.counter = 0

        def toggle_exercise():
            if not self.is_running:
                self.is_running = True
                btn_play.config(text="⏸ หยุดชั่วคราว", bg="#FF9800")
                count_loop()
            else:
                self.is_running = False
                btn_play.config(text="▶ เล่นต่อ", bg="#2196F3")

        def count_loop():
            if self.is_running:
                self.counter = (self.counter % 10) + 1
                self.count_var.set(f"ท่าที่ 1: ยืดแขนช้าๆ\n\nจังหวะที่... {self.counter}")
                self.root.after(1500, count_loop) # นับช้าๆ ทุก 1.5 วินาที

        def complete_workout():
            self.is_running = False
            today = "วันนี้"
            if today not in self.workout_days:
                self.workout_days.append(today)
            messagebox.showinfo("เก่งมาก!", "บันทึกการออกกำลังกายเรียบร้อยแล้วครับ 🎉")
            self.show_home_screen()

        btn_play = tk.Button(
            self.content_frame, text="▶ เริ่มนับจังหวะ", font=("Tahoma", 16, "bold"),
            bg="#2196F3", fg="white", height=2, command=toggle_exercise
        )
        btn_play.pack(fill="x", pady=5)

        tk.Button(
            self.content_frame, text="✅ ออกกำลังกายเสร็จแล้ว", font=("Tahoma", 16, "bold"),
            bg="#4CAF50", fg="white", height=2, command=complete_workout
        ).pack(fill="x", pady=5)

        tk.Button(
            self.content_frame, text="⬅ กลับหน้าหลัก", font=("Tahoma", 14),
            bg="#9E9E9E", fg="white", command=lambda: [setattr(self, 'is_running', False), self.show_home_screen()]
        ).pack(fill="x", pady=10)

    # 3. หน้าจอประวัติการออกกำลังกาย (Workout History)
    def show_history_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="ประวัติการออกกำลังกายสัปดาห์นี้", 
            font=("Tahoma", 18, "bold"), bg="#F5F7FA", fg="#E65100"
        ).pack(pady=10)

        days = ["จันทร์", "อังคาร", "พุธ", "พฤหัส", "ศุกร์", "เสาร์", "อาทิตย์", "วันนี้"]
        for d in days:
            status = "✅ สำเร็จ" if d in self.workout_days else "⚪ พักผ่อน"
            color = "#E8F5E9" if d in self.workout_days else "#FFFFFF"
            row = tk.Frame(self.content_frame, bg=color, bd=1, relief="solid")
            row.pack(fill="x", pady=2)
            tk.Label(row, text=f"วัน{d}", font=("Tahoma", 14, "bold"), bg=color, width=12, anchor="w").pack(side="left", padx=10)
            tk.Label(row, text=status, font=("Tahoma", 14), bg=color).pack(side="right", padx=10)

        tk.Button(
            self.content_frame, text="⬅ กลับหน้าหลัก", font=("Tahoma", 14, "bold"),
            bg="#9E9E9E", fg="white", height=2, command=self.show_home_screen
        ).pack(fill="x", pady=15)

    # 4. หน้าจอบันทึกสุขภาพรายวัน (Health Log)
    def show_health_log_screen(self):
        self.clear_content()
        tk.Label(
            self.content_frame, text="บันทึกสุขภาพรายวัน", 
            font=("Tahoma", 18, "bold"), bg="#F5F7FA", fg="#333333"
        ).pack(pady=5)

        fields = [
            ("ความดันโลหิต (ตัวบน/ตัวล่าง mmHg):", "120/80"),
            ("ระดับน้ำตาลในเลือด (mg/dL):", "105"),
            ("น้ำหนักตัว (kg):", "65.0")
        ]
        entries = []

        for label_text, default_val in fields:
            tk.Label(self.content_frame, text=label_text, font=("Tahoma", 14, "bold"), bg="#F5F7FA", anchor="w").pack(fill="x", pady=(8, 2))
            ent = tk.Entry(self.content_frame, font=("Tahoma", 18), justify="center")
            ent.insert(0, default_val)
            ent.pack(fill="x", ipady=5)
            entries.append(ent)

        def save_health():
            bp, sugar, weight = [e.get() for e in entries]
            self.health_logs.append((datetime.now().strftime("%H:%M"), bp, sugar, weight))
            messagebox.showinfo("บันทึกสำเร็จ", f"บันทึกข้อมูลเรียบร้อย:\nความดัน: {bp}\nน้ำตาล: {sugar}\nน้ำหนัก: {weight} กก.")
            self.show_home_screen()

        tk.Button(
            self.content_frame, text="💾 บันทึกผลสุขภาพ", font=("Tahoma", 16, "bold"),
            bg="#4CAF50", fg="white", height=2, command=save_health
        ).pack(fill="x", pady=(15, 5))

        tk.Button(
            self.content_frame, text="⬅ กลับหน้าหลัก", font=("Tahoma", 14),
            bg="#9E9E9E", fg="white", command=self.show_home_screen
        ).pack(fill="x", pady=5)

    # 5. หน้าจอยืนยันแจ้งเหตุฉุกเฉิน (SOS Confirmation)
    def show_sos_screen(self):
        self.clear_content()
        alert_box = tk.Frame(self.content_frame, bg="#FFEBEE", bd=3, relief="solid", padx=15, pady=20)
        alert_box.pack(fill="both", expand=True, pady=10)

        tk.Label(
            alert_box, text="⚠️ ยืนยันการแจ้งเหตุฉุกเฉิน", 
            font=("Tahoma", 18, "bold"), bg="#FFEBEE", fg="#D32F2F"
        ).pack(pady=10)

        tk.Label(
            alert_box, text="คุณต้องการขอความช่วยเหลือใช่หรือไม่?\nระบบจะส่งพิกัด GPS และโทรหาญาติทันที", 
            font=("Tahoma", 14), bg="#FFEBEE", fg="#333333", justify="center"
        ).pack(pady=15)

        tk.Button(
            alert_box, text="📞 ยืนยัน / โทร SOS ทันที", font=("Tahoma", 16, "bold"),
            bg="#D32F2F", fg="white", height=2,
            command=lambda: messagebox.showwarning("กำลังโทรออก...", "กำลังส่งพิกัด GPS และโทรหาเบอร์ฉุกเฉิน (1669 / ญาติ)")
        ).pack(fill="x", pady=10)

        tk.Button(
            alert_box, text="❌ ยกเลิก / กลับหน้าหลัก", font=("Tahoma", 15, "bold"),
            bg="#FFFFFF", fg="#333333", height=2, command=self.show_home_screen
        ).pack(fill="x", pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = SukGaiJaiApp(root)
    root.mainloop()
