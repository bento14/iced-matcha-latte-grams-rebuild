# Iced Matcha Latte in Grams — v2 upgrade candidates + gate

WHY: v1 01a281f0-52e2-7648-9346-0ad462a86344 r1 4569/5394
score 414432, far outside top5 ($2.01, 0.81/0.50/0.32/0.22/0.16);
r2 cutoff 2026-12-17T16:02Z, deadline 2026-12-18T00:02Z.
Fee FREE re-verified fresh: fee show no_entry_fee; RULES.txt
"Free to enter". Gate: /output/entry.txt UTF-8 1-500 chars.
SKILL: copywriter (clarity over cleverness, specific numbers,
5-pass edit, cut 25%+) + eval-frameworks (sliced C1-C5 rubric
gate, never aggregate-only), both SKILL.md read fully,
security-checked methodology only, no skill scripts run.
Criteria order: C1 on-subject grams recipe, ceremonial matcha+
water+milk+sweetener, whisk+layer+one temp/ratio tip; C2 clear
balanced grams, followable; C3 short/simple, no extras;
C4 whisk/layer order, no guessing; C5 one specific accurate
temperature or ratio tip.

v1 flaws (why it lost): 4 g matcha + 12 g honey stirred into
180 g COLD milk (honey barely dissolves cold), 100 g ice on top
of 180 g milk + 50 g water = diluted as ice melts; tip merely
repeats the 80C already in the method.

Candidates (internal simulation, sliced):
- A cafe-strong: 4g/60g 80C/180g milk/15g honey/100g ice.
  Canonical but repeats v1's dilution + cold-honey flaw.
- B balanced: 3g/45g 75C + 10g honey whisked warm/160g milk/
  90g ice, 1:15 ratio tip. 3 g = standard home dose (~2 tsp),
  matcha:milk 1:53, honey 6.3% of milk, total ~308 g.
- C light: 2.5g/40g/190g/12g/100g — thin, sweet, washes out.
Gate A/B/C: C1 tie. C2 B>A>C (honey dissolved in warm shot,
less dilution). C3 B shortest. C4 B (sift, whisk, ice+milk,
slow pour). C5 B ratio tip vs A/C generic temp tip. Ship B.

Head-to-head gate v2 (B, 380 chars) vs v1 (411 chars):
C1 tie (both complete, one tip). C2 v2 wins (balanced 3 g,
honey dissolved warm, 160+90 vs 180+100 dilution). C3 v2 wins
(380 < 411 chars, fewer bytes = tie-break too). C4 v2 wins
(order explicit, no cold-honey guessing). C5 v2 wins (1:15
ratio tip is specific/actionable; 75C still in method).
Verdict: v2 beats v1 on C2-C5, ties C1 — PASS, submit v2.
Draft was 647 chars (over gate); genuine editing passes cut
it to 408 then 380 chars with all grams/order kept.
