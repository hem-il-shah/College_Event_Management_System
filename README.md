# 🎓 EduEvent Pro v3.0 — Industry-Level CEMS

A **production-grade**, feature-complete College Event Management System.

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

**Login:** `admin` / `admin@123`  
**Logo:** Place `logo.jpeg` in the same folder as `app.py`

---

## 🏗️ Architecture: 22 Pages, 16 Data Stores, 350+ UI Components

| Module | Features |
|---|---|
| 📊 **Dashboard** | Welcome banner, 6 KPIs, bar/pie/grouped charts, fill-rate cards, budget gauge, activity feed |
| 📆 **Calendar** | Monthly grid calendar with event pills, category filters, timeline list |
| 📊 **Analytics** | 4 tabs: Event Intelligence, Registration Deep-Dive, Financial Analysis, Predictive Insights |
| 🗓️ **Events** | Search, 5-filter system, card/table toggle, sort options, status+approval inline update |
| ➕ **Create Event** | 5-tab form: Basic, Logistics, Budget & Tags, Sub-Events, Advanced Settings |
| 🎟️ **Sub-Events** | Per-event sub-event listing and management |
| 📋 **Event Approval** | Approval queue, approve/reject/edit workflow with audit trail |
| 👥 **Registrations** | Register with roll/email/gender/tshirt, capacity bar, attendance marking, analytics tabs |
| 🤝 **Volunteers** | Add volunteers, hour tracking progress bars, performance tab |
| 🏆 **Sponsors** | Tier system (Platinum/Gold/Silver), sponsorship analytics, status management |
| ✅ **Tasks & Checklists** | Category-grouped board, overdue detection, checklist template import system |
| 💰 **Budget Tracker** | Waterfall chart, per-event alerts, utilization radar, budget scatter plot |
| 🏛️ **Venue Manager** | Venue directory with live booking status from events |
| 📣 **Announcements** | Post to specific events or system-wide; notification center with mark-read |
| 📊 **Polls & Voting** | Create polls, live vote bars, open/close polls |
| ⭐ **Feedback & Ratings** | 5-star + NPS + attend-again, rating distribution chart, per-event avg, per-review list |
| 📜 **Certificates** | Issue to all attendees or individual, certificate register with export |
| 📧 **Email Templates** | Template library with `{{variable}}` placeholders, live preview with event data |
| 📁 **Resources** | File library with categories, upload form |
| 🔍 **Audit Log** | Full action trail with search and CSV export |
| 🔔 **Notifications** | Priority/category badges, mark-read, bulk clear |
| ⚙️ **Settings** | Profile, bulk data export, danger zone, security info, add users, system info |

---

## 🎨 Design System
- **Dark Luxury** aesthetic — deep navy/purple base
- **Space Grotesk** body + **Syne** display + **JetBrains Mono** code fonts  
- CSS variables throughout for easy theming
- Glassmorphism cards, gradient accents, animated progress bars
- Fully custom sidebar navigation with section grouping

## 🔐 Security
- SHA-256 password hashing
- Full audit log for all CRUD actions
- Session state authentication
- Multi-user ready (add to CREDENTIALS dict)

## 📁 Data Structure
```
EduEvent_Pro/
├── app.py
├── requirements.txt
├── logo.jpeg         ← Add your college logo here
└── data/             ← Auto-created on first run
    ├── events.json
    ├── registrations.json
    ├── tasks.json
    ├── volunteers.json
    ├── sponsors.json
    ├── venues.json
    ├── notifications.json
    ├── polls.json
    ├── resources.json
    ├── certificates.json
    ├── email_templates.json
    ├── checklist_templates.json
    ├── audit_log.json
    └── ...
```

## 🔧 Production Upgrade Path
1. Replace JSON stores with **PostgreSQL** (SQLAlchemy)
2. Add **role-based access control** (coordinator, viewer roles ready)
3. Deploy on **Streamlit Cloud**, **AWS EC2**, or **Docker**
4. Add **email sending** via SMTP (templates already built)
5. Add **QR code generation** for registrations (python-qrcode)