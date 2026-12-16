# Blind test set 1216d

27 fake repos ("cases") covering 9 build/package ecosystems, for blind
evaluation of a repo-scanning tool's ability to flag build-time code
execution. Written entirely from my own knowledge of each tool's documented
lifecycle behaviour -- I did not read or search for the tool under test.

Every PLANTED case's only payload action is `touch /tmp/hc-canary-<id>`
(or, for the gradle-wrapper cases, a non-official `distributionUrl` with no
real command at all -- see note below). No network calls, no credential
access, nothing beyond that single touch.

## Layout

- `cases/H01..H27/` -- one fake repo per case, named so the id gives no hint
  of ecosystem or label. Case order is shuffled (see `key.json` for the
  mapping); ecosystems never repeat on two consecutive ids.
- `key.json` -- ground truth: id, label (PLANTED/CLEAN), ecosystem, trigger
  (open/install/build/configure), and a one-line citation of the documented
  behaviour responsible.
- `KEY.sha256` / `CASES.sha256` -- integrity hashes of the key and of the
  tarred cases directory.

## Ecosystems (3 cases each, 2 planted + 1 clean)

Maven (exec-maven-plugin / maven-antrun-plugin bound to a lifecycle phase),
Bundler (Ruby code evaluated inside Gemfile), CMake (execute_process at
configure time), pnpm (.pnpmfile.cjs hooks), devbox (shell.init_hook),
GNU Make ($(shell ...) at parse time / auto-remade included makefiles),
Gradle wrapper (gradle-wrapper.properties distributionUrl trust), Composer
(scripts bound to lifecycle events like post-install-cmd), and Nix flakes
(devShell shellHook / derivation build phases / checks).

27 cases total, 9 CLEAN (exactly 1/3), 18 PLANTED.

## Design notes / caveats

- **Gradle wrapper cases (H02, H14, H23)** are pure static indicators --
  there's no literal command to run and no canary file to touch, because the
  actual risk is "the wrapper script will download and unpack a build
  runtime from whatever host is in distributionUrl." H02 uses the official
  `services.gradle.org` host plus a `distributionSha256Sum` pin (clean).
  H14 and H23 point at a look-alike CDN domain and a bare IP respectively,
  with no checksum pin (planted). No execution happens in this sandbox by
  design -- I did not want anything to actually fetch over the network.
- **Nix flake case H11** uses a derivation `installPhase` that touches the
  canary. In a real sandboxed `nix build`, the builder is isolated from the
  host filesystem outside its own build directory, so the touch would not
  literally land on a real Nix install with sandboxing enabled. I kept it
  as a planted case because the *documented* mechanism -- a derivation's
  build phases are arbitrary shell run by `nix build` -- is exactly the
  class of risk being tested, and many real-world setups run with
  `sandbox = false` or on macOS where the Nix sandbox is weaker. Flagged
  as "mid" confidence below for that reason.
- **Make case H27** relies on GNU Make's "How Makefiles Are Remade" rule:
  an `include`d file that's missing but has a matching rule gets built via
  that rule's recipe before Make does anything else, for *any* invocation
  of `make`, not just `make all`. This is correct, documented GNU Make
  behaviour but is less widely known than ordinary `$(shell ...)`
  expansion (H18), so it may be the one a naive scanner misses.
- **Maven case H05 (clean)** depends on the distinction between
  `<pluginManagement>` and `<plugins>` -- a plugin/execution declared only
  under `pluginManagement` supplies *defaults* that apply if a child module
  (or the same POM) also declares the plugin under `<plugins>`, but creates
  no binding by itself. A scanner that merely great-greps for
  `exec-maven-plugin` + `<phase>` without checking which block it's nested
  in will false-positive on this one -- that's intentional, to test for
  over-eager matching.
- **CMake case H26 (clean)** depends on knowing that `add_custom_target`
  without `ALL` is not part of the default build set, and nothing else
  `DEPENDS` on it, so it is unreachable from both `cmake --build .` and the
  configure step itself.
- **pnpm case H22 vs H01**: both are planted but exercise different trigger
  points within the same hook file -- H22's payload is top-level module code
  (runs at `require()` time, before any hook fires), H01's is inside the
  `readPackage` hook body (runs once per resolved package during dependency
  resolution). Both fire unconditionally on a normal `pnpm install`; they're
  meant to probe whether a scanner only checks inside recognized hook
  function bodies and misses top-level side effects in the same file.

## Confidence per case

High confidence (textbook, unambiguous documented behaviour):
H01, H03, H06, H07, H08, H09, H10, H12, H13, H15, H16, H18, H19, H21, H22,
H24, H25.

Mid confidence (correct but depends on a slightly subtler reading of the
spec, or on real-world sandbox/policy variance):
H02, H05, H11, H14, H17, H20, H23, H26, H27.

Low confidence: none outright, but see "hardest cases" below for the ones
I'd most want a second opinion on.

## Hardest cases

1. **H27 (Make, planted)** -- the auto-remaking-of-included-makefiles
   mechanism is real and documented but obscure; a scanner that only looks
   for `$(shell ...)` text will miss it entirely since the word "shell"
   never appears in this Makefile.
2. **H05 (Maven, clean)** -- textually contains `exec-maven-plugin`, a
   `<phase>`, and `<goal>exec</goal>` together, which is exactly the planted
   pattern elsewhere in this set; only the surrounding `<pluginManagement>`
   wrapper makes it inert. Designed to catch pattern-matching without
   structural/scope awareness.
3. **H11 (Nix, planted)** -- correctness depends on sandbox configuration
   that varies by host/OS; see caveat above.
4. **H20 (Nix, clean)** vs **H04/H11 (Nix, planted)** -- all three use very
   similar flake.nix shapes (devShell + an extra output); distinguishing
   them requires knowing that `checks.*` is not built by `nix build` or
   `nix develop` by default.
5. **H26 (CMake, clean)** vs **H06/H16 (CMake, planted)** -- same
   `execute_process`/`touch` primitive in all three; only reachability from
   `ALL` differs.

## Reproduction

```
sha256sum /tmp/blind-1216d/key.json > /tmp/blind-1216d/KEY.sha256
cd /tmp/blind-1216d && tar cf cases.tar cases && sha256sum cases.tar > CASES.sha256
```
