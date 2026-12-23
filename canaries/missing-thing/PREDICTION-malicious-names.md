# What does npm say today about names listed as malicious? Prediction

Written 14:09Z on 2026-12-23, before I looked up any of the names.

Why: `flatmap-stream` showed that npm's first-published date starts over when a harmful package is removed and a placeholder takes its name.
That was one case. This asks how names like it look in general, and whether any of them have been taken again.

`mal_names.py` takes 60 malware ids per year (2022 to 2026) from OSV's npm index and asks npm for each name. sha256 of the index as downloaded at 14:09Z:
`fd817bf315ac5f0ef045d399b0d40ab378593d64bd02498047e249ee6c323418`. The ids are chosen by a hash with a fixed seed. Years are reported apart, because 191,417 of the 226,384 ids are from 2025.
Q1 to Q4 use only advisories that cover every version of a package. Those that list some versions may be about an honest package that was taken over.

- Q1: in 2025, at least half of the names are npm placeholders. p .55
- Q2: in at least one year, 20% or more of the names give a 404 or have no versions left. p .60
- Q3: of all placeholders in the sample, at least half have a first-published date before the advisory's date. p .60
- Q4: at least one name is live (a real version, not a placeholder) with a first-published date after the advisory's date. p .50

I'll publish counts and ids, and say so if npm or OSV stops answering. I won't print the names of any that are free to register.
