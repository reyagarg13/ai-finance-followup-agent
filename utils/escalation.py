from datetime import datetime

def get_followup_stage(due_date):

    today = datetime.today().date()
    due = datetime.strptime(due_date, "%Y-%m-%d").date()

    days_overdue = (today - due).days

    if days_overdue <= 0:
        return None, days_overdue

    if 1 <= days_overdue <= 7:
        return "Warm & Friendly", days_overdue

    elif 8 <= days_overdue <= 14:
        return "Polite but Firm", days_overdue

    elif 15 <= days_overdue <= 21:
        return "Formal & Serious", days_overdue

    elif 22 <= days_overdue <= 30:
        return "Stern & Urgent", days_overdue

    else:
        return "Escalate to Finance Team", days_overdue