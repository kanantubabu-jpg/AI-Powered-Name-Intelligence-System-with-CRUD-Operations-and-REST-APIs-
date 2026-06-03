import os
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from config import Config

EXPORT_PATH = Path(Config.EXPORT_FOLDER)
EXPORT_PATH.mkdir(parents=True, exist_ok=True)


def export_users_excel(users):
    file_path = EXPORT_PATH / 'users_export.xlsx'
    rows = [
        {
            'ID': user.id,
            'Name': user.name,
            'Gender': user.gender,
            'Nationality': user.nationality,
            'Created At': user.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'Updated At': user.updated_at.strftime('%Y-%m-%d %H:%M:%S')
        }
        for user in users
    ]
    df = pd.DataFrame(rows)
    df.to_excel(file_path, index=False)
    return str(file_path)


def export_users_pdf(users):
    file_path = EXPORT_PATH / 'users_report.pdf'
    document = SimpleDocTemplate(str(file_path), pagesize=letter)
    styles = getSampleStyleSheet()
    story = [Paragraph('AI-Powered Name Intelligence System - User Report', styles['Title']), Spacer(1, 12)]

    table_data = [[
        'ID', 'Name', 'Gender', 'Nationality', 'Created At', 'Updated At'
    ]]

    for user in users:
        table_data.append([
            str(user.id),
            user.name,
            user.gender,
            user.nationality,
            user.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            user.updated_at.strftime('%Y-%m-%d %H:%M:%S')
        ])

    table = Table(table_data, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d6efd')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')])
    ]))

    story.append(table)
    document.build(story)
    return str(file_path)
