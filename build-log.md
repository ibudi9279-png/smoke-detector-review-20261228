# Build log — Smoke Detector Restaurant Review

Gate: one line, 1–180 characters, UTF-8, not only whitespace, written to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), no trailing newline.

Lesson applied (FOKUS MENANG): minimal 10 candidates, each scored explicitly
against the winner pattern — literal review format with stars (S), exact
quoted phrase from the cook (Q), witness proof only the detector knows (W),
exact time (T), named second actor (A), consequence already moved (C),
short close ≤6 words (P) — 1 point each, plus vivid/relatable/fast-laugh
judged 0–3. Total /10. Only the strongest is submitted.

| # | Candidate | S | Q | W | T | A | C | P | Vivid/laugh | Total |
|---|-----------|---|---|---|---|---|---|---|-------------|-------|
| 1 | ★☆☆☆☆ At 6:42 you said, "It's just browning"; by 6:47 the chicken was charcoal, Maya had ordered Thai, and I was screaming. Charcoal isn't cuisine. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.2 | 9.2 |
| 2 | ★☆☆☆☆ "Don't open it, it'll dry out," you said at 7:03. I watched the meatloaf smoke through the oven seal; Jon opened every window. It dried out. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.1 | 9.1 |
| 3 | ★☆☆☆☆ At 6:18 you called the steak "medium-rare"; I tasted smoke first, and Priya had the kids eating cereal on the porch. That cow died twice. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.4 | 9.4 |
| 4 | ★☆☆☆☆ "Garlic bread just needs a minute," you said at 7:41; I screamed at 7:42 while Sam fanned me with a takeout menu. It needed less. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.3 | 9.3 |
| 5 | ★☆☆☆☆ "Frozen pizza can't burn," you said at 8:05, still in its plastic; I screamed twice before Ben carried it outside like evidence. It can. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.7 | 9.7 |
| 6 | ★☆☆☆☆ At 6:30 you whispered "crispy skin" to the chicken; by 6:36 I was screaming and Ana had moved dinner to the fire escape. Crispy. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.0 | 9.0 |
| 7 | ★☆☆☆☆ "It's the pan seasoning itself," 7:12. No — bacon smoke, you on a chair fanning me with a tea towel, Luis already calling for takeout. Seasoned. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.2 | 9.2 |
| 8 | ★☆☆☆☆ You told Grandma "almost ready" at 6:44 while I screamed over black salmon; she was already buttering toast for everyone. Almost. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.1 | 9.1 |
| 9 | ★☆☆☆☆ At 7:20, "just resting" — the steak smoked on the counter, I beeped, and Noah's neighbour arrived with an extinguisher. Rested. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.9 | 8.9 |
| 10 | ★☆☆☆☆ "Extra char, chef's kiss," you said at 6:51, waving a broom at me; Kate had already set four places for delivery pizza. Kiss denied. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.2 | 9.2 |
| 11 | ★☆☆☆☆ At 6:05 you said "low and slow"; I watched the roast smoke for forty minutes until Marta put me in the sock drawer. Slow, yes. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.0 | 9.0 |
| 12 | ★☆☆☆☆ "The recipe said twenty minutes," you told the flames at 7:33; I screamed, and Dev was already scraping dinner into the bin. Recipe lied. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2.1 | 9.1 |

Winner: #5 (9.7). The plastic still on the frozen pizza is the single
domestic proof only the ceiling witness saw, the quoted denial sets up the
two-word close "It can.", Ben carrying it out "like evidence" is the
already-moved consequence, and the image is instantly relatable. #3 was
built first and tested; #5 replaced it after scoring because its proof is
more visual and its close is shorter.

Tests: ran twice to separate temp output dirs with
`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`; outputs byte-identical;
gate guard rejects blank/over-length/multi-line text (negative test).
