# ClearDoc AI — Demo preparation

## Prepare before presenting
1. Use a synthetic/sample two-page rental agreement or public notice. Do not use a real person's confidential document.
2. Confirm the document has clear text, dates, amounts and at least one obligation.
3. Test English and one local language with a fluent speaker.
4. Keep your Gemini API key private. Do not put it in the slide deck, source code, screenshots or public repository.
5. Check API quota and network connection before the demo.

## 90-second pitch
“Important documents often contain deadlines, payments and obligations written in language that is difficult to understand. A person may miss a deadline or agree to something without understanding it.

ClearDoc AI turns a multi-page document into a plain-language summary and a practical action guide. It extracts important facts, deadlines and obligations, creates a checklist, and lets the reader ask questions grounded only in the uploaded document. Each answer is paired with a supporting quotation. It can also read the summary aloud, export dates to a calendar and compare two versions.

We designed it with responsible AI in mind: if the document does not contain an answer, the assistant should say so. It warns users that the explanation is not legal, medical or financial advice and encourages professional help for important decisions.

Our next step is to test it with real local readers and validate translation quality, extraction accuracy and accessibility before wider deployment.”

## Judge Q&A preparation
**Q: How do you reduce hallucinations?**  
A: We instruct the model to use only the uploaded document, return “not stated” for missing information, and attach supporting quotations. This reduces risk but does not eliminate model errors; we still require verification.

**Q: Is it legal advice?**  
A: No. It explains the document in plain language and directs users to a qualified professional when needed.

**Q: What is unique?**  
A: The workflow combines explanation, extracted obligations and deadlines, evidence-backed Q&A, an action checklist, read-aloud, calendar export and version comparison in one reader-focused flow.

**Q: How do you protect privacy?**  
A: The current prototype sends the selected document to the Gemini API when analysis is requested. Users must be told this before upload. A production version needs a secure backend, clear retention policy, access controls and deletion process.

**Q: Is it fully tested?**  
A: It is a prototype. Report only tests actually completed. Do not claim production-grade accuracy or user impact without measured results.
