"""Consistency checks for the CT2026 deck. Usage: python3 tools/check_deck.py "CT2026 – Slides BM.pptx"
Checks: top section pills (active = current section), page numbers, footer text,
outline/divider wording vs slide titles, leftover Spanish and template placeholders."""
import re
import sys
from pptx import Presentation
from pptx.oxml.ns import qn

DIVIDER_LABELS = {"01": 1, "02": 2, "03": 3, "04": 4}   # a divider slide carries its "0N" label
FOOTER = "B. MARY - Concurso Oposición 2026"
NO_NUMBER = {1}                                  # title slide (last slide is checked below)
SPANISH = re.compile(r"Integración|Financiación|Red de|Gracias|atención|Objetivos|Línea|LINEA", re.I)
PLACEHOLDER = re.compile(r"\[[^\]]{3,}\]|Title of the slide|Name Surname|Author et al\.|\bXX\b|Objective one|Objective two")


def fill(sh):
    sf = sh._element.spPr.find(qn("a:solidFill"))
    return sf[0].get("val") if sf is not None and len(sf) else None


def texts(slide):
    return [sh.text_frame.text.strip() for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip()]


def main(path):
    prs = Presentation(path)
    slides = list(prs.slides)
    last, section, problems = len(slides), 0, []
    dividers = {i: DIVIDER_LABELS[t] for i, s in enumerate(slides, 1) for t in texts(s) if t in DIVIDER_LABELS}
    for i, s in enumerate(slides, 1):
        section = dividers.get(i, section)
        nav = [sh for sh in s.shapes if sh.top == 177800 and sh.has_text_frame and sh.text_frame.text.strip()]
        active = [sh.text_frame.text.strip()[0] for sh in nav if fill(sh) == "1F5FA8"]
        if nav and active != [str(section)]:
            problems.append((i, f"top pill active {active}, expected section {section}"))
        if i not in dividers and 2 < i < last and not nav:
            problems.append((i, "no section pills"))
        if i not in NO_NUMBER and i != last:
            num = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.left == 10414000 and sh.top == 6395740]
            foot = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.left == 457200 and sh.top == 6395740]
            if num != [str(i)]: problems.append((i, f"page number {num}"))
            if foot != [FOOTER]: problems.append((i, f"footer {foot}"))
        for t in texts(s):
            if t == FOOTER: continue
            if SPANISH.search(t): problems.append((i, f"Spanish text: {t[:50]!r}"))
            if PLACEHOLDER.search(t): problems.append((i, f"placeholder: {t[:50]!r}"))
    titles = {t for n, s in enumerate(slides, 1) if n != 2 and dividers.get(n) != 4 for t in texts(s)}
    for i in (2, next(k for k, v in dividers.items() if v == 4)):                                   # outline and section 4 divider list the section 4 slides
        for t in texts(slides[i - 1]):
            if t in ("Long-term observatories", "AI strategies", "Integration within the CSIC strategy"):
                if not any(x.startswith(t) for x in titles):
                    problems.append((i, f"entry {t!r} matches no slide title"))
    for i, msg in problems: print(f"slide {i}: {msg}")
    print(f"{len(problems)} problem(s) in {last} slides")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
