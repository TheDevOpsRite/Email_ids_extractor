import os
import pickle
import re
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Step 1: Define the scope
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Step 2: Authenticate and build Gmail service
def gmail_authenticate():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    service = build('gmail', 'v1', credentials=creds)
    return service

# Step 3: Extract all sender email addresses with @gmail.com
def extract_gmail_senders(service):
    senders = set()
    query = "in:anywhere"
    results = service.users().messages().list(userId='me', q=query, maxResults=500).execute()
    messages = results.get('messages', [])

    print(f"Found {len(messages)} emails.")

    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id'], format='metadata').execute()
        headers = msg_data['payload']['headers']
        for header in headers:
            if header['name'] == 'From':
                match = re.search(r'<(.+?)>', header['value'])
                email_addr = match.group(1) if match else header['value']
                if "@gmail.com" in email_addr.lower():
                    senders.add(email_addr.lower())
    return list(senders)

# Step 4: Main execution
if __name__ == "__main__":
    service = gmail_authenticate()
    gmail_senders = extract_gmail_senders(service)
    print("\n📬 Unique @gmail.com senders:")
    for sender in gmail_senders:
        print(f" - {sender}")
