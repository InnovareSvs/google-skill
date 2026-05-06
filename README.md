# Google Skill

A Claude Code skill providing full access to Google account services via the Google APIs.

## Services
- **Gmail** — list, read, send, search, draft, trash emails
- **Calendar** — list, create, update, delete events across all calendars
- **Drive** — list, upload, download, share, delete files and folders
- **Sheets** — read, write, append, create spreadsheets
- **Docs** — read, create, edit Google Docs
- **Contacts** — list, search, create contacts

## Setup

### 1. Install dependencies
```bash
bash setup.sh
```

### 2. Google Cloud Console
1. Go to [console.cloud.google.com](https://console.cloud.google.com/)
2. Create a new project (or use an existing one)
3. Enable the following APIs:
   - Gmail API
   - Google Calendar API
   - Google Drive API
   - Google Sheets API
   - Google Docs API
   - Google People API
4. Go to **Credentials** → **Create Credentials** → **OAuth 2.0 Client IDs**
5. Select **Desktop application**
6. Download the JSON file and rename it to `credentials.json`
7. Place `credentials.json` in the project root

### 3. Authenticate
```bash
python google_skill.py auth
```
A browser window will open. Sign in and grant permissions.

### 4. Install as Claude Code skill
Copy `skill/google.md` to your Claude Code commands directory:
```bash
mkdir -p ~/.claude/commands
cp skill/google.md ~/.claude/commands/google.md
```

## Usage
```bash
python google_skill.py gmail list --limit 5
python google_skill.py calendar list
python google_skill.py drive list
```

See `skill/google.md` for full command reference.

## Security
- `token.json` and `credentials.json` are gitignored — never commit them
- Tokens are stored locally and refreshed automatically
- Full OAuth 2.0 scopes are requested for complete access

## License
MIT
