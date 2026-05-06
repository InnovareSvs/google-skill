from googleapiclient.discovery import build
from auth.oauth import get_credentials


def _service():
    return build("sheets", "v4", credentials=get_credentials())


def read_range(spreadsheet_id, range_notation):
    svc = _service()
    result = svc.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id, range=range_notation
    ).execute()
    return result.get("values", [])


def write_range(spreadsheet_id, range_notation, values):
    svc = _service()
    body = {"values": values}
    return svc.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id, range=range_notation,
        valueInputOption="USER_ENTERED", body=body
    ).execute()


def append_rows(spreadsheet_id, range_notation, values):
    svc = _service()
    body = {"values": values}
    return svc.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id, range=range_notation,
        valueInputOption="USER_ENTERED", body=body
    ).execute()


def create_spreadsheet(title):
    svc = _service()
    body = {"properties": {"title": title}}
    return svc.spreadsheets().create(body=body, fields="spreadsheetId, spreadsheetUrl").execute()


def get_spreadsheet_info(spreadsheet_id):
    svc = _service()
    return svc.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()


def clear_range(spreadsheet_id, range_notation):
    svc = _service()
    return svc.spreadsheets().values().clear(
        spreadsheetId=spreadsheet_id, range=range_notation
    ).execute()
