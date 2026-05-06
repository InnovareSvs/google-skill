from googleapiclient.discovery import build
from auth.oauth import get_credentials


def _service():
    return build("people", "v1", credentials=get_credentials())


def list_contacts(max_results=50):
    svc = _service()
    result = svc.people().connections().list(
        resourceName="people/me",
        pageSize=max_results,
        personFields="names,emailAddresses,phoneNumbers,organizations",
    ).execute()
    return result.get("connections", [])


def search_contacts(query):
    svc = _service()
    result = svc.people().searchContacts(
        query=query,
        readMask="names,emailAddresses,phoneNumbers,organizations",
    ).execute()
    return result.get("results", [])


def get_contact(resource_name):
    svc = _service()
    return svc.people().get(
        resourceName=resource_name,
        personFields="names,emailAddresses,phoneNumbers,organizations,addresses,birthdays",
    ).execute()


def create_contact(given_name, family_name="", email="", phone=""):
    svc = _service()
    body = {
        "names": [{"givenName": given_name, "familyName": family_name}],
    }
    if email:
        body["emailAddresses"] = [{"value": email}]
    if phone:
        body["phoneNumbers"] = [{"value": phone}]
    return svc.people().createContact(body=body).execute()


def update_contact(resource_name, updates):
    svc = _service()
    person = get_contact(resource_name)
    etag = person.get("etag")
    update_fields = ",".join(updates.keys())
    person.update(updates)
    return svc.people().updateContact(
        resourceName=resource_name,
        updatePersonFields=update_fields,
        body={**person, "etag": etag},
    ).execute()
