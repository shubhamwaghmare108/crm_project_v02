from flask import Blueprint, render_template
from db import get_db
from .utils import login_required

reports_bp = Blueprint("reports", __name__)


@reports_bp.route('/report/monthly')
@login_required
def monthly_report():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT DATE_FORMAT(created_at,'%Y-%m') month,
               COUNT(*) total
        FROM leads
        GROUP BY DATE_FORMAT(created_at,'%Y-%m')
        ORDER BY month DESC
        """
    )
    rows = cursor.fetchall()
    db.close()

    return render_template("monthly_report.html", rows=rows)
