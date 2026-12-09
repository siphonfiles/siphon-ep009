# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | BAD 0.88 | twenty sixteen → 2016 | June 2016. Fawn Weaver is in Singapore, reading the New York Times. |
| a2 | OK 1.00 |  | On the front page, a name she has never heard. Nearest Green. |
| a3 | OK 1.00 |  | An enslaved man who, the story says, taught a young Jack Daniel how to make whiskey. |
| a4 | OK 1.00 |  | She spends the next year chasing his story, archives, descendants, old land records. |
| a4b | BAD 0.88 | daniel's → daniels; honour → honor | That same year, Jack Daniels had begun to honor him publicly as its first master distiller. |
| a5 | BAD 0.90 | twenty sixteen → 2016 | By the end of 2016, she and her husband Keith have founded a company. |
| a6 | OK 1.00 |  | They name the whiskey after him, Uncle Nearest. |
| a7 | OK 1.00 |  | The brand calls itself the fastest-growing American whiskey in history. |
| a8 | OK 1.00 |  | Bars stock it. Awards pile up. Investors line up. |
| a8b | OK 1.00 |  | And the story behind the bottle becomes part of what investors are buying. |
| a9 | BAD 0.77 | twenty twenty four → 2024; point → ∅; dollars → ∅ | In 2024, one magazine values the company at $1.1 billion. |
| a10 | OK 1.00 |  | But according to the indictment, the growth had started to bend years earlier. |
| b1 | CHECK 0.92 | twenty eighteen → 2018 | June 2018. Fawn Weaver writes that she is concerned about where the company landed for the second quarter. |
| b1b | OK 1.00 |  | And, she adds, with no clear plan for the third. |
| b2 | BAD 0.85 | one hundred percent → 100 | Three months later, prosecutors say, she sets a goal. A 100% increase. |
| b3 | OK 1.00 |  | doubling, every single year. For a young whiskey company that is a brutal number. |
| b4 | OK 1.00 |  | So, the indictment says, the numbers were made to double instead. |
| b4b | OK 1.00 |  | Why does that matter? Because a young company is valued on its growth. Double the sales, and you can ask investors for far more. |
| b5 | OK 1.00 |  | First trick, orders that could still be cancelled were counted as sales. |
| b6 | OK 1.00 |  | The finance chief, Michael Senzaki, told them that was wrong. That's in the indictment too. |
| b7 | OK 1.00 |  | Second, sales got moved from one quarter to another to keep the streak alive. |
| b8 | BAD 0.82 | twenty twenty → 2020; first → 1st; second → 2nd | One text, about the summer of 2020, prosecutors say, add July the 1st and 2nd into the second quarter. |
| b9 | BAD 0.83 | twenty twenty one → 2021; tenth → 10th | In May 2021, investors get an email, triple-digit growth, for the 10th quarter in a row. |
| b10 | OK 1.00 |  | That streak, prosecutors say, was partly built by hand. |
| c1 | OK 1.00 |  | Then came the barrel. |
| c2 | BAD 0.80 | twenty twenty one → 2021 | From 2021, the indictment describes something called barrel sales. |
| c3 | OK 1.00 |  | A buyer pays for barrels of aging whiskey. Uncle Nearest promises to buy them back later. |
| c4 | OK 1.00 |  | That's not a sale, that's a short-term loan, with whiskey as the deposit. |
| c4b | OK 1.00 |  | Think of a pawn shop. You hand over the watch, you get cash, and you buy the watch back later. You did not sell a watch. |
| c5 | OK 1.00 |  | But in the books, prosecutors say it was counted as revenue. |
| c6 | OK 1.00 |  | and then dressed up as cases of whiskey sold in stores, which made the retail numbers look far bigger. |
| c7 | BAD 0.71 | twenty twenty three → 2023 | Here is where it lands. 2023. |
| c8 | BAD 0.80 | twenty five → 25; dollars → ∅ | Internal sales, according to the indictment, about $25 million. |
| c9 | BAD 0.80 | seventy seven → 77 | What investors were told, about 77 million. |
| c10 | OK 1.00 |  | 3 times the real number. |
| c11 | BAD 0.72 | twenty twenty four → 2024; thirty five → 35; eighty one → 81 | and 2024, about $35 million in sales and losing money. Investors were told more than $81. |
| d1 | OK 1.00 |  | There's a problem with a company that looks that good. It borrows on it. |
| d2 | OK 1.00 |  | Uncle Nearest's main lender was a farm credit cooperative, owned by its own borrowers. |
| d3 | BAD 0.63 | twenty twenty two → 2022; fifty five → 55; dollars → ∅; twenty twenty three → 2023; one hundred → 100 | In 2022, the credit line reaches $55 million, by the end of 2023, more than $100 million. |
| d4 | OK 1.00 |  | Part of that money, prosecutors say, was lent against barrels the company said it had bought. |
| d5 | CHECK 0.91 | sixteen → 16; dollars' → ∅ | at least $16 million worth. Only a fraction of them, the indictment says, were ever bought. |
| d6 | BAD 0.72 | twenty twenty three → 2023; two hundred and fifty thousand → 250 000 | December 2023, Fawn Weaver tells the lender a distributor has committed to more than 250,000 cases. |
| d7 | OK 1.00 |  | Prosecutors say that number was her own target. The distributor never came close. |
| d8 | OK 1.00 |  | The balance sheet sent to the lender for the end of that year was false too, according to the indictment. |
| d9 | BAD 0.78 | twenty twenty four → 2024 | In January 2024, the loan goes into default. |
| e1 | BAD 0.71 | twenty twenty three → 2023; forty five → 45; dollars → ∅ | Summer 2023. About $45 million is raised for a new cognac business. |
| e2 | CHECK 0.92 | whiskey → whisky | Most of it, prosecutors say, went to keep the whisky company running. |
| e3 | BAD 0.86 | point → ∅; weavers' → weaver's; back → backed | And about 1.6 million, they say, paid the Weaver's personal debts. An old government loan. Backed taxes. |
| e4 | OK 1.00 |  | Then, a name appears in the paperwork. Quill and Cask. |
| e5 | BAD 0.88 | twenty three → 23; dollars → ∅ | On paper, it buys about $23 million of barrels. Prosecutors say those sales were fake, |
| e6 | OK 1.00 |  | and four investors receive shares from a seller with that name. The indictment says that company did not exist. |
| e8 | OK 1.00 |  | The barrel had gone from sold to borrowed to invented. |
| f1 | BAD 0.70 | twenty twenty four → 2024; twenty → 20; dollars → ∅ | December 2024. A wealthy investor is asked for $20 million. |
| f2 | OK 1.00 |  | The money, she says, is for glass bottles from Mexico, before the tariffs hit, and it has to move fast. |
| f3 | BAD 0.67 | twenty twenty five → 2025 | February 2025. The money arrives. |
| f4 | OK 1.00 |  | It lands in a brand new bank account. The company's head of finance has been cut off from it. |
| f5 | OK 1.00 |  | And from there, according to the indictment, almost all of it moves to Grant Sidney, the couple's personal holding company. |
| f6 | BAD 0.83 | and a half → five; dollars → ∅; weavers' → weavers | One month later, $7.5 million from that account is shown to the lender. As the weavers own money, |
| f7 | OK 1.00 |  | That move is the heart of the money laundering charge. |
| g1 | BAD 0.64 | twenty twenty five → 2025; one hundred and eight → 108; dollars → ∅ | July 2025, the lender sues about $108 million, across three loans. |
| g2 | BAD 0.81 | fawn weaver → formweaver; twenty → 20; dollars' → ∅ | That same month, Formweaver says publicly that she personally bought $20 million worth of barrels. |
| g3 | OK 1.00 |  | In August, a federal judge hands the company to a receiver. |
| g3b | OK 1.00 |  | A receiver is an outside manager the court puts in charge to protect the people who are owed money. |
| g4 | OK 1.00 |  | The weavers point at one man, their finance chief. They say he hid bills and forged her signature. |
| g5 | OK 1.00 |  | They fire him. |
| g6 | BAD 0.67 | twenty twenty six → 2026; weavers' → weaver's | June 2026. The receiver ends the Weaver's contracts. |
| g7 | BAD 0.75 | the thirtieth of → 30; crimes → crime | On 30 November, Michael Senzaki pleads guilty to four federal crime. |
| g8 | OK 1.00 |  | and he agrees to cooperate with the government. |
| g8b | OK 1.00 |  | He is not a bystander in this story. By pleading guilty he admitted his own part in it. |
| g9 | OK 1.00 |  | Four days later, both founders are arrested. |
| g10 | OK 1.00 |  | In Manhattan federal court each faces six counts. Securities fraud, wire fraud, money laundering conspiracy. |
| g11 | BAD 0.89 | thirty → 30 | One count alone carries a maximum of 30 years. |
| g11b | CHECK 0.92 | castel → castell | Next, the case moves to Manhattan, in front of Judge P. Kevin Castell. |
| g11c | OK 1.00 |  | And there is a second case. The SEC has sued the company, both founders, and the former finance chief. It wants the money back, and bans on running companies. |
| h1 | OK 1.00 |  | Online, you'll see one claim over and over that the whiskey was made by someone else. |
| h2 | OK 1.00 |  | For the early bottles, it was. That's common in whiskey, and it's legal. |
| h3 | OK 1.00 |  | That's not what this case is about. |
| h4 | OK 1.00 |  | The case is about the books. What was sold, what was borrowed, and who was told what. |
| i1 | BAD 0.67 | the ninth of → 9th; twenty twenty six → 2026 | Everything in this video is as of 9th December, 2026. |
| i2 | OK 1.00 |  | Fawn and Keith Weaver are charged, not convicted. They are presumed innocent. |
| k1 | BAD 0.80 | two hundred and fifty → 250; dollars → ∅ | Prosecutors put the total at more than $250 million from investors and lenders. |
| k2 | BAD 0.83 | one hundred and thirty six → 136 | The SEC says more than 136 million came from investors, many of them small, everyday investors. |
| k3 | OK 1.00 |  | According to the indictment, the vast majority of the people who bought shares lost the full value of their investment. |
| k4 | CHECK 0.94 | weavers' → weaver's | As of the date this video was made, the Weaver's lawyers had not responded publicly to the charges. |
| k5 | OK 1.00 |  | Nothing here has been proven in court. |
| k6 | OK 1.00 |  | Somewhere in Tennessee, there are real barrels still aging, real whiskey. |
| k7 | OK 1.00 |  | and a name on the label that belonged to a man who was never paid for what he knew. |
| k8 | OK 1.00 |  | This is Siphon Files. Where the money went. |
| m1 | CHECK 0.94 | twenty → 20; dollars → ∅ | In the next few minutes, how the numbers were made to double, how a barrel became a loan and where $20 million went. |
| r1 | BAD 0.87 | a hundred → 100; dollars → ∅ | At this point, the company is behind on more than $100 million of debt. |
| r2 | OK 1.00 |  | And it is about to raise even more money from people who have no idea. |
| t1 | BAD 0.80 | fifty three → 53 | A whiskey barrel holds about 53 gallons. |
| t2 | OK 1.00 |  | On paper, this one was sold. |
| t3 | BAD 0.89 | ∅ → at all | Prosecutors say it was never sold at all. At all. |
| t4 | BAD 0.90 | fourth → 4th | Friday afternoon, the 4th of December, Dallas-Fort Worth Airport. |
| t5 | CHECK 0.93 | point → ∅; dollars → ∅ | The founder of a whiskey brand once valued at $1.1 billion is arrested. |
| t6 | OK 1.00 |  | That evening in Georgia, her husband is arrested too. |
| t7 | OK 1.00 |  | And the man they blamed for everything, he is now working with the government. |
| t8 | OK 1.00 |  | This is the story of Uncle Nearest, and of the barrels that only existed in the books. |

40 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a1 | the@3.9s p0.48 |
| a3 | An@0.0s p0.44 |
| a5 | have@2.8s p0.57 |
| a8b | And@0.0s p0.54 |
| b2 | %@3.9s p0.56 |
| b3 | whiskey@2.3s p0.56 |
| b9 | triple@2.8s p0.58 |
| c2 | describes@2.2s p0.58, barrel@3.3s p0.37 |
| c6 | whiskey@1.4s p0.60 |
| c10 | 3@0.0s p0.40 |
| c11 | $81.@6.3s p0.56 |
| d6 | Fawn@1.6s p0.60 |
| e6 | and@0.0s p0.44 |
| f4 | new@0.9s p0.55 |
| g4 | and@4.6s p0.60 |
| h1 | whiskey@3.1s p0.50 |
| h2 | whiskey,@3.0s p0.60 |
| i1 | 9th@1.7s p0.46 |
| k3 | lost@3.4s p0.44 |
| r2 | And@0.0s p0.52 |
| t7 | And@0.0s p0.44 |
