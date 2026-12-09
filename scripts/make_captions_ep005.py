"""English captions (SRT) for ep. 005, from the exact voice timeline + the spoken lines turned back into
written form (digits, names, tickers). Timing: graphics/motion/ep005_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep005.py  ->  episodes/publish/005-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("Eighty million dollars lands", "$80 million lands"), ("Twenty-eight hours later", "28 hours later"),
     ("nineteen billion dollars of other people's bets", "$19 billion of other people's bets"),
     ("one hundred and fifty million dollars.", "$150 million."),
     ("The ninth of October, 2025. Twenty-one minutes to five in the afternoon, UTC.", "9 October 2025. 16:39 UTC."),
     ("Eighty million dollars in stablecoins", "$80 million in stablecoins"),
     ("about one point one billion dollars", "about $1.1 billion"),
     ("On the sixth of October", "On 6 October"), ("Twenty percent for one token. Thirty for the other.",
      "20% for one token. 30% for the other."), ("the fourteenth of October", "14 October"),
     ("four days before it", "4 days before it"), ("U S D e", "USDe"),
     ("Friday the tenth. Three minutes to three in the afternoon.", "Friday the 10th. 14:57 UTC."),
     ("China is becoming very hostile, he writes. A massive increase of tariffs is being calculated.",
      "\"China is becoming very hostile,\" he writes. \"A massive increase of tariffs\" is being calculated."),
     ("More than twenty-seven million dollars on paper", "More than $27 million on paper"),
     ("about six thousand two hundred Bitcoin, and ninety-one thousand Ether", "about 6,200 Bitcoin, and 91,000 Ether"),
     ("Eleven minutes to nine in the evening.", "20:49 UTC."),
     ("From the first of November, the United States will impose a tariff of one hundred percent on China.",
      "\"From 1 November, the United States will impose a tariff of 100% on China.\""),
     ("Over and above any tariff already in place.", "\"Over and above any tariff already in place.\""),
     ("Within thirty minutes", "Within 30 minutes"), ("at eighteen minutes past nine", "at 21:18"),
     ("For thirty-three minutes.", "For 33 minutes."), ("At nine thirty-six", "At 21:36"),
     ("about sixty-five cents", "about 65 cents"), ("close to one dollar", "close to $1"),
     ("four hundred and thirty dollars", "$430"), ("more than two years", "more than 2 years"),
     ("In twenty-four hours, more than nineteen billion dollars", "In 24 hours, more than $19 billion"),
     ("About one point six million accounts.", "About 1.6 million accounts."),
     ("At thirty-two minutes past ten that night", "At 22:32 that night"),
     ("Nine million, nine hundred and ninety-nine thousand, nine hundred and ninety-nine dollars.", "$9,999,999."),
     ("Fifteen times in ninety-four seconds.", "15 times in 94 seconds."),
     ("One hour and forty-two minutes after", "1 hour and 42 minutes after"), ("Just under one hundred and fifty million dollars. One hour and forty-two minutes after the post.",
      "Just under $150 million. 1 hour and 42 minutes after the post."),
     ("from one hundred and fifty to two hundred million dollars", "from $150 million to $200 million"),
     ("The fund isn't mine, he wrote. It's my clients'.", "\"The fund isn't mine,\" he wrote. \"It's my clients'.\""),
     ("More than three hundred and twenty-eight million dollars", "More than $328 million"),
     ("a three hundred million dollar relief programme, and one hundred million in loans",
      "a $300 million relief programme, and $100 million in loans"),
     ("From the fourteenth to the eleventh.", "From the 14th to the 11th."),
     ("The twenty-ninth of September, 2026.", "29 September 2026."),
     ("He calls the trade, quote, precisely timed to a nonpublic government decision.",
      "He calls the trade \"precisely timed to a nonpublic government decision\"."),
     ("by the thirteenth of October", "by 13 October"),
     ("Eighty million in.", "$80 million in."), ("One hundred and fifty million out.", "$150 million out."),
     ("Fifteen withdrawals. Each one a single dollar short of ten million.",
      "15 withdrawals. Each one a single dollar short of $10 million.")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep005/ep005_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep005_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/005-captions-en.srt")
MAX = 84


def chunks(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for p in parts:
        while len(p) > MAX:
            cut = max(p.rfind(", ", 0, MAX), p.rfind(": ", 0, MAX), p.rfind("; ", 0, MAX))
            if cut < 20:
                cut = p.rfind(" ", 0, MAX)
            out.append(p[:cut + 1].strip())
            p = p[cut + 1:].strip()
        if p:
            out.append(p)
    # merge very short neighbours when they fit on one cue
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
