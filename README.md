# IF in Action — Python + Streamlit

สื่อการเรียนรู้สำหรับรายวิชาการเขียนโปรแกรมในงานสารสนเทศ มี 5 สถานการณ์ตามระดับความยาก พร้อมตัวทดลองผลลัพธ์แบบทันที โค้ด Python ที่ใช้จริง Challenge และแบบทดสอบท้ายบทเรียน

## เปิดบนเครื่อง Windows หรือ Mac

แตก ZIP แล้วเปิด Terminal (Windows: Command Prompt หรือ PowerShell) ในโฟลเดอร์ IF_in_Action_Streamlit

Windows:
```bat
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

macOS (กรณีใช้คำสั่ง python3):
```sh
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

เปิด URL ที่แสดงใน Terminal (โดยปกติ http://localhost:8501)

## นำขึ้น GitHub และ Streamlit Community Cloud

1. สร้าง GitHub repository ใหม่ เช่น if-in-action-streamlit
2. อัปโหลดเนื้อหาภายในโฟลเดอร์ที่แตกไฟล์แล้วทั้งหมด โดย app.py, logic.py, requirements.txt และ images/ อยู่ที่ระดับรากของ repository; เก็บ .streamlit/config.toml ไว้ด้วยหากต้องการธีมที่ตั้งไว้
3. เปิด https://share.streamlit.io/ และเชื่อมบัญชี GitHub ของอาจารย์
4. สร้าง app ใหม่จาก repository เลือก app.py เป็น main file
5. เลือกเวอร์ชัน Python ที่แพลตฟอร์มรองรับ เช่น 3.12 จากการตั้งค่าหากมี แล้ว Deploy
6. เมื่อสถานะพร้อมใช้งาน ให้ทดสอบทั้ง 5 สถานการณ์และแบบทดสอบ จากนั้นตั้งค่าการเข้าถึงให้เหมาะสมก่อนแชร์ลิงก์ให้นิสิต

## โครงสร้างไฟล์

- app.py — หน้าจอ Streamlit และการโต้ตอบ
- logic.py — ฟังก์ชัน IF ทั้ง 5 ที่ประมวลผลจริง
- requirements.txt — ไลบรารีที่ต้องใช้
- images/ — ภาพประกอบจากไฟล์ที่ผู้สอนส่งมา
- .streamlit/config.toml — ธีม
- test_logic.py — ทดสอบเงื่อนไข Python

ความก้าวหน้าและคะแนนอยู่ใน Streamlit session ของผู้ใช้ ไม่ใช่ฐานข้อมูลส่วนกลาง; เมื่อสร้าง session ใหม่อาจเริ่มต้นใหม่ ไม่ต้องลงชื่อเข้าใช้ภายในแอป ตัวอย่างนโยบายและคะแนน AI เป็นเกณฑ์สมมติ ไม่ใช่ผลการตรวจ AI จริง ระบบจำแนกไฟล์เป็นตัวอย่างจากนามสกุล ไม่ตรวจข้อมูลภายในไฟล์

## ทดสอบตรรกะ
```sh
python -m unittest -v test_logic
```
