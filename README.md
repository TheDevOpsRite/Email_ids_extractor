# EmailIdExtractor

A small toolkit to:
- Authenticate with Gmail and extract unique sender email addresses from your mailbox (`main.py`)
- Send a marketing email in bulk with a custom HTML template (`newmarkettdr.py`)

This guide walks you through creating Google API credentials, installing dependencies, running the tools, and understanding how the extraction works.

## Prerequisites
- Python 3.10+ (tested on Windows)
- A Google account with Gmail enabled
- Internet access

## 1) Create Google Cloud credentials (credentials.json)
Follow these steps to obtain OAuth 2.0 client credentials for a desktop app:

1. Go to https://console.cloud.google.com/
2. Create a new project (or select an existing one).
3. In the left sidebar, go to "APIs & Services" > "Enabled APIs & services".
4. Click "+ ENABLE APIS AND SERVICES" and search for "Gmail API". Enable it.
5. Go to "APIs & Services" > "Credentials".
6. Click "+ CREATE CREDENTIALS" > "OAuth client ID".
7. If prompted, configure the OAuth consent screen:
   - User Type: External (for personal/testing)
   - App name: EmailIdExtractor (or any)
   - User support email: your Gmail
   - Developer contact email: your Gmail
   - Save and continue (you can skip scopes for now).
   - Add yourself as a test user if needed.
8. Create OAuth client:
   - Application type: Desktop app
   - Name: EmailIdExtractor Desktop
   - Click "Create".
9. Click "Download JSON" for the created client and save the file as `credentials.json` in the project root folder: `c:\Users\Shivam\Desktop\EmailIdExtractor\credentials.json`.

Notes:
- The first time you run, a browser window will ask you to sign in and approve access. This generates `token.pickle` for reuse.
- If you later see "invalid_grant: Token has been expired or revoked", delete `token.pickle` and run again to re-consent.

## 2) Install dependencies
Create/activate your virtual environment (optional but recommended), then install requirements.

Windows PowerShell example:

```powershell
# From the project folder
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

## 3) How the extraction works (`main.py`)
- Scope used: `https://www.googleapis.com/auth/gmail.readonly`
- Auth flow:
  - If `token.pickle` exists and is valid, it is reused.
  - If expired and refreshable, it's refreshed.
  - Otherwise, the app opens a browser for OAuth login and stores a new token in `token.pickle`.
- Extraction:
  - Lists up to 500 messages with `q="in:anywhere"`.
  - Fetches each message's metadata and reads the `From` header.
  - Extracts an email address (prefers the address within `<...>` if present).
  - Filters only addresses containing `@gmail.com`.
  - Deduplicates them using a `set` and prints the unique list.

You can change the search query or domain filter in `main.py` to fit your needs.

## 4) Run the extraction
```powershell
# Ensure credentials.json is present
python main.py
```
Output will show the number of emails scanned and a list of unique @gmail.com senders.

##
## Troubleshooting
- invalid_grant / expired token:
  - Delete `token.pickle` and run `python main.py` again to re-authenticate.
- Browser window blocked:
  - Copy the device flow URL shown in the console into a browser and complete the consent.
- SMTP sending blocked:
  - Ensure you use a Gmail App Password and 2-Step Verification is enabled.
  - Gmail has sending limits for new accounts; send in small batches.
- HTML template not rendering:
  - Some clients block remote images. Always include meaningful text and CTAs.

## Safety and compliance
- Respect anti-spam laws and only email recipients who have consented or where you have a lawful basis.
- Include an unsubscribe option and honor requests promptly.
