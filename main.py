#!/usr/bin/env python3
"""Kitchen Bleu v2: inspired-by Bleu de Chanel, 50.0g at 20% oils.

R1 placed v1 (15% oils, 14-day maceration) at #215 of 5,089, in a
tight cluster whose neighbours ran stronger (18-20% oils), rested
longer (21-28 days), decanted off sediment and dab-tested diluted
perfume instead of spraying. v2 answers each point: a 20% pyramid
on a plain 0.1g kitchen scale, layer-by-layer swirling, a 21-day
maceration with paper checks on days 7, 14 and 21, a 48-hour rest
and coffee-filter decant, and a one-drop forearm patch test.
Weights live in named dicts and are summed before anything is
written; output goes only under $MAKEFUN_OUTPUT_DIR.
"""
import os

BATCH = {"total_g": 50.0, "oils_g": 10.0, "alcohol_g": 40.0,
         "oil_share": "20%"}
NOTES = {
    "top": {"lemon": 1.8, "mint": 0.6},
    "heart": {"grapefruit": 1.7, "ginger": 0.9},
    "base": {"cedarwood": 2.1, "sandalwood": 1.8, "incense": 1.1},
}
TEXT = {
    "title": "Kitchen Bleu (inspired by Bleu de Chanel), 50.0g, 20% oils",
    "top": "Top: lemon 1.8g, mint 0.6g.",
    "heart": "Heart: grapefruit 1.7g, ginger 0.9g.",
    "base": "Base: cedarwood 2.1g, sandalwood 1.8g, incense 1.1g.",
    "totals": "Oils 10.0g + perfumer's alcohol 40.0g = 50.0g.",
    "weigh": ("1. Amber bottle on 0.1g scale, tare. Weigh base, "
              "swirl; heart, swirl; lemon and mint last. "
              "Check 10.0g."),
    "mix": ("2. Pour alcohol in slowly, cap, shake 1 minute "
            "until clear. Label with date."),
    "macerate": ("3. Macerate 21 days cool and dark; shake daily "
                 "week 1, then still. Smell on paper days 7, 14, "
                 "21; if sharp, rest 7 more."),
    "decant": ("4. Rest 48 hours, coffee-filter if cloudy, funnel "
               "to spray bottle, leave sediment. Store from heat "
               "and flame."),
    "safety": ("Patch test: dab one drop of perfume, never neat "
               "oil, inside forearm; wait 24 hours. Skip if red, "
               "itchy or burning; avoid eyes, broken skin, "
               "strong sun 12 hours."),
}
SEQUENCE = ["title", "top", "heart", "base", "totals", "weigh",
            "mix", "macerate", "decant", "safety"]


# Layer subtotals: top 2.4g, heart 2.6g, base 5.0g (half the oils
# in the woody base, so the dry-down outlasts the citrus opening).
def layer_g(name):
    return round(sum(NOTES[name].values()), 10)


def check_weights():
    assert layer_g("top") == 2.4
    assert layer_g("heart") == 2.6
    assert layer_g("base") == 5.0
    oils = sum(layer_g(name) for name in NOTES)
    assert abs(oils - BATCH["oils_g"]) < 1e-9
    assert abs(oils + BATCH["alcohol_g"] - BATCH["total_g"]) < 1e-9


def recipe():
    check_weights()
    head = " ".join(TEXT[name] for name in SEQUENCE[1:5])
    lines = [TEXT["title"], head]
    lines += [TEXT[name] for name in SEQUENCE[5:]]
    return "\n".join(lines)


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
