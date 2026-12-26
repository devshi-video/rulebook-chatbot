"""Run:  python -m pytest"""
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from rulebot.bot import RuleBot  # noqa: E402
from rulebot.pdf_reader import page_image  # noqa: E402

PDF = (ROOT / "data" / "college-rules.pdf").read_bytes()


@pytest.fixture(scope="module")
def bot():
    return RuleBot(PDF)


@pytest.fixture
def fake_ai():
    """A small local server that acts like the AI service, so tests need no key and no internet."""
    state = {"status": 200, "reply": "", "seen": None}

    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            state["seen"] = (self.path, self.headers["Authorization"], json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            body = json.dumps({"choices": [{"message": {"content": state["reply"]}}]}).encode()
            self.send_response(state["status"])
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    state["cfg"] = {"key": "test-key", "url": f"http://127.0.0.1:{srv.server_port}/v1/", "model": "m"}
    yield state
    srv.shutdown()


def test_reads_every_page_and_rule(bot):
    assert bot.pages == 14
    assert {p.page for p in bot.pieces} == set(range(1, 15))
    assert not any("Sample document" in p.text or "Student Rule Book 2026-27" in p.text for p in bot.pieces)


def test_attendance_answer_has_page_12(bot):
    a = bot.ask("Attendance कितनी चाहिए?")
    assert a.source.page == 12 and "75 percent" in a.text


@pytest.mark.parametrize("q", ["What is the wifi password?", "Who won the cricket match?", "???", "", "क्या"])
def test_does_not_guess(bot, q):
    assert bot.ask(q).source is None


def test_highlight_changes_the_page(bot):
    img = page_image(PDF, bot.ask("attendance percent minimum").source)
    assert (255, 226, 122) in [c for _, c in img.getcolors(1 << 24)]


def test_ai_answer_keeps_the_right_page(bot, fake_ai):
    fake_ai["reply"] = "RULE: A\nकम से कम 75% attendance चाहिए।"
    a = bot.ask("Attendance कितनी चाहिए?", fake_ai["cfg"])
    assert a.by_ai and a.source.page == 12 and a.text.startswith("कम")
    path, auth, body = fake_ai["seen"]
    assert path == "/v1/chat/completions" and auth == "Bearer test-key" and "75 percent" in body["messages"][0]["content"]


def test_ai_can_say_not_in_pdf(bot, fake_ai):
    fake_ai["reply"] = "NOT_IN_PDF"
    assert bot.ask("Is attendance fun?", fake_ai["cfg"]).source is None


@pytest.mark.parametrize("status,reply", [(401, "x"), (429, "x"), (500, "x"), (200, ""), (200, "no rule named"), (200, "RULE: J\nx")])
def test_ai_problem_falls_back_to_the_pdf(bot, fake_ai, status, reply):
    fake_ai.update(status=status, reply=reply)
    a = bot.ask("Attendance कितनी चाहिए?", {**fake_ai["cfg"]})
    assert not a.by_ai and a.source.page == 12 and a.note


def test_pdf_without_rule_numbers():
    import io
    from reportlab.pdfgen import canvas
    f = io.BytesIO()
    c = canvas.Canvas(f)
    c.drawString(60, 700, "Welcome to the gym handbook for all members.")
    c.showPage()
    c.drawString(60, 700, "The swimming pool opens at 6 am and closes at 8 pm daily.")
    c.save()
    assert RuleBot(f.getvalue()).ask("When does the swimming pool open?").source.page == 2


def test_scanned_pdf_gives_a_clear_message():
    import io
    from reportlab.pdfgen import canvas
    f = io.BytesIO()
    c = canvas.Canvas(f)
    c.rect(50, 50, 100, 100)
    c.save()
    with pytest.raises(ValueError, match="scan"):
        RuleBot(f.getvalue())
