"""Keyword search over the passages in knowledge/."""

import re
from pathlib import Path

STOP = set("a an and are at be do for how i if in is it me my of on or should the to we what when with".split())


def words(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


def passages():
    for path in sorted((Path(__file__).parent.parent / "knowledge").glob("*.md")):
        for block in path.read_text(encoding="utf-8").split("\n## ")[1:]:
            yield path.name, block.strip()


def search_knowledge(query):
    wanted = words(query)
    scored = []
    for source, text in passages():
        title = text.split("\n")[0]
        score = len(wanted & words(text)) + 2 * len(wanted & words(title))
        if score >= 2:
            scored.append((score, source, text))
    scored.sort(reverse=True)
    return {"passages": [{"source": s, "text": t[:900]} for _, s, t in scored[:3]]}
