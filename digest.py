import os
import smtplib
from email.mime.text import MIMEText


def build_email_body(jobs: list[dict[str, str]]) -> str:
    if not jobs:
        return "No new job items to share today."

    lines = ["Daily Job Summary:", ""]
    for job in jobs:
        title = job.get("title", "Unknown Role")
        company = job.get("company", "Unknown Company")
        location = job.get("location", "Unknown Location")
        notes = job.get("notes", "")
        lines.append(f"- {title} | {company} | {location}")
        if notes:
            lines.append(f"  Details: {notes}")
    return "\n".join(lines)


def send_email(subject: str, body: str) -> None:
    smtp_host = os.environ["SMTP_HOST"]
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    smtp_user = os.environ["SMTP_USER"]
    smtp_pass = os.environ["SMTP_PASS"]
    to_email = os.environ["TO_EMAIL"]

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = smtp_user
    msg["To"] = to_email

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)


if __name__ == "__main__":
    sample_jobs = [
        {
            "title": "Voyage Manager",
            "company": "Sample Shipping Co.",
            "location": "Dubai, UAE",
            "notes": "Example entry for testing the email format.",
        }
    ]
    email_body = build_email_body(sample_jobs)
    send_email("Daily Voyage Manager Summary", email_body)
