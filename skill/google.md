# Google Skill

Full access to Google account services: Gmail, Calendar, Drive, Sheets, Docs, and Contacts.

## Setup (first time only)
1. `cd /path/to/google-skill && pip install -r requirements.txt`
2. Place `credentials.json` (OAuth 2.0 Desktop app) from Google Cloud Console in the project root
3. Run `python google_skill.py auth` — a browser window will open to authorize

## Usage

Use `python /path/to/google-skill/google_skill.py <service> <action> [options]` for all operations.

### Gmail
- List emails: `gmail list [--limit N] [--query QUERY]`
- Read email: `gmail read --id MSG_ID`
- Send email: `gmail send --to EMAIL --subject SUBJECT --body BODY`
- Search: `gmail search --query QUERY`
- Trash: `gmail trash --id MSG_ID`
- Create draft: `gmail draft --to EMAIL --subject SUBJECT --body BODY`
- List labels: `gmail labels`

### Calendar
- List upcoming events: `calendar list [--limit N]`
- List calendars: `calendar calendars`
- Create event: `calendar create --summary TITLE --start ISO_DATETIME --end ISO_DATETIME [--description TEXT] [--attendees email1 email2]`
- Delete event: `calendar delete --id EVENT_ID`
- Get event: `calendar get --id EVENT_ID`

### Drive
- List files: `drive list [--limit N] [--query QUERY]`
- Upload file: `drive upload --file /local/path`
- Download file: `drive download --id FILE_ID --destination /local/path`
- Delete file: `drive delete --id FILE_ID`
- Search files: `drive search --query NAME`
- Share file: `drive share --id FILE_ID --email EMAIL [--role reader|writer|owner]`
- Create folder: `drive mkdir --name FOLDER_NAME`

### Sheets
- Read range: `sheets read --id SPREADSHEET_ID --range "Sheet1!A1:Z100"`
- Write range: `sheets write --id ID --range RANGE --values '[[row1col1, row1col2], [row2col1]]'`
- Append rows: `sheets append --id ID --range RANGE --values '[[...]]'`
- Create spreadsheet: `sheets create --title TITLE`
- Get info: `sheets info --id ID`

### Docs
- Get document: `docs get --id DOC_ID`
- Get text: `docs text --id DOC_ID`
- Create document: `docs create --title TITLE`
- Insert text: `docs insert --id DOC_ID --text TEXT`
- Replace text: `docs replace --id DOC_ID --find OLD --replace NEW`

### Contacts
- List contacts: `contacts list [--limit N]`
- Search contacts: `contacts search --query NAME_OR_EMAIL`
- Get contact: `contacts get --resource people/RESOURCE_ID`
- Create contact: `contacts create --given-name NAME [--family-name NAME] [--email EMAIL] [--phone PHONE]`
