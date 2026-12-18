from flask import Blueprint, send_file
from db import get_db
import pandas as pd
from io import BytesIO
from .utils import login_required

exports_bp = Blueprint("exports", __name__)


@exports_bp.route('/export/csv')
@login_required
def export_csv():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM leads ORDER BY id DESC")
    rows = cursor.fetchall()
    db.close()

    df = pd.DataFrame(rows)
    output = BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)

    return send_file(
        output,
        mimetype='text/csv',
        as_attachment=True,
        download_name='leads.csv'
    )


@exports_bp.route('/export/excel')
@login_required
def export_excel():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM leads ORDER BY id DESC")
    rows = cursor.fetchall()
    db.close()

    df = pd.DataFrame(rows)
    output = BytesIO()

    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Leads')

    output.seek(0)
    return send_file(
        output,
        as_attachment=True,
        download_name='leads.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
