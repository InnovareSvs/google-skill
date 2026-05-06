from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
from auth.oauth import get_credentials
import io
import os


def _service():
    return build("drive", "v3", credentials=get_credentials())


def list_files(max_results=20, query="", folder_id=None):
    svc = _service()
    q = query
    if folder_id:
        q = f"'{folder_id}' in parents" + (f" and {query}" if query else "")
    params = {
        "pageSize": max_results,
        "fields": "files(id, name, mimeType, size, modifiedTime, webViewLink)",
    }
    if q:
        params["q"] = q
    result = svc.files().list(**params).execute()
    return result.get("files", [])


def get_file_metadata(file_id):
    svc = _service()
    return svc.files().get(fileId=file_id,
                           fields="id, name, mimeType, size, modifiedTime, webViewLink, parents").execute()


def upload_file(file_path, parent_id=None, mime_type=None):
    svc = _service()
    name = os.path.basename(file_path)
    metadata = {"name": name}
    if parent_id:
        metadata["parents"] = [parent_id]
    media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)
    return svc.files().create(body=metadata, media_body=media, fields="id, name, webViewLink").execute()


def download_file(file_id, destination):
    svc = _service()
    request = svc.files().get_media(fileId=file_id)
    with open(destination, "wb") as f:
        downloader = MediaIoBaseDownload(f, request)
        done = False
        while not done:
            _, done = downloader.next_chunk()
    return destination


def create_folder(name, parent_id=None):
    svc = _service()
    metadata = {"name": name, "mimeType": "application/vnd.google-apps.folder"}
    if parent_id:
        metadata["parents"] = [parent_id]
    return svc.files().create(body=metadata, fields="id, name").execute()


def delete_file(file_id):
    svc = _service()
    svc.files().delete(fileId=file_id).execute()
    return {"deleted": file_id}


def share_file(file_id, email, role="reader"):
    svc = _service()
    permission = {"type": "user", "role": role, "emailAddress": email}
    return svc.permissions().create(fileId=file_id, body=permission, fields="id").execute()


def search_files(query, max_results=20):
    return list_files(max_results=max_results, query=f"name contains '{query}'")
