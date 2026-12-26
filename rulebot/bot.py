"""Puts the steps together: question -> search -> answer with page number."""
from dataclasses import dataclass, field

from .ai import AIError, ask_ai
from .pdf_reader import Piece, read_pdf
from .search import Search

MIN_MATCH = 0.5  # below this the bot says "not in the PDF" instead of guessing


@dataclass
class Answer:
    text: str
    source: Piece | None = None
    also: list = field(default_factory=list)
    by_ai: bool = False
    note: str = ""


class RuleBot:
    def __init__(self, pdf_bytes):
        self.data = pdf_bytes
        self.pieces, self.pages = read_pdf(pdf_bytes)
        self.search = Search(self.pieces)

    def ask(self, question, ai=None):
        """ai = settings from rulebot.ai.settings(), or None to use only the PDF."""
        found = self.search.find(question)
        note = ""
        if ai and ai["key"] and found:
            try:
                text, piece = ask_ai(question, [p for p, _, _ in found], ai)
                if piece is None:
                    return self.not_found(by_ai=True)
                return Answer(text, piece, by_ai=True)
            except AIError as e:
                note = f"{e} Showing the exact rule instead."
        if not found or found[0][2] < MIN_MATCH:
            return self.not_found(note=note)
        best, top, _ = found[0]
        also = [p for p, s, m in found[1:3] if s > 0.75 * top and m >= MIN_MATCH]
        return Answer(best.text, best, also, note=note)

    def not_found(self, by_ai=False, note=""):
        return Answer("I could not find this in the PDF, so I will not guess. Try other words, or ask the Student Office.", by_ai=by_ai, note=note)
