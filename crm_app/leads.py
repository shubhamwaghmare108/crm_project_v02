from flask import Blueprint, render_template, request, redirect, flash
from db import get_db
from .utils import login_required

leads_bp = Blueprint("leads", __name__)


@leads_bp.route('/dashboard')
@login_required
def dashboard():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT COUNT(*) total FROM leads")
    total = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) today_total FROM leads WHERE DATE(created_at)=CURDATE()")
    today = cursor.fetchone()['today_total']

    cursor.execute("SELECT COUNT(*) won_total FROM leads WHERE status='Won'")
    won = cursor.fetchone()['won_total']

    cursor.execute("SELECT COUNT(*) lost_total FROM leads WHERE status='Lost'")
    lost = cursor.fetchone()['lost_total']

    cursor.execute("SELECT status, COUNT(*) total FROM leads GROUP BY status")
    status_data = cursor.fetchall()

    cursor.execute(
        """
        SELECT YEAR(created_at) yr,
               MONTH(created_at) mn,
               DATE_FORMAT(created_at, '%b') AS month,
               COUNT(*) AS total
        FROM leads
        GROUP BY YEAR(created_at), MONTH(created_at), DATE_FORMAT(created_at, '%b')
        ORDER BY yr, mn
        """
    )
    monthly = cursor.fetchall()
    db.close()

    return render_template(
        "dashboard.html",
        total=total,
        today=today,
        won=won,
        lost=lost,
        status_data=status_data,
        monthly=monthly
    )


@leads_bp.route('/leads')
@login_required
def leads():
    search = request.args.get("search", "")
    db = get_db()
    cursor = db.cursor()

    if search:
        cursor.execute(
            """
            SELECT * FROM leads
            WHERE name LIKE %s OR phone LIKE %s OR email LIKE %s
            ORDER BY id DESC
            """, (
                f"%{search}%",
                f"%{search}%",
                f"%{search}%"
            )
        )
    else:
        cursor.execute("SELECT * FROM leads ORDER BY id DESC")

    leads_data = cursor.fetchall()
    db.close()

    return render_template("leads.html", leads=leads_data)


@leads_bp.route('/lead/add', methods=['GET', 'POST'])
@login_required
def add_lead():
    if request.method == 'POST':
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            """
            INSERT INTO leads(name,email,phone,source,status,notes)
            VALUES(%s,%s,%s,%s,%s,%s)
            """, (
                request.form['name'],
                request.form['email'],
                request.form['phone'],
                request.form['source'],
                request.form['status'],
                request.form['notes']
            )
        )
        db.commit()
        db.close()
        flash("Lead Added", "success")
        return redirect('/leads')

    return render_template("lead_form.html", mode="Add")


@leads_bp.route('/lead/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_lead(id):
    db = get_db()
    cursor = db.cursor()

    if request.method == 'POST':
        cursor.execute(
            """
            UPDATE leads
            SET name=%s,email=%s,phone=%s,
                source=%s,status=%s,notes=%s
            WHERE id=%s
            """, (
                request.form['name'],
                request.form['email'],
                request.form['phone'],
                request.form['source'],
                request.form['status'],
                request.form['notes'],
                id
            )
        )
        db.commit()
        db.close()
        flash("Lead Updated", "success")
        return redirect('/leads')

    cursor.execute("SELECT * FROM leads WHERE id=%s", (id,))
    lead = cursor.fetchone()
    db.close()

    return render_template("lead_form.html", lead=lead, mode="Edit")


@leads_bp.route('/lead/delete/<int:id>')
@login_required
def delete_lead(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM leads WHERE id=%s", (id,))
    db.commit()
    db.close()
    flash("Lead Deleted", "info")
    return redirect('/leads')
