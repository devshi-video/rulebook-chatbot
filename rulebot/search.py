"""Step 2: find the rule that matches the question (BM25, a classic search formula). Runs on your laptop, no internet."""
import math
import re
from collections import Counter

from .words import IGNORE, MEANING

HOW_MUCH = re.compile(r"how (much|many|long|early)|minimum|maximum|कितन|kitn", re.I)
NEEDED = re.compile(r"\bneed|required|compulsory|minimum|चाहिए|chahiye|ज़रूरी|जरूरी|zaroori", re.I)
LEAST = re.compile(r"at least|minimum|or more", re.I)
MUST = re.compile(r"\bmust\b|at least|\bneeds?\b|needed|compulsory|required", re.I)

WORD = re.compile(r"[a-z0-9]+(?:[.:][0-9]+)?|[\u0900-\u097F]+")


def stem(w):
    """books -> book, fees -> fee, parking -> park. Small and simple on purpose."""
    for end in ("ing", "ies", "ed", "es", "s"):
        if w.isascii() and w.endswith(end) and len(w) - len(end) >= 3:
            w = w[: -len(end)] + ("y" if end == "ies" else "")
            break
    return w[:-1] if len(w) > 3 and w.endswith("e") else w


def tokens(text):
    return [stem(w) for w in WORD.findall(text.lower())]


def question_groups(question):
    """Each useful word of the question becomes a group of words that mean the same."""
    groups = []
    for w in WORD.findall(question.lower()):
        if w in IGNORE:
            continue
        same = {stem(x) for x in WORD.findall(MEANING.get(w, ""))} | {stem(w)}
        if same not in groups:
            groups.append(same)
    return groups


class Search:
    def __init__(self, pieces):
        self.pieces = pieces
        self.docs = [Counter(tokens(p.text) + tokens(p.heading) * 2) for p in pieces]
        self.sizes = [sum(d.values()) for d in self.docs]
        self.avg = sum(self.sizes) / len(self.sizes)
        self.df = Counter(w for d in self.docs for w in d)

    def idf(self, w):
        n = self.df.get(w, 0)
        return math.log(1 + (len(self.docs) - n + 0.5) / (n + 0.5))

    def find(self, question, top=6):
        """Returns [(piece, score, match)], best first. match = how much of the question the piece covers, 0 to 1."""
        groups = question_groups(question)
        if not groups:
            return []
        rare = self.idf("")  # weight of a word that is not in the PDF at all
        weight = [max([self.idf(w) for w in g if w in self.df], default=rare) for g in groups]
        out = []
        for piece, doc, size in zip(self.pieces, self.docs, self.sizes):
            score = covered = 0.0
            for g, gw in zip(groups, weight):
                best = 0.0
                for w in g:
                    tf = doc.get(w, 0)
                    if tf:
                        best = max(best, self.idf(w) * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * size / self.avg)))
                if best:
                    score += best
                    covered += gw
            if HOW_MUCH.search(question) and re.search(r"\d", piece.text[len(piece.rule):]):
                score *= 1.25  # "how much" is usually answered by a rule with a number
            if NEEDED.search(question) and MUST.search(piece.text):
                score *= 1.25  # "is it needed" is usually answered by a "must" rule
                if HOW_MUCH.search(question) and LEAST.search(piece.text):
                    score *= 1.4  # "how much is needed" is usually answered by "at least ..."
            if score:
                out.append((piece, score, covered / sum(weight)))
        return sorted(out, key=lambda r: -r[1])[:top]
