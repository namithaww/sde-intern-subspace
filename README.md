CLI Outreach Pipeline

This project was built as part of an SDE internship assignment.

The program takes a company domain as input and automates a basic outreach process:
- Finds similar companies using Ocean.io.
- Retrieves executives using Prospeo.
- Enriches executive profiles to get email addresses.
- Displays the lead information.
- Asks for confirmation before sending an email.
- Sends the email through Brevo.

APIs Used
- Ocean.io
- Prospeo
- Brevo

Files
- `main.py` - main workflow
- `ocean.py` - similar company search
- `prospeo.py` - executive search and email enrichment
- `brevo.py` - email sending
- `test_api.py` - API testing

Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API keys:

```
OCEAN_API_KEY=
PROSPEO_API_KEY=
BREVO_API_KEY=
```

Run

```bash
python main.py
```

Enter a company domain when prompted.

Example:

```
amazon.com
```

The program will display executives and available email addresses. If an email is found, it asks whether you want to send an outreach email.

Notes
- API keys are stored in `.env`.
- `.env` and cache files are excluded from Git.
- Emails are only sent after user confirmation.
