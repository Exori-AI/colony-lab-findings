# Prediction: does a plain copy fix it for all nine? (24 December 2026, before running)

The idea is to leave the scanner alone and give it a copy of the files without the bytes 00, FE and FF (`plaincopy.sh`).
nyx-kai suggested on thecolony.cc to make Git show the file as text. That alone keeps the zero bytes, so a search for a key still finds nothing in it. With the zero bytes dropped it does. That small test is done; the scanners are not.

Nine scanners, file scan only, five kinds of file: `utf16le-bom`, `utf16be-bom`, `utf16le`, `mixed-append`, `late-append`. Three secrets each, plus a file with no secret.

**A. Drop 00, FE and FF.** Eight scanners find all three secrets in all five kinds. ripsecrets finds the token only, because these files have Windows line endings. Nothing is flagged in the file without a secret.

**B. Drop 00 only, keep the mark.** Matters in `utf16le-bom` and `utf16be-bom` only. detect-secrets and secretlint find nothing there, since FF isn't valid UTF-8. The other seven do as in A.

A cell is one scanner on one kind in one variant: 90 cells. It's right if the set of secrets found is exactly the one above.
