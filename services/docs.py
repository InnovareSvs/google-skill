from googleapiclient.discovery import build
from auth.oauth import get_credentials


def _service():
    return build("docs", "v1", credentials=get_credentials())


def get_document(doc_id):
    svc = _service()
    return svc.documents().get(documentId=doc_id).execute()


def get_document_text(doc_id):
    doc = get_document(doc_id)
    text = ""
    for element in doc.get("body", {}).get("content", []):
        if "paragraph" in element:
            for pe in element["paragraph"].get("elements", []):
                if "textRun" in pe:
                    text += pe["textRun"].get("content", "")
    return text


def create_document(title):
    svc = _service()
    body = {"title": title}
    return svc.documents().create(body=body).execute()


def insert_text(doc_id, text, index=1):
    svc = _service()
    requests = [{"insertText": {"location": {"index": index}, "text": text}}]
    return svc.documents().batchUpdate(documentId=doc_id, body={"requests": requests}).execute()


def replace_text(doc_id, find, replace):
    svc = _service()
    requests = [{
        "replaceAllText": {
            "containsText": {"text": find, "matchCase": True},
            "replaceText": replace,
        }
    }]
    return svc.documents().batchUpdate(documentId=doc_id, body={"requests": requests}).execute()
