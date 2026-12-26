"""Step 4: test the bot with 20 questions and count right and wrong answers.

Run:  python eval/evaluate.py          (PDF only)
      python eval/evaluate.py --ai     (with the AI key from .env)
"""
import argparse
import csv
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from rulebot.ai import settings  # noqa: E402
from rulebot.bot import RuleBot  # noqa: E402


def load_questions(path=ROOT / "eval" / "questions.csv"):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(row, answer):
    """Right = correct page AND the expected words are in the rule it used. For NOT_IN_PDF, right = it refused."""
    if row["must_contain"] == "NOT_IN_PDF":
        return answer.source is None
    return bool(answer.source) and answer.source.page == int(row["page"]) and row["must_contain"].lower() in answer.source.text.lower()


def run(bot, ai=None, wait=0.0):
    out = []
    for row in load_questions():
        a = bot.ask(row["question"], ai)
        out.append({"No": int(row["id"]), "Question": row["question"], "Right": check(row, a),
                    "Expected page": row["page"] or "not in PDF", "Bot page": str(a.source.page) if a.source else "not in PDF",
                    "Answer": a.text, "Note": a.note})
        time.sleep(wait)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ai", action="store_true")
    args = p.parse_args()
    ai = None
    if args.ai:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
        ai = settings()
        if not ai["key"]:
            sys.exit("No key found. Copy .env.example to .env and add AI_API_KEY.")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    bot = RuleBot((ROOT / "data" / "college-rules.pdf").read_bytes())
    res = run(bot, ai, wait=6 if ai else 0)
    right = sum(r["Right"] for r in res)
    fell_back = sum(bool(r["Note"]) for r in res)
    for r in res:
        print("RIGHT" if r["Right"] else "WRONG", f"{r['No']:>2}. {r['Question']}  -> page {r['Bot page']}")
    print(f"\nScore: {right} right, {len(res) - right} wrong, out of {len(res)}")
    if fell_back:
        print(f"Note: the AI failed on {fell_back} questions, so those used the PDF only.")
    lines = ["# Test result", "", f"Mode: {'AI, ' + ai['model'] if ai else 'PDF only'}", "", f"**Score: {right} / {len(res)}**", ""]
    if fell_back:
        lines += [f"The AI failed on {fell_back} questions, so those used the PDF only.", ""]
    lines += ["| No | Question | Expected page | Bot page | Result |", "|---|---|---|---|---|"]
    lines += [f"| {r['No']} | {r['Question']} | {r['Expected page']} | {r['Bot page']} | {'Right' if r['Right'] else 'Wrong'} |" for r in res]
    (ROOT / "eval" / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Saved eval/results.md")


if __name__ == "__main__":
    main()
