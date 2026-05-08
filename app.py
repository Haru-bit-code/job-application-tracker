from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]       = "sqlite:///jobs.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ── Model ─────────────────────────────────────────────────────
class Job(db.Model):
    id          = db.Column(db.Integer,     primary_key=True)
    company     = db.Column(db.String(100), nullable=False)
    role        = db.Column(db.String(100), nullable=False)
    location    = db.Column(db.String(100), default="Remote")
    status      = db.Column(db.String(30),  default="Applied")
    salary      = db.Column(db.String(50),  default="")
    url         = db.Column(db.String(300), default="")
    notes       = db.Column(db.Text,        default="")
    applied_on  = db.Column(db.String(20),  nullable=False)
    updated_on  = db.Column(db.String(20),  nullable=False)

    def to_dict(self):
        return {
            "id":         self.id,
            "company":    self.company,
            "role":       self.role,
            "location":   self.location,
            "status":     self.status,
            "salary":     self.salary,
            "url":        self.url,
            "notes":      self.notes,
            "applied_on": self.applied_on,
            "updated_on": self.updated_on
        }

# ── Routes ────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/jobs", methods=["GET"])
def get_jobs():
    status   = request.args.get("status")
    search   = request.args.get("search", "").strip().lower()
    sort_by  = request.args.get("sort",   "updated_on")
    order    = request.args.get("order",  "desc")

    query = Job.query

    if status and status != "All":
        query = query.filter_by(status=status)

    if search:
        query = query.filter(
            db.or_(
                Job.company.ilike(f"%{search}%"),
                Job.role.ilike(f"%{search}%"),
                Job.location.ilike(f"%{search}%")
            )
        )

    col = getattr(Job, sort_by, Job.updated_on)
    if order == "desc":
        query = query.order_by(col.desc())
    else:
        query = query.order_by(col.asc())

    jobs = query.all()
    return jsonify({"jobs": [j.to_dict() for j in jobs]})

@app.route("/api/jobs", methods=["POST"])
def add_job():
    data = request.get_json()
    if not data.get("company") or not data.get("role"):
        return jsonify({"error": "Company and role are required"}), 400

    now = datetime.now().strftime("%Y-%m-%d")
    job = Job(
        company    = data["company"].strip(),
        role       = data["role"].strip(),
        location   = data.get("location",   "Remote").strip(),
        status     = data.get("status",     "Applied"),
        salary     = data.get("salary",     "").strip(),
        url        = data.get("url",        "").strip(),
        notes      = data.get("notes",      "").strip(),
        applied_on = data.get("applied_on", now),
        updated_on = now
    )
    db.session.add(job)
    db.session.commit()
    return jsonify(job.to_dict()), 201

@app.route("/api/jobs/<int:job_id>", methods=["PUT"])
def update_job(job_id):
    job = Job.query.get_or_404(job_id)
    data = request.get_json()

    for field in ["company","role","location","status","salary","url","notes","applied_on"]:
        if field in data:
            setattr(job, field, str(data[field]).strip())

    job.updated_on = datetime.now().strftime("%Y-%m-%d")
    db.session.commit()
    return jsonify(job.to_dict())

@app.route("/api/jobs/<int:job_id>", methods=["DELETE"])
def delete_job(job_id):
    job = Job.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    return jsonify({"message": "Deleted"})

@app.route("/api/stats", methods=["GET"])
def get_stats():
    total      = Job.query.count()
    by_status  = {}
    for status in ["Applied","Screening","Interview","Offer","Rejected","Ghosted"]:
        by_status[status] = Job.query.filter_by(status=status).count()

    return jsonify({
        "total":     total,
        "by_status": by_status
    })

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=10000, debug=True)