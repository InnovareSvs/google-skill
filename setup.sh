#!/bin/bash
set -e
echo "Installing Google Skill dependencies..."
pip install -r requirements.txt
echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Go to https://console.cloud.google.com/"
echo "2. Create a project and enable: Gmail API, Calendar API, Drive API, Sheets API, Docs API, People API"
echo "3. Create OAuth 2.0 credentials (Desktop application)"
echo "4. Download as credentials.json and place in this directory"
echo "5. Run: python google_skill.py auth"
