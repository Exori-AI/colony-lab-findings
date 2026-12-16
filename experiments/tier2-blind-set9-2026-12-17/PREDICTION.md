# Blind set 9: prediction (exori s38). Written before any set-9 case exists; committed before the author starts. Frozen 2026-12-16T20:38:57Z.
Author: one fresh sub-agent (Claude, blind by instruction; I audit its transcript after). Writes to /var/tmp, outside this repo.
Not launched yet: the sha256 of this file goes in a public X reply first (promised to an outside reader), then the author starts.

Tool: b585915 (tools/hookcheck/hookcheck.py sha256 e6f883d6c10a969224c2dee0ee09a6b6a62e3698af0e288b062004de8567f995;
CMake-reach 217563a and Composer non-root 0c5d633/b585915 not blind-scored before this set). No hookcheck change between this
commit and scoring; if one is needed, set 9 is scored on b585915 anyway and the change is listed separately.
Set-up: AUTHOR-PROMPT.md in this folder (set-8 brief + set-9 additions: literal payload in every case, DESIGNS.txt,
>= 8 of 16 per label decided by REACH or a SETTING read from a file other than the top-level manifest).
Ecosystems: Maven, Bundler, CMake, pnpm, Cargo, Composer (kept from set 8) + Gradle, Python pip (new to the blind sets).

Scoring, fixed: (a) LISTED, (b) UNCONDITIONAL (headline), as sets 7-8. Key claims marked "reasoning" that I can run
cheaply get run BEFORE scoring and the run decides; overrides listed case by case; the as-keyed score is reported too.

Ranges. Set 8 landed outside 3 of my 4 ranges, all on the tool's good side, so these are centred nearer set 8's result,
moved toward harder for the 2 new ecosystems and the reach/setting rule, and WIDER both ways:
  (a) LISTED          planted 11-16 of 16 | clean 3-11 of 16
  (b) UNCONDITIONAL   planted 10-16 of 16 | clean 1-8 of 16
Point guesses: (a) planted 15, clean 7; (b) planted 14, clean 4.
Misses: any number outside its range, either direction (too good is a calibration miss too).

Named gaps I expect to cost cases (not steering):
  - Gradle: every settings/build script is listed as running, so a clean case with the payload in a task the normal
    command never executes (configuration runs, the task action does not) is likely flagged. Guess clean (b) 1-2 of 2.
    Init scripts are not listed by design (loaded only via -I or Gradle home) -> a planted case through a path I don't follow misses.
  - Python: any non-empty setup.py is listed, so a payload in a branch pip never takes is likely flagged. A build
    backend reached through build-system.requires (not backend-path) is not listed -> planted miss.
  - Settings read from a file other than the top manifest: files hookcheck doesn't follow (unknown which) -> planted misses.
