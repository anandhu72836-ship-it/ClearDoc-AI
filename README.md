# ClearDoc AI — Document Understanding Assistant

A multilingual web app that helps people understand important documents in plain language.

## Features
- Upload a multi-page PDF or multiple document page photos (PDF, PNG, JPG, JPEG, WEBP); analysis is enabled after at least two pages are selected
- Plain-language summary in the selected language
- Key facts, dates, deadlines, amounts and obligations
- Action checklist
- Document-grounded Q&A with exact evidence quotes
- Warnings about unusual or potentially risky terms
- Professional-help guidance and disclaimer
- Browser read-aloud
- Export detected dates as an `.ics` calendar file
- Compare two document versions
- Simple Mode for shorter, easier sentences

## Run locally in VS Code

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal and run:

   ```bash
   python -m venv .venv
   ```

4. Activate the environment:

   **Windows PowerShell**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   source .venv/bin/activate
   ```

5. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Get a Gemini API key from Google AI Studio and paste it into the app's Settings sidebar. The app uses the Gemini 2.5 Flash API.

## Important API / privacy notes
- The app requires an internet connection and a Gemini API key for real document analysis.
- Check the current Gemini API pricing, quotas, supported regions and terms before the demo. Free-tier availability and limits can change.
- Uploaded documents are sent to Google's Gemini API when the user requests analysis, Q&A or comparison. Obtain user consent and never upload confidential documents without permission.
- The API key is entered into the running app's sidebar. For a public deployment, use Streamlit secrets or server-side environment variables and never commit API keys to GitHub.
- The model can make mistakes. Users must verify dates, amounts and important terms against the original document.

## Hackathon demo checklist
Test with:
1. A two-page rental agreement.
2. A government notice or utility bill.
3. A second version of one document for comparison.
4. At least two output languages.
5. One question whose answer is present and one whose answer is absent.
6. One document with a clear deadline.

Check that each generated quote really appears in the original document. This is a prototype, not a legal/medical/financial advice service.

## Suggested next improvements
- Add user accounts and secure storage only if the event requires them.
- Add an accessible high-contrast mode and keyboard navigation.
- Add a privacy-preserving document deletion workflow.
- Add automated tests for date extraction, unsupported questions and quote verification.
