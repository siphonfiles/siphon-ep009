"""English captions (SRT) for ep. 009, from the exact voice timeline + the spoken lines turned back into
written form (digits, names, tickers). Timing: graphics/motion/ep009_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep009.py  ->  episodes/publish/009-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("twenty million dollars' worth", "$20 million worth"), ("about fifty-three gallons", "about 53 gallons"), ("the fourth of December", "4 December"),
     ("one point one billion dollars", "$1.1 billion"), ("twenty million dollars", "$20 million"),
     ("the ninth of December, twenty twenty-six", "9 December 2026"), ("June, twenty sixteen", "June 2016"),
     ("end of twenty sixteen", "end of 2016"), ("In twenty twenty-four", "In 2024"), ("June, twenty eighteen", "June 2018"),
     ("one hundred percent", "100%"), ("summer of twenty twenty", "summer of 2020"),
     ("July the first and second", "July 1 and 2"), ("May twenty twenty-one", "May 2021"),
     ("From twenty twenty-one", "From 2021"), ("Twenty twenty-three.", "2023."),
     ("twenty-five million dollars", "$25 million"), ("seventy-seven million", "$77 million"),
     ("And twenty twenty-four?", "And 2024?"), ("thirty-five million", "$35 million"), ("eighty-one.", "$81 million."),
     ("In twenty twenty-two", "In 2022"), ("fifty-five million dollars", "$55 million"),
     ("end of twenty twenty-three", "end of 2023"), ("more than one hundred million.", "more than $100 million."),
     ("sixteen million dollars' worth", "$16 million worth"), ("December twenty twenty-three", "December 2023"),
     ("two hundred and fifty thousand cases", "250,000 cases"), ("January twenty twenty-four", "January 2024"),
     ("a hundred million dollars", "$100 million"), ("Summer twenty twenty-three", "Summer 2023"),
     ("forty-five million dollars", "$45 million"), ("one point six million", "$1.6 million"),
     ("twenty-three million dollars", "$23 million"), ("December twenty twenty-four", "December 2024"),
     ("February twenty twenty-five", "February 2025"), ("seven and a half million dollars", "$7.5 million"),
     ("July twenty twenty-five", "July 2025"), ("one hundred and eight million dollars", "$108 million"),
     ("twenty million dollars' worth", "$20 million worth"), ("June twenty twenty-six", "June 2026"),
     ("the thirtieth of November", "30 November"), ("thirty years", "30 years"),
     ("two hundred and fifty million dollars", "$250 million"), ("one hundred and thirty-six million", "$136 million")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep009/ep009_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep009_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/009-captions-en.srt")
MAX = 84


def _balanced(p):
    """Split a long sentence into the fewest pieces <= MAX, cutting at commas/colons when close to the
    balanced point, otherwise at a space; no short widows."""
    words = p.split(" ")
    k = -(-len(p) // MAX)
    while True:
        target = len(p) / k
        out, cur = [], ""
        for w in words:
            cand = (cur + " " + w).strip()
            if cur and len(cand) > target + 12 and len(out) < k - 1:
                out.append(cur)
                cur = w
            elif cur and cur.endswith((",", ":", ";")) and len(cur) >= target * 0.7 and len(out) < k - 1:
                out.append(cur)
                cur = w
            else:
                cur = cand
        out.append(cur)
        if all(len(x) <= MAX for x in out):
            return out
        k += 1


def chunks(text):
    parts = re.split(r"(?<=[.!?\"])\s+(?=[A-Z\"])", text.strip())
    out = []
    for p in parts:
        out += _balanced(p) if len(p) > MAX else [p]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= MAX and (len(c) < 30 or len(merged[-1]) < 30):
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def ts(t):
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    voices = [e for e in TL["events"] if e["kind"] == "voice"]
    cues = []
    for e in voices:
        text = TEXT[e["id"]]
        cs = chunks(text)
        total = sum(len(c) for c in cs)
        t = e["t"]
        for c in cs:
            d = e["dur"] * len(c) / total
            cues.append((t, t + d, c))
            t += d
    # no overlaps, small gap
    fixed = []
    for i, (a, b, c) in enumerate(cues):
        if i + 1 < len(cues):
            b = min(b, cues[i + 1][0] - 0.04)
        fixed.append((a, max(b, a + 0.6), c))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        for i, (a, b, c) in enumerate(fixed, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(len(fixed), "cues ->", OUT)


if __name__ == "__main__":
    main()
