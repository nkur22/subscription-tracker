#!/usr/bin/env python3
"""
Generate a formatted .xlsx spreadsheet from subscription tracker data.

Usage:
    echo '<JSON_DATA>' | python3 generate_xlsx.py output_path.xlsx

Expects a JSON array of subscription objects on stdin with these fields:
    - service_name (str)
    - amount (str, e.g. "$9.99")
    - billing_cycle (str, e.g. "monthly")
    - renewal_date (str, ISO date or null)
    - plan_tier (str or null)
    - cancellation_deadline (str, ISO date or null)
    - payment_link (str or null)
    - email_date (str, ISO date)
    - status (str: upcoming, paid, trial_ending, past_due, cancelled)
"""

import json
import sys
from datetime import datetime

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl", "--break-system-packages", "-q"])
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter


def create_subscription_xlsx(data, output_path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Subscription Renewals"

    # -- Color definitions --
    HEADER_FILL = PatternFill(start_color="1B2A4A", end_color="1B2A4A", fill_type="solid")
    HEADER_FONT = Font(name="Arial", bold=True, color="FFFFFF", size=11)
    DATA_FONT = Font(name="Arial", size=10)
    BOLD_FONT = Font(name="Arial", bold=True, size=10)

    STATUS_FILLS = {
        "upcoming": PatternFill(start_color="FFF3E0", end_color="FFF3E0", fill_type="solid"),
        "trial_ending": PatternFill(start_color="FFEBEE", end_color="FFEBEE", fill_type="solid"),
        "past_due": PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid"),
        "paid": PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid"),
        "cancelled": PatternFill(start_color="F5F5F5", end_color="F5F5F5", fill_type="solid"),
        "one_time": PatternFill(start_color="E3F2FD", end_color="E3F2FD", fill_type="solid"),
    }
    STATUS_FONTS = {
        "upcoming": Font(name="Arial", size=10, color="E65100"),
        "trial_ending": Font(name="Arial", size=10, bold=True, color="C62828"),
        "past_due": Font(name="Arial", size=10, bold=True, color="B71C1C"),
        "paid": Font(name="Arial", size=10, color="2E7D32"),
        "cancelled": Font(name="Arial", size=10, color="9E9E9E"),
        "one_time": Font(name="Arial", size=10, color="1565C0"),
    }

    THIN_BORDER = Border(
        left=Side(style="thin", color="D0D0D0"),
        right=Side(style="thin", color="D0D0D0"),
        top=Side(style="thin", color="D0D0D0"),
        bottom=Side(style="thin", color="D0D0D0"),
    )

    # -- Title row --
    ws.merge_cells("A1:I1")
    title_cell = ws["A1"]
    title_cell.value = f"Subscription Renewals — Generated {datetime.now().strftime('%B %d, %Y')}"
    title_cell.font = Font(name="Arial", bold=True, size=14, color="1B2A4A")
    title_cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 36

    # -- Summary row --
    active = [s for s in data if s.get("status") not in ("cancelled", "one_time")]
    total_monthly = 0
    for s in active:
        amt = s.get("amount", "")
        if amt:
            try:
                num = float("".join(c for c in amt if c.isdigit() or c == "."))
                cycle = (s.get("billing_cycle") or "monthly").lower()
                if "annual" in cycle or "year" in cycle:
                    num = num / 12
                elif "quarter" in cycle:
                    num = num / 3
                elif "week" in cycle:
                    num = num * 4.33
                total_monthly += num
            except ValueError:
                pass

    # -- Summary row --
    # Count by urgency
    urgent_count = sum(1 for s in data if s.get("urgency_tier") == "urgent")
    soon_count = sum(1 for s in data if s.get("urgency_tier") == "soon")

    ws.merge_cells("A2:K2")
    summary_cell = ws["A2"]
    urgency_note = ""
    if urgent_count > 0:
        urgency_note = f"  |  ⚠ {urgent_count} due this week!"
    elif soon_count > 0:
        urgency_note = f"  |  {soon_count} due this month"
    summary_cell.value = f"Active subscriptions: {len(active)}  |  Est. monthly spend: ${total_monthly:.2f}{urgency_note}  |  Last 30 days scan"
    summary_cell.font = Font(name="Arial", size=10, italic=True, color="616161")
    summary_cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[2].height = 24

    # -- Headers --
    headers = [
        "Urgency",
        "Service",
        "Amount",
        "Billing Cycle",
        "Days Until Renewal",
        "Next Renewal / Last Payment",
        "Plan / Tier",
        "Cancellation Deadline",
        "Payment Link",
        "Status",
        "Email Date",
    ]
    header_row = 4
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=header_row, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = THIN_BORDER
    ws.row_dimensions[header_row].height = 28

    # -- Urgency tier styling --
    URGENCY_FILLS = {
        "urgent": PatternFill(start_color="FFEBEE", end_color="FFEBEE", fill_type="solid"),
        "soon": PatternFill(start_color="FFF3E0", end_color="FFF3E0", fill_type="solid"),
        "upcoming": PatternFill(start_color="FFFDE7", end_color="FFFDE7", fill_type="solid"),
        "later": PatternFill(start_color="F5F5F5", end_color="F5F5F5", fill_type="solid"),
        "unknown": PatternFill(start_color="FAFAFA", end_color="FAFAFA", fill_type="solid"),
    }
    URGENCY_FONTS = {
        "urgent": Font(name="Arial", size=10, bold=True, color="C62828"),
        "soon": Font(name="Arial", size=10, bold=True, color="E65100"),
        "upcoming": Font(name="Arial", size=10, color="F57F17"),
        "later": Font(name="Arial", size=10, color="9E9E9E"),
        "unknown": Font(name="Arial", size=10, color="BDBDBD"),
    }
    URGENCY_LABELS = {
        "urgent": "🔴 This Week",
        "soon": "🟠 This Month",
        "upcoming": "🟡 Next 3 Months",
        "later": "⚪ Later This Year",
        "unknown": "— Unknown",
    }

    # -- Data rows --
    for row_idx, sub in enumerate(data, header_row + 1):
        status = sub.get("status", "paid")
        urgency = sub.get("urgency_tier", "unknown")
        days_until = sub.get("days_until_renewal")
        days_label = f"{days_until} days" if days_until is not None else "—"
        values = [
            URGENCY_LABELS.get(urgency, "—"),
            sub.get("service_name", "—"),
            sub.get("amount") or "—",
            (sub.get("billing_cycle") or "—").title(),
            days_label,
            sub.get("renewal_date") or sub.get("email_date") or "—",
            sub.get("plan_tier") or "—",
            sub.get("cancellation_deadline") or "—",
            sub.get("payment_link") or "—",
            status.replace("_", " ").title(),
            sub.get("email_date") or "—",
        ]
        for col_idx, value in enumerate(values, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.border = THIN_BORDER
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            # Apply muted font to "later" tier rows
            if urgency == "later":
                cell.font = Font(name="Arial", size=10, color="9E9E9E")
            else:
                cell.font = DATA_FONT

        # Urgency cell styling
        urgency_cell = ws.cell(row=row_idx, column=1)
        urgency_cell.fill = URGENCY_FILLS.get(urgency, URGENCY_FILLS["unknown"])
        urgency_cell.font = URGENCY_FONTS.get(urgency, DATA_FONT)

        # Days until renewal cell — color by urgency
        days_cell = ws.cell(row=row_idx, column=5)
        days_cell.font = URGENCY_FONTS.get(urgency, DATA_FONT)

        # Highlight cancellation deadline if present
        cancel_cell = ws.cell(row=row_idx, column=8)
        cancel_val = sub.get("cancellation_deadline")
        if cancel_val:
            try:
                cancel_date = datetime.strptime(cancel_val, "%Y-%m-%d")
                days_left = (cancel_date - datetime.now()).days
                if 0 <= days_left <= 7:
                    cancel_cell.font = Font(name="Arial", size=10, bold=True, color="C62828")
                    cancel_cell.fill = PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid")
            except ValueError:
                pass

        ws.row_dimensions[row_idx].height = 22

    # -- Column widths --
    col_widths = [18, 24, 12, 14, 18, 22, 18, 22, 40, 14, 14]
    for i, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width

    # -- Freeze panes --
    ws.freeze_panes = "A5"

    # -- Auto-filter --
    ws.auto_filter.ref = f"A{header_row}:K{header_row + len(data)}"

    wb.save(output_path)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: echo '<json>' | python3 generate_xlsx.py output.xlsx", file=sys.stderr)
        sys.exit(1)

    output_path = sys.argv[1]
    raw = sys.stdin.read()
    data = json.loads(raw)
    create_subscription_xlsx(data, output_path)
