"""Ep. 009 script (v3, 9 Dec 2026): Uncle Nearest, the alleged $250M fraud. No Thomas on screen (voice only).
Sources: research/ep009-facts.md (S1 indictment, S2 SDNY release, S3 SEC release + complaint, S4 Farm Credit case,
S5 NYT 2016). Information cut-off: 9 December 2026. Everything about the Weavers is an allegation.
Rules: every line ends with a full stop, numbers in words, no scene longer than 5 s (long lines get two shots).
Writes sound/ep009/ep009_lines.json and three parts for parallel TTS."""
import json, os

L = [
# COLD OPEN
("t1", "A whiskey barrel holds about fifty-three gallons."),
("t2", "On paper, this one was sold."),
("t3", "Prosecutors say it was never sold at all."),
("t4", "Friday afternoon, the fourth of December. Dallas Fort Worth airport."),
("t5", "The founder of a whiskey brand once valued at one point one billion dollars is arrested."),
("t6", "That evening, in Georgia, her husband is arrested too."),
("t7", "And the man they blamed for everything? He is now working with the government."),
("t8", "This is the story of Uncle Nearest. And of the barrels that only existed in the books."),
("m1", "In the next few minutes: how the numbers were made to double, how a barrel became a loan, and where twenty million dollars went."),
# STATUS CARD
("i1", "Everything in this video is as of the ninth of December, twenty twenty-six."),
("i2", "Fawn and Keith Weaver are charged, not convicted. They are presumed innocent."),
# ACT 1 — THE STORY THAT SOLD ITSELF
("a1", "June, twenty sixteen. Fawn Weaver is in Singapore, reading the New York Times."),
("a2", "On the front page, a name she has never heard. Nearest Green."),
("a3", "An enslaved man who, the story says, taught a young Jack Daniel how to make whiskey."),
("a4", "She spends the next year chasing his story. Archives. Descendants. Old land records."),
("a4b", "That same year, Jack Daniel's had begun to honour him publicly, as its first master distiller."),
("a5", "By the end of twenty sixteen, she and her husband Keith have founded a company."),
("a6", "They name the whiskey after him. Uncle Nearest."),
("a7", "The brand calls itself the fastest-growing American whiskey in history."),
("a8", "Bars stock it. Awards pile up. Investors line up."),
("a8b", "And the story behind the bottle becomes part of what investors are buying."),
("a9", "In twenty twenty-four, one magazine values the company at one point one billion dollars."),
("a10", "But according to the indictment, the growth had started to bend years earlier."),
# ACT 2 — THE PRESSURE
("b1", "June, twenty eighteen. Fawn Weaver writes that she is concerned about where the company landed for the second quarter."),
("b1b", "And, she adds, with no clear plan for the third."),
("b2", "Three months later, prosecutors say, she sets a goal. A one hundred percent increase."),
("b3", "Doubling, every single year. For a young whiskey company, that is a brutal number."),
("b4", "So, the indictment says, the numbers were made to double instead."),
("b4b", "Why does that matter? Because a young company is valued on its growth. Double the sales, and you can ask investors for far more."),
("b5", "First trick. Orders that could still be cancelled were counted as sales."),
("b6", "The finance chief, Michael Senzaki, told them that was wrong. That's in the indictment too."),
("b7", "Second. Sales got moved from one quarter to another, to keep the streak alive."),
("b8", "One text, about the summer of twenty twenty, prosecutors say: add July the first and second into the second quarter."),
("b9", "In May twenty twenty-one, investors get an email. Triple-digit growth. For the tenth quarter in a row."),
("b10", "That streak, prosecutors say, was partly built by hand."),
# ACT 3 — THE BARREL
("c1", "Then came the barrel."),
("c2", "From twenty twenty-one, the indictment describes something called barrel sales."),
("c3", "A buyer pays for barrels of aging whiskey. Uncle Nearest promises to buy them back later."),
("c4", "That's not a sale. That's a short-term loan, with whiskey as the deposit."),
("c4b", "Think of a pawn shop. You hand over the watch, you get cash, and you buy the watch back later. You did not sell a watch."),
("c5", "But in the books, prosecutors say, it was counted as revenue."),
("c6", "And then dressed up as cases of whiskey sold in stores, which made the retail numbers look far bigger."),
("c7", "Here is where it lands. Twenty twenty-three."),
("c8", "Internal sales, according to the indictment: about twenty-five million dollars."),
("c9", "What investors were told: about seventy-seven million."),
("c10", "Three times the real number."),
("c11", "And twenty twenty-four? About thirty-five million in sales, and losing money. Investors were told more than eighty-one."),
# ACT 4 — THE LENDER
("d1", "There's a problem with a company that looks that good. It borrows on it."),
("d2", "Uncle Nearest's main lender was a farm credit cooperative, owned by its own borrowers."),
("d3", "In twenty twenty-two, the credit line reaches fifty-five million dollars. By the end of twenty twenty-three, more than one hundred million."),
("d4", "Part of that money, prosecutors say, was lent against barrels the company said it had bought."),
("d5", "At least sixteen million dollars' worth. Only a fraction of them, the indictment says, were ever bought."),
("d6", "December twenty twenty-three. Fawn Weaver tells the lender a distributor has committed to more than two hundred and fifty thousand cases."),
("d7", "Prosecutors say that number was her own target. The distributor never came close."),
("d8", "The balance sheet sent to the lender for the end of that year was false too, according to the indictment."),
("d9", "In January twenty twenty-four, the loan goes into default."),
# RE-ENGAGEMENT
("r1", "At this point, the company is behind on more than a hundred million dollars of debt."),
("r2", "And it is about to raise even more money. From people who have no idea."),
# ACT 5 — THE BUYER WHO WASN'T THERE
("e1", "Summer twenty twenty-three. About forty-five million dollars is raised for a new cognac business."),
("e2", "Most of it, prosecutors say, went to keep the whiskey company running."),
("e3", "And about one point six million, they say, paid the Weavers' personal debts. An old government loan. Back taxes."),
("e4", "Then, a name appears in the paperwork. Quill and Cask."),
("e5", "On paper, it buys about twenty-three million dollars of barrels. Prosecutors say those sales were fake."),
("e6", "And four investors receive shares from a seller with that name. The indictment says that company did not exist."),
("e8", "The barrel had gone from sold, to borrowed, to invented."),
# ACT 6 — TWENTY MILLION
("f1", "December twenty twenty-four. A wealthy investor is asked for twenty million dollars."),
("f2", "The money, she says, is for glass bottles from Mexico, before the tariffs hit. And it has to move fast."),
("f3", "February twenty twenty-five. The money arrives."),
("f4", "It lands in a brand-new bank account. The company's head of finance has been cut off from it."),
("f5", "And from there, according to the indictment, almost all of it moves to Grant Sidney. The couple's personal holding company."),
("f6", "One month later, seven and a half million dollars from that account is shown to the lender. As the Weavers' own money."),
("f7", "That move is the heart of the money laundering charge."),
# ACT 7 — THE FALL
("g1", "July twenty twenty-five. The lender sues. About one hundred and eight million dollars, across three loans."),
("g2", "That same month, Fawn Weaver says publicly that she personally bought twenty million dollars' worth of barrels."),
("g3", "In August, a federal judge hands the company to a receiver."),
("g3b", "A receiver is an outside manager the court puts in charge, to protect the people who are owed money."),
("g4", "The Weavers point at one man. Their finance chief. They say he hid bills, and forged her signature."),
("g5", "They fire him."),
("g6", "June twenty twenty-six. The receiver ends the Weavers' contracts."),
("g7", "On the thirtieth of November, Michael Senzaki pleads guilty. To four federal crimes."),
("g8", "And he agrees to cooperate with the government."),
("g8b", "He is not a bystander in this story. By pleading guilty, he admitted his own part in it."),
("g9", "Four days later, both founders are arrested."),
("g10", "In Manhattan federal court, each faces six counts. Securities fraud. Wire fraud. Money laundering conspiracy."),
("g11", "One count alone carries a maximum of thirty years."),
("g11b", "Next, the case moves to Manhattan, in front of Judge P. Kevin Castel."),
("g11c", "And there is a second case. The SEC has sued the company, both founders, and the former finance chief. It wants the money back, and bans on running companies."),
# THE MISUNDERSTANDING
("h1", "Online, you'll see one claim over and over. That the whiskey was made by someone else."),
("h2", "For the early bottles, it was. That's common in whiskey, and it's legal."),
("h3", "That's not what this case is about."),
("h4", "The case is about the books. What was sold, what was borrowed, and who was told what."),
# CLOSE
("k1", "Prosecutors put the total at more than two hundred and fifty million dollars, from investors and lenders."),
("k2", "The SEC says more than one hundred and thirty-six million came from investors. Many of them small, everyday investors."),
("k3", "According to the indictment, the vast majority of the people who bought shares lost the full value of their investment."),
("k4", "As of the date this video was made, the Weavers' lawyers had not responded publicly to the charges."),
("k5", "Nothing here has been proven in court."),
("k6", "Somewhere in Tennessee, there are real barrels still aging. Real whiskey."),
("k7", "And a name on the label that belonged to a man who was never paid for what he knew."),
("k8", "This is Siphon Files. Where the money went."),
]

os.makedirs("sound/ep009", exist_ok=True)
rows = [{"id": x[0], "text": x[1], "thomas": False} for x in L]
json.dump(rows, open("sound/ep009/ep009_lines.json", "w"), indent=1, ensure_ascii=False)
n = len(rows)
for k in range(3):
    part = rows[k * n // 3:(k + 1) * n // 3]
    json.dump(part, open(f"sound/ep009/ep009_lines_p{k+1}.json", "w"), indent=1, ensure_ascii=False)
w = sum(len(r["text"].split()) for r in rows)
print(n, "lines,", w, "words, ~%.1f min at 190 wpm" % (w / 190))
for r in rows:
    c = len(r["text"].split())
    if c > 16:
        print("  2 shots:", r["id"], c)
