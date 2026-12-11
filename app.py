import streamlit as st
import requests, json, base64, re, uuid
from pypdf import PdfReader
from datetime import datetime, date, timedelta
from email.utils import formatdate
import streamlit.components.v1 as components

st.set_page_config(page_title="ClearDoc AI", page_icon="📄", layout="wide")

LANGUAGES = ["English", "Tamil", "Malayalam", "Hindi", "Kannada", "Telugu", "Spanish", "French"]
MODEL = "gemini-3.5-flash-lite"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(180deg,#f7f9ff 0%,#ffffff 48%);}
.hero {background:linear-gradient(120deg,#101f49,#193b78);padding:30px;border-radius:22px;color:white;margin-bottom:20px;}
.hero h1 {font-family:Manrope,sans-serif;font-size:2.1rem;margin:0 0 8px 0;color:white;}
.hero p {color:#dbe7ff;margin:0;font-size:1rem;}
.kicker {color:#8fa9dc;font-size:.72rem;letter-spacing:2px;font-weight:700;}
.section {font-family:Manrope,sans-serif;font-size:1.2rem;font-weight:800;color:#13244b;margin:10px 0;}
.smallnote {font-size:.85rem;color:#667085;}
div[data-testid="stMetric"] {background:#fff;border:1px solid #e6eaf2;padding:12px;border-radius:14px;}
div.stButton>button {border-radius:12px;font-weight:700;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="kicker">DOCUMENT CLARITY • MULTILINGUAL AI</div>
  <h1>ClearDoc AI</h1>
  <p>Understand important documents before you act. Simple explanations, clear evidence, safer next steps.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚙️ Settings")
    api_key = st.text_input("Gemini API key", type="password", help="Get a key from Google AI Studio. The key is used only for requests from this app.")
    st.caption("Model: Gemini 2.5 Flash")
    st.divider()
    st.markdown("**Privacy note**")
    st.caption("Your document is sent to Google's Gemini API for analysis when you click Analyse. Do not upload documents you are not allowed to share.")
    simple_mode = st.toggle("Simple Mode", value=False, help="Uses shorter sentences and simpler wording.")
    st.caption("This tool is not a lawyer, doctor, accountant or government authority.")

def file_part(upload):
    data = upload.getvalue()
    mime = upload.type or "application/octet-stream"
    return {"inline_data": {"mime_type": mime, "data": base64.b64encode(data).decode("utf-8")}}

def gemini(parts, prompt):
    if not api_key:
        raise RuntimeError("Add your Gemini API key in the left Settings panel.")
    contents = [{"role":"user","parts": parts + [{"text": prompt}]}]
    payload = {
        "contents": contents,
        "generationConfig": {"temperature": 0.15, "responseMimeType": "application/json"}
    }
    response = requests.post(API_URL, params={"key": api_key}, json=payload, timeout=180)
    if response.status_code != 200:
        try:
            detail = response.json().get("error", {}).get("message", response.text)
        except Exception:
            detail = response.text
        raise RuntimeError(f"Gemini API error ({response.status_code}): {detail}")
    result = response.json()
    try:
        raw = result["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(raw)
    except Exception:
        raise RuntimeError("The AI response was not valid JSON. Please try again.")

def analysis_prompt(language, simple):
    style = "Use very short sentences and common words. Explain technical terms." if simple else "Use clear, plain language and concise explanations."
    return f"""
You are ClearDoc AI, a careful document explainer. Analyse the attached document only.
Write the output in {language}. {style}
CRITICAL RULES:
- Never invent facts, dates, amounts, clauses, people, obligations or consequences.
- If information is absent or unreadable, say "Not stated in the document".
- Distinguish what the document explicitly says from a possible interpretation.
- For every key fact and warning, include a short exact quote copied from the document as evidence. Do not fabricate quotes.
- Do not provide legal, medical or financial advice. Flag when a qualified professional should be consulted.
- If the document is not actually a document or is unreadable, explain this in the summary and return empty arrays.
Return ONLY valid JSON with this exact structure:
{{
 "document_type":"string",
 "summary":"plain-language summary",
 "key_facts":[{{"label":"string","value":"string","evidence":"exact quote or Not available"}}],
 "deadlines":[{{"date":"YYYY-MM-DD or Not stated","task":"string","evidence":"exact quote"}}],
 "obligations":[{{"who":"string","must_do":"string","consequence":"string","evidence":"exact quote"}}],
 "checklist":["short action item"],
 "warnings":[{{"term":"string","why_it_matters":"string","evidence":"exact quote","severity":"Low, Medium, or High"}}],
 "important_questions":["question the reader should clarify"],
 "professional_help":"when to ask a qualified professional",
 "disclaimer":"This is an explanation, not legal, medical or financial advice."
}}
"""

st.markdown('<div class="section">01 · Upload your document</div>', unsafe_allow_html=True)
col1, col2 = st.columns([1.3, 1])
with col1:
    uploaded_files = st.file_uploader("Upload a PDF or document page photos", type=["pdf","png","jpg","jpeg","webp"], accept_multiple_files=True, help="Upload one PDF with at least two pages, or at least two page photos.")
with col2:
    language = st.selectbox("Summary language", LANGUAGES, index=0)
    st.info("Supported input: PDF, PNG, JPG, JPEG and WEBP. Best results come from clear scans and readable text.")

page_count = 0
if uploaded_files:
    for up in uploaded_files:
        if up.type == "application/pdf":
            try:
                page_count += len(PdfReader(up).pages)
            except Exception:
                st.warning(f"Could not count pages in {up.name}. Make sure the PDF is valid.")
        else:
            page_count += 1
    st.success(f"{len(uploaded_files)} file(s) selected · {page_count} page(s) detected")
    st.caption("For the required demo workflow, provide at least two pages. You can upload a multi-page PDF or multiple page photos.")

if st.button("✨ Analyse document", type="primary", disabled=not uploaded_files or page_count < 2, use_container_width=True):
    try:
        with st.spinner("Reading the document and preparing your plain-language guide..."):
            result = gemini([file_part(up) for up in uploaded_files], analysis_prompt(language, simple_mode))
        st.session_state["analysis"] = result
        st.session_state["doc_name"] = ", ".join(up.name for up in uploaded_files)
        st.session_state["doc_files"] = [{"name":up.name, "bytes":up.getvalue(), "type":up.type} for up in uploaded_files]
        st.session_state["language"] = language
        st.session_state["qa_history"] = []
    except Exception as e:
        st.error(str(e))

result = st.session_state.get("analysis")
if result:
    st.divider()
    st.markdown('<div class="section">02 · Your document, explained</div>', unsafe_allow_html=True)
    st.caption(f"Document: {st.session_state.get('doc_name','')} · Output language: {st.session_state.get('language','')}")
    st.subheader(result.get("document_type","Document"))
    st.markdown("### Plain-language summary")
    st.write(result.get("summary","Not stated in the document."))
    summary_text = result.get("summary","")
    components.html(f"""
    <div style="display:flex;gap:8px;align-items:center;margin:8px 0 16px 0">
      <button onclick="speakText()" style="background:#17366f;color:white;border:0;border-radius:10px;padding:10px 16px;font-weight:700;cursor:pointer">🔊 Read summary aloud</button>
      <button onclick="window.speechSynthesis.cancel()" style="background:#eef2fa;color:#172b55;border:0;border-radius:10px;padding:10px 16px;font-weight:700;cursor:pointer">Stop</button>
    </div>
    <script>
      const summary = {json.dumps(summary_text)};
      function speakText() {{
        if (!('speechSynthesis' in window)) {{ alert('Speech is not supported in this browser.'); return; }}
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(summary);
        window.speechSynthesis.speak(u);
      }}
    </script>
    """, height=65)

    facts = result.get("key_facts",[])
    if facts:
        st.markdown("### Key facts")
        for f in facts:
            with st.container(border=True):
                st.markdown(f"**{f.get('label','Fact')}**")
                st.write(f.get("value",""))
                st.caption("Document evidence: “" + f.get("evidence","Not available") + "”")

    deadlines = result.get("deadlines",[])
    st.markdown("### Dates and deadlines")
    if deadlines:
        for d in deadlines:
            with st.container(border=True):
                st.markdown(f"**{d.get('date','Not stated')}** — {d.get('task','')}")
                st.caption("Evidence: “" + d.get("evidence","") + "”")
    else:
        st.info("No deadline was identified in the document.")

    obligations = result.get("obligations",[])
    if obligations:
        st.markdown("### Who must do what?")
        for ob in obligations:
            with st.container(border=True):
                st.markdown(f"**{ob.get('who','Person/party')}**")
                st.write("Must do: " + ob.get("must_do","Not stated"))
                st.write("Possible consequence stated: " + ob.get("consequence","Not stated"))
                st.caption("Evidence: “" + ob.get("evidence","") + "”")

    st.markdown("### Your next-step checklist")
    for i, item in enumerate(result.get("checklist",[])):
        st.checkbox(item, key=f"task_{i}")

    warnings = result.get("warnings",[])
    st.markdown("### ⚠️ Unusual or risky terms")
    if warnings:
        for w in warnings:
            sev = w.get("severity","Unclear")
            with st.container(border=True):
                st.markdown(f"**{w.get('term','Term')}** · {sev}")
                st.write(w.get("why_it_matters",""))
                st.caption("Evidence: “" + w.get("evidence","") + "”")
    else:
        st.info("No unusual or risky term was identified. This does not guarantee that the document has no risk.")

    questions = result.get("important_questions",[])
    if questions:
        st.markdown("### Questions you may want to clarify")
        for q in questions:
            st.write("• " + q)
    st.info(result.get("professional_help","Ask a qualified professional if an important decision, dispute, medical issue or legal/financial risk is involved."))
    st.caption(result.get("disclaimer","This is an explanation, not professional advice."))

    # Calendar export
    valid_deadlines = []
    for d in deadlines:
        ds = d.get("date","")
        try:
            parsed = datetime.strptime(ds, "%Y-%m-%d").date()
            valid_deadlines.append((parsed, d.get("task","Document deadline")))
        except Exception:
            pass
    if valid_deadlines:
        st.markdown("### Add deadlines to your calendar")
        st.caption("Download an .ics calendar file and import it into Google Calendar, Apple Calendar or Outlook.")
        lines = ["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//ClearDoc AI//EN"]
        for dt, task in valid_deadlines:
            lines += ["BEGIN:VEVENT",f"UID:{uuid.uuid4()}@cleardoc.ai",f"DTSTAMP:{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",f"DTSTART;VALUE=DATE:{dt.strftime('%Y%m%d')}",f"SUMMARY:{task[:100]}","END:VEVENT"]
        lines += ["END:VCALENDAR"]
        st.download_button("📅 Download calendar deadlines (.ics)", "\r\n".join(lines), file_name="cleardoc_deadlines.ics", mime="text/calendar")

    st.divider()
    st.markdown('<div class="section">03 · Ask this document</div>', unsafe_allow_html=True)
    st.caption("Answers are restricted to the uploaded document. If the document does not say, the assistant must tell you.")
    with st.form("qa_form", clear_on_submit=True):
        question = st.text_input("Ask a question about this document", placeholder="Example: What is the payment deadline?")
        submitted = st.form_submit_button("Ask ClearDoc")
    if submitted and question.strip():
        try:
            prompt = f"""
Answer the user's question using ONLY the attached document. Respond in {st.session_state.get('language','English')}.
If the answer is not in the document, say exactly that it is not stated. Do not guess or give professional advice.
Return JSON: {{"answer":"plain-language answer","evidence":"an exact short quote from the document, or Not stated in the document"}}
Question: {question}
"""
            with st.spinner("Checking the document..."):
                doc_parts = [{"inline_data":{"mime_type":f["type"],"data":base64.b64encode(f["bytes"]).decode("utf-8")}} for f in st.session_state["doc_files"]]
            answer = gemini(doc_parts, prompt)
            st.session_state["qa_history"].append((question,answer))
        except Exception as e:
            st.error(str(e))
    for q, a in st.session_state.get("qa_history",[]):
        with st.chat_message("user"):
            st.write(q)
        with st.chat_message("assistant"):
            st.write(a.get("answer",""))
            st.caption("Document evidence: “" + a.get("evidence","") + "”")

    st.divider()
    st.markdown('<div class="section">04 · Compare two versions</div>', unsafe_allow_html=True)
    st.write("Upload an older or newer version to identify changes. This comparison is document-based, not a legal review.")
    second = st.file_uploader("Upload the second version", type=["pdf","png","jpg","jpeg","webp"], key="second_doc")
    if st.button("Compare versions", disabled=second is None):
        try:
            prompt = f"""
Compare the two attached versions of a document. Output in {st.session_state.get('language','English')}.
Use only visible content. Never claim a change unless both versions support it.
Return JSON: {{"overall":"short overview","added":["..."],"removed":["..."],"changed":["..."],"needs_attention":["..."],"note":"Comparison is not professional advice."}}
"""
            with st.spinner("Comparing both versions..."):
                original_parts = [{"inline_data":{"mime_type":f["type"],"data":base64.b64encode(f["bytes"]).decode("utf-8")}} for f in st.session_state["doc_files"]]
                comparison = gemini(original_parts + [file_part(second)], prompt)
            st.session_state["comparison"] = comparison
        except Exception as e:
            st.error(str(e))
    comp = st.session_state.get("comparison")
    if comp:
        st.markdown("#### Changes found")
        st.write(comp.get("overall",""))
        for key, label in [("added","Added"),("removed","Removed"),("changed","Changed"),("needs_attention","Needs attention")]:
            st.markdown(f"**{label}**")
            items = comp.get(key,[])
            if items:
                for item in items: st.write("• " + item)
            else: st.caption("No items identified.")
        st.caption(comp.get("note",""))

st.divider()
st.caption("ClearDoc AI · Hackathon prototype · Always verify important decisions with the relevant professional or issuing authority.")
