import sqlite3
from datetime import datetime

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Studora — Campus, in control",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- DATABASE ----------
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
conn.commit()


def load_students():
    return pd.read_sql_query(
        "SELECT roll_no, name, age, course FROM students ORDER BY roll_no",
        conn,
    )


def clean_text(value):
    return value.strip() if isinstance(value, str) else value


# ---------- VISUAL SYSTEM ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
  --navy:#18384A;
  --ink:#23495A;
  --muted:#78919D;
  --blue:#B9E4F2;
  --blue-strong:#6BB8D4;
  --mint:#BDEBD9;
  --green:#55A98D;
  --yellow:#F5D979;
  --paper:#F5FAF9;
  --line:rgba(76,126,145,.16);
}

/* Overall canvas */
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
  color:var(--ink);
  background:
    radial-gradient(ellipse at 12% 8%, rgba(189,235,217,.62), transparent 29%),
    radial-gradient(ellipse at 94% 12%, rgba(185,228,242,.72), transparent 31%),
    radial-gradient(ellipse at 78% 100%, rgba(245,217,121,.22), transparent 28%),
    linear-gradient(135deg,#F7FBF9 0%,#EDF7F8 54%,#F8FBF7 100%);
  background-attachment:fixed;
}
.block-container { max-width:1480px; padding:2.1rem 3rem 3.2rem; }

/* Hide Streamlit chrome that creates the black strip */
#MainMenu, footer { visibility:hidden; }
header[data-testid="stHeader"] { background:transparent; }
div[data-testid="stToolbar"] { background:transparent; }

/* Sidebar: deep teal panel for contrast */
section[data-testid="stSidebar"] {
  background:linear-gradient(165deg,#173D50 0%,#1B5260 100%);
  border-right:1px solid rgba(255,255,255,.12);
}
section[data-testid="stSidebar"] > div { padding:2rem 1.05rem 1.5rem; }
section[data-testid="stSidebar"] * { color:#EAF7F6; }
.brand-mark {
  width:48px;height:48px;border-radius:16px;
  display:flex;align-items:center;justify-content:center;
  background:linear-gradient(145deg,#C7F0E1,#B9E4F2);
  color:#1D5361;font-size:1.5rem;margin-bottom:14px;
  box-shadow:0 8px 20px rgba(0,0,0,.12);
}
.brand-name {font-family:'Manrope',sans-serif;font-weight:800;font-size:1.65rem;letter-spacing:-.8px;}
.brand-caption {font-size:.66rem;letter-spacing:2px;color:#A9CFD2!important;font-weight:700;margin-top:3px;}
.side-label {font-size:.67rem;letter-spacing:1.8px;color:#9FC4C9!important;font-weight:700;margin:32px 0 12px;}
.side-foot {
  border:1px solid rgba(255,255,255,.14);border-radius:17px;
  background:rgba(255,255,255,.07);padding:14px;
  color:#D5E9E8!important;font-size:.82rem;line-height:1.55;
}

/* Sidebar navigation */
section[data-testid="stSidebar"] div[role="radiogroup"] {gap:7px;}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
  border:1px solid transparent;border-radius:12px;padding:10px 12px;
  background:rgba(255,255,255,.045);transition:.18s ease;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
  background:rgba(255,255,255,.12);border-color:rgba(255,255,255,.12);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
  background:linear-gradient(100deg,rgba(189,235,217,.24),rgba(185,228,242,.20));
  border-color:rgba(189,235,217,.34);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {font-weight:600;}

/* Type */
h1,h2,h3 {font-family:'Manrope',sans-serif!important;color:var(--navy)!important;letter-spacing:-.7px;}
p, label, .stCaption {color:var(--muted);}
.eyebrow {
  display:inline-flex;align-items:center;gap:8px;
  padding:7px 12px;border-radius:999px;
  background:rgba(189,235,217,.52);border:1px solid rgba(85,169,141,.20);
  color:#36836F;font-size:.68rem;font-weight:800;letter-spacing:1.35px;
}
.eyebrow-dot {width:7px;height:7px;border-radius:50%;background:#55A98D;display:inline-block;}
.hero-title {
  font-family:'Manrope',sans-serif;font-size:clamp(2.2rem,4vw,3.35rem);
  line-height:1.08;letter-spacing:-2px;font-weight:800;color:#183D50;margin:15px 0 10px;
}
.hero-title span {color:#55A98D;}
.hero-subtitle {font-size:1rem;color:#718B97;margin-bottom:1.7rem;}

/* Top status strip */
.topline {
  display:flex;justify-content:space-between;align-items:center;gap:12px;
  margin-bottom:22px;color:#77919C;font-size:.78rem;
}
.live-pill {
  display:inline-flex;align-items:center;gap:7px;padding:7px 11px;
  background:rgba(255,255,255,.62);border:1px solid var(--line);
  border-radius:999px;color:#4E8E7D;font-weight:700;
}
.live-dot {width:7px;height:7px;background:#65B99A;border-radius:50%;}

/* KPI bento cards */
.kpi {
  position:relative;overflow:hidden;min-height:155px;padding:22px 23px;
  border:1px solid rgba(255,255,255,.95);border-radius:22px;
  background:rgba(255,255,255,.66);
  box-shadow:0 14px 35px rgba(42,93,111,.075);
  backdrop-filter:blur(18px);
}
.kpi:after {
  content:"";position:absolute;width:125px;height:125px;border-radius:50%;
  right:-42px;top:-48px;background:var(--orb);opacity:.55;
}
.kpi-top {display:flex;align-items:center;justify-content:space-between;position:relative;z-index:1;}
.kpi-icon {
  width:37px;height:37px;border-radius:12px;display:flex;align-items:center;justify-content:center;
  background:var(--icon-bg);font-size:1.05rem;
}
.kpi-tag {font-size:.68rem;color:#77919C;font-weight:700;letter-spacing:.8px;text-transform:uppercase;}
.kpi-number {font-family:'Manrope',sans-serif;font-size:2.35rem;font-weight:800;color:#1D4C60;line-height:1.15;margin-top:16px;position:relative;z-index:1;}
.kpi-foot {font-size:.76rem;color:#6F9298;margin-top:5px;position:relative;z-index:1;}

/* Content cards */
.panel {
  background:rgba(255,255,255,.63);border:1px solid rgba(255,255,255,.92);
  border-radius:22px;padding:21px 22px;
  box-shadow:0 12px 32px rgba(42,93,111,.065);
  backdrop-filter:blur(16px);
}
.panel-title {font-family:'Manrope',sans-serif;font-size:1.12rem;font-weight:800;color:#21495B;}
.panel-note {font-size:.82rem;color:#8299A2;margin-top:4px;margin-bottom:15px;}
.mini-stat {
  border-radius:15px;padding:13px 14px;background:rgba(233,247,244,.78);
  border:1px solid rgba(115,184,162,.17);margin-top:10px;
}
.mini-stat b {color:#2B7467;font-size:1.1rem;}
.mini-stat span {display:block;color:#78949B;font-size:.73rem;margin-top:3px;}

/* Inputs: force light appearance even if browser/system is dark */
.stTextInput input,.stNumberInput input,.stTextArea textarea,
div[data-baseweb="select"] > div {
  color:#23495A!important;background:#FFFFFF!important;
  border:1px solid #C9DDE2!important;border-radius:12px!important;
  box-shadow:none!important;
}
.stTextInput input::placeholder,.stTextArea textarea::placeholder {color:#A0B3B9!important;}
.stTextInput input:focus,.stNumberInput input:focus,.stTextArea textarea:focus {
  border-color:#73BBD1!important;box-shadow:0 0 0 3px rgba(107,184,212,.15)!important;
}
div[data-testid="stForm"] {
  padding:24px;border-radius:22px;background:rgba(255,255,255,.70);
  border:1px solid rgba(255,255,255,.95);box-shadow:0 12px 32px rgba(42,93,111,.06);
}
div[data-baseweb="select"] * {color:#23495A!important;}
div[data-testid="stNumberInput"] button {background:#E8F5F3!important;color:#326B70!important;border:0!important;}

/* Buttons */
.stButton > button,.stFormSubmitButton > button {
  border:0!important;border-radius:12px!important;
  background:linear-gradient(105deg,#65B6D2,#62B99B)!important;
  color:white!important;font-weight:700!important;padding:.62rem 1.1rem!important;
  box-shadow:0 8px 18px rgba(79,166,159,.19);transition:transform .18s ease,box-shadow .18s ease;
}
.stButton > button:hover,.stFormSubmitButton > button:hover {
  transform:translateY(-2px);box-shadow:0 11px 22px rgba(79,166,159,.26);
}
.stButton > button:disabled {opacity:.4;}

/* Data table and alerts */
div[data-testid="stDataFrame"] {
  border:1px solid rgba(255,255,255,.95);border-radius:15px;overflow:hidden;
  box-shadow:0 8px 22px rgba(42,93,111,.055);
}
div[data-testid="stAlert"] {border-radius:14px;}
hr {border-color:rgba(90,145,160,.16);}
@media(max-width:850px) {
  .block-container {padding:1.3rem 1rem 2rem;}
  .hero-title {letter-spacing:-1px;}
}
            /* Add spacing between dashboard panels and tables */
div[data-testid="stDataFrame"] {
    margin-top: 20px !important;
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown('<div class="brand-mark">✦</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-name">studora<span style="color:#F5D979">.</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-caption">STUDENT MANAGEMENT SPACE</div>', unsafe_allow_html=True)

    st.markdown('<div class="side-label">YOUR WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Overview", "Add student", "Directory", "Edit student", "Remove student"],
        label_visibility="collapsed",
        format_func=lambda x: {
            "Overview": "◈   Overview",
            "Add student": "＋   Add student",
            "Directory": "▤   Directory",
            "Edit student": "✎   Edit student",
            "Remove student": "−   Remove student",
        }[x],
    )
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        '<div class="side-foot">✧ <b>A little more organised.</b><br>Keep every student detail in one calm, easy-to-manage space.</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="side-label">STUDORA · CAMPUS TOOLS</div>', unsafe_allow_html=True)


df = load_students()


def page_heading(kicker, title, subtitle):
    st.markdown(f'<div class="eyebrow"><span class="eyebrow-dot"></span>{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def render_kpi(icon, label, value, foot, icon_bg, orb):
    st.markdown(f"""
    <div class="kpi" style="--icon-bg:{icon_bg};--orb:{orb}">
      <div class="kpi-top"><div class="kpi-icon">{icon}</div><div class="kpi-tag">{label}</div></div>
      <div class="kpi-number">{value}</div>
      <div class="kpi-foot">{foot}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------- OVERVIEW ----------
if page == "Overview":
    st.markdown(
        '<div class="topline"><span>MONDAY — YOUR CAMPUS SNAPSHOT</span><span class="live-pill"><span class="live-dot"></span> Workspace active</span></div>',
        unsafe_allow_html=True,
    )
    page_heading("STUDENT HUB / OVERVIEW", "Your campus,<br><span>beautifully organised.</span>", "A fresh perspective on your student records. Everything important, all in one place.")

    total = len(df)
    course_count = int(df["course"].nunique()) if total else 0
    avg_age = round(float(df["age"].mean()), 1) if total and df["age"].notna().any() else "—"

    k1, k2, k3 = st.columns(3, gap="medium")
    with k1:
        render_kpi("♙", "STUDENTS", total, "Total registered profiles", "#DDF2F8", "#B9E4F2")
    with k2:
        render_kpi("▤", "COURSES", course_count, "Unique courses represented", "#DDF5EA", "#BDEBD9")
    with k3:
        render_kpi("✳", "AVERAGE AGE", avg_age, "Across all student records", "#FFF4CE", "#F5D979")

    st.write("")
    st.write("")
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Recently added</div><div class="panel-note">The latest faces in your student community.</div>', unsafe_allow_html=True)
        if not df.empty:
            recent = df.tail(5).copy()
            st.dataframe(recent, use_container_width=True, hide_index=True)
        else:
            st.info("No student profiles yet. Add your first student to bring this space to life.")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel"><div class="panel-title">Course mix</div><div class="panel-note">How your students are distributed.</div>', unsafe_allow_html=True)
        if not df.empty:
            counts = df["course"].value_counts().rename_axis("Course").reset_index(name="Students")
            st.dataframe(counts, use_container_width=True, hide_index=True)
            st.markdown(f'<div class="mini-stat"><b>{len(counts)}</b><span>different course(s) in your directory</span></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="mini-stat"><b>Ready when you are</b><span>Your course insights will appear here after adding students.</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ---------- ADD ----------
elif page == "Add student":
    page_heading("NEW PROFILE", "Make room for<br><span>someone new.</span>", "Add a student profile to your campus directory.")
    with st.form("add_student_form", clear_on_submit=True):
        a, b = st.columns(2)
        roll = a.number_input("Roll number", min_value=1, step=1)
        name = b.text_input("Full name", placeholder="e.g. Aanya Sharma")
        age = a.number_input("Age", min_value=1, max_value=100, value=18)
        course = b.text_input("Course", placeholder="e.g. Computer Science")
        submit = st.form_submit_button("＋  Create student profile")
        if submit:
            if not clean_text(name) or not clean_text(course):
                st.warning("Please enter the student's name and course.")
            else:
                try:
                    cursor.execute(
                        "INSERT INTO students (roll_no, name, age, course) VALUES (?, ?, ?, ?)",
                        (int(roll), clean_text(name), int(age), clean_text(course)),
                    )
                    conn.commit()
                    st.success(f"{name.strip()} has been added to Studora.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("This roll number already exists. Choose a unique roll number.")


# ---------- DIRECTORY ----------
elif page == "Directory":
    page_heading("STUDENT RECORDS", "The people behind<br><span>the numbers.</span>", "Search and browse your complete student directory.")
    search = st.text_input("Search directory", placeholder="Type a name, course or roll number...")
    if not df.empty:
        filtered = df[
            df["name"].str.contains(search, case=False, na=False)
            | df["course"].str.contains(search, case=False, na=False)
            | df["roll_no"].astype(str).str.contains(search, na=False)
        ] if search else df
        st.markdown(f'<div class="panel-note">SHOWING {len(filtered)} OF {len(df)} STUDENT RECORDS</div>', unsafe_allow_html=True)
        st.dataframe(filtered, use_container_width=True, hide_index=True)
    else:
        st.info("Your directory is empty. Add a student profile to get started.")


# ---------- EDIT ----------
elif page == "Edit student":
    page_heading("PROFILE SETTINGS", "Small changes,<br><span>kept in sync.</span>", "Update a student's details whenever something changes.")
    if df.empty:
        st.info("There are no student records to edit yet.")
    else:
        roll = st.selectbox("Choose a student · Roll number", df["roll_no"].tolist())
        student = df[df["roll_no"] == roll].iloc[0]
        with st.form("edit_student_form"):
            a, b = st.columns(2)
            name = a.text_input("Full name", value=str(student["name"]))
            age = b.number_input("Age", min_value=1, max_value=100, value=int(student["age"]))
            course = st.text_input("Course", value=str(student["course"]))
            submit = st.form_submit_button("Save profile changes")
            if submit:
                if not clean_text(name) or not clean_text(course):
                    st.warning("Name and course cannot be empty.")
                else:
                    cursor.execute(
                        "UPDATE students SET name=?, age=?, course=? WHERE roll_no=?",
                        (clean_text(name), int(age), clean_text(course), int(roll)),
                    )
                    conn.commit()
                    st.success("Student profile updated.")
                    st.rerun()


# ---------- REMOVE ----------
elif page == "Remove student":
    page_heading("RECORD CLEANUP", "Keep your list<br><span>just right.</span>", "Remove a student record that is no longer needed.")
    if df.empty:
        st.info("There are no student records to remove.")
    else:
        roll = st.selectbox("Choose a student · Roll number", df["roll_no"].tolist())
        student = df[df["roll_no"] == roll].iloc[0]
        st.markdown(f"""
        <div class="panel">
          <div class="panel-note">SELECTED STUDENT</div>
          <div style="font-family:Manrope;font-size:1.35rem;font-weight:800;color:#21495B">{student["name"]}</div>
          <div style="color:#78919D;font-size:.85rem;margin-top:5px">Roll no. {int(student["roll_no"])} &nbsp; · &nbsp; {student["course"]} &nbsp; · &nbsp; Age {int(student["age"])}</div>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        confirm = st.checkbox("I confirm that I want to permanently remove this record.")
        
        if st.button("Remove student", disabled=not confirm):
            cursor.execute("DELETE FROM students WHERE roll_no=?", (int(roll),))
            conn.commit()
            st.success("Student record removed.")
            st.rerun()

conn.close()
