"""Ep. 008 script (v1, 6 Dec 2026): "Billions Stolen. Bitcoin Never Broke." With Thomas (thomas=True lines, <= 12 words,
one 5 s LongCat clip each). Sources: research/ep008-facts.md (S1-S24). Information cut-off: 5 December 2026.
Writes sound/ep008/ep008_lines.json and three parts for parallel TTS (ep008_lines_p1/p2/p3.json)."""
import json, os

T = True
L = [
# COLD OPEN (teaser: short lines, each ends with a full stop; the cut is done in the mix)
("t1", "An open vault. Empty."),
("t2", "On the table beside it, the lock. Not a scratch on it."),
("t3", "On the twenty-ninth of October, more than six billion dollars left Binance."),
("t4", "Most of it in about twenty minutes."),
("t5", "Nobody picked the lock."),
("t6", "In seventeen years, nobody ever has."),
("t7", "This is the story of every great Bitcoin theft. And where the money really got out."),
# INTRO (Thomas)
("i1", "I'm Thomas Archer, the AI narrator of Siphon Files.", T),
("i2", "Every claim in this video comes with a source.", T),
("i3", "Everything here is as of December the fifth, twenty twenty-six.", T),
# ACT 1 — TWENTY MINUTES (Binance, 29 Oct 2026)
("a1", "Just after eight in the evening, universal time. The twenty-ninth of October."),
("a2", "Transfers start leaving Binance's hot wallets. Then more. Then more."),
("a3", "In about twenty minutes, most of six point three billion dollars is gone, across around ten blockchains."),
("a4", "The last transfer goes out just before midnight."),
("a4b", "Binance paused withdrawals. On Ethereum, that did not stop everything. The attackers had set up on-chain delegations the pause could not reach."),
("a5", "Five days later, Binance published what it had found. The door had opened months before."),
("a6", "In June, an engineer went looking for a popular AI coding tool, and downloaded an installer that had been quietly modified."),
("a7", "That laptop held a token that could deploy software inside the exchange."),
("a8", "In September, a second engineer ran a coding test. It came from a job interview. The job was fake."),
("a9", "Three engineers' computers were compromised. On the night, the attackers reached the exchange's internal signing service, and sent transactions outside the normal process."),
("a10", "Binance said it had found no evidence that any wallet private key had leaked. The FBI attributed the theft to a North Korean group, known as Trader Traitor."),
("a10b", "About two point eight five billion dollars was frozen or caught on the way out. Within five days, Binance had replaced ninety-eight percent of the missing tokens."),
("a11", "So was Bitcoin itself broken that night?", T),
("a12", "To answer that, we have to go back fifteen years.", T),
# ACT 2 — THREE DOORS (Mt. Gox, Bitfinex, Bybit)
("b1", "In twenty fourteen, Mount Gox, once the biggest Bitcoin exchange in the world, collapsed."),
("b2", "About six hundred and fifty thousand bitcoin were missing."),
("b2b", "It had first said eight hundred and fifty thousand. About two hundred thousand turned up later, in an old wallet."),
("b3", "Years later, investigators traced where it started. September twenty eleven. The keys to the exchange's hot wallet were stolen."),
("b4", "Not cracked. Copied. A single wallet file."),
("b5", "For years after that, the wallet was drained, a little at a time. By the middle of twenty thirteen, most of the coins were gone. And the exchange was still open."),
("b6", "In August twenty sixteen, it was Bitfinex. A hundred and nineteen thousand, seven hundred and fifty-four bitcoin."),
("b7", "Ilya Lichtenstein got into the exchange's network, and authorised more than two thousand fraudulent transactions. He pleaded guilty, and was sentenced to five years."),
("b7b", "Investigators recovered ninety-four thousand, six hundred and forty-three of those bitcoin, from a single wallet."),
("b8", "In February twenty twenty-five, Bybit lost about one and a half billion dollars, in Ether."),
("b9", "Bybit used a wallet service called Safe. On the fourth of February, a developer at Safe downloaded a software project onto a work laptop. That was the way in."),
("b9b", "Seventeen days later, code on Safe's website had been quietly changed. Bybit's signers approved a transaction that was not what it looked like. The FBI blamed the same North Korean group."),
("b9c", "One analytics firm ranked the biggest crypto thefts in history. At Binance, Bybit, WazirX and DMM, the way in was a signing system, a screen, or a person."),
("b9d", "Chainalysis counted three point four billion dollars stolen across crypto in twenty twenty-five. It attributed two point zero two billion of it to North Korea."),
("b10", "Three exchanges. Three different doors. Not one broken lock.", T),
# ACT 3 — THE WEAK KEY (Coldcard)
("c1", "This summer, the theft looked different. It came from inside the key itself."),
("c2", "From the thirtieth of July, more than eighteen hundred bitcoin left over five thousand two hundred addresses, all created on one brand of hardware wallet. Coldcard."),
("c3", "The first wave emptied almost twelve hundred addresses in forty-one minutes. Nobody touched a single device."),
("c4", "A build error from March twenty twenty-one meant the wallet skipped its hardware random-number chip when it made a new key. It used a predictable substitute instead."),
("c5", "So the keys had only about forty bits of real randomness. Few enough to be guessed, offline, one after another."),
("c6", "The lock was fine. The key was weak from birth.", T),
# ACT 4 — THE TWO REAL BREAKS (2010, 2018)
("d1", "So has Bitcoin itself ever broken? Yes. Twice.", T),
("d2", "On the fifteenth of August, twenty ten, block seventy-four thousand, six hundred and thirty-eight contained a transaction that created a hundred and eighty-four billion bitcoin."),
("d3", "The code checked each output. It did not check what happened when the outputs were added together. The number overflowed."),
("d4", "Within about five hours, a fixed version of Bitcoin was out. Miners switched, and the good chain overtook the bad one. The hundred and eighty-four billion were gone."),
("d4b", "The fix was written by Satoshi Nakamoto, Bitcoin's creator, and a developer called Gavin Andresen."),
("d5", "The second time was in September twenty eighteen. A bug in Bitcoin Core could have let someone create coins from nothing."),
("d5b", "It had come in with a speed improvement, a year earlier."),
("d6", "It was reported anonymously on the seventeenth. A fix was released the next day. It was never used on the real network."),
("d7", "Both times, it was the code. Never the maths.", T),
# ACT 5 — THE PUZZLE (why a key can't be guessed)
("e1", "So how hard is it to guess a real Bitcoin key?", T),
("e1b", "A Bitcoin key is a number, picked at random. Whoever knows the number controls the coins. There is no password reset, and no bank to call."),
("e1c", "To take the coins without stealing the key, you would have to guess the number."),
("e2", "In January twenty fifteen, someone created a test. Two hundred and fifty-six addresses, each with a deliberately weakened key."),
("e3", "Puzzle number one had a one-bit key. Puzzle number two, a two-bit key. And so on, all the way up. More than nine hundred bitcoin still sit in them."),
("e4", "Every extra bit doubles the work.", T),
("e5", "In September twenty twenty-four, someone solved puzzle sixty-six. Six point six bitcoin."),
("e6", "But to claim it, they had to broadcast a transaction. That exposed the public key. Someone else used it to crack the key faster, and took the prize with a higher fee."),
("e6b", "Puzzles sixty-seven to seventy were solved next. This time, the winners sent their transactions privately to miners, away from the public queue."),
("e7", "On the twenty-eighth of July this year, a user called RetiredCoder moved the coins from puzzle one hundred and thirty-five."),
("e8", "Nineteen minutes later, he posted: it took about five months, on two hundred GPUs. Then: I quit, officially."),
("e9", "And even that was only possible because the public key was already visible."),
("e10", "Puzzle seventy-one shows only its address. At the speed of the people searching for it, that is about four hundred and twenty-two years."),
("e11", "A real Bitcoin key has two hundred and fifty-six bits.", T),
("e12", "Two to the power of two hundred and fifty-six is a number seventy-eight digits long. Coldcard's keys had about forty bits."),
# ACT 6 — THE OPEN QUESTION (quantum, AI)
("f1", "So is there anything that could break the maths itself?", T),
("f2", "The one serious candidate is a quantum computer."),
("f3", "In April this year, a researcher broke a fifteen-bit key on a public quantum computer, and won a prize of one bitcoin. Bitcoin's keys are two hundred and fifty-six bits."),
("f3b", "That key space was five hundred and twelve times larger than the record from the September before. Bitcoin's is larger by a number with sixty-eight digits."),
("f4", "But the estimates are moving. One team says its estimate of the resources needed for the attack has fallen by eighty-six percent."),
("f5", "And about six point nine million bitcoin sit in wallets whose public key is already visible. Those would be the first at risk."),
("f6", "On the second of December, America's cyber agencies warned that AI labs had found something new in cryptography. Some Bitcoin developers are working on new signatures, and plan first drafts by the end of January."),
("f7", "That's not a break. But it's no longer zero.", T),
("f8", "As of the date this video was made, no Bitcoin key in use has been broken by a quantum computer."),
# FINAL
("g1", "Mount Gox. A copied file. Bitfinex. A network break-in. Bybit. A laptop. Binance. A modified installer, and a fake job."),
("g2", "Fifteen years apart, the same kind of door."),
("g3", "Cold-card. A key that was weak from the day it was made."),
("g4", "And twice, a bug in the code. Both fixed within days."),
("g5", "Billions stolen. And the lock is still on the table."),
("g6", "Nobody picked it. They took the keys."),
("g7", "None of this is financial advice. It's where the money actually went."),
("g8", "I'm Thomas Archer. This is Siphon Files.", T),
]
os.makedirs("sound/ep008", exist_ok=True)
rows = [{"id": x[0], "text": x[1], "thomas": len(x) > 2} for x in L]
json.dump(rows, open("sound/ep008/ep008_lines.json", "w"), indent=1, ensure_ascii=False)
n = len(rows)
for k in range(3):
    part = rows[k * n // 3:(k + 1) * n // 3]
    json.dump(part, open(f"sound/ep008/ep008_lines_p{k+1}.json", "w"), indent=1, ensure_ascii=False)
w = sum(len(r["text"].split()) for r in rows)
th = [r for r in rows if r["thomas"]]
print(n, "lines,", w, "words, ~%.1f min at 190 wpm;" % (w / 190), len(th), "Thomas lines")
for r in th:
    print(" ", r["id"], len(r["text"].split()), r["text"])
