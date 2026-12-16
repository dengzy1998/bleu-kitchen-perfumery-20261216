#!/usr/bin/env python3
"""Blue Kitchen: an inspired-by Bleu de Chanel kitchen recipe.

A 50.00g spray at 15% scent oils, built only from the public notes
(lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense).
Every weight is a multiple of 0.25g so a home scale can measure it;
the pyramid, mixing order, maceration checkpoints and patch-test
note are named sections, each checkable on its own. The program
writes only under $MAKEFUN_OUTPUT_DIR, never beside itself, and
the text stays inside the 800-character gate. Citrus-mint top,
ginger-grapefruit heart, cedar-sandalwood-incense base.
"""
import os

PYRAMID = {
    "top": {"lemon": 1.00, "mint": 0.50},
    "heart": {"grapefruit": 1.25, "ginger": 0.75},
    "base": {"cedarwood": 1.75, "sandalwood": 1.50, "incense": 0.75},
}
ALCOHOL_G = 42.50

LINES = {
    "title": "Blue Kitchen, inspired by Bleu de Chanel — 50g, 15% oils",
    "top": "Top: lemon 1.00g, mint 0.50g.",
    "heart": "Heart: grapefruit 1.25g, ginger 0.75g.",
    "base": "Base: cedarwood 1.75g, sandalwood 1.50g, incense 0.75g.",
    "totals": "Oils 7.50g + perfumer's alcohol 42.50g = 50.00g.",
    "weigh": (
        "1. Bottle on 0.01g scale, tare. Weigh base first, then "
        "ginger and grapefruit, lemon and mint last; scale "
        "should read 7.50g."
    ),
    "mix": "2. Add alcohol, cap, shake one minute until clear.",
    "macerate": (
        "3. Label with date; macerate 14 days dark and cool, "
        "shaking daily week one. Smell on paper day 7 and 14; "
        "if sharp, rest 7 more days."
    ),
    "bottle": (
        "4. Funnel into spray bottle; store away from heat "
        "and flame."
    ),
    "safety": (
        "Patch test: spray once on inner elbow, wait 24 hours; "
        "skip it if skin turns red, itchy or sore. Keep off "
        "broken skin, out of eyes, and out of strong sun 12 "
        "hours — citrus irritates in sunlight."
    ),
}

ORDER = ["title", "top", "heart", "base", "totals", "weigh",
         "mix", "macerate", "bottle", "safety"]


def oils_total():
    return sum(sum(notes.values()) for notes in PYRAMID.values())


def recipe():
    assert abs(oils_total() - 7.50) < 1e-9
    assert abs(oils_total() + ALCOHOL_G - 50.00) < 1e-9
    head = " ".join(LINES[name] for name in ORDER[1:5])
    body = [LINES["title"], head] + [LINES[name] for name in ORDER[5:]]
    return "\n".join(body)


def main():
    text = recipe()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
