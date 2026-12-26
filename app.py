"""Rule Book Chatbot: ask a PDF, get the answer with its page number.

Run:  streamlit run app.py
"""
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

from eval.evaluate import run  # noqa: E402
from rulebot.ai import settings  # noqa: E402
from rulebot.bot import RuleBot  # noqa: E402
from rulebot.pdf_reader import page_image  # noqa: E402

SAMPLE = ROOT / "data" / "college-rules.pdf"
EXAMPLES = ["Attendance कितनी चाहिए?", "Hostel में रात को कितने बजे तक आना है?", "Library की late fine कितनी है?", "Exam में phone ले जा सकते हैं?"]

st.set_page_config(page_title="Rule Book Chatbot", page_icon="📘", layout="centered")
st.markdown("""<style>
.block-container{padding-top:4rem;max-width:820px}
.hero{background:#0B1220;border-radius:18px;padding:24px 28px;margin-bottom:10px}
.hero h1{color:#fff;font-size:2rem;margin:0;padding:0}
.hero p{color:#A5F3FC;margin:.35rem 0 0;font-size:1.02rem}
.src{border-left:5px solid #F59E0B;background:rgba(245,158,11,.12);border-radius:8px;padding:10px 14px;margin:6px 0 2px}
.src b{color:#B45309}
</style>""", unsafe_allow_html=True)


@st.cache_resource(show_spinner="Reading the PDF...", max_entries=5)
def load_bot(data):
    return RuleBot(data)


def show_answer(bot, a, key):
    st.write(a.text)
    if a.note:
        st.warning(a.note)
    if not a.source:
        return
    s = a.source
    st.markdown(f'<div class="src">📄 <b>Page {s.page}</b>{" · Rule " + s.rule if s.rule else ""}</div>', unsafe_allow_html=True)
    if a.by_ai:
        st.caption("Written by AI from this rule. Open the page to check it.")
    if a.also:
        st.caption("Also see: " + ", ".join(f"page {p.page}" + (f" (rule {p.rule})" if p.rule else "") for p in a.also))
    if st.toggle("Show the page", key=key):
        st.image(page_image(bot.data, s), caption=f"From page {s.page}, answer in yellow")


with st.sidebar:
    st.header("Settings")
    up = st.file_uploader("Use your own PDF", type="pdf", help="The PDF stays on this computer unless you turn on AI answers.")
    use_ai = st.toggle("AI answers", value=False, help="Off: shows the exact rule. On: an AI writes a short answer from the rules.")
    ai = None
    if use_ai:
        typed = st.text_input("API key", type="password", placeholder="Already set in .env" if settings()["key"] else "Paste your key")
        ai = settings(typed)
        st.caption("The question and the matching rules are sent to the AI service. Do not use private PDFs on a free plan.")
        if not ai["key"]:
            st.info("Add a key to use AI answers. Until then you get the exact rule.")
    if st.button("Clear chat", width="stretch"):
        st.session_state.chat = []

data = up.getvalue() if up else SAMPLE.read_bytes()
name = up.name if up else SAMPLE.name
try:
    bot = load_bot(data)
except Exception as e:  # a damaged, locked or scanned PDF should show a message, not crash the app
    st.error(f"This PDF could not be read. {e if isinstance(e, ValueError) else 'It may be damaged or password protected.'}")
    st.stop()

if st.session_state.get("pdf") != hash(data):
    st.session_state.pdf = hash(data)
    st.session_state.chat = []
    st.session_state.pop("test", None)

st.markdown('<div class="hero"><h1>📘 Rule Book Chatbot</h1><p>PDF से पूछो। जवाब page number के साथ।</p></div>', unsafe_allow_html=True)
st.caption(f"Reading: {name} · {bot.pages} pages" + ("" if up else " · sample rules, not a real college"))

chat_tab, test_tab = st.tabs(["💬 Chat", "✅ Test score"])

with chat_tab:
    asked = None
    if not st.session_state.chat and not up:
        st.write("Try one of these:")
        cols = st.columns(2)
        for i, q in enumerate(EXAMPLES):
            if cols[i % 2].button(q, key=f"ex{i}", width="stretch"):
                asked = q
    box = st.container(height=460) if st.session_state.chat else st.container()
    asked = st.chat_input("Ask a question about the PDF", max_chars=500) or asked
    if asked and asked.strip():
        with st.spinner("Searching the PDF..."):
            st.session_state.chat.append((asked, bot.ask(asked, ai)))
        st.rerun()
    with box:
        for i, (q, a) in enumerate(st.session_state.chat):
            with st.chat_message("user"):
                st.write(q)
            with st.chat_message("assistant", avatar="📘"):
                show_answer(bot, a, f"p{i}")

with test_tab:
    if up:
        st.info("This test is for the sample PDF. For your own PDF, write your questions in eval/questions.csv.")
    else:
        st.write("Asks 20 questions and compares each answer with the PDF. This check is called **evaluation**.")
        if st.button("Run the test", type="primary"):
            st.session_state.test = run(bot)
        if "test" in st.session_state:
            res = st.session_state.test
            right = sum(r["Right"] for r in res)
            a, b, c = st.columns(3)
            a.metric("Right", right)
            b.metric("Wrong", len(res) - right)
            c.metric("Score", f"{right}/{len(res)}")
            st.dataframe([{"": "✅" if r["Right"] else "❌", "No": r["No"], "Question": r["Question"], "Expected page": r["Expected page"], "Bot page": r["Bot page"]} for r in res],
                         hide_index=True, width="stretch", height=738)
            st.caption("This button tests PDF only mode. For AI mode run: python eval/evaluate.py --ai")
