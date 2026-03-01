"""
College Event Management System
Industry-Level Streamlit Application
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import os
import hashlib
import base64
from datetime import datetime, timedelta, date
import uuid
import time
import re
from io import BytesIO
import calendar

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="EduEvent Pro | College Event Management",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

CREDENTIALS = {"admin": hashlib.sha256("admin@123".encode()).hexdigest()}

CATEGORIES = [
    "Academic", "Cultural", "Sports", "Technical", "Workshop",
    "Seminar", "Hackathon", "Competition", "Social", "Career Fair",
    "Research", "Alumni", "Orientation", "Farewell", "Other"
]

DEPARTMENTS = [
    "Computer Science", "Mechanical Engineering", "Electrical Engineering",
    "Civil Engineering", "Business Administration", "Arts & Humanities",
    "Science", "Law", "Medicine", "Architecture", "Design", "Music", "All"
]

VENUES = [
    "Main Auditorium", "Seminar Hall A", "Seminar Hall B",
    "Sports Ground", "Cafeteria Hall", "Library Conference Room",
    "Open Amphitheater", "Lab Block 1", "Lab Block 2", "Virtual / Online"
]

STATUS_OPTIONS = ["Upcoming", "Ongoing", "Completed", "Cancelled", "Postponed"]

PRIORITY_OPTIONS = ["Low", "Medium", "High", "Critical"]

# ─────────────────────────────────────────────
# DATA HELPERS
# ─────────────────────────────────────────────
def load_data(filename: str, default):
    path = os.path.join(DATA_DIR, filename)
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return default

def save_data(filename: str, data):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)

def init_data():
    if not os.path.exists(os.path.join(DATA_DIR, "events.json")):
        events = []
        sample_events = [
            {
                "id": str(uuid.uuid4()),
                "name": "Annual Tech Symposium 2025",
                "category": "Technical",
                "department": "Computer Science",
                "venue": "Main Auditorium",
                "date": str(date.today() + timedelta(days=15)),
                "time": "09:00",
                "end_time": "17:00",
                "description": "A grand showcase of student innovations, projects, and technological breakthroughs across various CS domains.",
                "organizer": "CS Student Council",
                "contact_email": "techsymp@college.edu",
                "capacity": 500,
                "registered": 312,
                "status": "Upcoming",
                "priority": "High",
                "budget": 85000,
                "expenses": 42000,
                "tags": ["AI", "Machine Learning", "Web Dev"],
                "image_url": "",
                "created_at": str(datetime.now()),
                "announcements": [],
                "feedback": [],
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Cultural Night 2025",
                "category": "Cultural",
                "department": "All",
                "venue": "Open Amphitheater",
                "date": str(date.today() + timedelta(days=7)),
                "time": "18:00",
                "end_time": "22:00",
                "description": "An evening celebrating cultural diversity with dance, music, drama, and art performances from students across all departments.",
                "organizer": "Cultural Committee",
                "contact_email": "culture@college.edu",
                "capacity": 800,
                "registered": 756,
                "status": "Upcoming",
                "priority": "High",
                "budget": 120000,
                "expenses": 98000,
                "tags": ["Dance", "Music", "Drama"],
                "image_url": "",
                "created_at": str(datetime.now()),
                "announcements": [],
                "feedback": [],
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Inter-College Hackathon",
                "category": "Hackathon",
                "department": "Computer Science",
                "venue": "Lab Block 1",
                "date": str(date.today() - timedelta(days=5)),
                "time": "08:00",
                "end_time": "08:00",
                "description": "48-hour hackathon bringing together the brightest minds from colleges across the region.",
                "organizer": "Innovation Cell",
                "contact_email": "hackathon@college.edu",
                "capacity": 200,
                "registered": 198,
                "status": "Completed",
                "priority": "Critical",
                "budget": 200000,
                "expenses": 185000,
                "tags": ["Coding", "Innovation", "Prizes"],
                "image_url": "",
                "created_at": str(datetime.now()),
                "announcements": [],
                "feedback": [
                    {"name": "Raj Kumar", "rating": 5, "comment": "Absolutely amazing experience!", "date": str(date.today() - timedelta(days=3))},
                    {"name": "Priya Sharma", "rating": 4, "comment": "Great event, well organized.", "date": str(date.today() - timedelta(days=3))},
                ],
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Career Fair Spring 2025",
                "category": "Career Fair",
                "department": "All",
                "venue": "Main Auditorium",
                "date": str(date.today() + timedelta(days=30)),
                "time": "10:00",
                "end_time": "16:00",
                "description": "Meet 50+ top recruiters and explore internship and placement opportunities.",
                "organizer": "Placement Cell",
                "contact_email": "placement@college.edu",
                "capacity": 1000,
                "registered": 650,
                "status": "Upcoming",
                "priority": "Critical",
                "budget": 150000,
                "expenses": 30000,
                "tags": ["Jobs", "Internships", "Networking"],
                "image_url": "",
                "created_at": str(datetime.now()),
                "announcements": [],
                "feedback": [],
            },
            {
                "id": str(uuid.uuid4()),
                "name": "Sports Day Championship",
                "category": "Sports",
                "department": "All",
                "venue": "Sports Ground",
                "date": str(date.today() + timedelta(days=20)),
                "time": "07:00",
                "end_time": "18:00",
                "description": "Annual inter-department sports championships featuring cricket, football, basketball, athletics and more.",
                "organizer": "Sports Committee",
                "contact_email": "sports@college.edu",
                "capacity": 600,
                "registered": 420,
                "status": "Upcoming",
                "priority": "Medium",
                "budget": 75000,
                "expenses": 25000,
                "tags": ["Cricket", "Football", "Athletics"],
                "image_url": "",
                "created_at": str(datetime.now()),
                "announcements": [],
                "feedback": [],
            },
        ]
        save_data("events.json", sample_events)

    if not os.path.exists(os.path.join(DATA_DIR, "registrations.json")):
        save_data("registrations.json", [])

    if not os.path.exists(os.path.join(DATA_DIR, "notifications.json")):
        save_data("notifications.json", [
            {"id": str(uuid.uuid4()), "message": "Cultural Night registrations are filling up fast!", "type": "warning", "date": str(datetime.now()), "read": False},
            {"id": str(uuid.uuid4()), "message": "Tech Symposium speaker lineup announced!", "type": "info", "date": str(datetime.now()), "read": False},
            {"id": str(uuid.uuid4()), "message": "Hackathon results are out — check winners!", "type": "success", "date": str(datetime.now()), "read": True},
        ])

    if not os.path.exists(os.path.join(DATA_DIR, "tasks.json")):
        save_data("tasks.json", [])

    if not os.path.exists(os.path.join(DATA_DIR, "sponsors.json")):
        save_data("sponsors.json", [])

    if not os.path.exists(os.path.join(DATA_DIR, "volunteers.json")):
        save_data("volunteers.json", [])

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
def inject_css():
    st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');

/* ── Root Variables ── */
:root {
    --primary: #6C63FF;
    --secondary: #FF6584;
    --accent: #43E97B;
    --dark: #0F0F23;
    --card-bg: #1A1A2E;
    --card-hover: #16213E;
    --text: #E8E8F0;
    --text-muted: #9090A8;
    --border: rgba(108,99,255,0.25);
    --gradient-1: linear-gradient(135deg, #6C63FF 0%, #9B59B6 100%);
    --gradient-2: linear-gradient(135deg, #FF6584 0%, #FF8E53 100%);
    --gradient-3: linear-gradient(135deg, #43E97B 0%, #38F9D7 100%);
    --gradient-4: linear-gradient(135deg, #4FACFE 0%, #00F2FE 100%);
    --shadow: 0 8px 32px rgba(108,99,255,0.2);
    --shadow-lg: 0 20px 60px rgba(0,0,0,0.4);
}

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: var(--dark);
    color: var(--text);
}

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

/* ── Hide Streamlit Branding ── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F0F23 0%, #1A1A2E 100%);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1rem;
}

/* ── Metric Cards ── */
.metric-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 4px;
}

.metric-card.purple::before { background: var(--gradient-1); }
.metric-card.pink::before   { background: var(--gradient-2); }
.metric-card.green::before  { background: var(--gradient-3); }
.metric-card.blue::before   { background: var(--gradient-4); }

.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow);
    border-color: var(--primary);
}

.metric-number {
    font-family: 'Poppins', sans-serif;
    font-size: 2.5rem;
    font-weight: 800;
    background: var(--gradient-1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.1;
}

.metric-label {
    font-size: 0.85rem;
    color: var(--text-muted);
    margin-top: 0.3rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 500;
}

.metric-icon {
    font-size: 2rem;
    margin-bottom: 0.5rem;
}

/* ── Section Headers ── */
.section-header {
    font-family: 'Poppins', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6C63FF, #9B59B6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.25rem;
}

.section-sub {
    color: var(--text-muted);
    font-size: 0.9rem;
    margin-bottom: 1.5rem;
}

/* ── Event Cards ── */
.event-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.event-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow);
    border-color: var(--primary);
}

.event-card-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.4rem;
}

.event-meta {
    font-size: 0.82rem;
    color: var(--text-muted);
    margin-bottom: 0.2rem;
}

/* ── Badges ── */
.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 50px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.03em;
}

.badge-upcoming  { background: rgba(108,99,255,0.2); color: #6C63FF; border: 1px solid rgba(108,99,255,0.4); }
.badge-ongoing   { background: rgba(67,233,123,0.2); color: #43E97B; border: 1px solid rgba(67,233,123,0.4); }
.badge-completed { background: rgba(144,144,168,0.2); color: #9090A8; border: 1px solid rgba(144,144,168,0.3); }
.badge-cancelled { background: rgba(255,101,132,0.2); color: #FF6584; border: 1px solid rgba(255,101,132,0.4); }
.badge-postponed { background: rgba(255,193,7,0.2);  color: #FFC107;  border: 1px solid rgba(255,193,7,0.4); }

.badge-high     { background: rgba(255,101,132,0.2); color: #FF6584; }
.badge-critical { background: rgba(255,50,50,0.2);   color: #FF4444; }
.badge-medium   { background: rgba(255,193,7,0.2);   color: #FFC107; }
.badge-low      { background: rgba(67,233,123,0.2);  color: #43E97B; }

/* ── Progress Bar ── */
.progress-container {
    background: rgba(255,255,255,0.08);
    border-radius: 50px;
    height: 8px;
    margin-top: 0.5rem;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 50px;
    background: var(--gradient-1);
    transition: width 0.5s ease;
}

/* ── Login Page ── */
.login-wrapper {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(ellipse at 20% 50%, rgba(108,99,255,0.15) 0%, transparent 60%),
                radial-gradient(ellipse at 80% 20%, rgba(255,101,132,0.1) 0%, transparent 50%),
                var(--dark);
}

.login-box {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 3rem;
    max-width: 420px;
    width: 100%;
    box-shadow: var(--shadow-lg);
}

/* ── Notification Badge ── */
.notif-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: var(--secondary);
    border-radius: 50%;
    margin-left: 6px;
    vertical-align: middle;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%,100% { opacity: 1; transform: scale(1); }
    50%      { opacity: 0.5; transform: scale(1.3); }
}

/* ── Timeline ── */
.timeline-item {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.2rem;
    position: relative;
}

.timeline-dot {
    width: 12px; height: 12px;
    border-radius: 50%;
    background: var(--primary);
    flex-shrink: 0;
    margin-top: 4px;
    box-shadow: 0 0 0 4px rgba(108,99,255,0.2);
}

.timeline-content {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.8rem 1rem;
    flex: 1;
}

/* ── Tabs override ── */
.stTabs [data-baseweb="tab-list"] {
    background: var(--card-bg);
    border-radius: 12px;
    padding: 0.3rem;
    gap: 0.25rem;
    border: 1px solid var(--border);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    color: var(--text-muted);
    font-weight: 500;
    padding: 0.5rem 1.2rem;
}

.stTabs [aria-selected="true"] {
    background: var(--gradient-1) !important;
    color: white !important;
}

/* ── Input Fields ── */
.stTextInput input, .stSelectbox select, .stTextArea textarea,
.stDateInput input, .stNumberInput input, .stTimeInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
}

.stTextInput input:focus, .stSelectbox select:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 2px rgba(108,99,255,0.2) !important;
}

/* ── Buttons ── */
.stButton button {
    background: var(--gradient-1) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s ease !important;
}

.stButton button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 20px rgba(108,99,255,0.4) !important;
}

/* ── Download button ── */
.stDownloadButton button {
    background: var(--gradient-3) !important;
    color: #000 !important;
}

/* ── Dataframe ── */
.stDataFrame {
    border-radius: 12px;
    overflow: hidden;
}

/* ── Alert Boxes ── */
.stSuccess, .stError, .stWarning, .stInfo {
    border-radius: 12px !important;
}

/* ── Sidebar nav item ── */
.nav-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.7rem 1rem;
    border-radius: 10px;
    margin-bottom: 0.3rem;
    cursor: pointer;
    transition: all 0.2s ease;
    font-weight: 500;
    color: var(--text-muted);
    border: 1px solid transparent;
}

.nav-item:hover, .nav-item.active {
    background: rgba(108,99,255,0.15);
    color: var(--primary);
    border-color: rgba(108,99,255,0.3);
}

.glass-card {
    background: rgba(255,255,255,0.03);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.5rem;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--dark); }
::-webkit-scrollbar-thumb { background: var(--primary); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# AUTH
# ─────────────────────────────────────────────
def check_login(username, password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return CREDENTIALS.get(username) == hashed

def login_page():
    inject_css()

    # Try loading logo
    logo_html = ""
    logo_path = "logo.jpeg"
    if os.path.exists(logo_path):
        with open(logo_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        logo_html = f'<img src="data:image/jpeg;base64,{b64}" style="width:90px;height:90px;border-radius:50%;object-fit:cover;border:3px solid rgba(108,99,255,0.6);margin-bottom:1rem;" />'
    else:
        logo_html = '<div style="font-size:4rem;margin-bottom:1rem;">🎓</div>'

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown(f"""
<div style="background:#1A1A2E;border:1px solid rgba(108,99,255,0.3);border-radius:24px;padding:2.5rem 2rem;box-shadow:0 20px 60px rgba(0,0,0,0.5);text-align:center;margin-top:4rem;">
    {logo_html}
    <div style="font-family:'Poppins',sans-serif;font-size:1.6rem;font-weight:800;background:linear-gradient(135deg,#6C63FF,#FF6584);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:0.25rem;">EduEvent Pro</div>
    <div style="color:#9090A8;font-size:0.85rem;margin-bottom:2rem;letter-spacing:0.05em;">COLLEGE EVENT MANAGEMENT SYSTEM</div>
</div>
""", unsafe_allow_html=True)

        with st.container():
            st.markdown("<br>", unsafe_allow_html=True)
            username = st.text_input("👤 Username", placeholder="Enter your username", key="login_user")
            password = st.text_input("🔒 Password", placeholder="Enter your password", type="password", key="login_pass")
            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("🚀 Sign In to Dashboard", use_container_width=True):
                if check_login(username, password):
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.login_time = str(datetime.now())
                    st.success("✅ Login successful! Redirecting...")
                    time.sleep(0.8)
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Please try again.")

            st.markdown("""
<div style="text-align:center;margin-top:1.5rem;color:#9090A8;font-size:0.78rem;">
    Secured with SHA-256 Encryption &nbsp;|&nbsp; Admin Access Only
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def get_logo_b64():
    for ext in ["logo.jpeg", "logo.jpg", "logo.png"]:
        if os.path.exists(ext):
            with open(ext, "rb") as f:
                return base64.b64encode(f.read()).decode(), ext.split(".")[-1]
    return None, None

def render_sidebar():
    logo_b64, ext = get_logo_b64()
    with st.sidebar:
        if logo_b64:
            mime = "jpeg" if ext in ["jpeg", "jpg"] else "png"
            st.markdown(f"""
<div style="text-align:center;padding:1rem 0 0.5rem;">
    <img src="data:image/{mime};base64,{logo_b64}" style="width:75px;height:75px;border-radius:50%;object-fit:cover;border:3px solid rgba(108,99,255,0.6);box-shadow:0 0 20px rgba(108,99,255,0.3);" />
    <div style="font-family:'Poppins',sans-serif;font-weight:800;font-size:1rem;background:linear-gradient(135deg,#6C63FF,#FF6584);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-top:0.5rem;">EduEvent Pro</div>
    <div style="color:#9090A8;font-size:0.7rem;letter-spacing:0.08em;">ADMIN PANEL</div>
</div>
""", unsafe_allow_html=True)
        else:
            st.markdown("""
<div style="text-align:center;padding:1rem 0 0.5rem;">
    <div style="font-size:3rem;">🎓</div>
    <div style="font-family:'Poppins',sans-serif;font-weight:800;font-size:1rem;background:linear-gradient(135deg,#6C63FF,#FF6584);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-top:0.5rem;">EduEvent Pro</div>
    <div style="color:#9090A8;font-size:0.7rem;letter-spacing:0.08em;">ADMIN PANEL</div>
</div>
""", unsafe_allow_html=True)

        st.markdown("<hr style='border-color:rgba(108,99,255,0.2);margin:0.5rem 0 1rem;'>", unsafe_allow_html=True)

        pages = {
            "📊 Dashboard": "Dashboard",
            "📅 Events": "Events",
            "➕ Create Event": "Create Event",
            "👥 Registrations": "Registrations",
            "📋 Tasks & Checklist": "Tasks",
            "🤝 Volunteers": "Volunteers",
            "💰 Budget Tracker": "Budget",
            "🏆 Sponsors": "Sponsors",
            "📣 Announcements": "Announcements",
            "⭐ Feedback & Ratings": "Feedback",
            "📆 Calendar View": "Calendar",
            "📊 Analytics": "Analytics",
            "🔔 Notifications": "Notifications",
            "⚙️ Settings": "Settings",
        }

        if "page" not in st.session_state:
            st.session_state.page = "Dashboard"

        notifications = load_data("notifications.json", [])
        unread = sum(1 for n in notifications if not n.get("read", True))

        for label, page_key in pages.items():
            is_active = st.session_state.page == page_key
            notif_dot = " 🔴" if page_key == "Notifications" and unread > 0 else ""
            active_style = "background:rgba(108,99,255,0.2);border-left:3px solid #6C63FF;" if is_active else ""

            if st.sidebar.button(
                f"{label}{notif_dot}",
                key=f"nav_{page_key}",
                use_container_width=True,
            ):
                st.session_state.page = page_key
                st.rerun()

        st.sidebar.markdown("<hr style='border-color:rgba(108,99,255,0.2);margin:1rem 0;'>", unsafe_allow_html=True)

        login_time = st.session_state.get("login_time", "")
        st.sidebar.markdown(f"""
<div style="color:#9090A8;font-size:0.75rem;text-align:center;padding:0.5rem;">
    👤 admin &nbsp;|&nbsp; Admin<br>
    🕐 {login_time[:16] if login_time else ''}
</div>
""", unsafe_allow_html=True)

        if st.sidebar.button("🚪 Logout", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

# ─────────────────────────────────────────────
# PAGES
# ─────────────────────────────────────────────

def page_dashboard():
    events = load_data("events.json", [])
    registrations = load_data("registrations.json", [])
    tasks = load_data("tasks.json", [])
    volunteers = load_data("volunteers.json", [])

    st.markdown('<div class="section-header">📊 Dashboard Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Welcome back, Admin! Here\'s your real-time event intelligence hub.</div>', unsafe_allow_html=True)

    # ── KPI Cards ──
    total_events = len(events)
    upcoming = sum(1 for e in events if e.get("status") == "Upcoming")
    total_reg = sum(e.get("registered", 0) for e in events)
    total_budget = sum(e.get("budget", 0) for e in events)
    total_expenses = sum(e.get("expenses", 0) for e in events)
    completed = sum(1 for e in events if e.get("status") == "Completed")

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    metrics = [
        (c1, "🗓️", total_events, "Total Events", "purple"),
        (c2, "⏳", upcoming, "Upcoming", "blue"),
        (c3, "✅", completed, "Completed", "green"),
        (c4, "👥", total_reg, "Registrations", "pink"),
        (c5, "💰", f"₹{total_budget:,.0f}", "Total Budget", "purple"),
        (c6, "📤", f"₹{total_expenses:,.0f}", "Total Spent", "pink"),
    ]
    for col, icon, val, label, cls in metrics:
        with col:
            st.markdown(f"""
<div class="metric-card {cls}">
    <div class="metric-icon">{icon}</div>
    <div class="metric-number">{val}</div>
    <div class="metric-label">{label}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts Row ──
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown("#### 📈 Events by Category")
        if events:
            cat_counts = {}
            for e in events:
                cat = e.get("category", "Other")
                cat_counts[cat] = cat_counts.get(cat, 0) + 1
            df_cat = pd.DataFrame(list(cat_counts.items()), columns=["Category", "Count"])
            fig = px.bar(
                df_cat.sort_values("Count", ascending=True),
                x="Count", y="Category", orientation="h",
                color="Count",
                color_continuous_scale=["#6C63FF", "#FF6584", "#43E97B"],
                template="plotly_dark",
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=10, b=0), showlegend=False,
                coloraxis_showscale=False, height=280,
            )
            fig.update_traces(marker_line_color="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No events yet.")

    with col_right:
        st.markdown("#### 🥧 Status Breakdown")
        if events:
            status_counts = {}
            for e in events:
                s = e.get("status", "Upcoming")
                status_counts[s] = status_counts.get(s, 0) + 1
            fig2 = go.Figure(data=[go.Pie(
                labels=list(status_counts.keys()),
                values=list(status_counts.values()),
                hole=0.55,
                marker=dict(colors=["#6C63FF", "#43E97B", "#FF6584", "#FFC107", "#4FACFE"]),
            )])
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=10, b=0), height=280,
                legend=dict(font=dict(color="#9090A8")),
                showlegend=True,
            )
            st.plotly_chart(fig2, use_container_width=True)

    # ── Budget vs Expense ──
    st.markdown("#### 💸 Budget vs Expense by Event")
    if events:
        names = [e["name"][:25] for e in events]
        budgets = [e.get("budget", 0) for e in events]
        expenses = [e.get("expenses", 0) for e in events]
        fig3 = go.Figure(data=[
            go.Bar(name="Budget", x=names, y=budgets, marker_color="#6C63FF"),
            go.Bar(name="Expense", x=names, y=expenses, marker_color="#FF6584"),
        ])
        fig3.update_layout(
            barmode="group", template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=280,
            legend=dict(font=dict(color="#9090A8")),
        )
        st.plotly_chart(fig3, use_container_width=True)

    # ── Upcoming Events + Activity ──
    c_upcoming, c_activity = st.columns([3, 2])

    with c_upcoming:
        st.markdown("#### 📅 Upcoming Events")
        upcoming_events = [e for e in events if e.get("status") == "Upcoming"]
        upcoming_events.sort(key=lambda x: x.get("date", ""))
        for e in upcoming_events[:4]:
            reg = e.get("registered", 0)
            cap = e.get("capacity", 1)
            pct = min(int(reg / cap * 100), 100)
            badge_cls = f"badge-{e.get('priority','low').lower()}"
            st.markdown(f"""
<div class="event-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;">
        <div class="event-card-title">{e['name']}</div>
        <span class="badge {badge_cls}">{e.get('priority','—')}</span>
    </div>
    <div class="event-meta">📆 {e['date']} &nbsp;|&nbsp; 🕐 {e.get('time','')} &nbsp;|&nbsp; 📍 {e['venue']}</div>
    <div class="event-meta">👥 {reg}/{cap} registered</div>
    <div class="progress-container"><div class="progress-fill" style="width:{pct}%"></div></div>
    <div style="font-size:0.75rem;color:#9090A8;margin-top:0.4rem;">{pct}% capacity filled</div>
</div>
""", unsafe_allow_html=True)

    with c_activity:
        st.markdown("#### 📋 Quick Stats")
        pending_tasks = sum(1 for t in tasks if not t.get("done", False))
        active_vols = len(volunteers)
        avg_rating = 0
        all_fb = [fb for e in events for fb in e.get("feedback", [])]
        if all_fb:
            avg_rating = sum(fb.get("rating", 0) for fb in all_fb) / len(all_fb)

        quick = [
            ("📋", "Pending Tasks", pending_tasks, "#FFC107"),
            ("🙋", "Volunteers", active_vols, "#43E97B"),
            ("⭐", "Avg Rating", f"{avg_rating:.1f}/5", "#6C63FF"),
            ("📣", "Events w/ Feedback", sum(1 for e in events if e.get("feedback")), "#FF6584"),
        ]
        for icon, label, val, color in quick:
            st.markdown(f"""
<div class="glass-card" style="margin-bottom:0.75rem;display:flex;align-items:center;gap:1rem;">
    <div style="font-size:1.8rem;">{icon}</div>
    <div>
        <div style="font-size:1.3rem;font-weight:700;color:{color};">{val}</div>
        <div style="font-size:0.8rem;color:#9090A8;">{label}</div>
    </div>
</div>
""", unsafe_allow_html=True)

def page_events():
    events = load_data("events.json", [])
    st.markdown('<div class="section-header">📅 Event Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Browse, search, filter and manage all college events.</div>', unsafe_allow_html=True)

    # ── Filters ──
    c1, c2, c3, c4 = st.columns([3, 2, 2, 2])
    with c1:
        search = st.text_input("🔍 Search events", placeholder="Name, venue, organizer...")
    with c2:
        filter_cat = st.selectbox("Category", ["All"] + CATEGORIES)
    with c3:
        filter_status = st.selectbox("Status", ["All"] + STATUS_OPTIONS)
    with c4:
        filter_dept = st.selectbox("Department", ["All"] + DEPARTMENTS)

    # Filter
    filtered = events
    if search:
        s = search.lower()
        filtered = [e for e in filtered if
                    s in e.get("name", "").lower() or
                    s in e.get("venue", "").lower() or
                    s in e.get("organizer", "").lower() or
                    s in e.get("description", "").lower()]
    if filter_cat != "All":
        filtered = [e for e in filtered if e.get("category") == filter_cat]
    if filter_status != "All":
        filtered = [e for e in filtered if e.get("status") == filter_status]
    if filter_dept != "All":
        filtered = [e for e in filtered if e.get("department") in [filter_dept, "All"]]

    st.markdown(f"<div style='color:#9090A8;margin-bottom:1rem;'>Showing {len(filtered)} event(s)</div>", unsafe_allow_html=True)

    if not filtered:
        st.info("No events match your filters.")
        return

    # ── View toggle ──
    view_mode = st.radio("View", ["Card View", "Table View"], horizontal=True)

    if view_mode == "Table View":
        df = pd.DataFrame([{
            "Name": e["name"],
            "Category": e.get("category", ""),
            "Date": e.get("date", ""),
            "Venue": e.get("venue", ""),
            "Status": e.get("status", ""),
            "Priority": e.get("priority", ""),
            "Registered": e.get("registered", 0),
            "Capacity": e.get("capacity", 0),
            "Budget (₹)": e.get("budget", 0),
        } for e in filtered])
        st.dataframe(df, use_container_width=True, hide_index=True)

        csv = df.to_csv(index=False).encode()
        st.download_button("📥 Export CSV", csv, "events.csv", "text/csv")
    else:
        for i in range(0, len(filtered), 2):
            cols = st.columns(2)
            for j, col in enumerate(cols):
                if i + j < len(filtered):
                    e = filtered[i + j]
                    with col:
                        render_event_card_full(e, events)

def render_event_card_full(e, all_events):
    reg = e.get("registered", 0)
    cap = e.get("capacity", 1)
    pct = min(int(reg / cap * 100), 100)
    status = e.get("status", "Upcoming")
    status_cls = f"badge-{status.lower()}"
    priority_cls = f"badge-{e.get('priority','low').lower()}"
    tags = e.get("tags", [])
    tags_html = " ".join([f'<span class="badge" style="background:rgba(108,99,255,0.15);color:#6C63FF;margin-right:4px;">{t}</span>' for t in tags])

    st.markdown(f"""
<div class="event-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.5rem;">
        <div class="event-card-title">{e['name']}</div>
        <div>
            <span class="badge {status_cls}">{status}</span>&nbsp;
            <span class="badge {priority_cls}">{e.get('priority','')}</span>
        </div>
    </div>
    <div class="event-meta" style="margin-top:0.5rem;">📂 {e.get('category','')} &nbsp;|&nbsp; 🏛️ {e.get('department','')}</div>
    <div class="event-meta">📆 {e.get('date','')} &nbsp;|&nbsp; 🕐 {e.get('time','')}–{e.get('end_time','')}</div>
    <div class="event-meta">📍 {e.get('venue','')} &nbsp;|&nbsp; 👤 {e.get('organizer','')}</div>
    <div style="margin:0.6rem 0;color:#C0C0D0;font-size:0.85rem;">{e.get('description','')[:140]}...</div>
    <div style="margin-bottom:0.5rem;">{tags_html}</div>
    <div class="event-meta">👥 {reg}/{cap} &nbsp;|&nbsp; 💰 Budget: ₹{e.get('budget',0):,} &nbsp;|&nbsp; 📤 Spent: ₹{e.get('expenses',0):,}</div>
    <div class="progress-container"><div class="progress-fill" style="width:{pct}%"></div></div>
    <div style="font-size:0.75rem;color:#9090A8;margin-top:0.3rem;">{pct}% capacity filled</div>
</div>
""", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("✏️ Edit", key=f"edit_{e['id']}"):
            st.session_state.editing_event = e["id"]
            st.session_state.page = "Create Event"
            st.rerun()
    with col2:
        new_status = st.selectbox("Status", STATUS_OPTIONS,
                                  index=STATUS_OPTIONS.index(status),
                                  key=f"status_{e['id']}")
        if new_status != status:
            for ev in all_events:
                if ev["id"] == e["id"]:
                    ev["status"] = new_status
            save_data("events.json", all_events)
            st.success("Status updated!")
            st.rerun()
    with col3:
        if st.button("🗑️ Delete", key=f"del_{e['id']}"):
            updated = [ev for ev in all_events if ev["id"] != e["id"]]
            save_data("events.json", updated)
            st.success("Event deleted.")
            st.rerun()

def page_create_event():
    events = load_data("events.json", [])
    editing_id = st.session_state.get("editing_event", None)
    editing_event = None
    if editing_id:
        editing_event = next((e for e in events if e["id"] == editing_id), None)

    title = "✏️ Edit Event" if editing_event else "➕ Create New Event"
    st.markdown(f'<div class="section-header">{title}</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Fill in the details below to create a comprehensive event entry.</div>', unsafe_allow_html=True)

    def v(field, default=""):
        return editing_event.get(field, default) if editing_event else default

    tab1, tab2, tab3 = st.tabs(["📋 Basic Info", "📍 Logistics", "💰 Budget & Tags"])

    with tab1:
        name = st.text_input("Event Name *", value=v("name"), placeholder="e.g., Annual Tech Symposium 2025")
        col1, col2 = st.columns(2)
        with col1:
            category = st.selectbox("Category *", CATEGORIES, index=CATEGORIES.index(v("category", "Academic")) if v("category", "Academic") in CATEGORIES else 0)
            department = st.selectbox("Department *", DEPARTMENTS, index=DEPARTMENTS.index(v("department", "All")) if v("department", "All") in DEPARTMENTS else 0)
        with col2:
            status = st.selectbox("Status", STATUS_OPTIONS, index=STATUS_OPTIONS.index(v("status", "Upcoming")) if v("status", "Upcoming") in STATUS_OPTIONS else 0)
            priority = st.selectbox("Priority", PRIORITY_OPTIONS, index=PRIORITY_OPTIONS.index(v("priority", "Medium")) if v("priority", "Medium") in PRIORITY_OPTIONS else 1)
        description = st.text_area("Description *", value=v("description"), height=130, placeholder="Describe the event...")
        col3, col4 = st.columns(2)
        with col3:
            organizer = st.text_input("Organizer Name *", value=v("organizer"), placeholder="e.g., CS Student Council")
        with col4:
            contact_email = st.text_input("Contact Email", value=v("contact_email"), placeholder="organizer@college.edu")

    with tab2:
        venue = st.selectbox("Venue *", VENUES, index=VENUES.index(v("venue", "Main Auditorium")) if v("venue", "Main Auditorium") in VENUES else 0)
        col1, col2, col3 = st.columns(3)
        with col1:
            default_date = datetime.strptime(v("date", str(date.today())), "%Y-%m-%d").date() if v("date") else date.today()
            event_date = st.date_input("Event Date *", value=default_date)
        with col2:
            start_time = st.time_input("Start Time", value=datetime.strptime(v("time", "09:00"), "%H:%M").time() if v("time") else datetime.strptime("09:00", "%H:%M").time())
        with col3:
            end_time = st.time_input("End Time", value=datetime.strptime(v("end_time", "17:00"), "%H:%M").time() if v("end_time") else datetime.strptime("17:00", "%H:%M").time())
        capacity = st.number_input("Capacity (max attendees)", min_value=1, max_value=100000, value=int(v("capacity", 100)))
        registered = st.number_input("Already Registered", min_value=0, max_value=int(capacity), value=int(v("registered", 0)))

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            budget = st.number_input("Total Budget (₹)", min_value=0, value=int(v("budget", 0)), step=1000)
        with col2:
            expenses = st.number_input("Expenses Spent (₹)", min_value=0, value=int(v("expenses", 0)), step=500)
        tags_str = st.text_input("Tags (comma-separated)", value=", ".join(v("tags", [])), placeholder="AI, Coding, Music...")
        tags = [t.strip() for t in tags_str.split(",") if t.strip()]

    st.markdown("<br>", unsafe_allow_html=True)
    col_save, col_cancel = st.columns([1, 4])
    with col_save:
        btn_label = "💾 Update Event" if editing_event else "🚀 Create Event"
        if st.button(btn_label, use_container_width=True):
            if not name or not organizer or not description:
                st.error("Please fill all required (*) fields.")
            else:
                event_obj = {
                    "id": editing_event["id"] if editing_event else str(uuid.uuid4()),
                    "name": name,
                    "category": category,
                    "department": department,
                    "venue": venue,
                    "date": str(event_date),
                    "time": str(start_time)[:5],
                    "end_time": str(end_time)[:5],
                    "description": description,
                    "organizer": organizer,
                    "contact_email": contact_email,
                    "capacity": int(capacity),
                    "registered": int(registered),
                    "status": status,
                    "priority": priority,
                    "budget": int(budget),
                    "expenses": int(expenses),
                    "tags": tags,
                    "image_url": v("image_url", ""),
                    "created_at": v("created_at", str(datetime.now())),
                    "announcements": v("announcements", []),
                    "feedback": v("feedback", []),
                }
                if editing_event:
                    events = [event_obj if e["id"] == editing_event["id"] else e for e in events]
                    st.success("✅ Event updated successfully!")
                else:
                    events.append(event_obj)
                    st.success("🎉 Event created successfully!")
                save_data("events.json", events)
                if "editing_event" in st.session_state:
                    del st.session_state["editing_event"]
                time.sleep(0.8)
                st.session_state.page = "Events"
                st.rerun()
    with col_cancel:
        if editing_event and st.button("❌ Cancel Edit"):
            del st.session_state["editing_event"]
            st.session_state.page = "Events"
            st.rerun()

def page_registrations():
    events = load_data("events.json", [])
    registrations = load_data("registrations.json", [])

    st.markdown('<div class="section-header">👥 Registration Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Register students, manage attendee lists, and track participation.</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📝 Register Student", "📋 All Registrations", "📊 Stats"])

    with tab1:
        st.markdown("#### 📝 New Registration")
        event_names = {e["id"]: e["name"] for e in events}
        selected_event_id = st.selectbox("Select Event", options=list(event_names.keys()),
                                         format_func=lambda x: event_names[x])
        selected_event = next((e for e in events if e["id"] == selected_event_id), {})

        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input("Student Name *")
            roll_no = st.text_input("Roll Number *")
            email = st.text_input("Email Address *")
        with col2:
            phone = st.text_input("Phone Number")
            dept = st.selectbox("Department", DEPARTMENTS[:-1])
            year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year", "PG", "PhD"])

        if st.button("✅ Register Student", use_container_width=True):
            if not student_name or not roll_no or not email:
                st.error("Please fill all required fields.")
            else:
                # Check duplicate
                dup = any(r["roll_no"] == roll_no and r["event_id"] == selected_event_id
                          for r in registrations)
                if dup:
                    st.warning("⚠️ This student is already registered for this event.")
                elif selected_event.get("registered", 0) >= selected_event.get("capacity", 0):
                    st.error("❌ Event is at full capacity!")
                else:
                    reg = {
                        "id": str(uuid.uuid4()),
                        "event_id": selected_event_id,
                        "event_name": selected_event.get("name", ""),
                        "student_name": student_name,
                        "roll_no": roll_no,
                        "email": email,
                        "phone": phone,
                        "department": dept,
                        "year": year,
                        "registered_at": str(datetime.now()),
                        "attended": False,
                    }
                    registrations.append(reg)
                    save_data("registrations.json", registrations)
                    # Update event count
                    for ev in events:
                        if ev["id"] == selected_event_id:
                            ev["registered"] = ev.get("registered", 0) + 1
                    save_data("events.json", events)
                    st.success(f"✅ {student_name} registered for {selected_event.get('name','')}")
                    st.rerun()

    with tab2:
        st.markdown("#### 📋 All Registrations")
        c1, c2 = st.columns(2)
        with c1:
            filter_event = st.selectbox("Filter by Event", ["All"] + [e["name"] for e in events])
        with c2:
            filter_year = st.selectbox("Filter by Year", ["All", "1st Year", "2nd Year", "3rd Year", "4th Year", "PG", "PhD"])

        filtered_regs = registrations
        if filter_event != "All":
            filtered_regs = [r for r in filtered_regs if r.get("event_name") == filter_event]
        if filter_year != "All":
            filtered_regs = [r for r in filtered_regs if r.get("year") == filter_year]

        if filtered_regs:
            df = pd.DataFrame([{
                "Name": r["student_name"],
                "Roll No": r["roll_no"],
                "Event": r["event_name"],
                "Department": r["department"],
                "Year": r["year"],
                "Email": r["email"],
                "Phone": r.get("phone", ""),
                "Registered At": r.get("registered_at", "")[:16],
                "Attended": "✅" if r.get("attended") else "❌",
            } for r in filtered_regs])
            st.dataframe(df, use_container_width=True, hide_index=True)
            csv = df.to_csv(index=False).encode()
            st.download_button("📥 Export CSV", csv, "registrations.csv", "text/csv")

            # Mark attendance
            st.markdown("#### ✅ Mark Attendance")
            roll_attend = st.text_input("Enter Roll No to mark attended")
            evt_attend = st.selectbox("Event", [e["name"] for e in events], key="attend_evt")
            if st.button("Mark as Attended"):
                for r in registrations:
                    if r["roll_no"] == roll_attend and r["event_name"] == evt_attend:
                        r["attended"] = True
                save_data("registrations.json", registrations)
                st.success("Attendance marked!")
                st.rerun()
        else:
            st.info("No registrations found.")

    with tab3:
        st.markdown("#### 📊 Registration Analytics")
        if registrations:
            dept_counts = {}
            for r in registrations:
                d = r.get("department", "Unknown")
                dept_counts[d] = dept_counts.get(d, 0) + 1
            df_dept = pd.DataFrame(list(dept_counts.items()), columns=["Department", "Count"])
            fig = px.pie(df_dept, names="Department", values="Count",
                         color_discrete_sequence=px.colors.qualitative.Plotly,
                         template="plotly_dark")
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=300, margin=dict(l=0,r=0,t=10,b=0))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No registration data yet.")

def page_tasks():
    tasks = load_data("tasks.json", [])
    events = load_data("events.json", [])

    st.markdown('<div class="section-header">📋 Tasks & Checklists</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Manage event preparation tasks, assign responsibilities, and track progress.</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📝 Add Task", "📋 Task Board"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            task_title = st.text_input("Task Title *")
            task_event = st.selectbox("Related Event", ["General"] + [e["name"] for e in events])
            task_priority = st.selectbox("Priority", PRIORITY_OPTIONS)
        with col2:
            task_assignee = st.text_input("Assigned To", placeholder="Name or role")
            task_due = st.date_input("Due Date", value=date.today() + timedelta(days=3))
            task_cat = st.selectbox("Task Category", ["Logistics", "Marketing", "Technical", "Finance", "Communication", "Other"])
        task_notes = st.text_area("Notes", placeholder="Any additional details...")

        if st.button("➕ Add Task", use_container_width=True):
            if not task_title:
                st.error("Task title is required.")
            else:
                tasks.append({
                    "id": str(uuid.uuid4()),
                    "title": task_title,
                    "event": task_event,
                    "priority": task_priority,
                    "assignee": task_assignee,
                    "due": str(task_due),
                    "category": task_cat,
                    "notes": task_notes,
                    "done": False,
                    "created_at": str(datetime.now()),
                })
                save_data("tasks.json", tasks)
                st.success("✅ Task added!")
                st.rerun()

    with tab2:
        col_filter1, col_filter2 = st.columns(2)
        with col_filter1:
            show_done = st.checkbox("Show Completed Tasks", value=True)
        with col_filter2:
            filter_priority = st.selectbox("Filter Priority", ["All"] + PRIORITY_OPTIONS)

        display_tasks = tasks
        if not show_done:
            display_tasks = [t for t in tasks if not t.get("done")]
        if filter_priority != "All":
            display_tasks = [t for t in tasks if t.get("priority") == filter_priority]

        if not display_tasks:
            st.info("No tasks found.")
        else:
            done_count = sum(1 for t in tasks if t.get("done"))
            total = len(tasks)
            pct = int(done_count / total * 100) if total else 0
            st.markdown(f"""
<div class="glass-card" style="margin-bottom:1rem;">
    <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;">
        <span style="color:#9090A8;">Overall Progress</span>
        <span style="color:#6C63FF;font-weight:700;">{done_count}/{total} tasks</span>
    </div>
    <div class="progress-container"><div class="progress-fill" style="width:{pct}%"></div></div>
</div>
""", unsafe_allow_html=True)

            for t in display_tasks:
                p_cls = f"badge-{t.get('priority','low').lower()}"
                done_style = "opacity:0.5;text-decoration:line-through;" if t.get("done") else ""
                col1, col2, col3 = st.columns([5, 1, 1])
                with col1:
                    st.markdown(f"""
<div class="event-card" style="{done_style}">
    <div style="display:flex;gap:0.5rem;align-items:center;flex-wrap:wrap;">
        <span style="font-weight:700;color:#fff;">{t['title']}</span>
        <span class="badge {p_cls}">{t.get('priority','')}</span>
        <span class="badge" style="background:rgba(255,255,255,0.05);color:#9090A8;">{t.get('category','')}</span>
    </div>
    <div class="event-meta" style="margin-top:0.4rem;">📅 Due: {t.get('due','')} &nbsp;|&nbsp; 👤 {t.get('assignee','Unassigned')} &nbsp;|&nbsp; 🎪 {t.get('event','General')}</div>
    {f'<div style="color:#9090A8;font-size:0.83rem;margin-top:0.3rem;">{t.get("notes","")}</div>' if t.get('notes') else ''}
</div>
""", unsafe_allow_html=True)
                with col2:
                    toggle_label = "↩️ Undo" if t.get("done") else "✅ Done"
                    if st.button(toggle_label, key=f"task_done_{t['id']}"):
                        for task in tasks:
                            if task["id"] == t["id"]:
                                task["done"] = not task["done"]
                        save_data("tasks.json", tasks)
                        st.rerun()
                with col3:
                    if st.button("🗑️", key=f"task_del_{t['id']}"):
                        tasks = [task for task in tasks if task["id"] != t["id"]]
                        save_data("tasks.json", tasks)
                        st.rerun()

def page_volunteers():
    volunteers = load_data("volunteers.json", [])
    events = load_data("events.json", [])

    st.markdown('<div class="section-header">🤝 Volunteer Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Recruit, assign, and manage volunteers for your events.</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["➕ Add Volunteer", "📋 Volunteer Directory"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            v_name = st.text_input("Volunteer Name *")
            v_email = st.text_input("Email *")
            v_phone = st.text_input("Phone")
            v_dept = st.selectbox("Department", DEPARTMENTS[:-1])
        with col2:
            v_year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year", "PG"])
            v_role = st.text_input("Role / Responsibility", placeholder="e.g., Stage Manager, Registration Desk")
            v_event = st.selectbox("Assigned Event", ["General"] + [e["name"] for e in events])
            v_skills = st.text_input("Skills", placeholder="e.g., Graphic Design, MC, Security")

        if st.button("➕ Add Volunteer", use_container_width=True):
            if not v_name or not v_email:
                st.error("Name and email are required.")
            else:
                volunteers.append({
                    "id": str(uuid.uuid4()),
                    "name": v_name,
                    "email": v_email,
                    "phone": v_phone,
                    "department": v_dept,
                    "year": v_year,
                    "role": v_role,
                    "event": v_event,
                    "skills": v_skills,
                    "added_at": str(datetime.now()),
                })
                save_data("volunteers.json", volunteers)
                st.success(f"✅ {v_name} added as volunteer!")
                st.rerun()

    with tab2:
        if not volunteers:
            st.info("No volunteers registered yet.")
        else:
            filter_event_v = st.selectbox("Filter by Event", ["All"] + [e["name"] for e in events], key="vol_filter")
            filtered_v = volunteers if filter_event_v == "All" else [v for v in volunteers if v.get("event") == filter_event_v]

            df = pd.DataFrame([{
                "Name": v["name"],
                "Email": v["email"],
                "Phone": v.get("phone", ""),
                "Department": v.get("department", ""),
                "Year": v.get("year", ""),
                "Role": v.get("role", ""),
                "Assigned Event": v.get("event", "General"),
                "Skills": v.get("skills", ""),
            } for v in filtered_v])
            st.dataframe(df, use_container_width=True, hide_index=True)
            csv = df.to_csv(index=False).encode()
            st.download_button("📥 Export Volunteers CSV", csv, "volunteers.csv", "text/csv")

            # Delete option
            del_name = st.selectbox("Remove Volunteer", ["—"] + [v["name"] for v in volunteers])
            if del_name != "—" and st.button("🗑️ Remove"):
                volunteers = [v for v in volunteers if v["name"] != del_name]
                save_data("volunteers.json", volunteers)
                st.success("Volunteer removed.")
                st.rerun()

def page_budget():
    events = load_data("events.json", [])

    st.markdown('<div class="section-header">💰 Budget Tracker</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Monitor financials, update expenses, and track budget utilization.</div>', unsafe_allow_html=True)

    total_budget = sum(e.get("budget", 0) for e in events)
    total_expense = sum(e.get("expenses", 0) for e in events)
    remaining = total_budget - total_expense
    util = int(total_expense / total_budget * 100) if total_budget else 0

    c1, c2, c3, c4 = st.columns(4)
    for col, icon, val, label, cls in [
        (c1, "💰", f"₹{total_budget:,.0f}", "Total Budget", "purple"),
        (c2, "📤", f"₹{total_expense:,.0f}", "Total Spent", "pink"),
        (c3, "💵", f"₹{remaining:,.0f}", "Remaining", "green"),
        (c4, "📊", f"{util}%", "Utilization", "blue"),
    ]:
        with col:
            st.markdown(f"""
<div class="metric-card {cls}">
    <div class="metric-icon">{icon}</div>
    <div class="metric-number">{val}</div>
    <div class="metric-label">{label}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Chart
    if events:
        df = pd.DataFrame([{
            "Event": e["name"][:20],
            "Budget": e.get("budget", 0),
            "Expenses": e.get("expenses", 0),
            "Remaining": max(0, e.get("budget", 0) - e.get("expenses", 0)),
        } for e in events])

        fig = go.Figure(data=[
            go.Bar(name="Budget", x=df["Event"], y=df["Budget"], marker_color="#6C63FF"),
            go.Bar(name="Expenses", x=df["Event"], y=df["Expenses"], marker_color="#FF6584"),
            go.Bar(name="Remaining", x=df["Event"], y=df["Remaining"], marker_color="#43E97B"),
        ])
        fig.update_layout(
            barmode="group", template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=320,
        )
        st.plotly_chart(fig, use_container_width=True)

    # Update expenses
    st.markdown("#### ✏️ Update Event Expenses")
    event_names = {e["id"]: e["name"] for e in events}
    sel_event_id = st.selectbox("Select Event", list(event_names.keys()),
                                format_func=lambda x: event_names[x])
    sel_event = next((e for e in events if e["id"] == sel_event_id), {})
    col1, col2 = st.columns(2)
    with col1:
        new_budget = st.number_input("Budget (₹)", value=int(sel_event.get("budget", 0)), step=1000)
    with col2:
        new_expense = st.number_input("Expenses (₹)", value=int(sel_event.get("expenses", 0)), step=500)
    if st.button("💾 Update Financials"):
        for e in events:
            if e["id"] == sel_event_id:
                e["budget"] = new_budget
                e["expenses"] = new_expense
        save_data("events.json", events)
        st.success("Financials updated!")
        st.rerun()

    # Table
    st.markdown("#### 📋 Event-wise Budget Summary")
    df2 = pd.DataFrame([{
        "Event": e["name"],
        "Category": e.get("category", ""),
        "Budget (₹)": e.get("budget", 0),
        "Expenses (₹)": e.get("expenses", 0),
        "Remaining (₹)": e.get("budget", 0) - e.get("expenses", 0),
        "Utilization (%)": round(e.get("expenses", 0) / e.get("budget", 1) * 100, 1) if e.get("budget") else 0,
    } for e in events])
    st.dataframe(df2, use_container_width=True, hide_index=True)
    csv = df2.to_csv(index=False).encode()
    st.download_button("📥 Export Budget Report", csv, "budget_report.csv", "text/csv")

def page_sponsors():
    sponsors = load_data("sponsors.json", [])
    events = load_data("events.json", [])

    st.markdown('<div class="section-header">🏆 Sponsor Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Manage sponsorships, track contributions, and maintain sponsor relationships.</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["➕ Add Sponsor", "📋 Sponsor Directory"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            s_name = st.text_input("Sponsor / Company Name *")
            s_contact = st.text_input("Contact Person")
            s_email = st.text_input("Email *")
            s_phone = st.text_input("Phone")
        with col2:
            s_type = st.selectbox("Sponsorship Type", ["Title Sponsor", "Co-Sponsor", "Associate Sponsor", "In-Kind", "Media Partner", "Other"])
            s_amount = st.number_input("Sponsorship Amount (₹)", min_value=0, step=1000)
            s_event = st.selectbox("Associated Event", ["All Events"] + [e["name"] for e in events])
            s_website = st.text_input("Website / Social")
        s_notes = st.text_area("Notes / Perks Offered", placeholder="Logo on banner, stall space, etc.")

        if st.button("➕ Add Sponsor", use_container_width=True):
            if not s_name or not s_email:
                st.error("Name and email required.")
            else:
                sponsors.append({
                    "id": str(uuid.uuid4()),
                    "name": s_name,
                    "contact": s_contact,
                    "email": s_email,
                    "phone": s_phone,
                    "type": s_type,
                    "amount": s_amount,
                    "event": s_event,
                    "website": s_website,
                    "notes": s_notes,
                    "added_at": str(datetime.now()),
                })
                save_data("sponsors.json", sponsors)
                st.success(f"✅ {s_name} added as sponsor!")
                st.rerun()

    with tab2:
        if not sponsors:
            st.info("No sponsors yet.")
        else:
            total_sponsorship = sum(s.get("amount", 0) for s in sponsors)
            st.markdown(f"""
<div class="glass-card" style="margin-bottom:1rem;">
    <span style="color:#43E97B;font-size:1.5rem;font-weight:800;">₹{total_sponsorship:,}</span>
    <span style="color:#9090A8;margin-left:0.5rem;">Total Sponsorship Value &nbsp;|&nbsp; {len(sponsors)} Sponsors</span>
</div>
""", unsafe_allow_html=True)
            df = pd.DataFrame([{
                "Sponsor": s["name"],
                "Type": s.get("type", ""),
                "Amount (₹)": s.get("amount", 0),
                "Contact": s.get("contact", ""),
                "Email": s.get("email", ""),
                "Event": s.get("event", ""),
            } for s in sponsors])
            st.dataframe(df, use_container_width=True, hide_index=True)
            csv = df.to_csv(index=False).encode()
            st.download_button("📥 Export Sponsors", csv, "sponsors.csv", "text/csv")

def page_announcements():
    events = load_data("events.json", [])
    notifications = load_data("notifications.json", [])

    st.markdown('<div class="section-header">📣 Announcements</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Post event-specific announcements and system-wide notifications.</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📢 Post Announcement", "🔔 All Notifications"])

    with tab1:
        ann_type = st.radio("Announcement For", ["Specific Event", "System-Wide"], horizontal=True)
        if ann_type == "Specific Event":
            event_names = {e["id"]: e["name"] for e in events}
            sel_id = st.selectbox("Select Event", list(event_names.keys()), format_func=lambda x: event_names[x])

        ann_title = st.text_input("Announcement Title *")
        ann_body = st.text_area("Announcement Body *", height=120)
        ann_notif_type = st.selectbox("Type", ["info", "success", "warning", "error"])

        if st.button("📢 Post Announcement", use_container_width=True):
            if not ann_title or not ann_body:
                st.error("Title and body are required.")
            else:
                notif = {
                    "id": str(uuid.uuid4()),
                    "message": f"[{ann_title}] {ann_body}",
                    "type": ann_notif_type,
                    "date": str(datetime.now()),
                    "read": False,
                }
                notifications.append(notif)
                save_data("notifications.json", notifications)

                if ann_type == "Specific Event":
                    for e in events:
                        if e["id"] == sel_id:
                            if "announcements" not in e:
                                e["announcements"] = []
                            e["announcements"].append({
                                "title": ann_title,
                                "body": ann_body,
                                "date": str(datetime.now()),
                            })
                    save_data("events.json", events)
                st.success("✅ Announcement posted!")
                st.rerun()

    with tab2:
        for n in reversed(notifications[-20:]):
            icon = {"info": "ℹ️", "success": "✅", "warning": "⚠️", "error": "❌"}.get(n.get("type"), "📣")
            read_style = "opacity:0.5;" if n.get("read") else ""
            col1, col2 = st.columns([8, 1])
            with col1:
                st.markdown(f"""
<div class="glass-card" style="margin-bottom:0.5rem;{read_style}">
    <div>{icon} {n['message']}</div>
    <div style="color:#9090A8;font-size:0.78rem;margin-top:0.3rem;">{n.get('date','')[:16]}</div>
</div>
""", unsafe_allow_html=True)
            with col2:
                if not n.get("read") and st.button("✓", key=f"read_{n['id']}"):
                    for notif in notifications:
                        if notif["id"] == n["id"]:
                            notif["read"] = True
                    save_data("notifications.json", notifications)
                    st.rerun()

def page_feedback():
    events = load_data("events.json", [])

    st.markdown('<div class="section-header">⭐ Feedback & Ratings</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Collect, view, and analyze attendee feedback and event ratings.</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📝 Submit Feedback", "📊 Feedback Analytics"])

    with tab1:
        event_names = {e["id"]: e["name"] for e in events}
        sel_id = st.selectbox("Event", list(event_names.keys()), format_func=lambda x: event_names[x])
        col1, col2 = st.columns(2)
        with col1:
            fb_name = st.text_input("Your Name")
            fb_roll = st.text_input("Roll Number")
        with col2:
            fb_rating = st.slider("Rating", 1, 5, 4)
            fb_aspect = st.selectbox("Rate Aspect", ["Overall", "Organization", "Content", "Venue", "Timing", "Hospitality"])
        fb_comment = st.text_area("Your Feedback", height=100, placeholder="Share your experience...")

        if st.button("📤 Submit Feedback", use_container_width=True):
            if not fb_comment:
                st.error("Please write feedback before submitting.")
            else:
                for e in events:
                    if e["id"] == sel_id:
                        if "feedback" not in e:
                            e["feedback"] = []
                        e["feedback"].append({
                            "name": fb_name or "Anonymous",
                            "roll": fb_roll,
                            "rating": fb_rating,
                            "aspect": fb_aspect,
                            "comment": fb_comment,
                            "date": str(date.today()),
                        })
                save_data("events.json", events)
                st.success("🙏 Thank you for your feedback!")
                st.rerun()

    with tab2:
        all_fb = [(e["name"], fb) for e in events for fb in e.get("feedback", [])]
        if not all_fb:
            st.info("No feedback submitted yet.")
            return

        avg_all = sum(fb["rating"] for _, fb in all_fb) / len(all_fb)
        st.markdown(f"""
<div class="glass-card" style="margin-bottom:1rem;text-align:center;">
    <div style="font-size:3rem;font-weight:800;background:linear-gradient(135deg,#6C63FF,#FF6584);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{avg_all:.2f} ⭐</div>
    <div style="color:#9090A8;">Overall Average Rating across {len(all_fb)} responses</div>
</div>
""", unsafe_allow_html=True)

        # Per-event rating
        event_ratings = {}
        for e in events:
            fbs = e.get("feedback", [])
            if fbs:
                event_ratings[e["name"][:25]] = sum(f["rating"] for f in fbs) / len(fbs)
        if event_ratings:
            df = pd.DataFrame(list(event_ratings.items()), columns=["Event", "Avg Rating"])
            fig = px.bar(df.sort_values("Avg Rating"),
                         x="Avg Rating", y="Event", orientation="h",
                         color="Avg Rating", range_color=[1, 5],
                         color_continuous_scale=["#FF6584", "#FFC107", "#43E97B"],
                         template="plotly_dark")
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                              margin=dict(l=0,r=0,t=10,b=0), height=280, coloraxis_showscale=False)
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### 💬 Recent Feedback Comments")
        for ev_name, fb in reversed(all_fb[-15:]):
            stars = "⭐" * fb["rating"]
            st.markdown(f"""
<div class="glass-card" style="margin-bottom:0.6rem;">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;">
        <div>
            <span style="font-weight:700;color:#fff;">{fb.get('name','Anonymous')}</span>
            <span style="color:#9090A8;margin-left:0.5rem;font-size:0.8rem;">on {ev_name}</span>
        </div>
        <span>{stars}</span>
    </div>
    <div style="color:#C0C0D0;margin-top:0.4rem;font-size:0.88rem;">"{fb.get('comment','')}"</div>
    <div style="color:#9090A8;font-size:0.75rem;margin-top:0.3rem;">{fb.get('date','')} &nbsp;|&nbsp; {fb.get('aspect','Overall')}</div>
</div>
""", unsafe_allow_html=True)

def page_calendar():
    events = load_data("events.json", [])
    st.markdown('<div class="section-header">📆 Calendar View</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Visual calendar to see all events at a glance.</div>', unsafe_allow_html=True)

    selected_month = st.selectbox("Select Month", range(1, 13),
                                  index=datetime.now().month - 1,
                                  format_func=lambda m: calendar.month_name[m])
    selected_year = st.number_input("Year", min_value=2020, max_value=2030, value=datetime.now().year)

    cal = calendar.Calendar(firstweekday=6)
    month_days = cal.monthdayscalendar(selected_year, selected_month)

    event_dates = {}
    for e in events:
        edate = e.get("date", "")
        if edate:
            try:
                d = datetime.strptime(edate, "%Y-%m-%d")
                if d.month == selected_month and d.year == selected_year:
                    event_dates.setdefault(d.day, []).append(e)
            except Exception:
                pass

    days_header = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    header_html = "".join([f'<th style="padding:0.5rem;color:#9090A8;font-size:0.8rem;text-align:center;border:1px solid rgba(108,99,255,0.15);">{d}</th>' for d in days_header])

    rows_html = ""
    for week in month_days:
        row = ""
        for day in week:
            if day == 0:
                row += '<td style="background:rgba(0,0,0,0.2);border:1px solid rgba(108,99,255,0.1);height:80px;vertical-align:top;padding:0.3rem;"></td>'
            else:
                day_events = event_dates.get(day, [])
                is_today = (day == datetime.now().day and selected_month == datetime.now().month and selected_year == datetime.now().year)
                day_bg = "rgba(108,99,255,0.2)" if is_today else "rgba(26,26,46,0.8)"
                day_border = "rgba(108,99,255,0.6)" if is_today else "rgba(108,99,255,0.15)"
                events_html = ""
                for ev in day_events[:2]:
                    events_html += f'<div style="background:rgba(108,99,255,0.3);border-radius:4px;padding:1px 4px;font-size:0.68rem;color:#C0C0FF;margin-top:2px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;">{ev["name"][:15]}</div>'
                if len(day_events) > 2:
                    events_html += f'<div style="font-size:0.65rem;color:#9090A8;margin-top:2px;">+{len(day_events)-2} more</div>'
                row += f'<td style="background:{day_bg};border:1px solid {day_border};height:80px;vertical-align:top;padding:0.4rem;width:14%;">' \
                       f'<div style="font-weight:700;color:{"#6C63FF" if is_today else "#fff"};font-size:0.85rem;">{day}</div>{events_html}</td>'
        rows_html += f"<tr>{row}</tr>"

    st.markdown(f"""
<div style="overflow-x:auto;">
<table style="width:100%;border-collapse:collapse;border-radius:12px;overflow:hidden;">
    <thead><tr>{header_html}</tr></thead>
    <tbody>{rows_html}</tbody>
</table>
</div>
""", unsafe_allow_html=True)

    # List events for selected month
    month_events = [e for e in events if e.get("date", "").startswith(f"{selected_year}-{selected_month:02d}")]
    if month_events:
        st.markdown(f"<br>#### 📋 {calendar.month_name[selected_month]} {selected_year} Events", unsafe_allow_html=True)
        for e in sorted(month_events, key=lambda x: x.get("date", "")):
            s_cls = f"badge-{e.get('status','upcoming').lower()}"
            st.markdown(f"""
<div class="event-card">
    <span style="font-weight:700;">{e['date']} — {e['name']}</span>
    &nbsp;<span class="badge {s_cls}">{e.get('status','')}</span>
    <div class="event-meta">📍 {e.get('venue','')} &nbsp;|&nbsp; 🕐 {e.get('time','')}</div>
</div>
""", unsafe_allow_html=True)

def page_analytics():
    events = load_data("events.json", [])
    registrations = load_data("registrations.json", [])
    tasks = load_data("tasks.json", [])

    st.markdown('<div class="section-header">📊 Advanced Analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Deep insights into event performance, registrations, and trends.</div>', unsafe_allow_html=True)

    if not events:
        st.info("No events data to analyze.")
        return

    tab1, tab2, tab3 = st.tabs(["📈 Event Trends", "👥 Registration Insights", "💰 Financial Analytics"])

    with tab1:
        # Registration fill rates
        df_fill = pd.DataFrame([{
            "Event": e["name"][:20],
            "Fill Rate (%)": round(e.get("registered", 0) / max(e.get("capacity", 1), 1) * 100, 1),
        } for e in events])
        fig = px.bar(df_fill.sort_values("Fill Rate (%)"), x="Fill Rate (%)", y="Event",
                     orientation="h", color="Fill Rate (%)",
                     color_continuous_scale=["#FF6584", "#FFC107", "#43E97B"],
                     template="plotly_dark", title="Event Fill Rate (%)")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          margin=dict(l=0,r=0,t=30,b=0), coloraxis_showscale=False, height=300)
        st.plotly_chart(fig, use_container_width=True)

        # Events by month
        month_event_count = {}
        for e in events:
            try:
                m = datetime.strptime(e.get("date", ""), "%Y-%m-%d").strftime("%b %Y")
                month_event_count[m] = month_event_count.get(m, 0) + 1
            except Exception:
                pass
        if month_event_count:
            df_m = pd.DataFrame(list(month_event_count.items()), columns=["Month", "Events"])
            fig2 = px.line(df_m, x="Month", y="Events", markers=True,
                           color_discrete_sequence=["#6C63FF"], template="plotly_dark",
                           title="Events per Month")
            fig2.update_traces(line_width=3, marker_size=8)
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               margin=dict(l=0,r=0,t=30,b=0), height=260)
            st.plotly_chart(fig2, use_container_width=True)

        # Task completion
        done = sum(1 for t in tasks if t.get("done"))
        not_done = len(tasks) - done
        fig3 = go.Figure(data=[go.Pie(
            labels=["Done", "Pending"],
            values=[done, not_done],
            hole=0.5,
            marker=dict(colors=["#43E97B", "#FF6584"]),
        )])
        fig3.update_layout(title_text="Task Completion", paper_bgcolor="rgba(0,0,0,0)",
                            margin=dict(l=0,r=0,t=40,b=0), height=260,
                            legend=dict(font=dict(color="#9090A8")))
        st.plotly_chart(fig3, use_container_width=True)

    with tab2:
        if registrations:
            # Dept distribution
            dept_map = {}
            for r in registrations:
                d = r.get("department", "Unknown")
                dept_map[d] = dept_map.get(d, 0) + 1
            df_d = pd.DataFrame(list(dept_map.items()), columns=["Dept", "Count"])
            fig4 = px.bar(df_d.sort_values("Count", ascending=False), x="Dept", y="Count",
                          color="Count", color_continuous_scale=["#4FACFE", "#6C63FF"],
                          template="plotly_dark", title="Registrations by Department")
            fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               margin=dict(l=0,r=0,t=30,b=60), coloraxis_showscale=False, height=300)
            st.plotly_chart(fig4, use_container_width=True)

            # Year distribution
            year_map = {}
            for r in registrations:
                y = r.get("year", "Unknown")
                year_map[y] = year_map.get(y, 0) + 1
            df_y = pd.DataFrame(list(year_map.items()), columns=["Year", "Count"])
            fig5 = px.pie(df_y, names="Year", values="Count", hole=0.4,
                          color_discrete_sequence=px.colors.qualitative.Pastel,
                          template="plotly_dark", title="Registrations by Year")
            fig5.update_layout(paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=0,r=0,t=30,b=0), height=280)
            st.plotly_chart(fig5, use_container_width=True)
        else:
            st.info("No registration data yet.")

    with tab3:
        budgets = [e.get("budget", 0) for e in events]
        expenses = [e.get("expenses", 0) for e in events]
        names = [e["name"][:20] for e in events]

        fig6 = make_subplots(rows=1, cols=2,
                              subplot_titles=["Budget vs Expense", "Expense Utilization (%)"],
                              specs=[[{"type": "bar"}, {"type": "scatter"}]])
        fig6.add_trace(go.Bar(name="Budget", x=names, y=budgets, marker_color="#6C63FF"), row=1, col=1)
        fig6.add_trace(go.Bar(name="Expenses", x=names, y=expenses, marker_color="#FF6584"), row=1, col=1)
        utils = [round(e / max(b, 1) * 100, 1) for b, e in zip(budgets, expenses)]
        fig6.add_trace(go.Scatter(x=names, y=utils, mode="lines+markers",
                                   marker_color="#43E97B", line_width=3, marker_size=8,
                                   name="Utilization %"), row=1, col=2)
        fig6.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)", height=320,
                            margin=dict(l=0,r=0,t=40,b=0))
        st.plotly_chart(fig6, use_container_width=True)

        # Scatter: budget vs attendance
        fig7 = px.scatter(
            x=budgets, y=[e.get("registered", 0) for e in events],
            size=budgets, color=names,
            labels={"x": "Budget (₹)", "y": "Registrations"},
            title="Budget vs Registrations",
            template="plotly_dark",
        )
        fig7.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                            margin=dict(l=0,r=0,t=30,b=0), height=300, showlegend=False)
        st.plotly_chart(fig7, use_container_width=True)

def page_notifications():
    notifications = load_data("notifications.json", [])
    st.markdown('<div class="section-header">🔔 Notifications</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">System-wide alerts and announcements.</div>', unsafe_allow_html=True)

    unread = [n for n in notifications if not n.get("read")]
    read = [n for n in notifications if n.get("read")]

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"<div style='color:#9090A8;'>🔴 {len(unread)} unread &nbsp;|&nbsp; ✅ {len(read)} read</div>", unsafe_allow_html=True)
    with col2:
        if st.button("✅ Mark All as Read"):
            for n in notifications:
                n["read"] = True
            save_data("notifications.json", notifications)
            st.rerun()

    st.markdown("#### 🔴 Unread")
    if not unread:
        st.markdown('<div class="glass-card" style="color:#9090A8;text-align:center;">All caught up! 🎉</div>', unsafe_allow_html=True)
    for n in reversed(unread):
        icon = {"info": "ℹ️", "success": "✅", "warning": "⚠️", "error": "❌"}.get(n.get("type"), "📣")
        col1, col2 = st.columns([8, 1])
        with col1:
            st.markdown(f"""
<div class="glass-card" style="margin-bottom:0.5rem;border-left:3px solid #6C63FF;">
    <div>{icon} {n['message']}</div>
    <div style="color:#9090A8;font-size:0.78rem;margin-top:0.3rem;">{n.get('date','')[:16]}</div>
</div>
""", unsafe_allow_html=True)
        with col2:
            if st.button("✓", key=f"n_read_{n['id']}"):
                for notif in notifications:
                    if notif["id"] == n["id"]:
                        notif["read"] = True
                save_data("notifications.json", notifications)
                st.rerun()

    st.markdown("#### ✅ Read")
    for n in reversed(read[-10:]):
        icon = {"info": "ℹ️", "success": "✅", "warning": "⚠️", "error": "❌"}.get(n.get("type"), "📣")
        st.markdown(f"""
<div class="glass-card" style="margin-bottom:0.4rem;opacity:0.5;">
    <div>{icon} {n['message']}</div>
    <div style="color:#9090A8;font-size:0.75rem;margin-top:0.2rem;">{n.get('date','')[:16]}</div>
</div>
""", unsafe_allow_html=True)

def page_settings():
    st.markdown('<div class="section-header">⚙️ Settings & Administration</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">System configuration and data management.</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["👤 Profile", "🗄️ Data Management", "ℹ️ System Info"])

    with tab1:
        st.markdown("#### 👤 Admin Profile")
        st.markdown(f"""
<div class="glass-card">
    <div style="font-size:1.1rem;font-weight:700;color:#fff;">Administrator</div>
    <div style="color:#9090A8;margin-top:0.3rem;">Username: admin</div>
    <div style="color:#9090A8;">Login Time: {st.session_state.get('login_time','')[:16]}</div>
    <div style="color:#43E97B;margin-top:0.5rem;">✅ Active Session</div>
</div>
""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🔒 Change Password")
        st.text_input("Current Password", type="password", key="curr_pass")
        st.text_input("New Password", type="password", key="new_pass")
        st.text_input("Confirm New Password", type="password", key="conf_pass")
        if st.button("🔒 Update Password"):
            st.info("Password update requires backend configuration in production.")

    with tab2:
        st.markdown("#### 🗄️ Data Management")
        events = load_data("events.json", [])
        regs = load_data("registrations.json", [])
        tasks = load_data("tasks.json", [])

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
<div class="glass-card" style="text-align:center;">
    <div style="font-size:2rem;font-weight:800;color:#6C63FF;">{len(events)}</div>
    <div style="color:#9090A8;">Events</div>
</div>
""", unsafe_allow_html=True)
            if events:
                csv = pd.DataFrame(events).to_csv(index=False).encode()
                st.download_button("📥 Export Events", csv, "all_events.csv", "text/csv")
        with col2:
            st.markdown(f"""
<div class="glass-card" style="text-align:center;">
    <div style="font-size:2rem;font-weight:800;color:#FF6584;">{len(regs)}</div>
    <div style="color:#9090A8;">Registrations</div>
</div>
""", unsafe_allow_html=True)
            if regs:
                csv2 = pd.DataFrame(regs).to_csv(index=False).encode()
                st.download_button("📥 Export Registrations", csv2, "all_registrations.csv", "text/csv")
        with col3:
            st.markdown(f"""
<div class="glass-card" style="text-align:center;">
    <div style="font-size:2rem;font-weight:800;color:#43E97B;">{len(tasks)}</div>
    <div style="color:#9090A8;">Tasks</div>
</div>
""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.warning("⚠️ Danger Zone")
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🗑️ Clear All Registrations"):
                save_data("registrations.json", [])
                st.success("All registrations cleared.")
        with col_b:
            if st.button("🗑️ Clear All Tasks"):
                save_data("tasks.json", [])
                st.success("All tasks cleared.")

    with tab3:
        st.markdown("#### ℹ️ System Information")
        st.markdown(f"""
<div class="glass-card">
    <table style="width:100%;border-collapse:collapse;">
        <tr><td style="padding:0.5rem;color:#9090A8;border-bottom:1px solid rgba(108,99,255,0.1);">Application</td><td style="padding:0.5rem;color:#fff;border-bottom:1px solid rgba(108,99,255,0.1);">EduEvent Pro — College Event Management System</td></tr>
        <tr><td style="padding:0.5rem;color:#9090A8;border-bottom:1px solid rgba(108,99,255,0.1);">Framework</td><td style="padding:0.5rem;color:#fff;border-bottom:1px solid rgba(108,99,255,0.1);">Python Streamlit</td></tr>
        <tr><td style="padding:0.5rem;color:#9090A8;border-bottom:1px solid rgba(108,99,255,0.1);">Version</td><td style="padding:0.5rem;color:#fff;border-bottom:1px solid rgba(108,99,255,0.1);">2.0.0</td></tr>
        <tr><td style="padding:0.5rem;color:#9090A8;border-bottom:1px solid rgba(108,99,255,0.1);">Storage</td><td style="padding:0.5rem;color:#fff;border-bottom:1px solid rgba(108,99,255,0.1);">JSON File Storage (upgradeable to SQL/NoSQL)</td></tr>
        <tr><td style="padding:0.5rem;color:#9090A8;border-bottom:1px solid rgba(108,99,255,0.1);">Authentication</td><td style="padding:0.5rem;color:#fff;border-bottom:1px solid rgba(108,99,255,0.1);">SHA-256 Password Hashing</td></tr>
        <tr><td style="padding:0.5rem;color:#9090A8;">Data Directory</td><td style="padding:0.5rem;color:#fff;">./data/</td></tr>
    </table>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def main():
    inject_css()
    init_data()

    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        login_page()
        return

    render_sidebar()

    page = st.session_state.get("page", "Dashboard")
    pages = {
        "Dashboard": page_dashboard,
        "Events": page_events,
        "Create Event": page_create_event,
        "Registrations": page_registrations,
        "Tasks": page_tasks,
        "Volunteers": page_volunteers,
        "Budget": page_budget,
        "Sponsors": page_sponsors,
        "Announcements": page_announcements,
        "Feedback": page_feedback,
        "Calendar": page_calendar,
        "Analytics": page_analytics,
        "Notifications": page_notifications,
        "Settings": page_settings,
    }

    func = pages.get(page, page_dashboard)
    func()

if __name__ == "__main__":
    main()