from googleapiclient.discovery import build
from auth.oauth import get_credentials
import base64
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def _service():
    return build("gmail", "v1", credentials=get_credentials())


def list_emails(max_results=10, query=""):
    svc = _service()
    result = svc.users().messages().list(userId="me", maxResults=max_results, q=query).execute()
    messages = result.get("messages", [])
    out = []
    for msg in messages:
        m = svc.users().messages().get(userId="me", id=msg["id"], format="metadata",
                                        metadataHeaders=["From", "Subject", "Date"]).execute()
        headers = {h["name"]: h["value"] for h in m["payload"]["headers"]}
        out.append({
            "id": msg["id"],
            "from": headers.get("From", ""),
            "subject": headers.get("Subject", ""),
            "date": headers.get("Date", ""),
            "snippet": m.get("snippet", ""),
        })
    return out


def read_email(msg_id):
    svc = _service()
    m = svc.users().messages().get(userId="me", id=msg_id, format="full").execute()
    headers = {h["name"]: h["value"] for h in m["payload"]["headers"]}
    body = ""
    if "parts" in m["payload"]:
        for part in m["payload"]["parts"]:
            if part["mimeType"] == "text/plain":
                body = base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8")
                break
    elif "body" in m["payload"] and "data" in m["payload"]["body"]:
        body = base64.urlsafe_b64decode(m["payload"]["body"]["data"]).decode("utf-8")
    return {
        "id": msg_id,
        "from": headers.get("From", ""),
        "to": headers.get("To", ""),
        "subject": headers.get("Subject", ""),
        "date": headers.get("Date", ""),
        "body": body,
    }


def send_email(to, subject, body, html=False):
    svc = _service()
    msg = MIMEMultipart("alternative") if html else MIMEText(body)
    msg["to"] = to
    msg["subject"] = subject
    if html:
        msg.attach(MIMEText(body, "html"))
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    result = svc.users().messages().send(userId="me", body={"raw": raw}).execute()
    return result


def search_emails(query, max_results=20):
    return list_emails(max_results=max_results, query=query)


def list_labels():
    svc = _service()
    result = svc.users().labels().list(userId="me").execute()
    return result.get("labels", [])


def create_draft(to, subject, body):
    svc = _service()
    msg = MIMEText(body)
    msg["to"] = to
    msg["subject"] = subject
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    draft = svc.users().drafts().create(userId="me", body={"message": {"raw": raw}}).execute()
    return draft


def trash_email(msg_id):
    svc = _service()
    return svc.users().messages().trash(userId="me", id=msg_id).execute()


def mark_read(msg_id):
    svc = _service()
    return svc.users().messages().modify(userId="me", id=msg_id,
                                          body={"removeLabelIds": ["UNREAD"]}).execute()
