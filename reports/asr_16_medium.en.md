# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| g2_s3 | BAD 0.88 | twenty → 20; dollars' → dollars | That same month, Fawn Weaver says publicly that she personally bought 20 million dollars worth of barrels. |
| g2_s5 | CHECK 0.91 | twenty → 20; dollars' → ∅ | That same month, Fawn Weaver says publicly that she personally bought $20 million worth of barrels. |
| g2_s7 | CHECK 0.91 | twenty → 20; dollars' → ∅ | That same month, Fawn Weaver says publicly that she personally bought $20 million worth of barrels. |
| g7_s3 | BAD 0.75 | the thirtieth of → 30; senzaki → sinzaki | On 30 November, Michael Sinzaki pleads guilty to four federal crimes. |
| g7_s5 | BAD 0.75 | the thirtieth of → 30; senzaki → sanzaki | On 30 November, Michael Sanzaki pleads guilty to four federal crimes. |
| g7_s7 | BAD 0.83 | the thirtieth of → 30 | On 30 November, Michael Senzaki pleads guilty to four federal crimes. |
| g2_s11 | CHECK 0.91 | twenty → 20; dollars' → ∅ | That same month, Fawn Weaver says publicly that she personally bought $20 million worth of barrels. |
| g7_s11 | BAD 0.83 | the thirtieth of → 30 | On 30 November, Michael Senzaki pleads guilty to four federal crimes. |

8 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| g2_s3 | 20@4.1s p0.23 |
