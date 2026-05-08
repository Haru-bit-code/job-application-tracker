# 💼 Job Application Tracker

A full-stack job application tracker with search, filtering,
sorting, and a visual stats dashboard.
Built to actually use during a job search.

## 🌐 Live Demo
**[Try it here →](https://job-application-tracker-o5dk.onrender.com)**

---

## ✨ Features

- **Full CRUD** — add, edit, delete applications
- **Smart search** — searches company, role, and location simultaneously
- **Status filter** — Applied, Screening, Interview, Offer, Rejected, Ghosted
- **Dynamic sorting** — by date applied, last updated, or company name
- **Stats dashboard** — see your application funnel at a glance
- **Color-coded cards** — status visible instantly without reading
- **Responsive** — works on mobile and desktop

---

## 🔍 How Search Works

```python
db.or_(
    Job.company.ilike(f"%{search}%"),
    Job.role.ilike(f"%{search}%"),
    Job.location.ilike(f"%{search}%")
)
```

One search box. Three columns. Case-insensitive.
Typing "eng" matches "Software Engineer", "Bengaluru", and "Engineering Manager".

---

## 📡 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/jobs` | Get jobs (supports search, status, sort params) |
| `POST` | `/api/jobs` | Add a new application |
| `PUT` | `/api/jobs/:id` | Update an application |
| `DELETE` | `/api/jobs/:id` | Delete an application |
| `GET` | `/api/stats` | Get counts per status |

---

## 🎯 Status State Machine

Applied → Screening → Interview → Offer ✅
↘ Rejected ❌
↘ Ghosted 👻

Same concept as Jira tickets and GitHub PRs.
Each job moves through states — track your real funnel.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| Database | SQLite via SQLAlchemy ORM |
| Frontend | Vanilla HTML, CSS, JavaScript |
| Hosting | Render (free tier) |

---

## 🚀 Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/job-tracker
cd job-tracker
pip install -r requirements.txt
python app.py
# Visit http://localhost:10000
```

---

## 📁 Project Structure

job-tracker/
├── app.py           # Flask backend + all API routes
├── requirements.txt
├── README.md
└── templates/
└── index.html   # Full responsive frontend
---

## 📈 How to Scale This

| Current | Production |
|---------|-----------|
| Return all rows | Paginate (20 per page) |
| No indexes | Index on status + company |
| SQLite | PostgreSQL |
| Stats recalculated always | Cache stats for 60 seconds |

---

## 👨‍💻 Author

**Ansar Kamal** — building one project every day
until landing a role at a top tech company.

## 📅 The Journey

| Day | Project | Concept |
|-----|---------|---------|
| 1 | URL Shortener | REST APIs, hashing |
| 2 | Chat App + Voice | WebSockets, WebRTC |
| 3 | Expense Tracker | JWT auth, CRUD |
| 4 | Weather Dashboard | External APIs, caching |
| **6** | **Job Tracker** | **Search, filtering, state machines** |
