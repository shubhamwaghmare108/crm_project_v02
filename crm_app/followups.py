from flask import Blueprint, render_template, request, redirect, flash
from db import get_db
from .utils import login_required

followups_bp = Blueprint("followups", __name__)


@followups_bp.route('/followups')
@login_required
def followups():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT f.*, l.name, l.phone
        FROM followups f
        JOIN leads l ON f.lead_id = l.id
        ORDER BY f.followup_date ASC
        """
    )
    rows = cursor.fetchall()
    db.close()
    return render_template("followups.html", rows=rows)


@followups_bp.route('/followup/add/<int:lead_id>', methods=['GET', 'POST'])
@login_required
def add_followup(lead_id):
    if request.method == 'POST':
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            """
            INSERT INTO followups
            (lead_id,note,followup_date,followup_time,status)
            VALUES(%s,%s,%s,%s,%s)
            """, (
                lead_id,
                request.form['note'],
                request.form['followup_date'],
                request.form['followup_time'],
                request.form['status']
            )
        )
        db.commit()
        db.close()
        flash("Follow-up Added", "success")
        return redirect('/followups')

    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM leads WHERE id=%s", (lead_id,))
    lead = cursor.fetchone()
    db.close()
    return render_template("followup_form.html", lead=lead)


@followups_bp.route('/followup/done/<int:id>')
@login_required
def followup_done(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE followups SET status='Done' WHERE id=%s", (id,))
    db.commit()
    db.close()
    flash("Follow-up Completed", "success")
    return redirect('/followups')
