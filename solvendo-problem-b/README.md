# Problem B — The Verifier

```
answers.json        verdict + confidence + primary source for all 30 claims
claims_check.json   expected score (27 correct, Brier ~0.20)
claims.json         the 30 claims (supplied)
check_format.py     format checker (supplied)
```

Check: `python check_format.py answers.json claims.json` (Linux: `python3`).

## Approach
1. **Sort claims by what kind of evidence could settle them.**
   - Treaty status facts (dates, party counts, signatures) -> UN Treaty Collection depositary record.
   - Membership facts -> the organisation's own page (NATO "Member countries", WTO "Members and Observers").
   - Treaty wording -> the treaty text itself (Rome Statute Art. 126, BBNJ Art. 68(1)).
   - Claims sourced to anonymous diplomats, confidential annexes, private drafts or internal
     assessments -> **unverifiable**: no official document exists to check them against.
2. **Judge as of 4 Dec 2026.** Several claims were true once but not on that date
   (the US left Paris a second time in Jan 2026; the WTO has 166 members, not 164).
3. **Watch for traps:** right fact, wrong count (137 = Rome Statute *signatories*, not parties;
   96 = TPNW *signatories*); right fact, wrong document (Art. 126 has no date);
   wrong procedure (Tonga *acceded*, it did not sign then ratify); off-by-one rankings (Comoros was 165th).
4. **Confidence = honest probability.** Lower where the verdict depends on wording or on
   a 2026 count I could only confirm through secondary reporting of the official figure.

## Summary
12 supported, 12 contradicted, 6 unverifiable.
