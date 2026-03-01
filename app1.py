"""
╔══════════════════════════════════════════════════════════════╗
║         EduEvent Pro — Industry-Level CEMS v3.0             ║
║         College Event Management System                      ║
║         Built with Python Streamlit                          ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json, os, hashlib, base64, uuid, time, re, csv, io, math
from datetime import datetime, timedelta, date
from collections import defaultdict
import calendar as cal_module
import random

# ══════════════════════════════════════════════════════════════
# PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="EduEvent Pro | CEMS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════
# CONSTANTS & CONFIG
# ══════════════════════════════════════════════════════════════
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

CREDENTIALS = {
    "admin": hashlib.sha256("admin@123".encode()).hexdigest(),
}

ROLE_PERMISSIONS = {
    "admin":      ["all"],
    "coordinator":["events","registrations","tasks","volunteers","announcements","feedback"],
    "viewer":     ["events","feedback","calendar"],
}

CATEGORIES = ["Academic","Cultural","Sports","Technical","Workshop","Seminar",
               "Hackathon","Competition","Social","Career Fair","Research",
               "Alumni","Orientation","Farewell","Exhibition","Debate","Quiz","Other"]

DEPARTMENTS = ["Computer Science","Mechanical Engineering","Electrical Engineering",
               "Civil Engineering","Business Administration","Arts & Humanities",
               "Science","Law","Medicine","Architecture","Design","Music","All"]

VENUES = ["Main Auditorium","Seminar Hall A","Seminar Hall B","Sports Ground",
          "Cafeteria Hall","Library Conference Room","Open Amphitheater",
          "Lab Block 1","Lab Block 2","Innovation Center","Board Room","Virtual/Online"]

STATUS_OPTIONS  = ["Upcoming","Ongoing","Completed","Cancelled","Postponed","Draft"]
PRIORITY_OPTIONS= ["Low","Medium","High","Critical"]
TICKET_TYPES    = ["Free","Paid","Invite-Only","Limited"]

COLORS = {
    "primary":"#7C3AED", "secondary":"#EC4899", "accent":"#10B981",
    "info":"#3B82F6",    "warning":"#F59E0B",   "danger":"#EF4444",
    "dark":"#0D0D1A",    "card":"#12122A",       "border":"rgba(124,58,237,0.3)",
}

# ══════════════════════════════════════════════════════════════
# DATA LAYER
# ══════════════════════════════════════════════════════════════
def load(filename, default=None):
    path = os.path.join(DATA_DIR, filename)
    if os.path.exists(path):
        with open(path,"r") as f:
            return json.load(f)
    return default if default is not None else []

def save(filename, data):
    with open(os.path.join(DATA_DIR, filename),"w") as f:
        json.dump(data, f, indent=2, default=str)

def init_data():
    """Seed all JSON stores with rich demo data on first launch."""

    files = {
        "events.json": _seed_events,
        "registrations.json": lambda: [],
        "tasks.json": _seed_tasks,
        "volunteers.json": _seed_volunteers,
        "sponsors.json": _seed_sponsors,
        "notifications.json": _seed_notifications,
        "venues.json": _seed_venues,
        "certificates.json": lambda: [],
        "gallery.json": lambda: [],
        "polls.json": _seed_polls,
        "resources.json": _seed_resources,
        "audit_log.json": lambda: [],
        "checklist_templates.json": _seed_checklist_templates,
        "email_templates.json": _seed_email_templates,
        "report_schedules.json": lambda: [],
        "qr_data.json": lambda: [],
    }
    for fname, seeder in files.items():
        if not os.path.exists(os.path.join(DATA_DIR, fname)):
            save(fname, seeder())

def _seed_events():
    base = date.today()
    events = [
        {
            "id": str(uuid.uuid4()),
            "name": "Annual Tech Symposium 2025",
            "category": "Technical",
            "department": "Computer Science",
            "venue": "Main Auditorium",
            "date": str(base + timedelta(days=15)),
            "time": "09:00", "end_time": "17:00",
            "description": "A grand showcase of student innovations, AI/ML projects, and tech demos. Features keynotes from industry leaders, panel discussions, and live project exhibitions.",
            "organizer": "CS Student Council",
            "contact_email": "techsymp@college.edu",
            "contact_phone": "+91 98765 43210",
            "capacity": 500, "registered": 312,
            "status": "Upcoming", "priority": "High",
            "ticket_type": "Free",
            "budget": 85000, "expenses": 42000,
            "tags": ["AI","Machine Learning","Web Dev","IoT"],
            "chief_guest": "Dr. Ananya Krishnan, CTO - TechCorp India",
            "sponsors": ["TechCorp India","DevSolutions"],
            "sub_events": ["Paper Presentation","Project Expo","Tech Quiz","Hackathon"],
            "registration_deadline": str(base + timedelta(days=12)),
            "website": "https://techsymp.college.edu",
            "created_at": str(datetime.now()),
            "announcements": [
                {"title":"Speaker Announced","body":"Proud to announce Dr. Ananya Krishnan as our keynote!","date":str(datetime.now()-timedelta(days=2))},
            ],
            "feedback": [],
            "attendance_marked": False,
            "certificates_issued": False,
            "media_links": [],
            "risk_level": "Low",
            "approval_status": "Approved",
            "coordinator": "Rahul Verma",
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Cultural Night Extravaganza",
            "category": "Cultural",
            "department": "All",
            "venue": "Open Amphitheater",
            "date": str(base + timedelta(days=7)),
            "time": "18:00", "end_time": "22:00",
            "description": "A spectacular evening of cultural diversity with classical dance, western music, drama, stand-up comedy, and fashion show.",
            "organizer": "Cultural Committee",
            "contact_email": "culture@college.edu",
            "contact_phone": "+91 87654 32109",
            "capacity": 800, "registered": 756,
            "status": "Upcoming", "priority": "High",
            "ticket_type": "Free",
            "budget": 120000, "expenses": 98000,
            "tags": ["Dance","Music","Drama","Fashion"],
            "chief_guest": "Padma Shri Meenakshi Sundaram",
            "sponsors": ["CulturalArts Foundation"],
            "sub_events": ["Classical Dance","Western Music","Drama","Stand-up Comedy","Fashion Show"],
            "registration_deadline": str(base + timedelta(days=5)),
            "website": "",
            "created_at": str(datetime.now()),
            "announcements": [],
            "feedback": [],
            "attendance_marked": False,
            "certificates_issued": False,
            "media_links": [],
            "risk_level": "Low",
            "approval_status": "Approved",
            "coordinator": "Priya Singh",
        },
        {
            "id": str(uuid.uuid4()),
            "name": "National Hackathon 2025",
            "category": "Hackathon",
            "department": "Computer Science",
            "venue": "Lab Block 1",
            "date": str(base - timedelta(days=5)),
            "time": "08:00", "end_time": "08:00",
            "description": "48-hour hackathon attracting participants from 50+ colleges nationwide. Theme: AI for Social Good. Prize pool ₹5,00,000.",
            "organizer": "Innovation Cell",
            "contact_email": "hackathon@college.edu",
            "contact_phone": "+91 76543 21098",
            "capacity": 300, "registered": 298,
            "status": "Completed", "priority": "Critical",
            "ticket_type": "Free",
            "budget": 200000, "expenses": 185000,
            "tags": ["Coding","AI","Innovation","Prizes"],
            "chief_guest": "Mr. Vikram Nair, Founder - StartupHub",
            "sponsors": ["TechCorp India","CloudNine","ByteForce"],
            "sub_events": ["Ideathon","Prototype Phase","Final Pitch","Networking"],
            "registration_deadline": str(base - timedelta(days=10)),
            "website": "https://hackathon.college.edu",
            "created_at": str(datetime.now()),
            "announcements": [
                {"title":"Winners Announced!","body":"Team CodeCraft wins the Grand Prize of ₹2,00,000!","date":str(datetime.now()-timedelta(days=4))},
            ],
            "feedback": [
                {"name":"Raj Kumar","roll":"CS21001","rating":5,"aspect":"Overall","comment":"Best hackathon experience! World-class organization.","date":str(date.today()-timedelta(days=3))},
                {"name":"Priya Sharma","roll":"CS21045","rating":4,"aspect":"Organization","comment":"Very well managed. Minor food delay but overall great.","date":str(date.today()-timedelta(days=3))},
                {"name":"Arjun Mehta","roll":"ME21012","rating":5,"aspect":"Content","comment":"Loved the problem statements. Very industry-relevant.","date":str(date.today()-timedelta(days=2))},
                {"name":"Sneha Roy","roll":"IT21033","rating":4,"aspect":"Venue","comment":"Lab infrastructure was excellent.","date":str(date.today()-timedelta(days=2))},
            ],
            "attendance_marked": True,
            "certificates_issued": True,
            "media_links": [],
            "risk_level": "Medium",
            "approval_status": "Approved",
            "coordinator": "Dr. Anil Kumar",
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Spring Career Fair 2025",
            "category": "Career Fair",
            "department": "All",
            "venue": "Main Auditorium",
            "date": str(base + timedelta(days=30)),
            "time": "10:00", "end_time": "16:00",
            "description": "Meet 60+ top recruiters from Fortune 500 companies. Explore internships, PPOs, and full-time opportunities across sectors.",
            "organizer": "Placement Cell",
            "contact_email": "placement@college.edu",
            "contact_phone": "+91 65432 10987",
            "capacity": 1200, "registered": 874,
            "status": "Upcoming", "priority": "Critical",
            "ticket_type": "Invite-Only",
            "budget": 200000, "expenses": 55000,
            "tags": ["Jobs","Internships","Networking","Placement"],
            "chief_guest": "HR Heads from TCS, Infosys, Google",
            "sponsors": [],
            "sub_events": ["Resume Workshop","Mock Interview","Company Stalls","Group Discussion"],
            "registration_deadline": str(base + timedelta(days=25)),
            "website": "",
            "created_at": str(datetime.now()),
            "announcements": [],
            "feedback": [],
            "attendance_marked": False,
            "certificates_issued": False,
            "media_links": [],
            "risk_level": "Low",
            "approval_status": "Approved",
            "coordinator": "Prof. Meera Iyer",
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Annual Sports Championship",
            "category": "Sports",
            "department": "All",
            "venue": "Sports Ground",
            "date": str(base + timedelta(days=20)),
            "time": "07:00", "end_time": "18:00",
            "description": "5-day inter-department sports championships. Events: Cricket, Football, Basketball, Volleyball, Athletics, Badminton, Chess, Table Tennis.",
            "organizer": "Sports Committee",
            "contact_email": "sports@college.edu",
            "contact_phone": "+91 54321 09876",
            "capacity": 600, "registered": 423,
            "status": "Upcoming", "priority": "Medium",
            "ticket_type": "Free",
            "budget": 80000, "expenses": 28000,
            "tags": ["Cricket","Football","Athletics","Basketball"],
            "chief_guest": "Olympian Ravi Shankar",
            "sponsors": ["SportsPro","FitGear India"],
            "sub_events": ["Cricket","Football","Basketball","Volleyball","Athletics","Chess"],
            "registration_deadline": str(base + timedelta(days=15)),
            "website": "",
            "created_at": str(datetime.now()),
            "announcements": [],
            "feedback": [],
            "attendance_marked": False,
            "certificates_issued": False,
            "media_links": [],
            "risk_level": "Medium",
            "approval_status": "Approved",
            "coordinator": "Coach Rajendra Prasad",
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Research Colloquium 2025",
            "category": "Research",
            "department": "All",
            "venue": "Seminar Hall A",
            "date": str(base + timedelta(days=45)),
            "time": "10:00", "end_time": "17:00",
            "description": "Annual research paper presentations, poster sessions, and panel discussions by faculty and PhD scholars.",
            "organizer": "Research Cell",
            "contact_email": "research@college.edu",
            "contact_phone": "+91 43210 98765",
            "capacity": 200, "registered": 87,
            "status": "Upcoming", "priority": "Medium",
            "ticket_type": "Free",
            "budget": 50000, "expenses": 8000,
            "tags": ["Research","PhD","Publications","Innovation"],
            "chief_guest": "Prof. Sunder Rajan, IIT Bombay",
            "sponsors": [],
            "sub_events": ["Paper Presentation","Poster Session","Panel Discussion","Awards"],
            "registration_deadline": str(base + timedelta(days=40)),
            "website": "",
            "created_at": str(datetime.now()),
            "announcements": [],
            "feedback": [],
            "attendance_marked": False,
            "certificates_issued": False,
            "media_links": [],
            "risk_level": "Low",
            "approval_status": "Pending",
            "coordinator": "Dr. Sunita Reddy",
        },
    ]
    return events

def _seed_tasks():
    base = date.today()
    categories = ["Logistics","Marketing","Technical","Finance","Communication","Decoration","Security","Catering"]
    tasks = []
    sample = [
        ("Book AV equipment for Main Auditorium","Logistics","High","Rahul Verma", 3),
        ("Design event poster & social media banners","Marketing","High","Design Team", 5),
        ("Confirm caterer for 500 guests","Catering","Critical","Priya Singh", 2),
        ("Send invitation emails to speakers","Communication","High","Secretary", 4),
        ("Prepare registration desk setup","Logistics","Medium","Volunteers Head", 8),
        ("Create event WhatsApp/Telegram group","Communication","Low","PR Team", 1),
        ("Arrange security personnel for venue","Security","High","Security Officer", 10),
        ("Order prizes and trophies","Finance","High","Treasurer", 7),
        ("Setup live streaming equipment","Technical","Critical","AV Team", 6),
        ("Print certificates in advance","Logistics","Medium","Printing Team", 12),
        ("Coordinate with college newspaper","Marketing","Low","Media Team", 9),
        ("Prepare emergency medical station","Logistics","Critical","Medical Team", 5),
    ]
    for title, cat, priority, assignee, days_due in sample:
        tasks.append({
            "id": str(uuid.uuid4()),
            "title": title,
            "event": "General",
            "category": cat,
            "priority": priority,
            "assignee": assignee,
            "due": str(base + timedelta(days=days_due)),
            "notes": "",
            "done": random.choice([True, False, False]),
            "created_at": str(datetime.now()),
            "sub_tasks": [],
            "comments": [],
            "attachments": [],
        })
    return tasks

def _seed_volunteers():
    names = [
        ("Arjun Mehta","CS","3rd Year"),("Sunita Reddy","EC","2nd Year"),
        ("Kiran Kumar","ME","3rd Year"),("Deepa Nair","BA","2nd Year"),
        ("Rohit Sharma","IT","4th Year"),("Pooja Iyer","CS","3rd Year"),
        ("Varun Das","Civil","2nd Year"),("Anjali Pillai","Design","3rd Year"),
    ]
    roles = ["Registration Desk","Stage Manager","Technical Support","Photography","MC/Anchor","Security","Hospitality","Social Media"]
    volunteers = []
    for i, (name, dept, year) in enumerate(names):
        volunteers.append({
            "id": str(uuid.uuid4()),
            "name": name,
            "email": f"{name.lower().replace(' ','.')}@college.edu",
            "phone": f"+91 9{random.randint(1000000000,9999999999)}",
            "department": dept,
            "year": year,
            "role": roles[i % len(roles)],
            "event": "General",
            "skills": "Communication, Leadership",
            "hours_committed": random.randint(4,20),
            "hours_completed": random.randint(0,10),
            "rating": round(random.uniform(3.5,5.0),1),
            "status": random.choice(["Active","Active","Active","On Leave"]),
            "joined_at": str(datetime.now()),
            "emergency_contact": "",
            "tshirt_size": random.choice(["S","M","L","XL"]),
        })
    return volunteers

def _seed_sponsors():
    sponsors = [
        {"name":"TechCorp India","type":"Title Sponsor","amount":150000,"contact":"Anil Gupta","email":"anil@techcorp.in","phone":"+91 98001 23456","event":"Annual Tech Symposium 2025","website":"techcorp.in","tier":"Platinum","status":"Confirmed","perks":"Logo on all materials, 2 stalls, 5 passes","notes":""},
        {"name":"DevSolutions Pvt Ltd","type":"Co-Sponsor","amount":75000,"contact":"Ritu Agarwal","email":"ritu@devsolutions.com","phone":"+91 98002 34567","event":"Annual Tech Symposium 2025","website":"devsolutions.com","tier":"Gold","status":"Confirmed","perks":"Logo on banner, 1 stall","notes":""},
        {"name":"SportsPro Equipment","type":"In-Kind","amount":40000,"contact":"Vikram Singh","email":"vikram@sportspro.com","phone":"+91 98003 45678","event":"Annual Sports Championship","website":"sportspro.com","tier":"Silver","status":"Confirmed","perks":"Banner placement","notes":"Providing sports equipment worth ₹40,000"},
        {"name":"CloudNine Technologies","type":"Associate Sponsor","amount":50000,"contact":"Neha Sharma","email":"neha@cloudnine.io","phone":"+91 98004 56789","event":"National Hackathon 2025","website":"cloudnine.io","tier":"Gold","status":"Invoice Sent","perks":"Mention in certificates","notes":""},
    ]
    return [{"id":str(uuid.uuid4()), **s, "added_at":str(datetime.now())} for s in sponsors]

def _seed_notifications():
    return [
        {"id":str(uuid.uuid4()),"title":"Cultural Night Almost Full!","message":"Cultural Night has 756/800 registrations. Only 44 spots left!","type":"warning","category":"Registration","priority":"High","date":str(datetime.now()),"read":False,"event_id":"","action_url":""},
        {"id":str(uuid.uuid4()),"title":"Hackathon Winners Announced","message":"Team CodeCraft wins the Grand Prize. Certificates being processed.","type":"success","category":"Event","priority":"Medium","date":str(datetime.now()-timedelta(hours=2)),"read":False,"event_id":"","action_url":""},
        {"id":str(uuid.uuid4()),"title":"Budget Alert: Hackathon","message":"Hackathon expenses (₹1,85,000) at 92.5% of budget (₹2,00,000).","type":"danger","category":"Budget","priority":"Critical","date":str(datetime.now()-timedelta(hours=5)),"read":False,"event_id":"","action_url":""},
        {"id":str(uuid.uuid4()),"title":"New Sponsor Confirmed","message":"CloudNine Technologies confirmed ₹50,000 sponsorship for Hackathon.","type":"info","category":"Sponsor","priority":"Medium","date":str(datetime.now()-timedelta(days=1)),"read":True,"event_id":"","action_url":""},
        {"id":str(uuid.uuid4()),"title":"Research Colloquium Pending Approval","message":"Research Colloquium 2025 awaiting admin approval.","type":"warning","category":"Approval","priority":"High","date":str(datetime.now()-timedelta(days=1)),"read":True,"event_id":"","action_url":""},
    ]

def _seed_venues():
    return [
        {"id":str(uuid.uuid4()),"name":"Main Auditorium","capacity":1000,"facilities":["Stage","AV System","AC","Wi-Fi","Green Room","Parking"],"contact":"Facility Manager","booking_status":"Available","floor":"Ground"},
        {"id":str(uuid.uuid4()),"name":"Open Amphitheater","capacity":1500,"facilities":["Open Stage","Lighting","Seating","Parking"],"contact":"Outdoor Team","booking_status":"Available","floor":"Ground"},
        {"id":str(uuid.uuid4()),"name":"Seminar Hall A","capacity":200,"facilities":["Projector","AC","Podium","Whiteboard","Wi-Fi"],"contact":"Admin Office","booking_status":"Available","floor":"1st"},
        {"id":str(uuid.uuid4()),"name":"Sports Ground","capacity":3000,"facilities":["Ground","Track","Scoreboard","Equipment Room","Flood Lights"],"contact":"Sports Officer","booking_status":"Available","floor":"Ground"},
        {"id":str(uuid.uuid4()),"name":"Innovation Center","capacity":150,"facilities":["3D Printers","VR Lab","Servers","Workstations","Lounge"],"contact":"Innovation Cell","booking_status":"Booked","floor":"3rd"},
    ]

def _seed_polls():
    return [
        {
            "id": str(uuid.uuid4()),
            "question": "Which venue do you prefer for the farewell party?",
            "options": ["Main Auditorium","Cafeteria Hall","Open Amphitheater","Hotel Venue"],
            "votes": {"Main Auditorium":45,"Cafeteria Hall":23,"Open Amphitheater":67,"Hotel Venue":31},
            "event": "General",
            "active": True,
            "created_at": str(datetime.now()),
            "ends_at": str(date.today() + timedelta(days=3)),
        },
        {
            "id": str(uuid.uuid4()),
            "question": "Best time slot for the Workshop on AI?",
            "options": ["9 AM - 12 PM","2 PM - 5 PM","6 PM - 9 PM","Weekend Morning"],
            "votes": {"9 AM - 12 PM":88,"2 PM - 5 PM":54,"6 PM - 9 PM":12,"Weekend Morning":95},
            "event": "Workshop",
            "active": True,
            "created_at": str(datetime.now()),
            "ends_at": str(date.today() + timedelta(days=5)),
        }
    ]

def _seed_resources():
    return [
        {"id":str(uuid.uuid4()),"name":"Event Planning Checklist 2025","type":"PDF","size":"245 KB","url":"","category":"Templates","uploaded_by":"Admin","date":str(date.today()),"description":"Comprehensive checklist for event planning"},
        {"id":str(uuid.uuid4()),"name":"Sponsorship Proposal Template","type":"DOCX","size":"128 KB","url":"","category":"Templates","uploaded_by":"Admin","date":str(date.today()),"description":"Ready-to-use sponsor proposal"},
        {"id":str(uuid.uuid4()),"name":"Certificate Design v3","type":"PNG","size":"1.2 MB","url":"","category":"Design Assets","uploaded_by":"Design Team","date":str(date.today()),"description":"Certificate template for events"},
    ]

def _seed_checklist_templates():
    return [
        {
            "id": str(uuid.uuid4()),
            "name": "Pre-Event Checklist",
            "items": [
                "Confirm venue booking","Finalize speakers/performers","Send invitations",
                "Setup registration system","Confirm catering","Arrange AV equipment",
                "Brief volunteers","Prepare contingency plan","Send reminders to registrants",
                "Print event materials",
            ]
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Day-of-Event Checklist",
            "items": [
                "Arrive 2 hours early","Setup registration desks","Test AV equipment",
                "Brief all volunteers","Arrange seating","Setup welcome banner",
                "Confirm catering delivery","Medical station ready","Security in place",
                "Social media updates live",
            ]
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Post-Event Checklist",
            "items": [
                "Collect attendance data","Send thank-you emails","Collect feedback forms",
                "Issue certificates","Submit financial report","Archive event media",
                "Write event summary report","Acknowledge sponsors","Update website",
                "Debrief with team",
            ]
        }
    ]

def _seed_email_templates():
    return [
        {"id":str(uuid.uuid4()),"name":"Event Invitation","subject":"You're Invited: {{event_name}}","body":"Dear {{name}},\n\nWe are delighted to invite you to {{event_name}} on {{date}} at {{venue}}.\n\nPlease register at your earliest convenience.\n\nBest Regards,\n{{organizer}}","tags":["invitation","general"]},
        {"id":str(uuid.uuid4()),"name":"Registration Confirmation","subject":"Registration Confirmed: {{event_name}}","body":"Dear {{name}},\n\nYour registration for {{event_name}} has been confirmed!\n\nEvent Details:\n📅 Date: {{date}}\n📍 Venue: {{venue}}\n🕐 Time: {{time}}\n\nYour Registration ID: {{reg_id}}\n\nSee you there!\n{{organizer}}","tags":["confirmation","registration"]},
        {"id":str(uuid.uuid4()),"name":"Certificate Issued","subject":"Your Certificate is Ready: {{event_name}}","body":"Dear {{name}},\n\nCongratulations! Your participation certificate for {{event_name}} is ready.\n\nThank you for your participation.\n\n{{organizer}}","tags":["certificate","post-event"]},
        {"id":str(uuid.uuid4()),"name":"Event Reminder","subject":"Reminder: {{event_name}} is Tomorrow!","body":"Dear {{name}},\n\nThis is a friendly reminder that {{event_name}} is scheduled for tomorrow, {{date}} at {{venue}}.\n\nWe look forward to seeing you!\n\n{{organizer}}","tags":["reminder","communication"]},
    ]

def log_audit(action, details, user="admin"):
    logs = load("audit_log.json", [])
    logs.append({
        "id": str(uuid.uuid4()),
        "timestamp": str(datetime.now()),
        "user": user,
        "action": action,
        "details": details,
    })
    save("audit_log.json", logs[-500:])  # keep last 500

# ══════════════════════════════════════════════════════════════
# CSS — PREMIUM DARK LUXURY AESTHETIC
# ══════════════════════════════════════════════════════════════
def inject_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ─── Disabled ─── */
/* Note: Space Grotesk used intentionally as system display; Syne for hero headings */

:root {
  --p: #7C3AED; --s: #EC4899; --a: #10B981; --i: #3B82F6; --w: #F59E0B; --d: #EF4444;
  --bg: #070711; --surface: #0E0E1E; --card: #121228; --card2: #161630;
  --border: rgba(124,58,237,0.25); --border2: rgba(255,255,255,0.06);
  --text: #E8E8FF; --muted: #7070A0; --subtle: rgba(232,232,255,0.04);
  --glow: 0 0 40px rgba(124,58,237,0.15);
  --shadow: 0 8px 32px rgba(0,0,0,0.6);
  --r: 16px; --r2: 12px; --r3: 8px;
}

/* ─── Global Reset ─── */
html, body, [class*="css"] {
    font-family:'Space Grotesk',sans-serif;
    background:var(--bg) !important;
    color:var(--text);
}
.main { background:var(--bg) !important; }
.main .block-container { padding:1.5rem 2rem 3rem; max-width:1500px; }
section[data-testid="stSidebar"] > div { background:var(--surface) !important; border-right:1px solid var(--border2); }
#MainMenu, footer, header { visibility:hidden; }
.stDeployButton { display:none; }

/* ─── Scrollbar ─── */
::-webkit-scrollbar { width:5px; height:5px; }
::-webkit-scrollbar-track { background:var(--bg); }
::-webkit-scrollbar-thumb { background:var(--p); border-radius:3px; }

/* ─── Sidebar ─── */
.sidebar-logo-wrap { text-align:center; padding:1.5rem 0 1rem; }
.sidebar-logo-wrap img { width:70px;height:70px;border-radius:50%;object-fit:cover;
    border:2px solid rgba(124,58,237,0.5);box-shadow:0 0 24px rgba(124,58,237,0.3); }
.sidebar-brand { font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:800;
    background:linear-gradient(135deg,#7C3AED,#EC4899);-webkit-background-clip:text;-webkit-text-fill-color:transparent; }
.sidebar-tagline { color:var(--muted);font-size:0.65rem;letter-spacing:0.12em;text-transform:uppercase; }
.sidebar-divider { border:none;border-top:1px solid var(--border2);margin:0.75rem 0; }
.sidebar-section { color:var(--muted);font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;
    padding:0.25rem 0.75rem;margin-top:0.5rem; }

/* ─── Nav Buttons Override ─── */
[data-testid="stSidebar"] .stButton button {
    background:transparent !important;
    border:none !important;
    border-radius:var(--r3) !important;
    color:var(--muted) !important;
    font-size:0.88rem !important;
    font-weight:500 !important;
    text-align:left !important;
    padding:0.6rem 0.75rem !important;
    width:100% !important;
    transition:all 0.2s !important;
    justify-content:flex-start !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background:rgba(124,58,237,0.12) !important;
    color:var(--text) !important;
    transform:none !important;
    box-shadow:none !important;
}

/* ─── Main Buttons ─── */
.main .stButton button {
    background:linear-gradient(135deg,#7C3AED,#9333EA) !important;
    color:#fff !important; border:none !important;
    border-radius:var(--r3) !important;
    font-weight:600 !important;
    transition:all 0.25s ease !important;
    font-family:'Space Grotesk',sans-serif !important;
}
.main .stButton button:hover {
    transform:translateY(-2px) !important;
    box-shadow:0 8px 24px rgba(124,58,237,0.4) !important;
}
.main .stDownloadButton button {
    background:linear-gradient(135deg,#10B981,#059669) !important;
    color:#fff !important;
}

/* ─── Inputs ─── */
.stTextInput input, .stTextArea textarea, .stNumberInput input,
.stDateInput input, .stTimeInput input, .stSelectbox > div > div {
    background:var(--card2) !important;
    border:1px solid var(--border2) !important;
    border-radius:var(--r3) !important;
    color:var(--text) !important;
    font-family:'Space Grotesk',sans-serif !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color:rgba(124,58,237,0.6) !important;
    box-shadow:0 0 0 3px rgba(124,58,237,0.1) !important;
    outline:none !important;
}

/* ─── Tabs ─── */
.stTabs [data-baseweb="tab-list"] {
    background:var(--card) !important;
    border-radius:var(--r2) !important;
    padding:0.3rem !important;
    gap:0.2rem !important;
    border:1px solid var(--border2) !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius:var(--r3) !important;
    color:var(--muted) !important;
    font-weight:600 !important;
    font-size:0.85rem !important;
    padding:0.45rem 1rem !important;
    transition:all 0.2s !important;
}
.stTabs [aria-selected="true"] {
    background:linear-gradient(135deg,#7C3AED,#9333EA) !important;
    color:#fff !important;
}

/* ─── Dataframe ─── */
.stDataFrame { border-radius:var(--r2); overflow:hidden; border:1px solid var(--border2); }
.stDataFrame th { background:var(--card2) !important; color:var(--muted) !important; font-size:0.78rem !important; text-transform:uppercase; letter-spacing:0.06em; }
.stDataFrame td { background:var(--card) !important; color:var(--text) !important; font-size:0.85rem !important; }

/* ─── Metric ─── */
[data-testid="stMetric"] { background:var(--card); border:1px solid var(--border2); border-radius:var(--r); padding:1rem; }
[data-testid="stMetricLabel"] { color:var(--muted) !important; font-size:0.75rem !important; text-transform:uppercase; letter-spacing:0.06em; }
[data-testid="stMetricValue"] { color:var(--text) !important; font-family:'Syne',sans-serif !important; font-size:1.6rem !important; }

/* ─── Alerts ─── */
.stSuccess, .stError, .stWarning, .stInfo { border-radius:var(--r2) !important; }

/* ─── Progress ─── */
.stProgress > div > div { background:var(--card2) !important; border-radius:50px !important; }
.stProgress > div > div > div { background:linear-gradient(90deg,#7C3AED,#EC4899) !important; border-radius:50px !important; }

/* ─── Checkbox / Radio ─── */
.stCheckbox label, .stRadio label { color:var(--text) !important; font-size:0.88rem !important; }

/* ──────────────────────────────────────── */
/* CUSTOM COMPONENTS                        */
/* ──────────────────────────────────────── */

/* Hero header */
.page-hero {
    padding:1.5rem 0 0.5rem;
    border-bottom:1px solid var(--border2);
    margin-bottom:1.5rem;
}
.page-hero h1 {
    font-family:'Syne',sans-serif;
    font-size:1.75rem;
    font-weight:800;
    background:linear-gradient(135deg,#C4B5FD,#FBCFE8);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
    margin:0 0 0.2rem;
    line-height:1.15;
}
.page-hero p { color:var(--muted); font-size:0.85rem; margin:0; }

/* KPI card */
.kpi-card {
    background:var(--card);
    border:1px solid var(--border2);
    border-radius:var(--r);
    padding:1.25rem 1.5rem;
    position:relative;
    overflow:hidden;
    transition:all 0.3s ease;
    height:100%;
}
.kpi-card::after {
    content:'';position:absolute;top:0;left:0;right:0;height:2px;
}
.kpi-card.purple::after { background:linear-gradient(90deg,#7C3AED,#9333EA); }
.kpi-card.pink::after   { background:linear-gradient(90deg,#EC4899,#F43F5E); }
.kpi-card.green::after  { background:linear-gradient(90deg,#10B981,#059669); }
.kpi-card.blue::after   { background:linear-gradient(90deg,#3B82F6,#2563EB); }
.kpi-card.amber::after  { background:linear-gradient(90deg,#F59E0B,#D97706); }
.kpi-card.red::after    { background:linear-gradient(90deg,#EF4444,#DC2626); }
.kpi-card:hover { transform:translateY(-3px); box-shadow:0 12px 40px rgba(0,0,0,0.5); border-color:var(--border); }
.kpi-icon { font-size:1.5rem; margin-bottom:0.5rem; }
.kpi-val { font-family:'Syne',sans-serif;font-size:2.1rem;font-weight:800;line-height:1;margin-bottom:0.25rem; color:#fff; }
.kpi-label { color:var(--muted);font-size:0.72rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:600; }
.kpi-delta { font-size:0.78rem;margin-top:0.4rem; }
.kpi-delta.up { color:#10B981; }
.kpi-delta.down { color:#EF4444; }

/* Event card */
.ev-card {
    background:var(--card);
    border:1px solid var(--border2);
    border-radius:var(--r);
    padding:1.25rem;
    margin-bottom:0.75rem;
    transition:all 0.25s;
    position:relative;
    overflow:hidden;
}
.ev-card:hover { border-color:rgba(124,58,237,0.4); box-shadow:0 8px 32px rgba(0,0,0,0.4); transform:translateY(-1px); }
.ev-card-left-bar {
    position:absolute;top:0;left:0;width:3px;height:100%;
}
.ev-card-left-bar.purple { background:linear-gradient(180deg,#7C3AED,#9333EA); }
.ev-card-left-bar.pink   { background:linear-gradient(180deg,#EC4899,#F43F5E); }
.ev-card-left-bar.green  { background:linear-gradient(180deg,#10B981,#059669); }
.ev-card-left-bar.blue   { background:linear-gradient(180deg,#3B82F6,#2563EB); }
.ev-card-left-bar.amber  { background:linear-gradient(180deg,#F59E0B,#D97706); }
.ev-card-title { font-weight:700;font-size:1rem;color:#fff;margin-bottom:0.3rem; }
.ev-meta { font-size:0.8rem;color:var(--muted);margin-bottom:0.15rem; }

/* Badges */
.badge {
    display:inline-flex;align-items:center;gap:0.25rem;
    padding:0.2rem 0.65rem;border-radius:50px;
    font-size:0.72rem;font-weight:700;letter-spacing:0.04em;
    border:1px solid currentColor;
}
.b-purple { color:#A78BFA; background:rgba(167,139,250,0.12); }
.b-pink   { color:#F9A8D4; background:rgba(249,168,212,0.12); }
.b-green  { color:#6EE7B7; background:rgba(110,231,183,0.12); }
.b-blue   { color:#93C5FD; background:rgba(147,197,253,0.12); }
.b-amber  { color:#FCD34D; background:rgba(252,211,77,0.12); }
.b-red    { color:#FCA5A5; background:rgba(252,165,165,0.12); }
.b-gray   { color:#94A3B8; background:rgba(148,163,184,0.1); }

/* Status → badge mapping */
.s-Upcoming   { color:#A78BFA;background:rgba(167,139,250,0.12);border-color:rgba(167,139,250,0.3); }
.s-Ongoing    { color:#6EE7B7;background:rgba(110,231,183,0.12);border-color:rgba(110,231,183,0.3); }
.s-Completed  { color:#94A3B8;background:rgba(148,163,184,0.1);border-color:rgba(148,163,184,0.2); }
.s-Cancelled  { color:#FCA5A5;background:rgba(252,165,165,0.1);border-color:rgba(252,165,165,0.25); }
.s-Postponed  { color:#FCD34D;background:rgba(252,211,77,0.12);border-color:rgba(252,211,77,0.3); }
.s-Draft      { color:#94A3B8;background:rgba(148,163,184,0.08);border-color:rgba(148,163,184,0.15); }

/* Priority badge */
.p-Critical { color:#FCA5A5;background:rgba(252,165,165,0.12);border-color:rgba(252,165,165,0.35); }
.p-High     { color:#FCD34D;background:rgba(252,211,77,0.12);border-color:rgba(252,211,77,0.3); }
.p-Medium   { color:#93C5FD;background:rgba(147,197,253,0.12);border-color:rgba(147,197,253,0.3); }
.p-Low      { color:#6EE7B7;background:rgba(110,231,183,0.12);border-color:rgba(110,231,183,0.3); }

/* Progress bar */
.prog-wrap { background:rgba(255,255,255,0.06);border-radius:50px;height:6px;overflow:hidden;margin-top:0.5rem; }
.prog-fill { height:100%;border-radius:50px;background:linear-gradient(90deg,#7C3AED,#EC4899);transition:width 0.5s ease; }
.prog-fill.green { background:linear-gradient(90deg,#10B981,#059669); }
.prog-fill.amber { background:linear-gradient(90deg,#F59E0B,#D97706); }
.prog-fill.red   { background:linear-gradient(90deg,#EF4444,#DC2626); }

/* Glass card */
.glass {
    background:rgba(255,255,255,0.03);
    backdrop-filter:blur(12px);
    border:1px solid var(--border2);
    border-radius:var(--r);
    padding:1.25rem;
}

/* Activity feed item */
.feed-item {
    display:flex;gap:0.75rem;align-items:flex-start;
    padding:0.75rem 0;border-bottom:1px solid var(--border2);
}
.feed-dot { width:8px;height:8px;border-radius:50%;flex-shrink:0;margin-top:5px; }

/* Stat row */
.stat-row {
    display:flex;align-items:center;justify-content:space-between;
    padding:0.7rem 0;border-bottom:1px solid var(--border2);
}
.stat-row:last-child { border-bottom:none; }

/* Section title */
.sec-title { font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:#fff;margin-bottom:1rem; }

/* Notification item */
.notif-item {
    background:var(--card2);border:1px solid var(--border2);border-radius:var(--r2);
    padding:0.85rem 1rem;margin-bottom:0.5rem;
    border-left:3px solid transparent;transition:all 0.2s;
}
.notif-item.unread { border-left-color:#7C3AED; }
.notif-item:hover { border-color:rgba(124,58,237,0.3); }
.notif-title { font-weight:600;font-size:0.88rem;color:#fff; }
.notif-body { font-size:0.8rem;color:var(--muted);margin-top:0.2rem; }
.notif-time { font-size:0.72rem;color:var(--muted);margin-top:0.3rem; }

/* Timeline */
.tl-item { display:flex;gap:1rem;position:relative;padding-bottom:1.25rem; }
.tl-line { display:flex;flex-direction:column;align-items:center; }
.tl-dot { width:10px;height:10px;border-radius:50%;background:var(--p);flex-shrink:0;margin-top:3px;box-shadow:0 0 0 3px rgba(124,58,237,0.2); }
.tl-connector { flex:1;width:1px;background:var(--border2);margin-top:4px; }
.tl-body { background:var(--card);border:1px solid var(--border2);border-radius:var(--r2);padding:0.75rem 1rem;flex:1; }

/* Calendar cell */
.cal-header { display:grid;grid-template-columns:repeat(7,1fr);gap:2px;margin-bottom:2px; }
.cal-day-name { text-align:center;font-size:0.7rem;font-weight:600;color:var(--muted);text-transform:uppercase;padding:0.4rem; }
.cal-grid { display:grid;grid-template-columns:repeat(7,1fr);gap:2px; }
.cal-cell { min-height:72px;background:var(--card);border:1px solid var(--border2);border-radius:6px;padding:0.35rem;font-size:0.75rem;vertical-align:top;transition:all 0.2s; }
.cal-cell:hover { border-color:rgba(124,58,237,0.4); }
.cal-cell.today { border-color:rgba(124,58,237,0.6);background:rgba(124,58,237,0.08); }
.cal-cell.empty { background:transparent;border-color:transparent; }
.cal-date { font-weight:700;color:#fff;font-size:0.78rem; }
.cal-date.today-num { color:#A78BFA; }
.cal-event-pill { background:rgba(124,58,237,0.25);border-radius:3px;padding:1px 5px;font-size:0.65rem;color:#C4B5FD;margin-top:2px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis; }

/* Sponsor tier */
.tier-platinum { background:linear-gradient(135deg,rgba(229,229,229,0.15),rgba(191,191,191,0.08));border-color:rgba(200,200,200,0.3); }
.tier-gold     { background:linear-gradient(135deg,rgba(251,191,36,0.12),rgba(217,119,6,0.06));border-color:rgba(251,191,36,0.3); }
.tier-silver   { background:linear-gradient(135deg,rgba(148,163,184,0.12),rgba(100,116,139,0.06));border-color:rgba(148,163,184,0.3); }

/* Login */
.login-page { min-height:100vh;display:flex;align-items:center;justify-content:center; }
.login-card { background:var(--card);border:1px solid var(--border);border-radius:24px;padding:2.5rem;max-width:400px;width:100%;box-shadow:0 24px 80px rgba(0,0,0,0.7); }
.login-logo { text-align:center;margin-bottom:1.5rem; }
.login-logo img { width:80px;height:80px;border-radius:50%;object-fit:cover;border:2px solid rgba(124,58,237,0.5);box-shadow:0 0 30px rgba(124,58,237,0.3); }
.login-title { font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;text-align:center;
    background:linear-gradient(135deg,#C4B5FD,#FBCFE8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:0.25rem; }
.login-sub { color:var(--muted);font-size:0.78rem;text-align:center;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:1.75rem; }

/* Table */
.data-table { width:100%;border-collapse:collapse;font-size:0.83rem; }
.data-table th { background:var(--card2);color:var(--muted);font-size:0.7rem;text-transform:uppercase;
    letter-spacing:0.07em;padding:0.7rem 0.9rem;border-bottom:1px solid var(--border2);font-weight:600; }
.data-table td { padding:0.65rem 0.9rem;border-bottom:1px solid var(--border2);color:var(--text); }
.data-table tr:hover td { background:rgba(124,58,237,0.05); }

/* Risk indicator */
.risk-low    { color:#10B981; } .risk-medium { color:#F59E0B; }
.risk-high   { color:#EF4444; } .risk-critical { color:#DC2626;animation:blink 1.5s infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.4} }

/* Approval badge */
.ap-Approved { color:#6EE7B7;background:rgba(110,231,183,0.12);border:1px solid rgba(110,231,183,0.3); }
.ap-Pending  { color:#FCD34D;background:rgba(252,211,77,0.12); border:1px solid rgba(252,211,77,0.3); }
.ap-Rejected { color:#FCA5A5;background:rgba(252,165,165,0.1);border:1px solid rgba(252,165,165,0.3); }

/* Code mono */
.mono { font-family:'JetBrains Mono',monospace;font-size:0.8rem;color:#C4B5FD; }

/* Pulse animation for notifications dot */
@keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:0.6;transform:scale(1.4)} }
.pulse-dot { display:inline-block;width:7px;height:7px;background:#EC4899;border-radius:50%;
    animation:pulse 2s infinite;vertical-align:middle;margin-left:4px; }

/* Tooltip helper */
.tooltip-text { font-size:0.75rem;color:var(--muted);font-style:italic; }

/* Expandable section */
.expand-section { background:var(--card2);border:1px solid var(--border2);border-radius:var(--r2);padding:1rem;margin-bottom:0.5rem; }

/* Dashboard welcome banner */
.welcome-banner {
    background:linear-gradient(135deg,rgba(124,58,237,0.15),rgba(236,72,153,0.1));
    border:1px solid rgba(124,58,237,0.3);border-radius:var(--r);
    padding:1.5rem 2rem;margin-bottom:1.5rem;
    display:flex;align-items:center;gap:1.5rem;
    position:relative;overflow:hidden;
}
.welcome-banner::before {
    content:'';position:absolute;top:-50%;right:-10%;width:300px;height:300px;
    background:radial-gradient(circle,rgba(124,58,237,0.15),transparent 70%);
    border-radius:50%;
}

/* Charts dark override */
.js-plotly-plot .plotly { background:transparent !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# UTILITIES
# ══════════════════════════════════════════════════════════════
def get_logo_b64():
    for name in ["logo.jpeg","logo.jpg","logo.png"]:
        if os.path.exists(name):
            with open(name,"rb") as f:
                data = base64.b64encode(f.read()).decode()
            ext = name.split(".")[-1]
            return data, "jpeg" if ext in ["jpeg","jpg"] else ext
    return None, None

def badge(text, cls):
    return f'<span class="badge {cls}">{text}</span>'

def status_badge(s):
    return f'<span class="badge s-{s}">{s}</span>'

def priority_badge(p):
    return f'<span class="badge p-{p}">{p}</span>'

def progress_bar(pct, color=""):
    fill_cls = f"prog-fill {color}".strip()
    color_fill = "red" if pct >= 90 else ("amber" if pct >= 70 else "")
    cls = f"prog-fill {color_fill}".strip()
    return f'<div class="prog-wrap"><div class="{cls}" style="width:{min(pct,100)}%"></div></div>'

def kpi_card(icon, value, label, cls, delta=None, delta_dir="up"):
    delta_html = f'<div class="kpi-delta {delta_dir}">{delta}</div>' if delta else ""
    return f"""
<div class="kpi-card {cls}">
  <div class="kpi-icon">{icon}</div>
  <div class="kpi-val">{value}</div>
  <div class="kpi-label">{label}</div>
  {delta_html}
</div>"""

def plotly_dark_layout(fig, height=300, margin_l=10, margin_b=30):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=margin_l,r=10,t=10,b=margin_b),
        height=height,
        font=dict(family="Space Grotesk",color="#7070A0",size=11),
        legend=dict(font=dict(color="#7070A0",size=10)),
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.04)",zeroline=False)
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.04)",zeroline=False)
    return fig

COLOR_SEQ = ["#7C3AED","#EC4899","#10B981","#3B82F6","#F59E0B","#EF4444","#8B5CF6","#F43F5E"]

def page_header(icon, title, subtitle):
    st.markdown(f"""
<div class="page-hero">
  <h1>{icon} {title}</h1>
  <p>{subtitle}</p>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# AUTH
# ══════════════════════════════════════════════════════════════
def login_page():
    inject_css()
    b64, mime = get_logo_b64()
    logo_html = f'<img src="data:image/{mime};base64,{b64}" />' if b64 else '<div style="font-size:3.5rem;">🎓</div>'

    col1, col2, col3 = st.columns([1, 1.1, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"""
<div class="login-card">
  <div class="login-logo">{logo_html}</div>
  <div class="login-title">EduEvent Pro</div>
  <div class="login-sub">College Event Management System</div>
</div>""", unsafe_allow_html=True)

        username = st.text_input("", placeholder="👤  Username", key="u")
        password = st.text_input("", placeholder="🔒  Password", type="password", key="p")
        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Sign In  →", use_container_width=True):
            if username in CREDENTIALS and CREDENTIALS[username] == hashlib.sha256(password.encode()).hexdigest():
                st.session_state.update({
                    "logged_in": True, "username": username,
                    "role": "admin", "login_time": str(datetime.now()),
                })
                log_audit("LOGIN", f"User '{username}' logged in successfully.")
                st.success("✓ Authenticated")
                time.sleep(0.5)
                st.rerun()
            else:
                st.error("Invalid credentials.")
                log_audit("LOGIN_FAIL", f"Failed login attempt for '{username}'.")

        st.markdown("""
<div style="text-align:center;margin-top:1.5rem;color:#3a3a5a;font-size:0.72rem;">
Protected with SHA-256 · Admin Access Only
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
def render_sidebar():
    b64, mime = get_logo_b64()
    logo_html = f'<img src="data:image/{mime};base64,{b64}" />' if b64 else '<div style="font-size:2.5rem;text-align:center;">🎓</div>'

    notifs = load("notifications.json", [])
    unread_count = sum(1 for n in notifs if not n.get("read"))

    with st.sidebar:
        st.markdown(f"""
<div class="sidebar-logo-wrap">
  {logo_html}
  <div class="sidebar-brand" style="margin-top:0.6rem;">EduEvent Pro</div>
  <div class="sidebar-tagline">Admin Command Center</div>
</div>
<hr class="sidebar-divider"/>""", unsafe_allow_html=True)

        if "page" not in st.session_state:
            st.session_state.page = "Dashboard"

        NAV = [
            ("OVERVIEW",   [("📊","Dashboard"),("📆","Calendar"),("📊 ","Analytics")]),
            ("EVENTS",     [("🗓️","Events"),("➕","Create Event"),("🎟️","Sub-Events"),("📋","Event Approval")]),
            ("PEOPLE",     [("👥","Registrations"),("🤝","Volunteers"),("🏆","Sponsors")]),
            ("OPERATIONS", [("✅","Tasks & Checklists"),("💰","Budget Tracker"),("🏛️","Venue Manager")]),
            ("ENGAGEMENT", [("📣","Announcements"),("📊 ","Polls & Voting"),("⭐","Feedback & Ratings")]),
            ("UTILITIES",  [("📜","Certificates"),("📧","Email Templates"),("📁","Resources"),("🔍","Audit Log")]),
            ("SYSTEM",     [("🔔","Notifications"),("⚙️","Settings")]),
        ]

        for section, items in NAV:
            st.markdown(f'<div class="sidebar-section">{section}</div>', unsafe_allow_html=True)
            for icon, name in items:
                label = name.strip()
                display = f"{icon} {label}"
                if label == "Notifications" and unread_count > 0:
                    display = f"{icon} {label} ({unread_count})"
                if st.button(display, key=f"nav_{label}", use_container_width=True):
                    st.session_state.page = label
                    st.rerun()

        st.markdown('<hr class="sidebar-divider"/>', unsafe_allow_html=True)
        login_t = st.session_state.get("login_time","")
        st.markdown(f"""
<div style="color:#3a3a5a;font-size:0.72rem;text-align:center;padding:0 0.5rem 0.5rem;">
  👤 {st.session_state.get('username','admin')} · Admin<br>
  🕐 {login_t[:16] if login_t else ''}
</div>""", unsafe_allow_html=True)

        if st.button("🚪 Logout", key="nav_Logout", use_container_width=True):
            log_audit("LOGOUT", f"User '{st.session_state.get('username')}' logged out.")
            for k in list(st.session_state.keys()): del st.session_state[k]
            st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════
def page_dashboard():
    events   = load("events.json", [])
    regs     = load("registrations.json", [])
    tasks    = load("tasks.json", [])
    vols     = load("volunteers.json", [])
    sponsors = load("sponsors.json", [])
    notifs   = load("notifications.json", [])

    all_fb   = [fb for e in events for fb in e.get("feedback",[])]
    avg_rating = round(sum(f["rating"] for f in all_fb)/max(len(all_fb),1),2)
    total_budget   = sum(e.get("budget",0) for e in events)
    total_expenses = sum(e.get("expenses",0) for e in events)
    unread_n = sum(1 for n in notifs if not n.get("read"))
    upcoming = [e for e in events if e.get("status")=="Upcoming"]
    pending_tasks  = sum(1 for t in tasks if not t.get("done"))
    total_reg      = sum(e.get("registered",0) for e in events)
    sponsor_val    = sum(s.get("amount",0) for s in sponsors)

    b64, mime = get_logo_b64()
    logo_html = f'<img src="data:image/{mime};base64,{b64}" style="width:52px;height:52px;border-radius:50%;object-fit:cover;border:2px solid rgba(124,58,237,0.5);" />' if b64 else "🎓"

    login_t = st.session_state.get("login_time","")
    hour = int(login_t[11:13]) if len(login_t) > 12 else datetime.now().hour
    greet = "Good Morning" if hour < 12 else ("Good Afternoon" if hour < 17 else "Good Evening")

    st.markdown(f"""
<div class="welcome-banner">
  {logo_html}
  <div>
    <div style="font-family:'Syne',sans-serif;font-size:1.3rem;font-weight:800;color:#fff;">{greet}, Admin 👋</div>
    <div style="color:var(--muted);font-size:0.85rem;margin-top:0.2rem;">
      {len(upcoming)} upcoming events · {pending_tasks} pending tasks · {unread_n} unread notifications
    </div>
  </div>
  <div style="margin-left:auto;text-align:right;">
    <div style="color:var(--muted);font-size:0.75rem;">{datetime.now().strftime('%A, %d %B %Y')}</div>
    <div style="font-family:'Syne',sans-serif;font-size:1.4rem;color:#C4B5FD;font-weight:800;">{datetime.now().strftime('%H:%M')}</div>
  </div>
</div>""", unsafe_allow_html=True)

    # ── KPIs ──
    cols = st.columns(6)
    kpis = [
        (cols[0], "🗓️", len(events), "Total Events", "purple", f"+{sum(1 for e in events if e.get('status')=='Upcoming')} upcoming"),
        (cols[1], "👥", f"{total_reg:,}", "Registrations", "pink", None),
        (cols[2], "✅", sum(1 for e in events if e.get("status")=="Completed"), "Completed", "green", None),
        (cols[3], "💰", f"₹{total_budget/100000:.1f}L", "Total Budget", "blue", None),
        (cols[4], "⭐", f"{avg_rating}/5", "Avg Rating", "amber", f"{len(all_fb)} reviews"),
        (cols[5], "🤝", f"₹{sponsor_val/100000:.1f}L", "Sponsorship", "purple", f"{len(sponsors)} sponsors"),
    ]
    for col, icon, val, label, cls, delta in kpis:
        with col:
            st.markdown(kpi_card(icon, val, label, cls, delta), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 2: Charts ──
    c1, c2, c3 = st.columns([2,2,1.5])

    with c1:
        st.markdown('<div class="sec-title">Events by Category</div>', unsafe_allow_html=True)
        cat_counts = defaultdict(int)
        for e in events: cat_counts[e.get("category","Other")] += 1
        df_cat = pd.DataFrame(list(cat_counts.items()), columns=["Category","Count"]).sort_values("Count",ascending=True)
        fig = px.bar(df_cat, x="Count", y="Category", orientation="h",
                     color="Count", color_continuous_scale=["#3B82F6","#7C3AED","#EC4899"],
                     text="Count")
        fig.update_traces(textfont_size=10, marker_line_width=0)
        fig.update_layout(**plotly_dark_layout(fig, 280, 0, 0).to_dict()["layout"])
        fig.update_layout(coloraxis_showscale=False, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          margin=dict(l=0,r=0,t=5,b=0), height=280,
                          font=dict(family="Space Grotesk",color="#7070A0",size=11))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="sec-title">Budget vs Expenses</div>', unsafe_allow_html=True)
        names  = [e["name"][:18] for e in events]
        budgets = [e.get("budget",0) for e in events]
        exps   = [e.get("expenses",0) for e in events]
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(name="Budget",x=names,y=budgets,marker_color="#7C3AED",marker_line_width=0))
        fig2.add_trace(go.Bar(name="Spent", x=names,y=exps,  marker_color="#EC4899",marker_line_width=0))
        fig2.update_layout(barmode="group", template="plotly_dark",
                            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                            margin=dict(l=0,r=0,t=5,b=60), height=280,
                            font=dict(family="Space Grotesk",color="#7070A0",size=11),
                            legend=dict(font=dict(color="#7070A0",size=10)),
                            xaxis=dict(gridcolor="rgba(255,255,255,0.03)"),
                            yaxis=dict(gridcolor="rgba(255,255,255,0.03)"))
        st.plotly_chart(fig2, use_container_width=True)

    with c3:
        st.markdown('<div class="sec-title">Status Snapshot</div>', unsafe_allow_html=True)
        sc = defaultdict(int)
        for e in events: sc[e.get("status","Upcoming")] += 1
        fig3 = go.Figure(go.Pie(
            labels=list(sc.keys()), values=list(sc.values()), hole=0.6,
            marker=dict(colors=["#7C3AED","#10B981","#94A3B8","#EF4444","#F59E0B","#3B82F6"]),
            textinfo="label+value", textfont_size=10,
        ))
        fig3.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                            margin=dict(l=0,r=0,t=5,b=0), height=280,
                            font=dict(family="Space Grotesk",color="#7070A0"),
                            showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

    # ── Row 3: Upcoming + Activity Feed ──
    c_ev, c_act = st.columns([3, 2])

    with c_ev:
        st.markdown('<div class="sec-title">🔥 Upcoming Events</div>', unsafe_allow_html=True)
        up_sorted = sorted(upcoming, key=lambda x: x.get("date",""))[:5]
        for e in up_sorted:
            reg = e.get("registered",0); cap = e.get("capacity",1)
            pct = min(int(reg/cap*100), 100)
            days_left = (datetime.strptime(e["date"],"%Y-%m-%d").date() - date.today()).days if e.get("date") else 0
            bar_color = "red" if pct>=90 else ("amber" if pct>=70 else "")
            cat_color = {"Technical":"purple","Cultural":"pink","Sports":"green","Career Fair":"blue",
                         "Hackathon":"red","Academic":"blue"}.get(e.get("category",""),"gray")
            st.markdown(f"""
<div class="ev-card">
  <div class="ev-card-left-bar {cat_color}"></div>
  <div style="padding-left:0.75rem;">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.5rem;flex-wrap:wrap;">
      <div class="ev-card-title">{e['name']}</div>
      <div style="display:flex;gap:0.3rem;flex-wrap:wrap;">
        {status_badge(e.get('status','Upcoming'))}
        {priority_badge(e.get('priority','Medium'))}
      </div>
    </div>
    <div class="ev-meta">📅 {e['date']} &nbsp;·&nbsp; 🕐 {e.get('time','')}–{e.get('end_time','')} &nbsp;·&nbsp; 📍 {e['venue']}</div>
    <div class="ev-meta">👤 {e.get('organizer','')} &nbsp;·&nbsp; 🏛️ {e.get('department','')}</div>
    <div style="display:flex;align-items:center;gap:1rem;margin-top:0.5rem;">
      <div style="flex:1;">
        {progress_bar(pct, bar_color)}
        <div style="font-size:0.72rem;color:var(--muted);margin-top:0.3rem;">{reg}/{cap} registered ({pct}%)</div>
      </div>
      <div style="text-align:right;font-size:0.78rem;color:{'#F59E0B' if days_left<=7 else '#7070A0'};">
        {'⚠️ ' if days_left<=3 else ''}{days_left}d left
      </div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

    with c_act:
        st.markdown('<div class="sec-title">📋 Quick Overview</div>', unsafe_allow_html=True)

        # Task completion gauge
        done = sum(1 for t in tasks if t.get("done"))
        total_t = max(len(tasks), 1)
        task_pct = int(done/total_t*100)
        st.markdown(f"""
<div class="glass" style="margin-bottom:0.75rem;">
  <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;">
    <span style="font-size:0.85rem;font-weight:600;">Task Completion</span>
    <span style="color:#7C3AED;font-weight:700;">{done}/{total_t}</span>
  </div>
  {progress_bar(task_pct)}
  <div style="font-size:0.72rem;color:var(--muted);margin-top:0.3rem;">{task_pct}% complete</div>
</div>""", unsafe_allow_html=True)

        # Key metrics list
        stats = [
            ("🙋 Active Volunteers", len([v for v in vols if v.get("status")=="Active"])),
            ("💸 Budget Utilization", f"{int(total_expenses/max(total_budget,1)*100)}%"),
            ("📝 Pending Tasks", pending_tasks),
            ("🔔 Unread Notifications", unread_n),
            ("📜 Events w/ Certificates", sum(1 for e in events if e.get("certificates_issued"))),
            ("🏆 Confirmed Sponsors", sum(1 for s in sponsors if s.get("status")=="Confirmed")),
        ]
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        for label, val in stats:
            st.markdown(f"""
<div class="stat-row">
  <span style="font-size:0.83rem;color:var(--muted);">{label}</span>
  <span style="font-weight:700;color:#fff;font-size:0.88rem;">{val}</span>
</div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 4: Recent Feedback + Budget Ring ──
    c_fb, c_gauge = st.columns([2, 1])

    with c_fb:
        st.markdown('<div class="sec-title">⭐ Latest Feedback</div>', unsafe_allow_html=True)
        recent_fb = [(e["name"],fb) for e in events for fb in e.get("feedback",[])][-4:]
        if recent_fb:
            for ev_name, fb in reversed(recent_fb):
                stars = "★"*fb["rating"] + "☆"*(5-fb["rating"])
                st.markdown(f"""
<div class="glass" style="margin-bottom:0.5rem;">
  <div style="display:flex;justify-content:space-between;align-items:center;">
    <div>
      <span style="font-weight:600;color:#fff;font-size:0.85rem;">{fb.get('name','Anon')}</span>
      <span style="color:var(--muted);font-size:0.75rem;margin-left:0.5rem;">on {ev_name[:25]}</span>
    </div>
    <span style="color:#F59E0B;font-size:0.85rem;">{stars}</span>
  </div>
  <div style="color:var(--muted);font-size:0.8rem;margin-top:0.3rem;">"{fb.get('comment','')[:100]}"</div>
</div>""", unsafe_allow_html=True)
        else:
            st.markdown('<div class="glass" style="color:var(--muted);text-align:center;">No feedback yet</div>', unsafe_allow_html=True)

    with c_gauge:
        st.markdown('<div class="sec-title">💰 Budget Health</div>', unsafe_allow_html=True)
        util_pct = int(total_expenses/max(total_budget,1)*100)
        gauge_color = "#EF4444" if util_pct>=90 else ("#F59E0B" if util_pct>=70 else "#10B981")
        fig_g = go.Figure(go.Indicator(
            mode="gauge+number",
            value=util_pct,
            number={"suffix":"%","font":{"family":"Space Grotesk","size":28,"color":"#fff"}},
            gauge={
                "axis":{"range":[0,100],"tickfont":{"color":"#7070A0","size":9},"tickcolor":"#7070A0"},
                "bar":{"color":gauge_color,"thickness":0.25},
                "bgcolor":"rgba(0,0,0,0)",
                "bordercolor":"rgba(0,0,0,0)",
                "steps":[
                    {"range":[0,70],"color":"rgba(16,185,129,0.08)"},
                    {"range":[70,90],"color":"rgba(245,158,11,0.08)"},
                    {"range":[90,100],"color":"rgba(239,68,68,0.08)"},
                ],
                "threshold":{"line":{"color":"#EC4899","width":2},"thickness":0.75,"value":85},
            }
        ))
        fig_g.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=200,
                             margin=dict(l=10,r=10,t=10,b=10),
                             font=dict(family="Space Grotesk"))
        st.plotly_chart(fig_g, use_container_width=True)
        st.markdown(f"""
<div style="text-align:center;font-size:0.78rem;color:var(--muted);">
  ₹{total_expenses:,} of ₹{total_budget:,} spent
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: EVENTS
# ══════════════════════════════════════════════════════════════
def page_events():
    events = load("events.json", [])
    page_header("🗓️","Event Management","Browse, search, filter, manage and analyze all college events.")

    # ── Filters ──
    with st.container():
        c1,c2,c3,c4,c5 = st.columns([3,1.5,1.5,1.5,1])
        with c1: search = st.text_input("",placeholder="🔍  Search by name, organizer, venue, tags...",key="ev_search")
        with c2: f_cat = st.selectbox("Category",["All"]+CATEGORIES,key="ev_cat")
        with c3: f_stat = st.selectbox("Status",["All"]+STATUS_OPTIONS,key="ev_stat")
        with c4: f_dept = st.selectbox("Department",["All"]+DEPARTMENTS,key="ev_dept")
        with c5: f_prio = st.selectbox("Priority",["All"]+PRIORITY_OPTIONS,key="ev_prio")

    filtered = events
    if search:
        s = search.lower()
        filtered = [e for e in filtered if
            s in e.get("name","").lower() or s in e.get("venue","").lower() or
            s in e.get("organizer","").lower() or s in e.get("description","").lower() or
            any(s in t.lower() for t in e.get("tags",[]))]
    if f_cat  != "All": filtered = [e for e in filtered if e.get("category")==f_cat]
    if f_stat != "All": filtered = [e for e in filtered if e.get("status")==f_stat]
    if f_dept != "All": filtered = [e for e in filtered if e.get("department") in [f_dept,"All"]]
    if f_prio != "All": filtered = [e for e in filtered if e.get("priority")==f_prio]

    c_count, c_sort, c_view = st.columns([2,2,1])
    with c_count:
        st.markdown(f"<div style='color:var(--muted);font-size:0.83rem;padding-top:0.5rem;'>{len(filtered)} event(s) found</div>", unsafe_allow_html=True)
    with c_sort:
        sort_by = st.selectbox("Sort by",["Date (Soonest)","Date (Latest)","Name A–Z","Priority","Capacity Fill%"],key="ev_sort",label_visibility="collapsed")
    with c_view:
        view = st.radio("",["Cards","Table"],horizontal=True,key="ev_view",label_visibility="collapsed")

    # Sort
    def sort_key(e):
        if sort_by=="Date (Soonest)": return e.get("date","9999")
        if sort_by=="Date (Latest)":  return ["9999" if not e.get("date") else str(datetime(9999,1,1)-datetime.strptime(e["date"],"%Y-%m-%d"))]
        if sort_by=="Name A–Z":       return e.get("name","").lower()
        if sort_by=="Priority":       return PRIORITY_OPTIONS.index(e.get("priority","Low"))
        return -(e.get("registered",0)/max(e.get("capacity",1),1))
    filtered = sorted(filtered, key=sort_key)

    if not filtered:
        st.info("No events match your filters.")
        return

    if view == "Table":
        df = pd.DataFrame([{
            "Name":e["name"],"Category":e.get("category",""),"Date":e.get("date",""),
            "Venue":e.get("venue",""),"Status":e.get("status",""),"Priority":e.get("priority",""),
            "Registered":e.get("registered",0),"Capacity":e.get("capacity",0),
            "Fill%":f'{int(e.get("registered",0)/max(e.get("capacity",1),1)*100)}%',
            "Budget(₹)":e.get("budget",0),"Spent(₹)":e.get("expenses",0),
            "Organizer":e.get("organizer",""),"Approval":e.get("approval_status",""),
        } for e in filtered])
        st.dataframe(df, use_container_width=True, hide_index=True)
        csv_bytes = df.to_csv(index=False).encode()
        st.download_button("📥 Export CSV", csv_bytes, "events.csv", "text/csv")
        return

    # Card view
    for i in range(0, len(filtered), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i+j >= len(filtered): break
            e = filtered[i+j]
            with col:
                _render_event_card_advanced(e, events)

def _render_event_card_advanced(e, all_events):
    reg = e.get("registered",0); cap = e.get("capacity",1)
    pct = min(int(reg/cap*100),100)
    bar_col = "red" if pct>=90 else ("amber" if pct>=70 else "")
    cat_c = {"Technical":"purple","Cultural":"pink","Sports":"green","Career Fair":"blue",
             "Hackathon":"red","Academic":"blue"}.get(e.get("category",""),"gray")
    tags_html = " ".join([f'<span class="badge b-gray" style="font-size:0.68rem;">{t}</span>' for t in e.get("tags",[])[:4]])
    risk_cls  = f"risk-{e.get('risk_level','Low').lower()}"
    ap_cls    = f"ap-{e.get('approval_status','Approved')}"

    with st.expander(f"{'🔴' if e.get('priority')=='Critical' else '🟡' if e.get('priority')=='High' else '🟢'} {e['name']} — {e.get('date','')}", expanded=False):
        st.markdown(f"""
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:0.4rem;margin-bottom:0.75rem;">
  {status_badge(e.get('status','Upcoming'))}
  {priority_badge(e.get('priority','Medium'))}
  <span class="badge {ap_cls}">{e.get('approval_status','Approved')}</span>
  <span class="badge b-gray"><span class="{risk_cls}">⬤</span> Risk: {e.get('risk_level','Low')}</span>
</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.5rem;margin-bottom:0.75rem;">
  <div class="ev-meta">📂 {e.get('category','')} · {e.get('department','')}</div>
  <div class="ev-meta">📍 {e.get('venue','')}</div>
  <div class="ev-meta">📅 {e.get('date','')} · {e.get('time','')}–{e.get('end_time','')}</div>
  <div class="ev-meta">👤 {e.get('organizer','')} · {e.get('contact_email','')}</div>
  <div class="ev-meta">🎟️ {e.get('ticket_type','Free')} · {e.get('capacity',0)} seats</div>
  <div class="ev-meta">👨‍💼 Coord: {e.get('coordinator','—')}</div>
</div>
<div style="color:#9090b8;font-size:0.83rem;margin-bottom:0.75rem;">{e.get('description','')[:200]}{'...' if len(e.get('description',''))>200 else ''}</div>
<div style="margin-bottom:0.75rem;">{tags_html}</div>""", unsafe_allow_html=True)

        if e.get("sub_events"):
            se_html = " ".join([f'<span class="badge b-blue">{se}</span>' for se in e.get("sub_events",[])])
            st.markdown(f"<div style='margin-bottom:0.5rem;'><span style='font-size:0.75rem;color:var(--muted);'>Sub-Events: </span>{se_html}</div>", unsafe_allow_html=True)

        if e.get("chief_guest"):
            st.markdown(f"<div class='ev-meta'>🎤 Chief Guest: {e.get('chief_guest','')}</div>", unsafe_allow_html=True)

        st.markdown(f"""
<div style="display:flex;gap:1.5rem;margin-bottom:0.5rem;">
  <div>
    {progress_bar(pct, bar_col)}
    <div style="font-size:0.72rem;color:var(--muted);margin-top:0.3rem;">{reg}/{cap} registered ({pct}%)</div>
  </div>
  <div style="text-align:right;white-space:nowrap;">
    <div style="font-size:0.78rem;color:var(--muted);">Budget: <b style="color:#fff;">₹{e.get('budget',0):,}</b></div>
    <div style="font-size:0.78rem;color:var(--muted);">Spent: <b style="color:#EC4899;">₹{e.get('expenses',0):,}</b></div>
  </div>
</div>""", unsafe_allow_html=True)

        c1,c2,c3,c4 = st.columns(4)
        with c1:
            if st.button("✏️ Edit",key=f"edit_{e['id']}"):
                st.session_state.editing_event = e["id"]
                st.session_state.page = "Create Event"
                st.rerun()
        with c2:
            new_s = st.selectbox("Status",STATUS_OPTIONS,
                                 index=STATUS_OPTIONS.index(e.get("status","Upcoming")),
                                 key=f"s_{e['id']}",label_visibility="collapsed")
            if new_s != e.get("status"):
                for ev in all_events:
                    if ev["id"]==e["id"]: ev["status"]=new_s
                save("events.json", all_events)
                log_audit("STATUS_CHANGE", f"Event '{e['name']}' status → {new_s}")
                st.rerun()
        with c3:
            new_ap = st.selectbox("Approval",["Approved","Pending","Rejected"],
                                  index=["Approved","Pending","Rejected"].index(e.get("approval_status","Approved")),
                                  key=f"ap_{e['id']}",label_visibility="collapsed")
            if new_ap != e.get("approval_status"):
                for ev in all_events:
                    if ev["id"]==e["id"]: ev["approval_status"]=new_ap
                save("events.json", all_events)
                log_audit("APPROVAL_CHANGE", f"Event '{e['name']}' approval → {new_ap}")
                st.rerun()
        with c4:
            if st.button("🗑️ Delete",key=f"del_{e['id']}"):
                updated = [ev for ev in all_events if ev["id"]!=e["id"]]
                save("events.json", updated)
                log_audit("EVENT_DELETE", f"Event '{e['name']}' deleted.")
                st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: CREATE / EDIT EVENT
# ══════════════════════════════════════════════════════════════
def page_create_event():
    events = load("events.json", [])
    eid = st.session_state.get("editing_event")
    ee  = next((e for e in events if e["id"]==eid), None) if eid else None

    page_header("➕" if not ee else "✏️",
                "Create New Event" if not ee else f"Edit: {ee['name']}",
                "Fill all sections for a complete, well-documented event entry.")

    def v(f, d=""): return ee.get(f,d) if ee else d
    def vi(f, lst, d):
        val = v(f,d)
        return lst.index(val) if val in lst else lst.index(d) if d in lst else 0

    tab1,tab2,tab3,tab4,tab5 = st.tabs(["📋 Basic Info","📍 Logistics","💰 Budget & Sponsors",
                                         "📢 Sub-Events & Details","🎨 Advanced Settings"])
    with tab1:
        col1,col2 = st.columns(2)
        with col1:
            name = st.text_input("Event Name *",value=v("name"),placeholder="e.g., Annual Tech Symposium 2025")
            category   = st.selectbox("Category *",CATEGORIES,index=vi("category",CATEGORIES,"Academic"))
            department = st.selectbox("Department *",DEPARTMENTS,index=vi("department",DEPARTMENTS,"All"))
            organizer  = st.text_input("Organizer *",value=v("organizer"))
            coordinator= st.text_input("Event Coordinator",value=v("coordinator"))
        with col2:
            status     = st.selectbox("Status",STATUS_OPTIONS,index=vi("status",STATUS_OPTIONS,"Upcoming"))
            priority   = st.selectbox("Priority",PRIORITY_OPTIONS,index=vi("priority",PRIORITY_OPTIONS,"Medium"))
            ticket_type= st.selectbox("Ticket Type",TICKET_TYPES,index=vi("ticket_type",TICKET_TYPES,"Free"))
            contact_email = st.text_input("Contact Email",value=v("contact_email"))
            contact_phone = st.text_input("Contact Phone",value=v("contact_phone"))
        description = st.text_area("Description *",value=v("description"),height=110)
        chief_guest = st.text_input("Chief Guest / Keynote Speaker",value=v("chief_guest"))
        website     = st.text_input("Event Website / Landing Page",value=v("website"),placeholder="https://")

    with tab2:
        col1,col2 = st.columns(2)
        with col1:
            venue    = st.selectbox("Venue *",VENUES,index=vi("venue",VENUES,"Main Auditorium"))
            edate    = st.date_input("Event Date *",value=datetime.strptime(v("date",str(date.today())),"%Y-%m-%d").date())
            etime    = st.time_input("Start Time",value=datetime.strptime(v("time","09:00"),"%H:%M").time())
            reg_dead = st.date_input("Registration Deadline",value=datetime.strptime(v("registration_deadline",str(date.today())),"%Y-%m-%d").date())
        with col2:
            capacity = st.number_input("Capacity",min_value=1,max_value=100000,value=int(v("capacity",100)))
            registered= st.number_input("Already Registered",min_value=0,max_value=int(capacity),value=int(v("registered",0)))
            end_time  = st.time_input("End Time",value=datetime.strptime(v("end_time","17:00"),"%H:%M").time())
            risk_level= st.selectbox("Risk Level",["Low","Medium","High","Critical"],
                                     index=["Low","Medium","High","Critical"].index(v("risk_level","Low")))
        approval = st.selectbox("Approval Status",["Approved","Pending","Rejected"],
                                index=["Approved","Pending","Rejected"].index(v("approval_status","Pending")))

    with tab3:
        col1,col2 = st.columns(2)
        with col1:
            budget   = st.number_input("Total Budget (₹)",min_value=0,value=int(v("budget",0)),step=1000)
        with col2:
            expenses = st.number_input("Expenses Incurred (₹)",min_value=0,value=int(v("expenses",0)),step=500)
        tags_str = st.text_input("Tags (comma-separated)",value=", ".join(v("tags",[])))
        sponsors_str= st.text_input("Sponsors (comma-separated)",value=", ".join(v("sponsors",[])))

    with tab4:
        sub_events_str = st.text_input("Sub-Events (comma-separated)",
                                        value=", ".join(v("sub_events",[])),
                                        placeholder="Paper Presentation, Project Expo, Quiz...")
        st.markdown("#### Existing Announcements")
        for ann in v("announcements",[]):
            st.markdown(f"<div class='glass' style='margin-bottom:0.4rem;'><b>{ann['title']}</b><br><span style='color:var(--muted);font-size:0.8rem;'>{ann['body'][:100]}</span></div>", unsafe_allow_html=True)
        st.markdown("#### Add Announcement")
        ann_title = st.text_input("Announcement Title",key="ann_t")
        ann_body  = st.text_area("Announcement Body",key="ann_b",height=80)

    with tab5:
        col1,col2 = st.columns(2)
        with col1:
            cert_issued  = st.checkbox("Certificates Issued",value=bool(v("certificates_issued",False)))
            att_marked   = st.checkbox("Attendance Marked",value=bool(v("attendance_marked",False)))
        with col2:
            image_url = st.text_input("Event Banner Image URL",value=v("image_url",""),placeholder="https://...")

    st.markdown("<br>",unsafe_allow_html=True)
    c_save, c_cancel, _ = st.columns([1.5,1,4])
    with c_save:
        if st.button("💾 Save Event", use_container_width=True):
            if not name or not organizer or not description:
                st.error("Name, Organizer and Description are required.")
                return
            anns = list(v("announcements",[]))
            if ann_title and ann_body:
                anns.append({"title":ann_title,"body":ann_body,"date":str(datetime.now())})
            obj = {
                "id":v("id",str(uuid.uuid4())), "name":name, "category":category,
                "department":department, "venue":venue, "date":str(edate),
                "time":str(etime)[:5], "end_time":str(end_time)[:5],
                "description":description, "organizer":organizer, "coordinator":coordinator,
                "contact_email":contact_email, "contact_phone":contact_phone,
                "capacity":int(capacity), "registered":int(registered),
                "status":status, "priority":priority, "ticket_type":ticket_type,
                "budget":int(budget), "expenses":int(expenses),
                "tags":[t.strip() for t in tags_str.split(",") if t.strip()],
                "sponsors":[s.strip() for s in sponsors_str.split(",") if s.strip()],
                "sub_events":[s.strip() for s in sub_events_str.split(",") if s.strip()],
                "chief_guest":chief_guest, "website":website,
                "registration_deadline":str(reg_dead),
                "risk_level":risk_level, "approval_status":approval,
                "certificates_issued":cert_issued, "attendance_marked":att_marked,
                "image_url":image_url,
                "created_at":v("created_at",str(datetime.now())),
                "announcements":anns, "feedback":v("feedback",[]), "media_links":v("media_links",[]),
            }
            if ee:
                events = [obj if e["id"]==ee["id"] else e for e in events]
                save("events.json", events)
                log_audit("EVENT_UPDATE", f"Event '{name}' updated.")
                st.success("✅ Event updated!")
            else:
                events.append(obj)
                save("events.json", events)
                log_audit("EVENT_CREATE", f"Event '{name}' created.")
                st.success("🎉 Event created!")
            if "editing_event" in st.session_state: del st.session_state["editing_event"]
            time.sleep(0.6)
            st.session_state.page = "Events"; st.rerun()
    with c_cancel:
        if st.button("❌ Cancel", use_container_width=True):
            if "editing_event" in st.session_state: del st.session_state["editing_event"]
            st.session_state.page = "Events"; st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: SUB-EVENTS
# ══════════════════════════════════════════════════════════════
def page_subevents():
    events = load("events.json", [])
    page_header("🎟️","Sub-Events Manager","Track and manage individual competitions, workshops, and sessions within events.")
    for e in events:
        if e.get("sub_events"):
            with st.expander(f"📌 {e['name']} — {len(e['sub_events'])} sub-events", expanded=False):
                for se in e["sub_events"]:
                    st.markdown(f"""
<div class="glass" style="margin-bottom:0.4rem;display:flex;align-items:center;justify-content:space-between;">
  <div>
    <span style="font-weight:600;color:#fff;">{se}</span>
    <span style="color:var(--muted);margin-left:0.5rem;font-size:0.78rem;">· {e['name']}</span>
  </div>
  <span class="badge b-purple">{e.get('category','')}</span>
</div>""", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("#### ➕ Add Sub-Event to Existing Event")
    event_map = {e["id"]:e["name"] for e in events}
    sel_id = st.selectbox("Select Parent Event", list(event_map.keys()), format_func=lambda x: event_map[x])
    new_se = st.text_input("Sub-Event Name")
    if st.button("Add Sub-Event"):
        for e in events:
            if e["id"]==sel_id:
                if "sub_events" not in e: e["sub_events"]=[]
                e["sub_events"].append(new_se)
        save("events.json", events)
        st.success("Sub-event added!"); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: EVENT APPROVAL
# ══════════════════════════════════════════════════════════════
def page_event_approval():
    events = load("events.json", [])
    page_header("📋","Event Approval Dashboard","Review, approve or reject pending event submissions.")

    pending = [e for e in events if e.get("approval_status","Approved")=="Pending"]
    approved= [e for e in events if e.get("approval_status","Approved")=="Approved"]
    rejected= [e for e in events if e.get("approval_status","Approved")=="Rejected"]

    c1,c2,c3 = st.columns(3)
    with c1: st.markdown(kpi_card("⏳",len(pending),"Pending Review","amber"), unsafe_allow_html=True)
    with c2: st.markdown(kpi_card("✅",len(approved),"Approved","green"), unsafe_allow_html=True)
    with c3: st.markdown(kpi_card("❌",len(rejected),"Rejected","red"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if not pending:
        st.success("✅ All events are reviewed. No pending approvals.")
    else:
        st.markdown('<div class="sec-title">⏳ Pending Approvals</div>', unsafe_allow_html=True)
        for e in pending:
            with st.expander(f"📋 {e['name']} — {e.get('department','')} — {e.get('date','')}"):
                st.markdown(f"""
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;">
  <div class="ev-meta">📂 {e.get('category','')} · {e.get('department','')}</div>
  <div class="ev-meta">📍 {e.get('venue','')}</div>
  <div class="ev-meta">📅 {e.get('date','')} · {e.get('time','')}–{e.get('end_time','')}</div>
  <div class="ev-meta">👤 {e.get('organizer','')} · {e.get('contact_email','')}</div>
  <div class="ev-meta">👥 Capacity: {e.get('capacity',0)}</div>
  <div class="ev-meta">💰 Budget: ₹{e.get('budget',0):,}</div>
</div>
<div style="color:var(--muted);font-size:0.83rem;margin-top:0.75rem;">{e.get('description','')}</div>
""", unsafe_allow_html=True)
                c1,c2,c3,_ = st.columns([1,1,1,3])
                with c1:
                    if st.button("✅ Approve", key=f"appr_{e['id']}"):
                        for ev in events:
                            if ev["id"]==e["id"]: ev["approval_status"]="Approved"
                        save("events.json", events)
                        log_audit("APPROVE_EVENT", f"Approved: {e['name']}")
                        st.success("Approved!"); st.rerun()
                with c2:
                    if st.button("❌ Reject", key=f"rej_{e['id']}"):
                        for ev in events:
                            if ev["id"]==e["id"]: ev["approval_status"]="Rejected"
                        save("events.json", events)
                        log_audit("REJECT_EVENT", f"Rejected: {e['name']}")
                        st.warning("Rejected."); st.rerun()
                with c3:
                    if st.button("✏️ Edit First", key=f"ef_{e['id']}"):
                        st.session_state.editing_event = e["id"]
                        st.session_state.page = "Create Event"
                        st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: REGISTRATIONS
# ══════════════════════════════════════════════════════════════
def page_registrations():
    events = load("events.json", [])
    regs   = load("registrations.json", [])
    page_header("👥","Registration Management","Register students, manage attendees, mark attendance, issue QR codes.")

    tab1,tab2,tab3,tab4 = st.tabs(["📝 Register","📋 All Registrations","✅ Attendance","📊 Analytics"])

    with tab1:
        event_map = {e["id"]:f"{e['name']} ({e.get('date','')}, {e.get('status','')})" for e in events}
        sel_id = st.selectbox("Select Event *", list(event_map.keys()), format_func=lambda x: event_map[x])
        sel_ev = next((e for e in events if e["id"]==sel_id), {})

        # Capacity indicator
        reg_c = sel_ev.get("registered",0); cap_c = sel_ev.get("capacity",1)
        pct_c = min(int(reg_c/cap_c*100),100)
        st.markdown(f"""
<div class="glass" style="margin-bottom:1rem;">
  <div style="display:flex;justify-content:space-between;margin-bottom:0.4rem;">
    <span style="font-size:0.83rem;color:var(--muted);">Capacity Status</span>
    <span style="font-weight:700;color:{'#EF4444' if pct_c>=90 else '#F59E0B' if pct_c>=70 else '#10B981'};">
      {reg_c}/{cap_c} ({pct_c}%)
    </span>
  </div>
  {progress_bar(pct_c)}
</div>""", unsafe_allow_html=True)

        c1,c2,c3 = st.columns(3)
        with c1:
            sname = st.text_input("Student Full Name *")
            roll  = st.text_input("Roll Number *")
            email = st.text_input("Email Address *")
        with c2:
            phone = st.text_input("Phone Number")
            dept  = st.selectbox("Department",DEPARTMENTS[:-1])
            year  = st.selectbox("Year",["1st Year","2nd Year","3rd Year","4th Year","PG","PhD"])
        with c3:
            gender = st.selectbox("Gender",["Male","Female","Other","Prefer not to say"])
            tshirt = st.selectbox("T-Shirt Size",["XS","S","M","L","XL","XXL"])
            special_needs = st.text_input("Special Requirements",placeholder="Wheelchair access, dietary, etc.")

        payment_status = "N/A"
        if sel_ev.get("ticket_type") == "Paid":
            payment_status = st.selectbox("Payment Status",["Pending","Paid","Waiver"])
            amount = st.number_input("Amount Paid (₹)",min_value=0, step=50)

        if st.button("✅ Register Student", use_container_width=True):
            if not sname or not roll or not email:
                st.error("Name, Roll No and Email are required.")
            elif any(r["roll_no"]==roll and r["event_id"]==sel_id for r in regs):
                st.warning("⚠️ Student already registered for this event.")
            elif sel_ev.get("registered",0) >= sel_ev.get("capacity",0):
                st.error("❌ Event is at full capacity!")
            else:
                reg_id = f"REG-{datetime.now().strftime('%Y%m%d%H%M%S')}-{str(uuid.uuid4())[:6].upper()}"
                regs.append({
                    "id":str(uuid.uuid4()), "reg_id":reg_id,
                    "event_id":sel_id, "event_name":sel_ev.get("name",""),
                    "student_name":sname, "roll_no":roll, "email":email,
                    "phone":phone, "department":dept, "year":year,
                    "gender":gender, "tshirt":tshirt, "special_needs":special_needs,
                    "payment_status":payment_status,
                    "registered_at":str(datetime.now()), "attended":False,
                    "certificate_issued":False, "feedback_given":False,
                })
                save("registrations.json", regs)
                for ev in events:
                    if ev["id"]==sel_id: ev["registered"] = ev.get("registered",0)+1
                save("events.json", events)
                log_audit("REGISTRATION", f"{sname} registered for {sel_ev.get('name','')}")
                st.success(f"✅ Registered! ID: `{reg_id}`")
                st.rerun()

    with tab2:
        c1,c2,c3 = st.columns(3)
        with c1: fe = st.selectbox("Filter Event",["All"]+[e["name"] for e in events],key="reg_fe")
        with c2: fy = st.selectbox("Filter Year",["All","1st Year","2nd Year","3rd Year","4th Year","PG","PhD"],key="reg_fy")
        with c3: fa = st.selectbox("Attended",["All","Yes","No"],key="reg_fa")

        filtered_r = regs
        if fe!="All": filtered_r=[r for r in filtered_r if r.get("event_name")==fe]
        if fy!="All": filtered_r=[r for r in filtered_r if r.get("year")==fy]
        if fa=="Yes": filtered_r=[r for r in filtered_r if r.get("attended")]
        elif fa=="No": filtered_r=[r for r in filtered_r if not r.get("attended")]

        if filtered_r:
            df = pd.DataFrame([{
                "Reg ID":r.get("reg_id",""), "Name":r["student_name"],
                "Roll":r["roll_no"], "Email":r["email"], "Phone":r.get("phone",""),
                "Event":r["event_name"], "Department":r.get("department",""),
                "Year":r.get("year",""), "Attended":"✅" if r.get("attended") else "❌",
                "Certificate":"✅" if r.get("certificate_issued") else "❌",
                "Registered At":r.get("registered_at","")[:16],
            } for r in filtered_r])
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.markdown(f"<div style='color:var(--muted);font-size:0.8rem;'>{len(filtered_r)} registrations</div>", unsafe_allow_html=True)
            col_dl1, col_dl2 = st.columns(2)
            with col_dl1:
                st.download_button("📥 Export CSV", df.to_csv(index=False).encode(), "registrations.csv","text/csv")
            with col_dl2:
                # Bulk delete
                if st.button("🗑️ Delete Shown Registrations"):
                    ids_to_del = {r.get("id") for r in filtered_r}
                    regs = [r for r in regs if r.get("id") not in ids_to_del]
                    save("registrations.json", regs)
                    st.success("Deleted."); st.rerun()
        else:
            st.info("No registrations found.")

    with tab3:
        st.markdown("#### ✅ Mark Attendance")
        c1,c2 = st.columns(2)
        with c1:
            att_roll = st.text_input("Roll Number to Mark Attended")
        with c2:
            att_event = st.selectbox("Event",["All"]+[e["name"] for e in events],key="att_ev")
        if st.button("Mark Attended", use_container_width=True):
            updated=False
            for r in regs:
                cond = r["roll_no"]==att_roll
                if att_event!="All": cond = cond and r.get("event_name")==att_event
                if cond:
                    r["attended"]=True; updated=True
            if updated:
                save("registrations.json", regs)
                st.success("Marked as attended!")
            else:
                st.warning("No matching registration found.")

        st.markdown("#### 📋 Attendance Summary by Event")
        for e in events:
            e_regs = [r for r in regs if r.get("event_id")==e["id"]]
            if e_regs:
                attended = sum(1 for r in e_regs if r.get("attended"))
                total    = len(e_regs)
                pct_a    = int(attended/total*100) if total else 0
                st.markdown(f"""
<div class="glass" style="margin-bottom:0.5rem;">
  <div style="display:flex;justify-content:space-between;align-items:center;">
    <span style="font-weight:600;color:#fff;font-size:0.88rem;">{e['name']}</span>
    <span style="color:{'#10B981' if pct_a>=70 else '#F59E0B'};font-weight:700;">{attended}/{total} ({pct_a}%)</span>
  </div>
  {progress_bar(pct_a)}
</div>""", unsafe_allow_html=True)

    with tab4:
        if regs:
            c1,c2 = st.columns(2)
            with c1:
                dept_map = defaultdict(int)
                for r in regs: dept_map[r.get("department","Unknown")]+=1
                df_d = pd.DataFrame(list(dept_map.items()),columns=["Dept","Count"])
                fig = px.pie(df_d,names="Dept",values="Count",hole=0.4,
                             color_discrete_sequence=COLOR_SEQ,title="By Department")
                fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                  height=280,margin=dict(l=0,r=0,t=30,b=0),
                                  font=dict(family="Space Grotesk",color="#7070A0",size=10))
                st.plotly_chart(fig,use_container_width=True)
            with c2:
                year_map = defaultdict(int)
                for r in regs: year_map[r.get("year","Unknown")]+=1
                df_y = pd.DataFrame(list(year_map.items()),columns=["Year","Count"])
                fig2 = px.bar(df_y.sort_values("Count",ascending=False),x="Year",y="Count",
                              color="Count",color_continuous_scale=["#3B82F6","#7C3AED","#EC4899"],
                              title="By Year")
                fig2.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                   plot_bgcolor="rgba(0,0,0,0)",height=280,
                                   margin=dict(l=0,r=0,t=30,b=40),coloraxis_showscale=False,
                                   font=dict(family="Space Grotesk",color="#7070A0",size=11))
                st.plotly_chart(fig2,use_container_width=True)

            # Event-wise registration funnel
            ev_reg_data = [(e["name"][:20], e.get("capacity",0), e.get("registered",0)) for e in events if e.get("registered",0)>0]
            if ev_reg_data:
                df_ev = pd.DataFrame(ev_reg_data, columns=["Event","Capacity","Registered"])
                fig3 = go.Figure()
                fig3.add_trace(go.Bar(name="Capacity",x=df_ev["Event"],y=df_ev["Capacity"],marker_color="rgba(124,58,237,0.3)",marker_line_width=0))
                fig3.add_trace(go.Bar(name="Registered",x=df_ev["Event"],y=df_ev["Registered"],marker_color="#EC4899",marker_line_width=0))
                fig3.update_layout(barmode="overlay",template="plotly_dark",
                                   paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                                   height=280,margin=dict(l=0,r=0,t=10,b=60),
                                   font=dict(family="Space Grotesk",color="#7070A0",size=11),
                                   title="Capacity vs Registrations")
                st.plotly_chart(fig3,use_container_width=True)
        else:
            st.info("No registration data yet.")

# ══════════════════════════════════════════════════════════════
# PAGE: TASKS & CHECKLISTS
# ══════════════════════════════════════════════════════════════
def page_tasks():
    tasks     = load("tasks.json", [])
    templates = load("checklist_templates.json", [])
    events    = load("events.json", [])
    page_header("✅","Tasks & Checklists","Manage event preparation tasks, assign responsibilities, and use checklist templates.")

    tab1,tab2,tab3 = st.tabs(["📝 Add Task","📋 Task Board","📝 Checklist Templates"])

    with tab1:
        c1,c2,c3 = st.columns(3)
        with c1:
            t_title    = st.text_input("Task Title *")
            t_event    = st.selectbox("Related Event",["General"]+[e["name"] for e in events])
            t_cat      = st.selectbox("Category",["Logistics","Marketing","Technical","Finance","Communication","Decoration","Security","Catering","Other"])
        with c2:
            t_priority = st.selectbox("Priority",PRIORITY_OPTIONS)
            t_assignee = st.text_input("Assigned To")
            t_due      = st.date_input("Due Date",value=date.today()+timedelta(days=3))
        with c3:
            t_notes = st.text_area("Notes",height=100)
        if st.button("➕ Add Task",use_container_width=True):
            if not t_title:
                st.error("Title required.")
            else:
                tasks.append({
                    "id":str(uuid.uuid4()), "title":t_title, "event":t_event,
                    "category":t_cat, "priority":t_priority, "assignee":t_assignee,
                    "due":str(t_due), "notes":t_notes, "done":False,
                    "created_at":str(datetime.now()), "sub_tasks":[], "comments":[], "attachments":[],
                })
                save("tasks.json",tasks)
                log_audit("TASK_CREATE",f"Task '{t_title}' created.")
                st.success("✅ Task added!"); st.rerun()

    with tab2:
        c1,c2,c3 = st.columns(3)
        with c1: show_done = st.checkbox("Show Completed",value=True)
        with c2: fp = st.selectbox("Priority Filter",["All"]+PRIORITY_OPTIONS,key="task_fp")
        with c3: fc = st.selectbox("Category Filter",["All","Logistics","Marketing","Technical","Finance","Communication","Decoration","Security","Catering","Other"],key="task_fc")

        display_t = tasks
        if not show_done: display_t=[t for t in tasks if not t.get("done")]
        if fp!="All":     display_t=[t for t in display_t if t.get("priority")==fp]
        if fc!="All":     display_t=[t for t in display_t if t.get("category")==fc]

        done_c = sum(1 for t in tasks if t.get("done"))
        total_t= len(tasks)
        pct_t  = int(done_c/max(total_t,1)*100)
        st.markdown(f"""
<div class="glass" style="margin-bottom:1rem;">
  <div style="display:flex;justify-content:space-between;margin-bottom:0.4rem;">
    <span style="font-weight:600;">Overall Task Progress</span>
    <span style="color:#7C3AED;font-weight:700;">{done_c}/{total_t} ({pct_t}%)</span>
  </div>
  {progress_bar(pct_t)}
</div>""", unsafe_allow_html=True)

        # Group by category
        by_cat = defaultdict(list)
        for t in display_t: by_cat[t.get("category","Other")].append(t)

        for cat, cat_tasks in by_cat.items():
            with st.expander(f"📁 {cat} ({len(cat_tasks)} tasks)", expanded=True):
                for t in cat_tasks:
                    done_style = "opacity:0.45;" if t.get("done") else ""
                    days_until = (datetime.strptime(t["due"],"%Y-%m-%d").date()-date.today()).days if t.get("due") else 99
                    due_color  = "#EF4444" if days_until<0 else ("#F59E0B" if days_until<=2 else "#7070A0")
                    c1,c2,c3 = st.columns([6,1,1])
                    with c1:
                        st.markdown(f"""
<div class="ev-card" style="{done_style}padding-left:1rem;">
  <div style="display:flex;gap:0.4rem;align-items:center;flex-wrap:wrap;">
    <span style="font-weight:700;color:#fff;">{'✅ ' if t.get('done') else ''}{t['title']}</span>
    {priority_badge(t.get('priority','Medium'))}
    <span class="badge b-gray">{t.get('category','')}</span>
  </div>
  <div style="display:flex;gap:1rem;margin-top:0.35rem;flex-wrap:wrap;">
    <span class="ev-meta">📅 Due: <span style="color:{due_color};">{t.get('due','')}</span></span>
    <span class="ev-meta">👤 {t.get('assignee','Unassigned')}</span>
    <span class="ev-meta">🎪 {t.get('event','General')}</span>
  </div>
  {f'<div style="color:var(--muted);font-size:0.78rem;margin-top:0.3rem;">{t.get("notes","")}</div>' if t.get("notes") else ''}
</div>""", unsafe_allow_html=True)
                    with c2:
                        lbl = "↩️ Undo" if t.get("done") else "✅"
                        if st.button(lbl,key=f"td_{t['id']}"):
                            for tk in tasks:
                                if tk["id"]==t["id"]: tk["done"]=not tk["done"]
                            save("tasks.json",tasks); st.rerun()
                    with c3:
                        if st.button("🗑️",key=f"tdd_{t['id']}"):
                            tasks=[tk for tk in tasks if tk["id"]!=t["id"]]
                            save("tasks.json",tasks); st.rerun()

    with tab3:
        st.markdown("#### 📝 Checklist Templates")
        col_tpl1, col_tpl2 = st.columns(2)
        for i, tpl in enumerate(templates):
            col = col_tpl1 if i%2==0 else col_tpl2
            with col:
                with st.expander(f"📋 {tpl['name']} ({len(tpl['items'])} items)"):
                    for item in tpl["items"]:
                        st.markdown(f"<div style='padding:0.3rem 0;border-bottom:1px solid var(--border2);font-size:0.83rem;color:var(--text);'>◦ {item}</div>", unsafe_allow_html=True)
                    if st.button(f"📥 Import to Tasks — {tpl['name']}", key=f"tpl_{tpl['id']}"):
                        count = 0
                        for item in tpl["items"]:
                            if not any(t["title"]==item for t in tasks):
                                tasks.append({
                                    "id":str(uuid.uuid4()), "title":item, "event":"General",
                                    "category":"Logistics", "priority":"Medium", "assignee":"",
                                    "due":str(date.today()+timedelta(days=7)), "notes":"", "done":False,
                                    "created_at":str(datetime.now()), "sub_tasks":[], "comments":[], "attachments":[],
                                })
                                count += 1
                        save("tasks.json",tasks)
                        st.success(f"Imported {count} tasks!"); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: VOLUNTEERS
# ══════════════════════════════════════════════════════════════
def page_volunteers():
    vols   = load("volunteers.json", [])
    events = load("events.json", [])
    page_header("🤝","Volunteer Management","Recruit, assign, track hours, and rate volunteers.")

    tab1,tab2,tab3 = st.tabs(["➕ Add Volunteer","📋 Directory","📊 Performance"])

    with tab1:
        c1,c2,c3 = st.columns(3)
        with c1:
            vn = st.text_input("Full Name *")
            ve = st.text_input("Email *")
            vp = st.text_input("Phone")
            vd = st.selectbox("Department",DEPARTMENTS[:-1])
        with c2:
            vy = st.selectbox("Year",["1st Year","2nd Year","3rd Year","4th Year","PG"])
            vr = st.text_input("Role / Responsibility",placeholder="e.g., Stage Manager")
            vev= st.selectbox("Assigned Event",["General"]+[e["name"] for e in events])
            vs = st.text_input("Skills",placeholder="Photography, MC, Technical")
        with c3:
            vh = st.number_input("Hours Committed",min_value=0,max_value=200,value=8)
            vt = st.selectbox("T-Shirt Size",["S","M","L","XL","XXL"])
            vst= st.selectbox("Status",["Active","Inactive","On Leave"])
            vem= st.text_input("Emergency Contact",placeholder="Name, Phone")

        if st.button("➕ Add Volunteer",use_container_width=True):
            if not vn or not ve:
                st.error("Name and email required.")
            else:
                vols.append({
                    "id":str(uuid.uuid4()), "name":vn, "email":ve, "phone":vp,
                    "department":vd, "year":vy, "role":vr, "event":vev, "skills":vs,
                    "hours_committed":int(vh), "hours_completed":0, "rating":0.0,
                    "status":vst, "tshirt_size":vt, "emergency_contact":vem,
                    "joined_at":str(datetime.now()),
                })
                save("volunteers.json",vols)
                log_audit("VOL_ADD",f"Volunteer '{vn}' added.")
                st.success(f"✅ {vn} added!"); st.rerun()

    with tab2:
        c1,c2 = st.columns(2)
        with c1: fve = st.selectbox("Filter Event",["All"]+[e["name"] for e in events],key="vol_fev")
        with c2: fvs = st.selectbox("Filter Status",["All","Active","Inactive","On Leave"],key="vol_fs")
        filt_v = vols
        if fve!="All": filt_v=[v for v in filt_v if v.get("event")==fve]
        if fvs!="All": filt_v=[v for v in filt_v if v.get("status")==fvs]

        if filt_v:
            for v in filt_v:
                hr_pct = int(v.get("hours_completed",0)/max(v.get("hours_committed",1),1)*100)
                c1,c2,c3 = st.columns([5,1,1])
                with c1:
                    st.markdown(f"""
<div class="ev-card">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <span style="font-weight:700;color:#fff;">{v['name']}</span>
      <span class="badge {'b-green' if v.get('status')=='Active' else 'b-gray'}" style="margin-left:0.4rem;">{v.get('status','Active')}</span>
    </div>
    <span style="color:#F59E0B;font-size:0.85rem;">{'⭐'*int(v.get('rating',0)) if v.get('rating') else '—'}</span>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.2rem;margin-top:0.5rem;">
    <div class="ev-meta">📧 {v.get('email','')}</div>
    <div class="ev-meta">📱 {v.get('phone','')}</div>
    <div class="ev-meta">🏛️ {v.get('department','')} · {v.get('year','')}</div>
    <div class="ev-meta">🎭 {v.get('role','')}</div>
    <div class="ev-meta">🎪 {v.get('event','General')}</div>
    <div class="ev-meta">🛠️ {v.get('skills','')}</div>
  </div>
  <div style="margin-top:0.5rem;">
    <div style="font-size:0.75rem;color:var(--muted);margin-bottom:0.2rem;">Hours: {v.get('hours_completed',0)}/{v.get('hours_committed',0)}</div>
    {progress_bar(hr_pct)}
  </div>
</div>""", unsafe_allow_html=True)
                with c2:
                    new_h = st.number_input("Hours Done",min_value=0,max_value=200,
                                             value=int(v.get("hours_completed",0)),key=f"vh_{v['id']}",label_visibility="collapsed")
                    if new_h != v.get("hours_completed",0):
                        for vol in vols:
                            if vol["id"]==v["id"]: vol["hours_completed"]=new_h
                        save("volunteers.json",vols); st.rerun()
                with c3:
                    if st.button("🗑️",key=f"vdel_{v['id']}"):
                        vols=[vol for vol in vols if vol["id"]!=v["id"]]
                        save("volunteers.json",vols); st.rerun()

            df_v = pd.DataFrame([{
                "Name":v["name"],"Email":v["email"],"Phone":v.get("phone",""),
                "Dept":v.get("department",""),"Year":v.get("year",""),
                "Role":v.get("role",""),"Event":v.get("event","General"),
                "Hours Committed":v.get("hours_committed",0),"Hours Done":v.get("hours_completed",0),
                "Status":v.get("status",""),"T-Shirt":v.get("tshirt_size",""),
            } for v in filt_v])
            st.download_button("📥 Export Volunteers CSV", df_v.to_csv(index=False).encode(),"volunteers.csv","text/csv")
        else:
            st.info("No volunteers found.")

    with tab3:
        if vols:
            total_h_committed = sum(v.get("hours_committed",0) for v in vols)
            total_h_done      = sum(v.get("hours_completed",0) for v in vols)
            active_count      = sum(1 for v in vols if v.get("status")=="Active")
            c1,c2,c3 = st.columns(3)
            with c1: st.markdown(kpi_card("🙋",len(vols),"Total Volunteers","purple"), unsafe_allow_html=True)
            with c2: st.markdown(kpi_card("⏰",total_h_done,"Hours Completed","green",f"/{total_h_committed} committed"), unsafe_allow_html=True)
            with c3: st.markdown(kpi_card("✅",active_count,"Active Now","blue"), unsafe_allow_html=True)

            dept_v = defaultdict(int)
            for v in vols: dept_v[v.get("department","Unknown")]+=1
            df_dv = pd.DataFrame(list(dept_v.items()),columns=["Dept","Count"])
            fig = px.bar(df_dv.sort_values("Count"),x="Count",y="Dept",orientation="h",
                         color="Count",color_continuous_scale=["#3B82F6","#7C3AED"],
                         template="plotly_dark",title="Volunteers by Department")
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                              margin=dict(l=0,r=0,t=30,b=0),height=260,coloraxis_showscale=False,
                              font=dict(family="Space Grotesk",color="#7070A0",size=11))
            st.plotly_chart(fig,use_container_width=True)

# ══════════════════════════════════════════════════════════════
# PAGE: BUDGET TRACKER
# ══════════════════════════════════════════════════════════════
def page_budget():
    events = load("events.json", [])
    page_header("💰","Budget Tracker","Comprehensive financial monitoring with forecasting and alerts.")

    total_b = sum(e.get("budget",0) for e in events)
    total_e = sum(e.get("expenses",0) for e in events)
    remaining = total_b - total_e
    util_pct  = int(total_e/max(total_b,1)*100)

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(kpi_card("💰",f"₹{total_b/100000:.1f}L","Total Budget","purple"), unsafe_allow_html=True)
    with c2: st.markdown(kpi_card("📤",f"₹{total_e/100000:.1f}L","Total Spent","pink"), unsafe_allow_html=True)
    with c3: st.markdown(kpi_card("💵",f"₹{remaining/100000:.1f}L","Remaining","green"), unsafe_allow_html=True)
    with c4: st.markdown(kpi_card("📊",f"{util_pct}%","Utilization","amber" if util_pct<85 else "red"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Waterfall chart
    fig_wf = go.Figure(go.Waterfall(
        name="Budget Flow",
        orientation="v",
        measure=["absolute"]+["relative"]*len(events)+["total"],
        x=["Total Budget"]+[e["name"][:15] for e in events]+["Balance"],
        y=[total_b]+[-e.get("expenses",0) for e in events]+[remaining],
        connector={"line":{"color":"rgba(124,58,237,0.3)"}},
        increasing={"marker":{"color":"#10B981"}},
        decreasing={"marker":{"color":"#EF4444"}},
        totals={"marker":{"color":"#7C3AED"}},
        textposition="outside",
        text=[f"₹{total_b:,.0f}"]+[f"-₹{e.get('expenses',0):,.0f}" for e in events]+[f"₹{remaining:,.0f}"],
        textfont={"size":9,"color":"#9090A0"},
    ))
    fig_wf.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)",height=300,
                          margin=dict(l=0,r=0,t=10,b=60),showlegend=False,
                          font=dict(family="Space Grotesk",color="#7070A0",size=11))
    st.plotly_chart(fig_wf, use_container_width=True)

    # Per-event table with alerts
    st.markdown('<div class="sec-title">📋 Event-wise Financial Summary</div>', unsafe_allow_html=True)
    for e in events:
        b = e.get("budget",0); ex = e.get("expenses",0)
        pct_u = int(ex/max(b,1)*100)
        bar_c = "red" if pct_u>=90 else ("amber" if pct_u>=70 else "")
        alert = "🔴 OVER BUDGET!" if ex>b else ("⚠️ Near Limit" if pct_u>=85 else "")
        st.markdown(f"""
<div class="ev-card">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <span style="font-weight:700;color:#fff;">{e['name']}</span>
      {f'<span style="color:#EF4444;font-size:0.8rem;margin-left:0.5rem;">{alert}</span>' if alert else ''}
    </div>
    <div style="display:flex;gap:1.5rem;font-size:0.83rem;">
      <div>Budget: <b style="color:#C4B5FD;">₹{b:,}</b></div>
      <div>Spent: <b style="color:#EC4899;">₹{ex:,}</b></div>
      <div>Remaining: <b style="color:#{'EF4444' if ex>b else '10B981'};">₹{b-ex:,}</b></div>
    </div>
  </div>
  {progress_bar(pct_u, bar_c)}
  <div style="font-size:0.72rem;color:var(--muted);margin-top:0.3rem;">{pct_u}% utilized</div>
</div>""", unsafe_allow_html=True)

    st.markdown("#### ✏️ Update Event Financials")
    ev_map = {e["id"]:e["name"] for e in events}
    sel_id = st.selectbox("Select Event", list(ev_map.keys()), format_func=lambda x: ev_map[x])
    sel_ev = next((e for e in events if e["id"]==sel_id), {})
    c1,c2,c3 = st.columns(3)
    with c1: new_b = st.number_input("Budget (₹)",value=int(sel_ev.get("budget",0)),step=1000)
    with c2: new_e = st.number_input("Expenses (₹)",value=int(sel_ev.get("expenses",0)),step=500)
    with c3: expense_note = st.text_input("Expense Note",placeholder="e.g., Catering payment")
    if st.button("💾 Update Financials",use_container_width=True):
        for ev in events:
            if ev["id"]==sel_id:
                ev["budget"]  = new_b
                ev["expenses"]= new_e
        save("events.json",events)
        log_audit("BUDGET_UPDATE",f"{sel_ev.get('name','')} budget={new_b}, expenses={new_e}. Note:{expense_note}")
        st.success("Updated!"); st.rerun()

    # Export
    df_budget = pd.DataFrame([{
        "Event":e["name"],"Category":e.get("category",""),
        "Budget(₹)":e.get("budget",0),"Expenses(₹)":e.get("expenses",0),
        "Remaining(₹)":e.get("budget",0)-e.get("expenses",0),
        "Utilization(%)":round(e.get("expenses",0)/max(e.get("budget",1),1)*100,1),
    } for e in events])
    st.download_button("📥 Export Budget Report CSV", df_budget.to_csv(index=False).encode(),"budget_report.csv","text/csv")

# ══════════════════════════════════════════════════════════════
# PAGE: VENUE MANAGER
# ══════════════════════════════════════════════════════════════
def page_venue_manager():
    venues = load("venues.json", [])
    events = load("events.json", [])
    page_header("🏛️","Venue Manager","Track venues, capacities, facilities, and booking status.")

    tab1,tab2 = st.tabs(["🏛️ Venue Directory","➕ Add Venue"])
    with tab1:
        for v in venues:
            ev_using = [e["name"] for e in events if e.get("venue")==v["name"] and e.get("status") in ["Upcoming","Ongoing"]]
            booked   = len(ev_using)>0
            stat_badge_cls = "b-red" if booked else "b-green"
            stat_label     = f"Booked ({', '.join(ev_using[:2])})" if booked else "Available"
            fac_html = " ".join([f'<span class="badge b-blue" style="font-size:0.68rem;">{f}</span>' for f in v.get("facilities",[])])
            st.markdown(f"""
<div class="ev-card">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <div class="ev-card-title">🏛️ {v['name']}</div>
      <div class="ev-meta">Floor: {v.get('floor','')} · Capacity: {v.get('capacity',0)} · Contact: {v.get('contact','')}</div>
    </div>
    <span class="badge {stat_badge_cls}">{stat_label}</span>
  </div>
  <div style="margin-top:0.5rem;">{fac_html}</div>
</div>""", unsafe_allow_html=True)

    with tab2:
        c1,c2 = st.columns(2)
        with c1:
            vname = st.text_input("Venue Name *")
            vcap  = st.number_input("Capacity",min_value=1,max_value=100000,value=200)
            vfloor= st.text_input("Floor/Location")
        with c2:
            vcontact = st.text_input("Contact Person")
            vfac_str = st.text_input("Facilities (comma-separated)",placeholder="AC, Projector, Wi-Fi...")
        if st.button("➕ Add Venue",use_container_width=True):
            if not vname:
                st.error("Venue name required.")
            else:
                venues.append({
                    "id":str(uuid.uuid4()), "name":vname, "capacity":int(vcap),
                    "floor":vfloor, "contact":vcontact,
                    "facilities":[f.strip() for f in vfac_str.split(",") if f.strip()],
                    "booking_status":"Available",
                })
                save("venues.json",venues)
                st.success("Venue added!"); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: SPONSORS
# ══════════════════════════════════════════════════════════════
def page_sponsors():
    sponsors = load("sponsors.json", [])
    events   = load("events.json", [])
    page_header("🏆","Sponsor Management","Manage sponsorships, track contributions, and maintain relationships.")

    tab1,tab2,tab3 = st.tabs(["➕ Add Sponsor","📋 Directory","📊 Analytics"])

    with tab1:
        c1,c2,c3 = st.columns(3)
        with c1:
            sname  = st.text_input("Company / Sponsor Name *")
            stype  = st.selectbox("Sponsorship Type",["Title Sponsor","Co-Sponsor","Associate Sponsor","In-Kind","Media Partner","Community Partner","Other"])
            stier  = st.selectbox("Tier",["Platinum","Gold","Silver","Bronze","Partner"])
        with c2:
            samount= st.number_input("Amount (₹)",min_value=0,step=5000)
            scontact=st.text_input("Contact Person")
            semail = st.text_input("Email *")
        with c3:
            sphone = st.text_input("Phone")
            sevent = st.selectbox("Associated Event",["All Events"]+[e["name"] for e in events])
            sstatus= st.selectbox("Status",["Confirmed","Invoice Sent","Pending","Negotiating","Declined"])
        swebsite = st.text_input("Website",placeholder="https://")
        sperks   = st.text_input("Perks Offered",placeholder="Logo on banner, 2 stalls, 10 passes...")
        snotes   = st.text_area("Internal Notes",height=80)
        if st.button("➕ Add Sponsor",use_container_width=True):
            if not sname or not semail:
                st.error("Name and email required.")
            else:
                sponsors.append({
                    "id":str(uuid.uuid4()), "name":sname, "type":stype, "tier":stier,
                    "amount":samount, "contact":scontact, "email":semail, "phone":sphone,
                    "event":sevent, "website":swebsite, "status":sstatus,
                    "perks":sperks, "notes":snotes, "added_at":str(datetime.now()),
                })
                save("sponsors.json",sponsors)
                log_audit("SPONSOR_ADD",f"Sponsor '{sname}' added. Amount: ₹{samount}")
                st.success(f"✅ {sname} added!"); st.rerun()

    with tab2:
        if not sponsors:
            st.info("No sponsors yet.")
        else:
            total_s = sum(s.get("amount",0) for s in sponsors)
            confirmed = sum(s.get("amount",0) for s in sponsors if s.get("status")=="Confirmed")
            c1,c2,c3 = st.columns(3)
            with c1: st.markdown(kpi_card("🏆",len(sponsors),"Total Sponsors","purple"), unsafe_allow_html=True)
            with c2: st.markdown(kpi_card("💰",f"₹{total_s:,}","Total Value","green"), unsafe_allow_html=True)
            with c3: st.markdown(kpi_card("✅",f"₹{confirmed:,}","Confirmed","blue"), unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            # Group by tier
            for tier in ["Platinum","Gold","Silver","Bronze","Partner"]:
                t_sponsors = [s for s in sponsors if s.get("tier")==tier]
                if t_sponsors:
                    tier_cls = {"Platinum":"tier-platinum","Gold":"tier-gold","Silver":"tier-silver"}.get(tier,"")
                    st.markdown(f"##### 🥇 {tier} Sponsors")
                    for s in t_sponsors:
                        stat_cls = {"Confirmed":"b-green","Pending":"b-amber","Invoice Sent":"b-blue","Declined":"b-red"}.get(s.get("status",""),"b-gray")
                        c1,c2,c3 = st.columns([5,1,1])
                        with c1:
                            st.markdown(f"""
<div class="ev-card {tier_cls}">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <span class="ev-card-title">{s['name']}</span>
      <span class="badge b-purple" style="margin-left:0.4rem;">{s.get('type','')}</span>
      <span class="badge {stat_cls}" style="margin-left:0.4rem;">{s.get('status','')}</span>
    </div>
    <span style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:800;color:#10B981;">₹{s.get('amount',0):,}</span>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.2rem;margin-top:0.5rem;">
    <div class="ev-meta">👤 {s.get('contact','')} · {s.get('email','')}</div>
    <div class="ev-meta">🎪 {s.get('event','')}</div>
    <div class="ev-meta">🌐 {s.get('website','')}</div>
    <div class="ev-meta">🎁 {s.get('perks','')[:50]}</div>
  </div>
</div>""", unsafe_allow_html=True)
                        with c2:
                            new_st = st.selectbox("",["Confirmed","Invoice Sent","Pending","Negotiating","Declined"],
                                                  index=["Confirmed","Invoice Sent","Pending","Negotiating","Declined"].index(s.get("status","Pending")),
                                                  key=f"sst_{s['id']}",label_visibility="collapsed")
                            if new_st != s.get("status"):
                                for sp in sponsors:
                                    if sp["id"]==s["id"]: sp["status"]=new_st
                                save("sponsors.json",sponsors); st.rerun()
                        with c3:
                            if st.button("🗑️",key=f"sdel_{s['id']}"):
                                sponsors=[sp for sp in sponsors if sp["id"]!=s["id"]]
                                save("sponsors.json",sponsors); st.rerun()

            df_s = pd.DataFrame([{
                "Name":s["name"],"Tier":s.get("tier",""),"Type":s.get("type",""),
                "Amount(₹)":s.get("amount",0),"Contact":s.get("contact",""),
                "Email":s.get("email",""),"Event":s.get("event",""),"Status":s.get("status",""),
            } for s in sponsors])
            st.download_button("📥 Export Sponsors CSV", df_s.to_csv(index=False).encode(),"sponsors.csv","text/csv")

    with tab3:
        if sponsors:
            c1,c2 = st.columns(2)
            with c1:
                tier_amt = defaultdict(int)
                for s in sponsors: tier_amt[s.get("tier","Other")]+=s.get("amount",0)
                df_t = pd.DataFrame(list(tier_amt.items()),columns=["Tier","Amount"])
                fig = px.pie(df_t,names="Tier",values="Amount",hole=0.45,
                             color_discrete_sequence=["#C0C0C0","#FFD700","#CD7F32","#7C3AED","#3B82F6"],
                             title="Sponsorship by Tier")
                fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                  height=260,margin=dict(l=0,r=0,t=30,b=0),
                                  font=dict(family="Space Grotesk",color="#7070A0",size=10))
                st.plotly_chart(fig,use_container_width=True)
            with c2:
                stat_amt = defaultdict(int)
                for s in sponsors: stat_amt[s.get("status","")]+=s.get("amount",0)
                df_st = pd.DataFrame(list(stat_amt.items()),columns=["Status","Amount"])
                fig2 = px.bar(df_st,x="Status",y="Amount",color="Amount",
                              color_continuous_scale=["#3B82F6","#10B981"],
                              template="plotly_dark",title="Amount by Status")
                fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                                   height=260,margin=dict(l=0,r=0,t=30,b=40),coloraxis_showscale=False,
                                   font=dict(family="Space Grotesk",color="#7070A0",size=11))
                st.plotly_chart(fig2,use_container_width=True)

# ══════════════════════════════════════════════════════════════
# PAGE: ANNOUNCEMENTS
# ══════════════════════════════════════════════════════════════
def page_announcements():
    events = load("events.json", [])
    notifs = load("notifications.json", [])
    page_header("📣","Announcements","Post event-specific and system-wide announcements.")

    tab1,tab2 = st.tabs(["📢 Post Announcement","🔔 Notification Center"])

    with tab1:
        scope = st.radio("Scope",["Specific Event","All Events / System-Wide"],horizontal=True)
        sel_id = None
        if scope=="Specific Event":
            ev_map = {e["id"]:e["name"] for e in events}
            sel_id = st.selectbox("Select Event",list(ev_map.keys()),format_func=lambda x: ev_map[x])

        c1,c2 = st.columns(2)
        with c1:
            ann_title = st.text_input("Announcement Title *")
            ann_type  = st.selectbox("Type",["info","success","warning","danger"])
            ann_prio  = st.selectbox("Priority",["High","Medium","Low"])
        with c2:
            ann_body  = st.text_area("Body *",height=120)
            ann_cat   = st.selectbox("Category",["General","Registration","Budget","Event","Sponsor","Schedule","Result","Other"])

        if st.button("📢 Post Announcement",use_container_width=True):
            if not ann_title or not ann_body:
                st.error("Title and body required.")
            else:
                notifs.append({
                    "id":str(uuid.uuid4()), "title":ann_title,
                    "message":ann_body, "type":ann_type, "category":ann_cat,
                    "priority":ann_prio, "date":str(datetime.now()),
                    "read":False, "event_id":sel_id or "", "action_url":"",
                })
                save("notifications.json",notifs)
                if sel_id:
                    for ev in events:
                        if ev["id"]==sel_id:
                            ev.setdefault("announcements",[]).append({
                                "title":ann_title,"body":ann_body,"date":str(datetime.now()),
                            })
                    save("events.json",events)
                log_audit("ANNOUNCEMENT",f"Posted: '{ann_title}'")
                st.success("✅ Announcement posted!"); st.rerun()

    with tab2:
        unread = [n for n in notifs if not n.get("read")]
        read   = [n for n in notifs if  n.get("read")]
        c1,c2,_ = st.columns([1,1,4])
        with c1:
            if st.button("✅ Mark All Read",use_container_width=True):
                for n in notifs: n["read"]=True
                save("notifications.json",notifs); st.rerun()
        with c2:
            if st.button("🗑️ Clear Read",use_container_width=True):
                notifs=[n for n in notifs if not n.get("read")]
                save("notifications.json",notifs); st.rerun()

        st.markdown(f"**🔴 Unread ({len(unread)})**")
        if not unread:
            st.markdown('<div class="glass" style="color:var(--muted);text-align:center;padding:1.5rem;">All caught up! 🎉</div>', unsafe_allow_html=True)
        for n in reversed(unread):
            icon_map={"info":"ℹ️","success":"✅","warning":"⚠️","danger":"❌"}
            icon = icon_map.get(n.get("type","info"),"📣")
            prio_cls = {"High":"b-red","Medium":"b-amber","Low":"b-green"}.get(n.get("priority","Medium"),"b-gray")
            c1,c2 = st.columns([9,1])
            with c1:
                st.markdown(f"""
<div class="notif-item unread">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;">
    <div class="notif-title">{icon} {n['title']}
      <span class="badge {prio_cls}" style="margin-left:0.4rem;font-size:0.65rem;">{n.get('priority','')}</span>
      <span class="badge b-gray" style="margin-left:0.3rem;font-size:0.65rem;">{n.get('category','')}</span>
    </div>
  </div>
  <div class="notif-body">{n.get('message','')}</div>
  <div class="notif-time">🕐 {n.get('date','')[:16]}</div>
</div>""", unsafe_allow_html=True)
            with c2:
                if st.button("✓",key=f"nr_{n['id']}"):
                    for nt in notifs:
                        if nt["id"]==n["id"]: nt["read"]=True
                    save("notifications.json",notifs); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: POLLS & VOTING
# ══════════════════════════════════════════════════════════════
def page_polls():
    polls = load("polls.json", [])
    events= load("events.json", [])
    page_header("📊 ","Polls & Voting","Create polls, gather feedback votes, and analyze results.")

    tab1,tab2 = st.tabs(["📊 Active Polls","➕ Create Poll"])

    with tab1:
        if not polls:
            st.info("No polls yet.")
        else:
            for p in polls:
                total_votes = sum(p["votes"].values())
                is_active = p.get("active",True)
                with st.expander(f"{'🟢' if is_active else '🔴'} {p['question']}", expanded=is_active):
                    st.markdown(f"""
<div style="display:flex;gap:0.5rem;margin-bottom:0.75rem;flex-wrap:wrap;">
  <span class="badge {'b-green' if is_active else 'b-gray'}">{'Active' if is_active else 'Closed'}</span>
  <span class="badge b-gray">Ends: {p.get('ends_at','')}</span>
  <span class="badge b-blue">{total_votes} total votes</span>
  <span class="badge b-purple">{p.get('event','General')}</span>
</div>""", unsafe_allow_html=True)
                    for opt, cnt in p["votes"].items():
                        pct_v = int(cnt/max(total_votes,1)*100)
                        st.markdown(f"""
<div style="margin-bottom:0.6rem;">
  <div style="display:flex;justify-content:space-between;font-size:0.85rem;margin-bottom:0.25rem;">
    <span style="color:#fff;">{opt}</span>
    <span style="color:var(--muted);">{cnt} votes ({pct_v}%)</span>
  </div>
  {progress_bar(pct_v)}
</div>""", unsafe_allow_html=True)

                    # Vote button
                    if is_active:
                        sel_opt = st.selectbox("Cast your vote",list(p["votes"].keys()),key=f"pvote_{p['id']}")
                        if st.button("🗳️ Vote",key=f"pb_{p['id']}"):
                            for pl in polls:
                                if pl["id"]==p["id"]: pl["votes"][sel_opt]+=1
                            save("polls.json",polls)
                            st.success("Vote recorded!"); st.rerun()
                    c1,c2,_ = st.columns([1,1,4])
                    with c1:
                        if st.button("🔒 Close Poll" if is_active else "🔓 Reopen",key=f"ptog_{p['id']}"):
                            for pl in polls:
                                if pl["id"]==p["id"]: pl["active"]=not pl["active"]
                            save("polls.json",polls); st.rerun()
                    with c2:
                        if st.button("🗑️ Delete",key=f"pdel_{p['id']}"):
                            polls=[pl for pl in polls if pl["id"]!=p["id"]]
                            save("polls.json",polls); st.rerun()

    with tab2:
        st.markdown("#### ➕ Create New Poll")
        p_q     = st.text_input("Poll Question *")
        p_event = st.selectbox("Related Event",["General"]+[e["name"] for e in events])
        p_ends  = st.date_input("Ends On",value=date.today()+timedelta(days=7))
        num_opts= st.number_input("Number of Options",min_value=2,max_value=8,value=4)
        options = []
        for i in range(int(num_opts)):
            opt = st.text_input(f"Option {i+1}",key=f"popt_{i}",placeholder=f"Option {i+1}")
            if opt: options.append(opt)
        if st.button("🚀 Create Poll",use_container_width=True):
            if not p_q or len(options)<2:
                st.error("Question and at least 2 options required.")
            else:
                polls.append({
                    "id":str(uuid.uuid4()), "question":p_q,
                    "options":options, "votes":{opt:0 for opt in options},
                    "event":p_event, "active":True,
                    "created_at":str(datetime.now()), "ends_at":str(p_ends),
                })
                save("polls.json",polls)
                st.success("Poll created!"); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: FEEDBACK & RATINGS
# ══════════════════════════════════════════════════════════════
def page_feedback():
    events = load("events.json", [])
    page_header("⭐","Feedback & Ratings","Collect, visualize, and analyze event feedback with NPS and sentiment analysis.")

    tab1,tab2,tab3 = st.tabs(["📝 Submit Feedback","📊 Analytics","💬 All Reviews"])

    with tab1:
        ev_map = {e["id"]:f"{e['name']} ({e.get('date','')})" for e in events}
        sel_id = st.selectbox("Select Event",list(ev_map.keys()),format_func=lambda x: ev_map[x])
        c1,c2,c3 = st.columns(3)
        with c1:
            fb_name   = st.text_input("Your Name (optional)")
            fb_roll   = st.text_input("Roll Number")
        with c2:
            fb_rating = st.slider("Overall Rating",1,5,4)
            fb_aspect = st.selectbox("Aspect",["Overall","Organization","Content","Venue","Timing","Hospitality","Speakers","Catering","Technical Setup"])
        with c3:
            fb_nps    = st.slider("Would you recommend? (0–10)",0,10,8)
            fb_attend_again = st.selectbox("Would you attend similar events?",["Definitely","Probably","Uncertain","Probably Not","Definitely Not"])
        fb_comment = st.text_area("Your Review *",height=110,placeholder="Share your detailed experience...")
        fb_suggestion = st.text_input("Suggestions for Improvement")

        if st.button("📤 Submit Feedback",use_container_width=True):
            if not fb_comment:
                st.error("Please write a review.")
            else:
                for ev in events:
                    if ev["id"]==sel_id:
                        ev.setdefault("feedback",[]).append({
                            "name":fb_name or "Anonymous",
                            "roll":fb_roll, "rating":fb_rating, "aspect":fb_aspect,
                            "nps":fb_nps, "attend_again":fb_attend_again,
                            "comment":fb_comment, "suggestion":fb_suggestion,
                            "date":str(date.today()),
                        })
                save("events.json",events)
                log_audit("FEEDBACK",f"Feedback submitted for event '{ev_map[sel_id]}'")
                st.success("🙏 Thank you for your feedback!"); st.rerun()

    with tab2:
        all_fb = [(e["name"],fb) for e in events for fb in e.get("feedback",[])]
        if not all_fb:
            st.info("No feedback yet."); return

        avg_r   = sum(fb["rating"] for _,fb in all_fb)/len(all_fb)
        avg_nps = sum(fb.get("nps",8) for _,fb in all_fb)/len(all_fb)
        promoters   = sum(1 for _,fb in all_fb if fb.get("nps",0)>=9)
        detractors  = sum(1 for _,fb in all_fb if fb.get("nps",0)<=6)
        nps_score   = int((promoters-detractors)/len(all_fb)*100)

        c1,c2,c3,c4 = st.columns(4)
        with c1: st.markdown(kpi_card("⭐",f"{avg_r:.2f}","Avg Rating","purple",f"{len(all_fb)} reviews"), unsafe_allow_html=True)
        with c2: st.markdown(kpi_card("📈",f"{avg_nps:.1f}","Avg NPS Score","blue"), unsafe_allow_html=True)
        with c3: st.markdown(kpi_card("😊",promoters,"Promoters (9-10)","green"), unsafe_allow_html=True)
        with c4: st.markdown(kpi_card("📊",f"{nps_score}","Net Promoter Score","amber"), unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        c_left, c_right = st.columns(2)
        with c_left:
            # Per-event avg rating
            ev_ratings = {}
            for ev in events:
                fbs = ev.get("feedback",[])
                if fbs: ev_ratings[ev["name"][:20]] = sum(f["rating"] for f in fbs)/len(fbs)
            if ev_ratings:
                df_er = pd.DataFrame(list(ev_ratings.items()),columns=["Event","Avg Rating"]).sort_values("Avg Rating")
                fig = px.bar(df_er, x="Avg Rating", y="Event", orientation="h",
                             color="Avg Rating", range_color=[1,5],
                             color_continuous_scale=["#EF4444","#F59E0B","#10B981"],
                             title="Average Rating by Event")
                fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                  plot_bgcolor="rgba(0,0,0,0)",height=260,
                                  margin=dict(l=0,r=0,t=30,b=0),coloraxis_showscale=False,
                                  font=dict(family="Space Grotesk",color="#7070A0",size=11))
                st.plotly_chart(fig,use_container_width=True)

        with c_right:
            # Rating distribution
            rating_dist = defaultdict(int)
            for _,fb in all_fb: rating_dist[fb["rating"]]+=1
            df_rd = pd.DataFrame([(k,v) for k,v in rating_dist.items()],columns=["Stars","Count"]).sort_values("Stars")
            fig2 = px.bar(df_rd,x="Stars",y="Count",color="Stars",
                          color_continuous_scale=["#EF4444","#F59E0B","#F59E0B","#10B981","#10B981"],
                          title="Rating Distribution",range_color=[1,5])
            fig2.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                               plot_bgcolor="rgba(0,0,0,0)",height=260,
                               margin=dict(l=0,r=0,t=30,b=40),coloraxis_showscale=False,
                               font=dict(family="Space Grotesk",color="#7070A0",size=11))
            st.plotly_chart(fig2,use_container_width=True)

        # Would attend again
        att_map = defaultdict(int)
        for _,fb in all_fb: att_map[fb.get("attend_again","Uncertain")]+=1
        df_att = pd.DataFrame(list(att_map.items()),columns=["Response","Count"])
        fig3 = px.pie(df_att,names="Response",values="Count",hole=0.4,
                      color_discrete_sequence=COLOR_SEQ,title="Would Attend Similar Events Again?")
        fig3.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                           height=260,margin=dict(l=0,r=0,t=30,b=0),
                           font=dict(family="Space Grotesk",color="#7070A0",size=10))
        st.plotly_chart(fig3,use_container_width=True)

    with tab3:
        filter_ev_fb = st.selectbox("Filter Event",["All"]+[e["name"] for e in events],key="fb_fev")
        filter_rat   = st.selectbox("Min Rating",["All","1+","2+","3+","4+","5"],key="fb_rat")

        display_fb = all_fb if 'all_fb' in dir() else [(e["name"],fb) for e in events for fb in e.get("feedback",[])]
        if filter_ev_fb!="All": display_fb=[(en,fb) for en,fb in display_fb if en==filter_ev_fb]
        if filter_rat!="All":
            min_r = int(filter_rat[0])
            display_fb=[(en,fb) for en,fb in display_fb if fb["rating"]>=min_r]

        for ev_name,fb in reversed(display_fb[-20:]):
            stars_full  = "★"*fb["rating"]
            stars_empty = "☆"*(5-fb["rating"])
            nps_html    = f'<span class="badge {"b-green" if fb.get("nps",8)>=9 else "b-amber" if fb.get("nps",8)>=7 else "b-red"}">NPS: {fb.get("nps","—")}</span>' if "nps" in fb else ""
            st.markdown(f"""
<div class="ev-card">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <span style="font-weight:700;color:#fff;">{fb.get('name','Anonymous')}</span>
      {f'<span style="color:var(--muted);font-size:0.78rem;margin-left:0.4rem;">Roll: {fb.get("roll","")}</span>' if fb.get("roll") else ''}
      <span style="color:var(--muted);font-size:0.78rem;margin-left:0.4rem;">on <b>{ev_name[:25]}</b></span>
    </div>
    <div style="display:flex;gap:0.4rem;align-items:center;flex-wrap:wrap;">
      <span style="color:#F59E0B;">{stars_full}<span style="color:#3a3a5a;">{stars_empty}</span></span>
      <span class="badge b-gray">{fb.get('aspect','Overall')}</span>
      {nps_html}
    </div>
  </div>
  <div style="color:#C0C0D0;font-size:0.85rem;margin-top:0.5rem;">"{fb.get('comment','')}"</div>
  {f'<div style="color:var(--muted);font-size:0.78rem;margin-top:0.3rem;">💡 Suggestion: {fb.get("suggestion","")}</div>' if fb.get("suggestion") else ''}
  <div style="color:var(--muted);font-size:0.72rem;margin-top:0.4rem;">📅 {fb.get('date','')} · {fb.get('attend_again','')}</div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: CALENDAR
# ══════════════════════════════════════════════════════════════
def page_calendar():
    events = load("events.json", [])
    page_header("📆","Calendar View","Interactive monthly calendar with event visualisation and timeline.")

    c1,c2,c3 = st.columns([1,1,3])
    with c1:
        sel_month = st.selectbox("Month",range(1,13),index=datetime.now().month-1,
                                 format_func=lambda m: cal_module.month_name[m])
    with c2:
        sel_year = st.number_input("Year",min_value=2023,max_value=2030,value=datetime.now().year)
    with c3:
        show_cats = st.multiselect("Show Categories",CATEGORIES,default=CATEGORIES[:5])

    # Build event map
    ev_date_map = defaultdict(list)
    for e in events:
        if not e.get("date"): continue
        if show_cats and e.get("category") not in show_cats: continue
        try:
            d = datetime.strptime(e["date"],"%Y-%m-%d")
            if d.month==sel_month and d.year==sel_year:
                ev_date_map[d.day].append(e)
        except: pass

    cal_obj = cal_module.Calendar(firstweekday=6)
    weeks   = cal_obj.monthdayscalendar(sel_year, sel_month)

    # Header
    days_html = "".join([f'<div class="cal-day-name">{d}</div>' for d in ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"]])

    # Grid
    grid_cells = ""
    today = date.today()
    for week in weeks:
        for day in week:
            if day==0:
                grid_cells += '<div class="cal-cell empty"></div>'
            else:
                is_today = (day==today.day and sel_month==today.month and sel_year==today.year)
                day_cls  = "cal-cell today" if is_today else "cal-cell"
                num_cls  = "cal-date today-num" if is_today else "cal-date"
                evs = ev_date_map.get(day, [])
                ev_pills = ""
                for ev in evs[:2]:
                    ev_pills += f'<div class="cal-event-pill" title="{ev["name"]}">{ev["name"][:14]}</div>'
                if len(evs)>2:
                    ev_pills += f'<div style="font-size:0.6rem;color:#7070A0;margin-top:1px;">+{len(evs)-2} more</div>'
                grid_cells += f'<div class="{day_cls}"><div class="{num_cls}">{day}</div>{ev_pills}</div>'

    st.markdown(f"""
<div class="glass" style="padding:1rem;">
  <div style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:800;color:#fff;text-align:center;margin-bottom:1rem;">
    {cal_module.month_name[sel_month]} {sel_year}
  </div>
  <div class="cal-header">{days_html}</div>
  <div class="cal-grid">{grid_cells}</div>
</div>""", unsafe_allow_html=True)

    # Month event list
    st.markdown("<br>", unsafe_allow_html=True)
    month_events = sorted(
        [e for e in events if e.get("date","").startswith(f"{sel_year}-{sel_month:02d}")],
        key=lambda x: x.get("date","")
    )
    if month_events:
        st.markdown(f'<div class="sec-title">📋 {cal_module.month_name[sel_month]} {sel_year} — {len(month_events)} Event(s)</div>', unsafe_allow_html=True)
        for e in month_events:
            cat_c={"Technical":"purple","Cultural":"pink","Sports":"green","Career Fair":"blue","Hackathon":"red"}.get(e.get("category",""),"gray")
            st.markdown(f"""
<div class="ev-card">
  <div class="ev-card-left-bar {cat_c}"></div>
  <div style="padding-left:0.75rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.4rem;">
    <div>
      <span class="ev-card-title">{e['date']} — {e['name']}</span>
      <div class="ev-meta">📍 {e.get('venue','')} · 🕐 {e.get('time','')}</div>
    </div>
    <div style="display:flex;gap:0.3rem;">{status_badge(e.get('status','Upcoming'))} {priority_badge(e.get('priority','Medium'))}</div>
  </div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: ANALYTICS
# ══════════════════════════════════════════════════════════════
def page_analytics():
    events = load("events.json", [])
    regs   = load("registrations.json", [])
    tasks  = load("tasks.json", [])
    vols   = load("volunteers.json", [])
    sponsors= load("sponsors.json", [])
    page_header("📊 ","Advanced Analytics","Deep dive into event performance, trends, and operational intelligence.")

    tab1,tab2,tab3,tab4 = st.tabs(["📈 Event Intelligence","👥 Registration Deep-Dive","💰 Financial Analysis","🔮 Predictive Insights"])

    with tab1:
        c1,c2 = st.columns(2)
        with c1:
            # Fill rate
            df_fr = pd.DataFrame([{
                "Event":e["name"][:20],
                "Fill%":round(e.get("registered",0)/max(e.get("capacity",1),1)*100,1)
            } for e in events]).sort_values("Fill%")
            fig = px.bar(df_fr,x="Fill%",y="Event",orientation="h",
                         color="Fill%",range_color=[0,100],
                         color_continuous_scale=["#EF4444","#F59E0B","#10B981"],
                         title="Capacity Fill Rate (%)")
            fig.add_vline(x=80,line_dash="dash",line_color="rgba(255,255,255,0.3)",annotation_text="80% target")
            fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)",height=280,
                              margin=dict(l=0,r=0,t=30,b=0),coloraxis_showscale=False,
                              font=dict(family="Space Grotesk",color="#7070A0",size=11))
            st.plotly_chart(fig,use_container_width=True)
        with c2:
            # Priority distribution
            prio_map = defaultdict(int)
            for e in events: prio_map[e.get("priority","Medium")]+=1
            df_p = pd.DataFrame(list(prio_map.items()),columns=["Priority","Count"])
            fig2 = px.pie(df_p,names="Priority",values="Count",hole=0.5,
                          color_discrete_map={"Critical":"#EF4444","High":"#F59E0B","Medium":"#3B82F6","Low":"#10B981"},
                          title="Events by Priority")
            fig2.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                               height=280,margin=dict(l=0,r=0,t=30,b=0),
                               font=dict(family="Space Grotesk",color="#7070A0",size=10))
            st.plotly_chart(fig2,use_container_width=True)

        # Timeline scatter
        ev_with_dates = [e for e in events if e.get("date")]
        if ev_with_dates:
            df_tl = pd.DataFrame([{
                "Date":e["date"],"Event":e["name"][:25],
                "Category":e.get("category",""),
                "Registered":e.get("registered",0),
                "Status":e.get("status",""),
            } for e in ev_with_dates])
            df_tl["Date"]=pd.to_datetime(df_tl["Date"])
            fig3 = px.scatter(df_tl,x="Date",y="Category",size="Registered",color="Status",
                              hover_name="Event",color_discrete_sequence=COLOR_SEQ,
                              title="Event Timeline by Category",size_max=40)
            fig3.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                               plot_bgcolor="rgba(0,0,0,0)",height=300,
                               margin=dict(l=0,r=0,t=30,b=40),
                               font=dict(family="Space Grotesk",color="#7070A0",size=11))
            st.plotly_chart(fig3,use_container_width=True)

    with tab2:
        if regs:
            # Registration over time
            reg_dates = defaultdict(int)
            for r in regs:
                d = r.get("registered_at","")[:10]
                if d: reg_dates[d]+=1
            if reg_dates:
                df_rt = pd.DataFrame(list(reg_dates.items()),columns=["Date","Count"]).sort_values("Date")
                df_rt["Cumulative"] = df_rt["Count"].cumsum()
                fig = make_subplots(specs=[[{"secondary_y":True}]])
                fig.add_trace(go.Bar(x=df_rt["Date"],y=df_rt["Count"],name="Daily",marker_color="#7C3AED"),secondary_y=False)
                fig.add_trace(go.Scatter(x=df_rt["Date"],y=df_rt["Cumulative"],name="Cumulative",
                                          line=dict(color="#EC4899",width=2),mode="lines"),secondary_y=True)
                fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                  plot_bgcolor="rgba(0,0,0,0)",height=280,
                                  margin=dict(l=0,r=0,t=10,b=60),
                                  font=dict(family="Space Grotesk",color="#7070A0",size=11),
                                  title_text="Registration Timeline",legend=dict(font=dict(color="#7070A0",size=10)))
                st.plotly_chart(fig,use_container_width=True)

            # Attendance rate
            att_by_ev = []
            for e in events:
                e_regs = [r for r in regs if r.get("event_id")==e["id"]]
                if e_regs:
                    att_r = sum(1 for r in e_regs if r.get("attended"))
                    att_by_ev.append({"Event":e["name"][:20],"Registered":len(e_regs),"Attended":att_r,"Attendance%":int(att_r/len(e_regs)*100)})
            if att_by_ev:
                df_att = pd.DataFrame(att_by_ev)
                fig2 = px.bar(df_att,x="Event",y=["Registered","Attended"],barmode="group",
                              color_discrete_sequence=["#7C3AED","#10B981"],
                              title="Registered vs Attended")
                fig2.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                   plot_bgcolor="rgba(0,0,0,0)",height=280,
                                   margin=dict(l=0,r=0,t=30,b=60),
                                   font=dict(family="Space Grotesk",color="#7070A0",size=11),
                                   legend=dict(font=dict(color="#7070A0",size=10)))
                st.plotly_chart(fig2,use_container_width=True)
        else:
            st.info("No registration data yet.")

    with tab3:
        if events:
            # Radar chart: budget utilization per event
            cats_r  = [e["name"][:15] for e in events]
            util_r  = [round(e.get("expenses",0)/max(e.get("budget",1),1)*100,1) for e in events]
            fig_r = go.Figure(go.Scatterpolar(
                r=util_r, theta=cats_r, fill="toself",
                line=dict(color="#7C3AED"), fillcolor="rgba(124,58,237,0.15)",
                name="Budget Utilization %"
            ))
            fig_r.update_layout(polar=dict(radialaxis=dict(visible=True,range=[0,120],
                                                             tickfont=dict(size=9,color="#7070A0"),
                                                             gridcolor="rgba(255,255,255,0.06)"),
                                           angularaxis=dict(tickfont=dict(size=9,color="#7070A0")),
                                           bgcolor="rgba(0,0,0,0)"),
                                template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",
                                height=320,margin=dict(l=30,r=30,t=10,b=10),
                                font=dict(family="Space Grotesk",color="#7070A0"),
                                title="Budget Utilization Radar")
            st.plotly_chart(fig_r,use_container_width=True)

            # Scatter: budget vs registrations
            fig_sc = px.scatter(
                x=[e.get("budget",0) for e in events],
                y=[e.get("registered",0) for e in events],
                color=[e.get("category","") for e in events],
                size=[e.get("capacity",100) for e in events],
                hover_name=[e["name"] for e in events],
                labels={"x":"Budget (₹)","y":"Registrations","color":"Category"},
                title="Budget vs Registrations (size = capacity)",
                color_discrete_sequence=COLOR_SEQ,
                template="plotly_dark",
            )
            fig_sc.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                                  height=300,margin=dict(l=0,r=0,t=30,b=40),
                                  font=dict(family="Space Grotesk",color="#7070A0",size=11))
            st.plotly_chart(fig_sc,use_container_width=True)

    with tab4:
        st.markdown("#### 🔮 Predictive Insights & Recommendations")
        for e in events:
            if e.get("status")!="Upcoming": continue
            reg = e.get("registered",0); cap = e.get("capacity",1)
            pct = reg/cap*100
            days_left = (datetime.strptime(e["date"],"%Y-%m-%d").date()-date.today()).days if e.get("date") else 0

            insights = []
            if pct >= 90:
                insights.append(("🔴","Critical: Event nearly full. Consider adding a waitlist or expanding capacity.","b-red"))
            elif pct >= 70:
                insights.append(("🟡","Warning: Good uptake. Send reminder to boost final registrations.","b-amber"))
            else:
                insights.append(("🟢","Opportunity: Run a targeted campaign to increase registrations.","b-green"))

            if days_left<=7 and days_left>=0:
                insights.append(("⚡","Urgent: Event in {days_left} days. Confirm all logistics now.".replace("{days_left}",str(days_left)),"b-red"))

            exp_util = e.get("expenses",0)/max(e.get("budget",1),1)*100
            if exp_util>=85:
                insights.append(("💸","Finance: Expenses at {p:.0f}% of budget. Monitor closely.".replace("{p:.0f}",f"{exp_util:.0f}"),"b-amber"))

            if insights:
                with st.expander(f"🔮 {e['name']}"):
                    for icon, msg, cls in insights:
                        st.markdown(f'<div class="glass" style="margin-bottom:0.4rem;">{icon} <span class="badge {cls}" style="margin-right:0.4rem;"> </span>{msg}</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: CERTIFICATES
# ══════════════════════════════════════════════════════════════
def page_certificates():
    events = load("events.json", [])
    regs   = load("registrations.json", [])
    page_header("📜","Certificate Manager","Issue participation & merit certificates; track issuance status.")

    tab1,tab2 = st.tabs(["📤 Issue Certificates","📋 Certificate Register"])

    with tab1:
        ev_map = {e["id"]:e["name"] for e in events}
        sel_id = st.selectbox("Select Event",list(ev_map.keys()),format_func=lambda x:ev_map[x])
        ev_regs = [r for r in regs if r.get("event_id")==sel_id and r.get("attended")]
        unissued = [r for r in ev_regs if not r.get("certificate_issued")]

        st.markdown(f"""
<div class="glass" style="margin-bottom:1rem;">
  <div style="display:flex;gap:2rem;flex-wrap:wrap;">
    <div><span style="color:var(--muted);">Attended:</span> <b style="color:#fff;">{len(ev_regs)}</b></div>
    <div><span style="color:var(--muted);">Certificates Issued:</span> <b style="color:#10B981;">{len(ev_regs)-len(unissued)}</b></div>
    <div><span style="color:var(--muted);">Pending:</span> <b style="color:#F59E0B;">{len(unissued)}</b></div>
  </div>
</div>""", unsafe_allow_html=True)

        cert_type = st.selectbox("Certificate Type",["Participation","Merit","Excellence","Organizer","Volunteer","Speaker"])
        if st.button("📤 Issue to All Attendees",use_container_width=True):
            if not unissued:
                st.info("All certificates already issued for this event.")
            else:
                for r in regs:
                    if r.get("event_id")==sel_id and r.get("attended"):
                        r["certificate_issued"]=True
                save("registrations.json",regs)
                for ev in events:
                    if ev["id"]==sel_id: ev["certificates_issued"]=True
                save("events.json",events)
                log_audit("CERTS_ISSUED",f"Certificates issued for {ev_map[sel_id]}: {len(unissued)} students")
                st.success(f"✅ Certificates issued to {len(unissued)} students!")
                st.rerun()

        # Individual
        if unissued:
            st.markdown("#### Issue Individual Certificate")
            roll_cert = st.text_input("Student Roll Number")
            if st.button("Issue to This Student"):
                matched = False
                for r in regs:
                    if r.get("roll_no")==roll_cert and r.get("event_id")==sel_id:
                        r["certificate_issued"]=True; matched=True
                if matched:
                    save("registrations.json",regs)
                    st.success("Certificate issued!"); st.rerun()
                else:
                    st.error("No matching attended registration found.")

    with tab2:
        all_cert = [(e["name"],r) for e in events for r in regs
                    if r.get("event_id")==e["id"] and r.get("certificate_issued")]
        if all_cert:
            df_c = pd.DataFrame([{
                "Name":r["student_name"],"Roll":r["roll_no"],
                "Event":en,"Department":r.get("department",""),"Year":r.get("year",""),
                "Issued At":r.get("registered_at","")[:16],
            } for en,r in all_cert])
            st.dataframe(df_c,use_container_width=True,hide_index=True)
            st.download_button("📥 Export Certificate Log",df_c.to_csv(index=False).encode(),"certificates.csv","text/csv")
        else:
            st.info("No certificates issued yet.")

# ══════════════════════════════════════════════════════════════
# PAGE: EMAIL TEMPLATES
# ══════════════════════════════════════════════════════════════
def page_email_templates():
    templates = load("email_templates.json", [])
    events    = load("events.json", [])
    page_header("📧","Email Templates","Manage and preview communication templates for event workflows.")

    tab1,tab2 = st.tabs(["📋 Templates Library","✉️ Preview & Customize"])

    with tab1:
        for t in templates:
            with st.expander(f"✉️ {t['name']} — {t['subject']}"):
                tag_html = " ".join([f'<span class="badge b-blue">{tg}</span>' for tg in t.get("tags",[])])
                st.markdown(f"""
<div style="margin-bottom:0.5rem;">{tag_html}</div>
<div style="background:var(--card2);border:1px solid var(--border2);border-radius:8px;padding:1rem;font-size:0.83rem;white-space:pre-line;color:var(--text);">{t['body']}</div>
""", unsafe_allow_html=True)
        st.markdown("#### ➕ Create New Template")
        c1,c2 = st.columns(2)
        with c1:
            nt_name = st.text_input("Template Name")
            nt_subj = st.text_input("Subject Line",placeholder="Use {{variable}} placeholders")
        with c2:
            nt_tags = st.text_input("Tags (comma-separated)")
        nt_body = st.text_area("Email Body",height=140,placeholder="Use {{name}}, {{event_name}}, {{date}}, {{venue}}, {{organizer}}")
        if st.button("💾 Save Template",use_container_width=True):
            if not nt_name or not nt_body:
                st.error("Name and body required.")
            else:
                templates.append({
                    "id":str(uuid.uuid4()),"name":nt_name,"subject":nt_subj,
                    "body":nt_body,"tags":[t.strip() for t in nt_tags.split(",") if t.strip()],
                })
                save("email_templates.json",templates)
                st.success("Template saved!"); st.rerun()

    with tab2:
        sel_tpl_id = st.selectbox("Select Template",
                                    [t["id"] for t in templates],
                                    format_func=lambda x: next((t["name"] for t in templates if t["id"]==x),x))
        sel_tpl = next((t for t in templates if t["id"]==sel_tpl_id), {})
        sel_ev  = st.selectbox("Populate with Event Data",["Manual"]+[e["name"] for e in events])

        ev_data = {}
        if sel_ev != "Manual":
            ev = next((e for e in events if e["name"]==sel_ev),{})
            ev_data = {"event_name":ev.get("name",""),"date":ev.get("date",""),
                       "venue":ev.get("venue",""),"time":ev.get("time",""),
                       "organizer":ev.get("organizer",""),"reg_id":"REG-DEMO-001"}
        preview_name = st.text_input("Recipient Name for Preview",value="Arjun Mehta")
        ev_data["name"] = preview_name

        body = sel_tpl.get("body","")
        for k,v in ev_data.items():
            body = body.replace(f"{{{{{k}}}}}",str(v))
        subj = sel_tpl.get("subject","")
        for k,v in ev_data.items():
            subj = subj.replace(f"{{{{{k}}}}}",str(v))

        st.markdown("#### 👁️ Preview")
        st.markdown(f"""
<div class="glass">
  <div style="font-size:0.75rem;color:var(--muted);margin-bottom:0.3rem;">SUBJECT</div>
  <div style="font-weight:700;color:#fff;margin-bottom:1rem;">{subj}</div>
  <div style="font-size:0.75rem;color:var(--muted);margin-bottom:0.3rem;">BODY</div>
  <div style="background:var(--card2);border-radius:8px;padding:1rem;font-size:0.85rem;white-space:pre-line;color:var(--text);line-height:1.7;">{body}</div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: RESOURCES
# ══════════════════════════════════════════════════════════════
def page_resources():
    resources = load("resources.json", [])
    page_header("📁","Resource Library","Store and manage event documents, templates, and design assets.")

    tab1,tab2 = st.tabs(["📂 Library","➕ Upload Resource"])

    with tab1:
        cats = list(set(r.get("category","Other") for r in resources))
        for cat in cats:
            cat_res = [r for r in resources if r.get("category")==cat]
            with st.expander(f"📁 {cat} ({len(cat_res)} files)",expanded=True):
                for r in cat_res:
                    type_icon = {"PDF":"📄","DOCX":"📝","PNG":"🖼️","XLSX":"📊","ZIP":"📦"}.get(r.get("type",""),"📎")
                    c1,c2 = st.columns([7,1])
                    with c1:
                        st.markdown(f"""
<div class="ev-card" style="padding:0.75rem 1rem;">
  <div style="display:flex;align-items:center;gap:0.6rem;">
    <span style="font-size:1.3rem;">{type_icon}</span>
    <div>
      <div style="font-weight:600;color:#fff;">{r['name']}</div>
      <div class="ev-meta">{r.get('type','')} · {r.get('size','')} · {r.get('date','')} · By: {r.get('uploaded_by','')}</div>
      <div style="color:var(--muted);font-size:0.78rem;">{r.get('description','')}</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
                    with c2:
                        if st.button("🗑️",key=f"rdel_{r['id']}"):
                            resources=[rs for rs in resources if rs["id"]!=r["id"]]
                            save("resources.json",resources); st.rerun()

    with tab2:
        c1,c2 = st.columns(2)
        with c1:
            rname = st.text_input("Resource Name *")
            rtype = st.selectbox("File Type",["PDF","DOCX","XLSX","PNG","JPG","ZIP","MP4","Other"])
            rcat  = st.selectbox("Category",["Templates","Design Assets","Guides","Reports","Media","Other"])
        with c2:
            rsize = st.text_input("File Size",placeholder="e.g., 1.2 MB")
            rdesc = st.text_area("Description",height=80)
        uploaded_file = st.file_uploader("Upload File",type=["pdf","docx","xlsx","png","jpg","zip","mp4"])
        if st.button("💾 Add Resource",use_container_width=True):
            if not rname:
                st.error("Name required.")
            else:
                resources.append({
                    "id":str(uuid.uuid4()), "name":rname, "type":rtype, "category":rcat,
                    "size":rsize, "description":rdesc, "url":"",
                    "uploaded_by":st.session_state.get("username","Admin"),
                    "date":str(date.today()),
                })
                save("resources.json",resources)
                log_audit("RESOURCE_ADD",f"Resource '{rname}' added.")
                st.success("Resource added!"); st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: AUDIT LOG
# ══════════════════════════════════════════════════════════════
def page_audit_log():
    logs = load("audit_log.json", [])
    page_header("🔍","Audit Log","Full audit trail of all system actions for security and accountability.")

    c1,c2 = st.columns([2,1])
    with c1:
        search_log = st.text_input("",placeholder="🔍  Search logs by action or details...",key="log_search")
    with c2:
        if st.button("🗑️ Clear Old Logs (keep last 100)",use_container_width=True):
            logs = logs[-100:]
            save("audit_log.json",logs)
            st.success("Old logs cleared."); st.rerun()

    filtered_l = [l for l in reversed(logs) if
                  not search_log or search_log.lower() in l.get("action","").lower() or
                  search_log.lower() in l.get("details","").lower()]

    st.markdown(f"<div style='color:var(--muted);font-size:0.8rem;margin-bottom:0.75rem;'>{len(filtered_l)} entries</div>", unsafe_allow_html=True)

    df_log = pd.DataFrame([{
        "Timestamp":l.get("timestamp","")[:19], "User":l.get("user",""),
        "Action":l.get("action",""), "Details":l.get("details","")[:80],
    } for l in filtered_l[:200]])
    if not df_log.empty:
        st.dataframe(df_log,use_container_width=True,hide_index=True)
        st.download_button("📥 Export Audit Log",df_log.to_csv(index=False).encode(),"audit_log.csv","text/csv")
    else:
        st.info("No audit logs yet. Actions will appear here.")

# ══════════════════════════════════════════════════════════════
# PAGE: NOTIFICATIONS
# ══════════════════════════════════════════════════════════════
def page_notifications():
    notifs = load("notifications.json", [])
    page_header("🔔","Notification Center","All system alerts, warnings, and updates in one place.")

    unread = [n for n in notifs if not n.get("read")]
    read   = [n for n in notifs if n.get("read")]

    c1,c2,c3 = st.columns([1,1,4])
    with c1:
        if st.button("✅ Mark All Read",use_container_width=True):
            for n in notifs: n["read"]=True
            save("notifications.json",notifs); st.rerun()
    with c2:
        if st.button("🗑️ Clear All Read",use_container_width=True):
            notifs=[n for n in notifs if not n.get("read")]
            save("notifications.json",notifs); st.rerun()

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(kpi_card("🔴",len(unread),"Unread","red"), unsafe_allow_html=True)
    with c2: st.markdown(kpi_card("✅",len(read),"Read","green"), unsafe_allow_html=True)
    with c3: st.markdown(kpi_card("🔔",len(notifs),"Total","purple"), unsafe_allow_html=True)
    with c4:
        crit_count = sum(1 for n in unread if n.get("priority")=="Critical")
        st.markdown(kpi_card("⚡",crit_count,"Critical","amber"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div class="sec-title">🔴 Unread ({len(unread)})</div>', unsafe_allow_html=True)
    if not unread:
        st.markdown('<div class="glass" style="text-align:center;color:var(--muted);padding:2rem;">🎉 You\'re all caught up!</div>', unsafe_allow_html=True)
    else:
        type_icon = {"info":"ℹ️","success":"✅","warning":"⚠️","danger":"❌"}
        prio_cls  = {"Critical":"b-red","High":"b-amber","Medium":"b-blue","Low":"b-green"}
        for n in reversed(unread):
            icon = type_icon.get(n.get("type","info"),"📣")
            pc   = prio_cls.get(n.get("priority","Medium"),"b-gray")
            c1,c2 = st.columns([10,1])
            with c1:
                st.markdown(f"""
<div class="notif-item unread">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:0.3rem;">
    <div class="notif-title">{icon} {n.get('title','')}
      <span class="badge {pc}" style="margin-left:0.4rem;font-size:0.65rem;">{n.get('priority','')}</span>
      <span class="badge b-gray" style="margin-left:0.3rem;font-size:0.65rem;">{n.get('category','')}</span>
    </div>
  </div>
  <div class="notif-body">{n.get('message','')}</div>
  <div class="notif-time">🕐 {n.get('date','')[:16]}</div>
</div>""", unsafe_allow_html=True)
            with c2:
                if st.button("✓",key=f"nread_{n['id']}"):
                    for nt in notifs:
                        if nt["id"]==n["id"]: nt["read"]=True
                    save("notifications.json",notifs); st.rerun()

    if read:
        with st.expander(f"✅ Read ({len(read)}) — click to expand"):
            for n in reversed(read[-20:]):
                icon=type_icon.get(n.get("type","info"),"📣")
                st.markdown(f"""
<div class="notif-item" style="opacity:0.5;">
  <div class="notif-title">{icon} {n.get('title','')}</div>
  <div class="notif-body">{n.get('message','')}</div>
  <div class="notif-time">🕐 {n.get('date','')[:16]}</div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: SETTINGS
# ══════════════════════════════════════════════════════════════
def page_settings():
    page_header("⚙️","Settings & Administration","System configuration, data management, and security settings.")

    tab1,tab2,tab3,tab4 = st.tabs(["👤 Profile","🗄️ Data","🔒 Security","ℹ️ System"])

    with tab1:
        b64,mime = get_logo_b64()
        logo_html = f'<img src="data:image/{mime};base64,{b64}" style="width:80px;height:80px;border-radius:50%;object-fit:cover;border:2px solid rgba(124,58,237,0.5);" />' if b64 else '🎓'
        st.markdown(f"""
<div class="glass" style="display:flex;align-items:center;gap:1.5rem;margin-bottom:1rem;">
  {logo_html}
  <div>
    <div style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:800;color:#fff;">Administrator</div>
    <div style="color:var(--muted);">@{st.session_state.get('username','admin')} · Super Admin</div>
    <div style="color:#10B981;font-size:0.8rem;margin-top:0.3rem;">● Active · Logged in {st.session_state.get('login_time','')[:16]}</div>
  </div>
</div>""", unsafe_allow_html=True)

        st.markdown("#### 🔒 Change Password")
        c1,c2,c3 = st.columns(3)
        with c1: cp = st.text_input("Current Password",type="password")
        with c2: np = st.text_input("New Password",type="password")
        with c3: cnp= st.text_input("Confirm New Password",type="password")
        if st.button("🔒 Update Password",use_container_width=True):
            if cp and np and cnp:
                if hashlib.sha256(cp.encode()).hexdigest() != CREDENTIALS.get("admin",""):
                    st.error("Current password incorrect.")
                elif np != cnp:
                    st.error("New passwords don't match.")
                elif len(np)<6:
                    st.error("Password must be at least 6 characters.")
                else:
                    CREDENTIALS["admin"] = hashlib.sha256(np.encode()).hexdigest()
                    log_audit("PASSWORD_CHANGE","Admin changed password.")
                    st.success("✅ Password updated!")
            else:
                st.warning("Fill all fields.")

    with tab2:
        events  = load("events.json",[])
        regs    = load("registrations.json",[])
        tasks   = load("tasks.json",[])
        vols    = load("volunteers.json",[])
        sponsors= load("sponsors.json",[])
        notifs  = load("notifications.json",[])
        logs    = load("audit_log.json",[])

        data_stats = [
            ("🗓️ Events",len(events),"events.json"),
            ("👥 Registrations",len(regs),"registrations.json"),
            ("✅ Tasks",len(tasks),"tasks.json"),
            ("🤝 Volunteers",len(vols),"volunteers.json"),
            ("🏆 Sponsors",len(sponsors),"sponsors.json"),
            ("🔔 Notifications",len(notifs),"notifications.json"),
            ("🔍 Audit Logs",len(logs),"audit_log.json"),
        ]
        cols = st.columns(4)
        for i,(label,cnt,fname) in enumerate(data_stats):
            with cols[i%4]:
                st.markdown(kpi_card(label.split()[0],cnt,label[2:],"purple"), unsafe_allow_html=True)

        st.markdown("<br>#### 📥 Bulk Export")
        col_ex = st.columns(4)
        for i,(label,cnt,fname) in enumerate(data_stats):
            fdata = load(fname,[])
            with col_ex[i%4]:
                if fdata:
                    try:
                        df_x = pd.DataFrame(fdata)
                        st.download_button(f"📥 {label[2:]}",df_x.to_csv(index=False).encode(),
                                           fname.replace(".json",".csv"),"text/csv",key=f"dl_{fname}")
                    except: pass

        st.markdown("<br>#### ⚠️ Danger Zone")
        c1,c2,c3 = st.columns(3)
        with c1:
            if st.button("🗑️ Clear Registrations"):
                save("registrations.json",[])
                log_audit("CLEAR_REGS","All registrations cleared.")
                st.success("Cleared!"); st.rerun()
        with c2:
            if st.button("🗑️ Clear Tasks"):
                save("tasks.json",[])
                log_audit("CLEAR_TASKS","All tasks cleared.")
                st.success("Cleared!"); st.rerun()
        with c3:
            if st.button("🗑️ Reset Notifications"):
                save("notifications.json",[])
                log_audit("CLEAR_NOTIFS","Notifications reset.")
                st.success("Reset!"); st.rerun()

    with tab3:
        st.markdown("#### 🔐 Security Settings")
        st.markdown("""
<div class="glass">
  <div class="stat-row"><span style="color:var(--muted);">Authentication</span><span class="badge b-green">SHA-256 Hashing</span></div>
  <div class="stat-row"><span style="color:var(--muted);">Session Management</span><span class="badge b-green">Streamlit Session State</span></div>
  <div class="stat-row"><span style="color:var(--muted);">Audit Logging</span><span class="badge b-green">Enabled</span></div>
  <div class="stat-row"><span style="color:var(--muted);">Data Storage</span><span class="badge b-blue">JSON (Local)</span></div>
  <div class="stat-row"><span style="color:var(--muted);">Multi-User Support</span><span class="badge b-amber">Add via CREDENTIALS dict</span></div>
</div>""", unsafe_allow_html=True)

        st.markdown("#### ➕ Add User Account")
        c1,c2,c3 = st.columns(3)
        with c1: new_u = st.text_input("Username")
        with c2: new_p = st.text_input("Password",type="password")
        with c3: new_r = st.selectbox("Role",["admin","coordinator","viewer"])
        if st.button("➕ Add User"):
            if new_u and new_p:
                CREDENTIALS[new_u] = hashlib.sha256(new_p.encode()).hexdigest()
                log_audit("USER_CREATED",f"User '{new_u}' created with role '{new_r}'.")
                st.success(f"User '{new_u}' added! (Session only — add to CREDENTIALS dict for persistence.)")

    with tab4:
        st.markdown("""
<div class="glass">
  <table class="data-table">
    <tr><th>Property</th><th>Value</th></tr>
    <tr><td>Application</td><td>EduEvent Pro — College Event Management System</td></tr>
    <tr><td>Version</td><td>3.0.0 Industry Edition</td></tr>
    <tr><td>Framework</td><td>Python Streamlit</td></tr>
    <tr><td>Charting</td><td>Plotly + Plotly Express</td></tr>
    <tr><td>Data Layer</td><td>JSON (upgradeable to PostgreSQL/MongoDB)</td></tr>
    <tr><td>Auth</td><td>SHA-256 password hashing</td></tr>
    <tr><td>Fonts</td><td>Space Grotesk + Syne + JetBrains Mono (Google Fonts)</td></tr>
    <tr><td>Color System</td><td>CSS Variables — Dark Luxury Theme</td></tr>
    <tr><td>Modules</td><td>14+ functional modules</td></tr>
    <tr><td>Pages/Routes</td><td>18 pages</td></tr>
    <tr><td>Data Files</td><td>16 JSON stores</td></tr>
    <tr><td>Storage Directory</td><td>./data/</td></tr>
  </table>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# ROUTER
# ══════════════════════════════════════════════════════════════
PAGE_MAP = {
    "Dashboard":         page_dashboard,
    "Calendar":          page_calendar,
    "Analytics":         page_analytics,
    "Events":            page_events,
    "Create Event":      page_create_event,
    "Sub-Events":        page_subevents,
    "Event Approval":    page_event_approval,
    "Registrations":     page_registrations,
    "Volunteers":        page_volunteers,
    "Sponsors":          page_sponsors,
    "Tasks & Checklists":page_tasks,
    "Budget Tracker":    page_budget,
    "Venue Manager":     page_venue_manager,
    "Announcements":     page_announcements,
    "Polls & Voting":    page_polls,
    "Feedback & Ratings":page_feedback,
    "Certificates":      page_certificates,
    "Email Templates":   page_email_templates,
    "Resources":         page_resources,
    "Audit Log":         page_audit_log,
    "Notifications":     page_notifications,
    "Settings":          page_settings,
}

# ══════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════
def main():
    inject_css()
    init_data()

    if not st.session_state.get("logged_in"):
        login_page()
        return

    render_sidebar()
    page = st.session_state.get("page","Dashboard")
    fn   = PAGE_MAP.get(page, page_dashboard)
    fn()

if __name__ == "__main__":
    main()