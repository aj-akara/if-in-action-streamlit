"""IF in Action — interactive Python / Streamlit teaching application."""
from pathlib import Path
import inspect
import streamlit as st
from logic import (
    book_availability, overdue_fine, classify_resource,
    access_control, metadata_quality,
)

st.set_page_config(page_title="IF in Action | Information Studies", page_icon="🐍", layout="wide")
ROOT = Path(__file__).resolve().parent

st.markdown("""
<style>
.stApp {background: #F4F8F7;}
[data-testid="stMainBlockContainer"] {max-width: 1250px; padding-top: 2.2rem;}
[data-testid="stSidebar"] {background: #FFFFFF; border-right: 1px solid #DCE8E4;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color: #29444B;}
[data-testid="stMarkdownContainer"] h1, [data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {color: #14323D;}
.hero {background: #16343E; color: #fff; border-radius: 21px; padding: 28px 34px; margin-bottom: 24px;}
.hero h1 {font-size: clamp(27px, 4vw, 43px); line-height: 1.25; color: #FFFFFF !important; margin: 0 0 8px;}
.hero h1 span {color: #A9E9D4;}
.hero p {color:#DCEEE8; margin: 8px 0 0;}
.hero .course {font-size: 13px; font-weight:700; letter-spacing:.07em; color:#A9E9D4;}
.flow {display:flex; align-items:center; flex-wrap:wrap; gap:10px; margin-top:19px; font-family:monospace;}
.flow span {border:1px solid #719892; border-radius:8px; padding:7px 13px; font-weight:700;}
.flow .if {background:#A9E9D4; color:#17343E; border-color:#A9E9D4;}
.pill {display:inline-block; font-size:14px; font-weight:700; color:#076B60; padding:5px 12px; border-radius:24px; background:#DDF2E9; margin:0 0 8px;}
.kicker {color:#087F76; font-weight:800; font-size:13px; letter-spacing:.05em; margin-bottom:4px;}
.think {background:#FFF4DD; border-left:4px solid #D8A44F; padding:13px 15px; border-radius:0 9px 9px 0; color:#694C19; margin-top:14px;}
.output {border-radius:12px; padding:20px; min-height:142px; border:1px solid #D6E8DE; background:#E1F4EC; color:#075D50;}
.output.bad {background:#FCEBE9;color:#9D392F;border-color:#EAD1CD;}
.output.warn {background:#FFF1D5;color:#85570D;border-color:#E9DDBD;}
.output .value {font-size:clamp(25px,3vw,35px); font-weight:bold; line-height:1.25; margin:8px 0; overflow-wrap:anywhere;}
.output .caption {font-size:13px; font-weight:700; letter-spacing:.06em;}
.output p {margin:0;}
.trace {padding:12px 14px; border-radius:8px; background:#ECF3EF; color:#263F45; overflow-wrap:anywhere;}
[data-testid="stImage"] img {border-radius:12px;}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:15px;}
@media(max-width:700px) {.hero {padding:22px 18px;} [data-testid="stMainBlockContainer"] {padding-top:1rem;}}
</style>
""", unsafe_allow_html=True)

CASES = [
    dict(title="ตรวจสอบสถานะหนังสือ", en="Book Availability", syntax="if / else", difficulty="ง่าย",
         img="library.jpg", scene="ผู้ใช้ค้นหาหนังสือในระบบห้องสมุด ระบบต้องตรวจสอบจำนวนหนังสือที่พร้อมให้ยืมก่อนแจ้งสถานะ",
         think="ถ้าหนังสือพร้อมให้บริการ 0 เล่ม ระบบควรแสดงข้อความอะไร?",
         rule="จำนวนหนังสือมากกว่า 0 → ยืมได้; มิฉะนั้น → ไม่พร้อมให้ยืม",
         question="เมื่อ available = 0 ผลลัพธ์คืออะไร?", options=["Available","Unavailable"], answer=1,
         why="0 > 0 เป็น False จึงทำคำสั่งใน else"),
    dict(title="คำนวณค่าปรับหนังสือ", en="Overdue Fine", syntax="if + calculation", difficulty="ง่าย",
         img="return.webp", scene="ผู้ใช้นำหนังสือมาคืน ระบบตรวจสอบจำนวนวันที่เกินกำหนด และคำนวณค่าปรับวันละ 5 บาทตามเกณฑ์สมมติ",
         think="ถ้าคืนตรงกำหนด ระบบควรคิดค่าปรับหรือไม่?", rule="คืนเกินกำหนด → จำนวนวัน × 5; ไม่เกินกำหนด → 0 บาท",
         question="คืนหนังสือช้า 7 วัน ต้องจ่ายเท่าไร?", options=["0 บาท","12 บาท","35 บาท"], answer=2,
         why="7 > 0 เป็น True จึงคำนวณ 7 × 5 = 35 บาท"),
    dict(title="จำแนกทรัพยากรดิจิทัล", en="Digital Resource Classification", syntax="if / elif / else", difficulty="ปานกลาง",
         img="files.webp", scene="คลังดิจิทัลรับไฟล์หลายประเภท ระบบใช้ข้อมูลนามสกุลเพื่อจำแนกประเภททรัพยากรเบื้องต้น",
         think="หากอัปโหลด research.pdf ระบบควรจัดเป็นทรัพยากรประเภทใด?",
         rule=".jpg → Image · .pdf → Document · .mp4 → Video · .mp3 → Audio · อื่น ๆ → Other",
         question="หากอัปโหลด archive.zip ระบบจะแสดงอะไร?", options=["Document","Other","Image"], answer=1,
         why="ไม่ตรงกับ if หรือ elif ใด จึงเข้าสู่ else"),
    dict(title="ควบคุมสิทธิ์การเข้าถึง", en="Information Access Control", syntax="Logical operator: and", difficulty="ค่อนข้างยาก",
         img="security.webp", scene="คลังสารสนเทศมีเอกสารจำกัดสิทธิ์ ระบบต้องตรวจสอบประเภทผู้ใช้และสถานะการเข้าสู่ระบบ",
         think="ถ้าเป็นนิสิตแต่ยังไม่ได้เข้าสู่ระบบ ควรได้รับสิทธิ์หรือไม่?",
         rule="Admin + Login → อ่านและแก้ไข; Student + Login → อ่านเท่านั้น; กรณีอื่น → ไม่อนุญาต",
         question="ผู้ดูแลระบบที่ยังไม่ได้เข้าสู่ระบบจะได้รับสิทธิ์ใด?", options=["Read & Edit","Read Only","Access Denied"], answer=2,
         why="and ต้องเป็น True ทั้งสองเงื่อนไข เมื่อ logged_in เป็น False จึงไม่อนุญาต"),
    dict(title="ตรวจสอบเมทาดาทาจาก AI", en="AI Metadata Quality Control", syntax="Nested IF", difficulty="ยาก",
         img="cat.webp", scene="AI เสนอคำสำคัญ Cat, Orange, Animal ระบบจำลองตรวจสอบหลักฐานและคะแนนความเชื่อมั่นก่อนนำคำสำคัญเข้าสู่ฐานข้อมูล",
         think="หาก AI ให้คะแนน 95% แต่ไม่มีหลักฐานสนับสนุน ควรอนุมัติหรือไม่?",
         rule="ไม่มีหลักฐาน → Reject; มีหลักฐานและคะแนน ≥ 90 → Accept; 70–89 → Review; ต่ำกว่า 70 → Reject",
         question="มีหลักฐานและคะแนนความเชื่อมั่น 70% ระบบตัดสินใจอย่างไร?", options=["Accept","Review","Reject"], answer=1,
         why="ผ่านเงื่อนไขหลักฐาน แต่คะแนนไม่ถึง 90 และถึง 70 จึงส่งตรวจสอบ"),
]

QUIZ = [
    ("available = 1 ระบบแสดงผลอะไร?", ["Unavailable","Available"], 1, "1 > 0 เป็นจริง"),
    ("overdue_days = 0 ค่าปรับเท่าไร?", ["0 บาท","5 บาท","10 บาท"], 0, "เงื่อนไข > 0 เป็นเท็จ จึง fine = 0"),
    ('file_type = ".mp4" จะถูกจำแนกเป็นอะไร?', ["Audio","Image","Video"], 2, "ตรงกับ elif สำหรับ .mp4"),
    ('role = "student" และ logged_in = True ได้สิทธิ์ใด?', ["Read Only","Read & Edit","Access Denied"], 0, "ทั้งสองเงื่อนไขของ student เป็นจริง"),
    ("confidence = 95 แต่ evidence = False ระบบแสดงอะไร?", ["Review","Accept","Reject"], 2, "ไม่ผ่านเงื่อนไขหลักฐาน จึงไม่ตรวจคะแนน"),
]

if "completed" not in st.session_state:
    st.session_state.completed = set()
if "page" not in st.session_state:
    st.session_state.page = 0

def change_page(target):
    st.session_state.page = target

def reset_inputs(i):
    for k in [["stock"],["days"],["ext"],["role","login"],["confidence","evidence"]][i]:
        st.session_state.pop(k, None)

def mark_answer(i):
    if st.session_state.get(f"challenge_{i}") == CASES[i]["options"][CASES[i]["answer"]]:
        st.session_state.completed.add(i)

def reset_quiz():
    for i in range(len(QUIZ)):
        st.session_state.pop(f"quiz_{i}", None)
    st.session_state.pop("quiz_result", None)

with st.sidebar:
    st.markdown("## 🐍 IF in Action")
    st.caption("INFORMATION STUDIES · PYTHON LAB")
    n = len(st.session_state.completed)
    st.progress(n/5, text=f"ความก้าวหน้า {n} / 5 บทเรียน")
    st.markdown("### บทเรียน")
    for i, c in enumerate(CASES):
        prefix = "✓" if i in st.session_state.completed else str(i+1)
        st.button(f"{prefix}. {c['title']}", key=f"nav_{i}", width="stretch",
                  type="primary" if st.session_state.page == i else "secondary",
                  on_click=change_page, args=(i,))
    st.divider()
    st.button("แบบทดสอบท้ายบทเรียน", key="quiz_nav", width="stretch",
              on_click=change_page, args=(5,),
              type="primary" if st.session_state.page == 5 else "secondary")
    st.caption("ความก้าวหน้าบันทึกเฉพาะเซสชันนี้ ไม่จัดเก็บคะแนนส่วนกลาง")

st.markdown("""
<div class="hero"><div class="course">การเขียนโปรแกรมในงานสารสนเทศ · PYTHON + STREAMLIT</div>
<h1>ทุกการตัดสินใจเริ่มต้นจาก <span>เงื่อนไข</span></h1>
<p>ลองทำหน้าที่เป็นระบบสารสนเทศ เปลี่ยนข้อมูลและสังเกตผลลัพธ์ของ IF ที่ประมวลผลด้วย Python จริง</p>
<div class="flow"><span>INPUT</span> › <span class="if">IF / CONDITION</span> › <span>OUTPUT</span></div></div>
""", unsafe_allow_html=True)

def result_card(out, desc, trace, style):
    st.markdown(f'<div class="output {style}"><div class="caption">LIVE OUTPUT</div><div class="value">{out}</div><p>{desc}</p></div>',
                unsafe_allow_html=True)
    st.markdown(f'<div class="trace"><strong>การตรวจสอบเงื่อนไข</strong><br><code>{trace}</code></div>',
                unsafe_allow_html=True)

def code_section(fn, assignments, call):
    with st.expander("แสดงโค้ด Python ที่ประมวลผลจริง"):
        st.caption("ฟังก์ชันนี้คือกฎการตัดสินใจที่เว็บเรียกใช้จริง ค่าตัวแปรด้านล่างเปลี่ยนตามตัวทดลอง")
        st.code(inspect.getsource(fn).rstrip() + "\n\n" + assignments + "\n" + call, language="python")

def experiment(i, c):
    with st.container(border=True):
        st.subheader("ทดลองเงื่อนไข")
        left, right = st.columns(2, gap="large")
        with left:
            st.markdown("**INPUT — ข้อมูลนำเข้า**")
            if i == 0:
                available = st.slider("จำนวนหนังสือที่พร้อมให้ยืม (เล่ม)", 0, 10, 3, key="stock")
                out = book_availability(available)
                desc = "สามารถยืมหนังสือได้" if out == "Available" else "หนังสือไม่พร้อมให้ยืม"
                trace = f"available &gt; 0 → {available > 0}"
                style = "" if out == "Available" else "bad"
                fn, assignments, call = book_availability, f"available = {available}", "print(book_availability(available))"
            elif i == 1:
                overdue_days = st.slider("จำนวนวันที่เกินกำหนด (วัน)", 0, 30, 4, key="days")
                fine = overdue_fine(overdue_days)
                out = f"{fine} บาท"
                desc = f"ค่าปรับ = {overdue_days} × 5" if fine > 0 else "ไม่มีค่าปรับ"
                trace = f"overdue_days &gt; 0 → {overdue_days > 0}"
                style = "warn" if fine > 0 else ""
                fn, assignments, call = overdue_fine, f"overdue_days = {overdue_days}", "print(overdue_fine(overdue_days))"
            elif i == 2:
                names = {"photo.jpg":".jpg","research.pdf":".pdf","lecture.mp4":".mp4","interview.mp3":".mp3","archive.zip":".zip"}
                filename = st.selectbox("เลือกไฟล์ที่อัปโหลด", list(names), key="ext")
                file_type = names[filename]
                out = classify_resource(file_type)
                desc = f"ระบบจัดประเภท {filename} เป็น {out}"
                trace = f'file_type == "{file_type}" → True' if out != "Other" else "ไม่ตรงกับเงื่อนไขใด → else"
                style = "warn" if out == "Other" else ""
                fn, assignments, call = classify_resource, f'file_type = "{file_type}"', "print(classify_resource(file_type))"
            elif i == 3:
                role = st.selectbox("ประเภทผู้ใช้", ["admin","student","guest"], index=1,
                    format_func=lambda x: {"admin":"ผู้ดูแลระบบ (Admin)","student":"นิสิต (Student)","guest":"บุคคลทั่วไป (Guest)"}[x], key="role")
                logged_in = st.checkbox("เข้าสู่ระบบแล้ว", True, key="login")
                out = access_control(role, logged_in)
                desc = {"Access Denied":"ไม่อนุญาตให้เข้าถึง","Read & Edit":"อ่านและแก้ไขเอกสารได้","Read Only":"อ่านเอกสารได้เท่านั้น"}[out]
                admin = role == "admin" and logged_in
                student = "ไม่ตรวจสอบ" if admin else str(role == "student" and logged_in)
                trace = f"admin and logged_in → {admin} | student and logged_in → {student}"
                style = "bad" if out == "Access Denied" else ""
                fn, assignments, call = access_control, f'role = "{role}"\nlogged_in = {logged_in}', "print(access_control(role, logged_in))"
            else:
                confidence = st.slider("คะแนนความเชื่อมั่น (%) (สมมติ)", 0, 100, 85, key="confidence")
                evidence = st.checkbox("มีหลักฐานสนับสนุนคำสำคัญ", True, key="evidence")
                out = metadata_quality(confidence, evidence)
                desc = {"Accept":"อนุมัติคำสำคัญ","Review":"ส่งให้เจ้าหน้าที่ตรวจสอบ","Reject":"ไม่อนุมัติคำสำคัญ"}[out]
                trace = f"evidence → {evidence}"
                if evidence:
                    trace += f" | confidence &gt;= 90 → {confidence >= 90}"
                    if confidence < 90:
                        trace += f" | confidence &gt;= 70 → {confidence >= 70}"
                else:
                    trace += " | ไม่ตรวจคะแนน"
                style = {"Accept":"","Review":"warn","Reject":"bad"}[out]
                fn, assignments, call = metadata_quality, f"confidence = {confidence}\nevidence = {evidence}", "print(metadata_quality(confidence, evidence))"
            st.caption(c["rule"])
            st.button("คืนค่าเริ่มต้น", key=f"reset_{i}", on_click=reset_inputs, args=(i,))
        with right:
            result_card(out, desc, trace, style)
        code_section(fn, assignments, call)

def show_lesson(i):
    c = CASES[i]
    with st.container(border=True):
        st.markdown(f'<span class="pill">ระดับ {i+1} · {c["difficulty"]}</span>', unsafe_allow_html=True)
        st.header(c["title"])
        st.caption(c["en"] + "  ·  " + c["syntax"])
        a,b = st.columns([1,1], gap="large")
        with a:
            st.image(str(ROOT / "images" / c["img"]), width="stretch")
        with b:
            st.markdown('<p class="kicker">SITUATION</p>', unsafe_allow_html=True)
            st.write(c["scene"])
            st.markdown(f'<div class="think"><strong>คิดก่อนทดลอง</strong><br>{c["think"]}</div>', unsafe_allow_html=True)
            if i == 4:
                st.caption("คะแนนและเกณฑ์อนุมัติเป็นตัวอย่างสมมติ ไม่ใช่มาตรฐานการประเมิน AI ในการปฏิบัติงานจริง")
    experiment(i, c)
    with st.container(border=True):
        st.subheader("Challenge")
        st.write(c["question"])
        selected = st.radio("เลือกคำตอบ", c["options"], index=None, key=f"challenge_{i}",
                           label_visibility="collapsed", on_change=mark_answer, args=(i,))
        if selected is not None:
            if selected == c["options"][c["answer"]]:
                st.success("ถูกต้อง! " + c["why"])
            else:
                st.warning("ยังไม่ถูกต้อง ลองเปลี่ยนค่าในตัวทดลองและตอบอีกครั้ง")
        if i in st.session_state.completed:
            st.caption("✓ ผ่าน Challenge ของบทเรียนนี้แล้ว")
    prev, nxt = st.columns(2)
    with prev:
        st.button("บทเรียนก่อนหน้า", disabled=i == 0, key=f"prev_{i}",
                  on_click=change_page, args=(i-1,), width="stretch")
    with nxt:
        st.button("ไปทำแบบทดสอบ" if i == 4 else "บทเรียนถัดไป", key=f"next_{i}",
                  type="primary", on_click=change_page, args=(i+1,), width="stretch")

def show_quiz():
    st.header("แบบทดสอบท้ายบทเรียน")
    st.caption("5 คำถาม · ทบทวนการทำงานของ IF ในงานสารสนเทศ")
    with st.form("final_quiz"):
        selected = []
        for i,(q,options,_,_) in enumerate(QUIZ):
            selected.append(st.radio(f"{i+1}. {q}", options, index=None, key=f"quiz_{i}"))
        submitted = st.form_submit_button("ตรวจคำตอบ", type="primary", width="stretch")
    if submitted:
        if any(x is None for x in selected):
            st.warning("กรุณาตอบให้ครบทุกข้อ")
            st.session_state.pop("quiz_result", None)
        else:
            st.session_state.quiz_result = tuple(selected)
    if "quiz_result" in st.session_state:
        answers = st.session_state.quiz_result
        score = sum(a == options[correct] for a,(_,options,correct,_) in zip(answers, QUIZ))
        st.metric("คะแนนแบบทดสอบ", f"{score} / 5")
        for i,(a,(q,options,correct,why)) in enumerate(zip(answers,QUIZ)):
            if a == options[correct]:
                st.success(f"ข้อ {i+1}: ถูกต้อง · {why}")
            else:
                st.error(f"ข้อ {i+1}: คำตอบคือ {options[correct]} · {why}")
    left,right = st.columns(2)
    with left:
        st.button("กลับบทเรียน", on_click=change_page, args=(4,), width="stretch")
    with right:
        st.button("ทำแบบทดสอบใหม่", on_click=reset_quiz, width="stretch")

if st.session_state.page == 5:
    show_quiz()
else:
    show_lesson(st.session_state.page)

st.divider()
st.caption("IF in Action · สารสนเทศศึกษา | ภาพประกอบจากไฟล์ที่ผู้สอนจัดเตรียม | นโยบายและคะแนนเป็นข้อมูลสมมติเพื่อการเรียนรู้")
