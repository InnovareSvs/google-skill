from googleapiclient.discovery import build
from auth.oauth import get_credentials
from datetime import datetime, timezone


def _service():
    return build("calendar", "v3", credentials=get_credentials())


def list_calendars():
    svc = _service()
    result = svc.calendarList().list().execute()
    return result.get("items", [])


def list_events(calendar_id="primary", max_results=20, time_min=None, time_max=None, query=""):
    svc = _service()
    now = datetime.now(timezone.utc).isoformat()
    params = {
        "calendarId": calendar_id,
        "maxResults": max_results,
        "singleEvents": True,
        "orderBy": "startTime",
        "timeMin": time_min or now,
    }
    if time_max:
        params["timeMax"] = time_max
    if query:
        params["q"] = query
    result = svc.events().list(**params).execute()
    return result.get("items", [])


def create_event(summary, start, end, description="", location="", attendees=None, calendar_id="primary"):
    svc = _service()
    event = {
        "summary": summary,
        "description": description,
        "location": location,
        "start": {"dateTime": start, "timeZone": "UTC"},
        "end": {"dateTime": end, "timeZone": "UTC"},
    }
    if attendees:
        event["attendees"] = [{"email": a} for a in attendees]
    return svc.events().insert(calendarId=calendar_id, body=event).execute()


def update_event(event_id, updates, calendar_id="primary"):
    svc = _service()
    event = svc.events().get(calendarId=calendar_id, eventId=event_id).execute()
    event.update(updates)
    return svc.events().update(calendarId=calendar_id, eventId=event_id, body=event).execute()


def delete_event(event_id, calendar_id="primary"):
    svc = _service()
    svc.events().delete(calendarId=calendar_id, eventId=event_id).execute()
    return {"deleted": event_id}


def get_event(event_id, calendar_id="primary"):
    svc = _service()
    return svc.events().get(calendarId=calendar_id, eventId=event_id).execute()
