#!/usr/bin/env python3
"""Google Skill — CLI entry point for Claude Code skill."""

import sys
import json
import argparse
from auth.oauth import get_credentials
from services import gmail, calendar, drive, sheets, docs, contacts


def cmd_auth(args):
    creds = get_credentials()
    print("Authenticated successfully.")
    print("Token saved to token.json")


def cmd_gmail(args):
    if args.action == "list":
        emails = gmail.list_emails(max_results=args.limit, query=args.query or "")
        print(json.dumps(emails, indent=2))
    elif args.action == "read":
        print(json.dumps(gmail.read_email(args.id), indent=2))
    elif args.action == "send":
        result = gmail.send_email(args.to, args.subject, args.body)
        print(json.dumps(result, indent=2))
    elif args.action == "search":
        emails = gmail.search_emails(args.query, max_results=args.limit)
        print(json.dumps(emails, indent=2))
    elif args.action == "labels":
        print(json.dumps(gmail.list_labels(), indent=2))
    elif args.action == "trash":
        print(json.dumps(gmail.trash_email(args.id), indent=2))
    elif args.action == "draft":
        print(json.dumps(gmail.create_draft(args.to, args.subject, args.body), indent=2))


def cmd_calendar(args):
    if args.action == "list":
        events = calendar.list_events(max_results=args.limit)
        print(json.dumps(events, indent=2))
    elif args.action == "calendars":
        print(json.dumps(calendar.list_calendars(), indent=2))
    elif args.action == "create":
        result = calendar.create_event(args.summary, args.start, args.end,
                                        description=args.description or "",
                                        attendees=args.attendees)
        print(json.dumps(result, indent=2))
    elif args.action == "delete":
        print(json.dumps(calendar.delete_event(args.id), indent=2))
    elif args.action == "get":
        print(json.dumps(calendar.get_event(args.id), indent=2))


def cmd_drive(args):
    if args.action == "list":
        files = drive.list_files(max_results=args.limit, query=args.query or "")
        print(json.dumps(files, indent=2))
    elif args.action == "upload":
        print(json.dumps(drive.upload_file(args.file), indent=2))
    elif args.action == "download":
        path = drive.download_file(args.id, args.destination)
        print(f"Downloaded to {path}")
    elif args.action == "delete":
        print(json.dumps(drive.delete_file(args.id), indent=2))
    elif args.action == "search":
        print(json.dumps(drive.search_files(args.query), indent=2))
    elif args.action == "share":
        print(json.dumps(drive.share_file(args.id, args.email, role=args.role or "reader"), indent=2))
    elif args.action == "mkdir":
        print(json.dumps(drive.create_folder(args.name), indent=2))


def cmd_sheets(args):
    if args.action == "read":
        data = sheets.read_range(args.id, args.range)
        print(json.dumps(data, indent=2))
    elif args.action == "write":
        values = json.loads(args.values)
        print(json.dumps(sheets.write_range(args.id, args.range, values), indent=2))
    elif args.action == "append":
        values = json.loads(args.values)
        print(json.dumps(sheets.append_rows(args.id, args.range, values), indent=2))
    elif args.action == "create":
        print(json.dumps(sheets.create_spreadsheet(args.title), indent=2))
    elif args.action == "info":
        print(json.dumps(sheets.get_spreadsheet_info(args.id), indent=2))


def cmd_docs(args):
    if args.action == "get":
        print(json.dumps(docs.get_document(args.id), indent=2))
    elif args.action == "text":
        print(docs.get_document_text(args.id))
    elif args.action == "create":
        print(json.dumps(docs.create_document(args.title), indent=2))
    elif args.action == "insert":
        print(json.dumps(docs.insert_text(args.id, args.text), indent=2))
    elif args.action == "replace":
        print(json.dumps(docs.replace_text(args.id, args.find, args.replace), indent=2))


def cmd_contacts(args):
    if args.action == "list":
        print(json.dumps(contacts.list_contacts(max_results=args.limit), indent=2))
    elif args.action == "search":
        print(json.dumps(contacts.search_contacts(args.query), indent=2))
    elif args.action == "get":
        print(json.dumps(contacts.get_contact(args.resource), indent=2))
    elif args.action == "create":
        print(json.dumps(contacts.create_contact(args.given_name, args.family_name or "",
                                                   args.email or "", args.phone or ""), indent=2))


def main():
    parser = argparse.ArgumentParser(description="Google Skill CLI")
    sub = parser.add_subparsers(dest="service")

    sub.add_parser("auth", help="Authenticate with Google")

    gm = sub.add_parser("gmail")
    gm.add_argument("action", choices=["list", "read", "send", "search", "labels", "trash", "draft"])
    gm.add_argument("--id")
    gm.add_argument("--to")
    gm.add_argument("--subject")
    gm.add_argument("--body")
    gm.add_argument("--query")
    gm.add_argument("--limit", type=int, default=10)

    cal = sub.add_parser("calendar")
    cal.add_argument("action", choices=["list", "calendars", "create", "delete", "get", "update"])
    cal.add_argument("--id")
    cal.add_argument("--summary")
    cal.add_argument("--start")
    cal.add_argument("--end")
    cal.add_argument("--description")
    cal.add_argument("--attendees", nargs="*")
    cal.add_argument("--limit", type=int, default=20)

    dr = sub.add_parser("drive")
    dr.add_argument("action", choices=["list", "upload", "download", "delete", "search", "share", "mkdir"])
    dr.add_argument("--id")
    dr.add_argument("--file")
    dr.add_argument("--destination")
    dr.add_argument("--query")
    dr.add_argument("--email")
    dr.add_argument("--role")
    dr.add_argument("--name")
    dr.add_argument("--limit", type=int, default=20)

    sh = sub.add_parser("sheets")
    sh.add_argument("action", choices=["read", "write", "append", "create", "info"])
    sh.add_argument("--id")
    sh.add_argument("--range")
    sh.add_argument("--values")
    sh.add_argument("--title")

    dc = sub.add_parser("docs")
    dc.add_argument("action", choices=["get", "text", "create", "insert", "replace"])
    dc.add_argument("--id")
    dc.add_argument("--title")
    dc.add_argument("--text")
    dc.add_argument("--find")
    dc.add_argument("--replace")

    ct = sub.add_parser("contacts")
    ct.add_argument("action", choices=["list", "search", "get", "create"])
    ct.add_argument("--query")
    ct.add_argument("--resource")
    ct.add_argument("--given-name")
    ct.add_argument("--family-name")
    ct.add_argument("--email")
    ct.add_argument("--phone")
    ct.add_argument("--limit", type=int, default=50)

    args = parser.parse_args()
    if not args.service:
        parser.print_help()
        sys.exit(1)

    dispatch = {
        "auth": cmd_auth,
        "gmail": cmd_gmail,
        "calendar": cmd_calendar,
        "drive": cmd_drive,
        "sheets": cmd_sheets,
        "docs": cmd_docs,
        "contacts": cmd_contacts,
    }
    dispatch[args.service](args)


if __name__ == "__main__":
    main()
