# ClearDoc AI — Hackathon Submission Pack

## Project overview
**ClearDoc AI** is a multilingual document-understanding assistant. A user uploads a PDF or document page photos and chooses an output language. The prototype uses Gemini to produce a plain-language summary, key facts, dates and deadlines, obligations, a next-step checklist, evidence-backed question answering, and warnings about unusual or potentially risky terms.

## Problem
People regularly receive rental agreements, government notices, bank letters, hospital discharge papers, school circulars, insurance policies and utility bills. Dense language, technical wording and language barriers can make it difficult to understand what action is required and by when. Misunderstanding can cause missed deadlines, avoidable costs or decisions made without full understanding.

## Target users
The product should be tested with one clearly defined local reader group and one common document type. Suggested initial pilot: readers who need help understanding a rental agreement or local public notice. Validate the choice with actual users before claiming community impact.

## Core workflow
1. Upload a multi-page PDF or page photos.
2. Select an output language and optional Simple Mode.
3. Generate a plain-language summary.
4. Review key facts, deadlines, obligations and consequences.
5. Tick the next-step checklist.
6. Ask follow-up questions grounded only in the document.
7. Review warnings and supporting quotations.
8. Read the summary aloud or download detected calendar deadlines.
9. Optionally compare another version of the document.

## Required features mapped
| Requirement | Prototype implementation |
|---|---|
| PDF/photo upload, at least two pages | Multi-file browser upload with page-count gate |
| Summary in chosen language, at least two languages | Language selector and Gemini prompt |
| Facts, deadlines, amounts, obligations, consequences | Structured JSON extraction and display |
| Tickable next-step checklist | Interactive checkboxes |
| Document-only Q&A with quotation | Follow-up Gemini request includes uploaded source and requests quote |
| Unusual/risky term warnings | Warning list with severity, reason and evidence |
| Responsible-use disclaimer | Visible warning and professional-help guidance |

## Bonus features
- Browser text-to-speech for the summary.
- Calendar export in `.ics` format for dates confidently detected as YYYY-MM-DD.
- Two-version comparison.
- Simple Mode.
- Responsive phone-first layout.

## Technology
- Front end: standalone HTML, CSS and JavaScript.
- AI: Google Gemini API (`gemini-3.5-flash-lite`).
- Browser capabilities: FileReader, Fetch API, Web Speech API and downloadable `.ics`.
- No VS Code or local server is required to test the standalone HTML file. It must be opened in a modern browser with internet access.

## Important limitations
- This is a hackathon prototype, not a production service.
- The user must supply their own Gemini API key. ChatGPT Free does not provide a Gemini API key.
- Direct browser API calls expose the key to the browser session and are not suitable for a public production deployment. A secure backend/proxy and server-side secret management are required before public deployment.
- Gemini quotas, pricing, model availability, accepted file types and request-size limits can change. Check current Google AI Studio documentation and account terms.
- AI-generated facts, quotations, dates, and risk assessments can be wrong. The prototype asks for evidence quotations but does not independently prove every quote against page coordinates. Human verification is required.
- PDF page counting in a browser without a PDF parser is approximate. Use a known multi-page PDF for the demo.
- Language output quality must be tested with fluent speakers, especially for legal or medical terminology.
- Do not upload private or confidential documents without informed permission.

## Demo script (about 3 minutes)
**0:00–0:25 — Problem:** “People are asked to act on documents they may not fully understand. ClearDoc AI helps them see what the document says, what matters, and what to do next.”

**0:25–0:50 — Upload:** Open the app, select a prepared two-page sample document and choose Tamil or English.

**0:50–1:30 — Understand:** Show the summary, extracted facts, a deadline and the exact quotation used as evidence.

**1:30–2:00 — Ask:** Ask one question whose answer appears in the document. Then ask something absent and show that the app says it is not stated.

**2:00–2:30 — Act:** Tick a checklist item, play the summary aloud and download the calendar file if a date was extracted.

**2:30–3:00 — Trust:** Show warnings, professional-help guidance and explain the limitations. Do not claim that AI output is guaranteed correct.

## Pre-submission test checklist
- [ ] A two-page PDF works.
- [ ] Two separate page photos work.
- [ ] English output is readable.
- [ ] Tamil output is checked by a fluent speaker.
- [ ] Malayalam output is checked by a fluent speaker.
- [ ] Dates and amounts match the source.
- [ ] Every displayed quotation is copied accurately from the source.
- [ ] An unanswerable question returns “not stated”.
- [ ] Checklist items can be ticked.
- [ ] Read-aloud works in the target browser.
- [ ] Calendar file imports and uses the correct date.
- [ ] Version comparison reports only visible differences.
- [ ] API key is not included in the submitted files or screenshots.
- [ ] User consent and privacy are explained before uploading real documents.

## Claims to avoid
Do not claim guaranteed legal accuracy, perfect OCR, complete risk detection, zero hallucinations, certified translation, or proven social impact unless independently tested. Do not claim a public deployment until the hosted URL has been tested.
