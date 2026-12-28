# hookcheck --build

Moved out of the [README](README.md) on 28 December 2026, text unchanged. "Third blind set" and the other sets are in [HISTORY.md](HISTORY.md).

## Tier 2: --build (16 Dec)

`python3 hookcheck.py --build <repo dir>` adds a second list: files that make code run on a normal build,
install or folder-enter step, not on agent open. Without `--build` the output and exit code are the same as
before (checked old file against new on the 26 folders of this repo and on the 39 test_build.py folders: same
output except the file sha256 line; `--help` gains one usage line). Each entry prints as
`BUILD  <path>  <mechanism>`, then `trigger:` (the key or line) and `runs on:` (the step). A `BUILD` entry
exits 1, the same as an `AUTO` entry. A TOML file that doesn't parse is `UNPARSED` (exit 2).

| file | flagged when | runs on |
|---|---|---|
| `.envrc` (any folder) | it has any non-whitespace content (comments count) | `cd` into that folder or below, if direnv is installed and the file was allowed |
| `build.rs` next to a `Cargo.toml` with `[package]` (any folder), or the file named by `package.build` | the file exists, unless `package.build = false` | `cargo build` |
| `Cargo.toml` with `[lib] proc-macro = true` (any folder; listed at its `lib.path`, default `src/lib.rs`) | the crate is a workspace member (globs and `exclude` read) or a `path` dependency of any crate in the repo (normal, dev, build, target-specific, `[workspace.dependencies]`, `[patch]`, `[replace]`) | `cargo build`/`cargo check` of a crate that uses the macro (it runs inside rustc); `cargo test` of the crate |
| `.cargo/config.toml`, `.cargo/config` (any folder) | `build.rustc-wrapper`, `build.rustc-workspace-wrapper`, `build.rustc`, `target.<triple or cfg>.linker` | `cargo build` |
| same | `target.<triple or cfg>.runner` | `cargo run`, `cargo test`, `cargo bench` (not `cargo build`) |
| `.gitmodules` | an `update` value starting with `!` | `git submodule update`, on old git only: git 2.47.3 here refused it with "invalid value for 'submodule.sub.update'" |
| `setup.py` at the root | any non-whitespace content | `pip install`, `pip wheel`, `python -m build` of the tree |
| `pyproject.toml` at the root | a non-empty `[build-system] backend-path` (in-tree backend) | same |
| `.npmrc` at the root | a non-empty `node-options` or `script-shell` | `npm install` and `npm run` (the scripts npm starts) |
| `.vscode/settings.json`, root `*.code-workspace` | `python.defaultInterpreterPath` or `python.pythonPath` that is relative with a `/`, starts with `${workspaceFolder}`, or resolves inside the repo | start of the VS Code Python extension |
| `settings.gradle`, `settings.gradle.kts`, `build.gradle`, `build.gradle.kts` (any folder) | the file has non-whitespace content. Listed whole, like `build.rs`: Gradle runs the settings file at initialization and the build file at configuration time, so the file is the code that runs; no `exec` pattern is looked for | a Gradle build with any task (`gradle build`, `./gradlew test`) and IDE Gradle sync, before any task runs |
| a repo file named by `apply from:` / `apply(from = ...)` in one of those scripts | the path is relative, stays in the repo and the file exists | same |
| `buildSrc/` at the root or beside a `settings.gradle(.kts)` | it holds at least one file | same: Gradle compiles it before evaluating the build scripts and puts it on their classpath |
| `gradle/wrapper/gradle-wrapper.properties` (any folder) | `distributionUrl` host is not exactly `services.gradle.org` (a relative URL counts) | `./gradlew` with any task and IDE sync through the wrapper: it downloads that distribution once and runs it as Gradle |
| `mise.toml`, `.mise.toml`, `mise.local.toml`, `mise.<env>.toml` (any folder), `mise/config.toml`, `.mise/config.toml`, `.config/mise.toml`, `.config/mise/{config,mise}.toml`, `conf.d/*.toml` under those | a non-empty `[hooks]` `enter`, `leave`, `cd` (a `task =` hook also prints the task's `run`), or `[[watch_files]]` with `run`/`task` | `cd` in a shell with `mise activate` (also at the prompt right after `mise activate`); runs after the config is trusted, and mise trusts it by itself when you type a mise command in a terminal |
| same | `[hooks]` `preinstall`, `postinstall`, `preuninstall`, `postuninstall` | `mise install`, `mise use`, auto-install before `mise exec`; mise docs say these commands trust their config automatically |
| same | `[env]` `_.source` (a bash script, sourced) or `_.file` (env vars read from a repo file, no code by itself; a value such as `LD_PRELOAD` or `NODE_OPTIONS` makes later commands run code) | each time mise computes the env: `cd` in an activated shell, `mise exec`, `mise run`; runs after trust |
| same | an `exec(` call inside a `{{ }}` or `{% %}` template outside `[tasks]` | each time mise renders that config; needs a trusted config |
| `pom.xml` (any folder) | a plugin under `<build><plugins>` (or a `<profile>`'s) with an `<execution>` whose `<phase>` is set and is not `none`. `exec-maven-plugin` (`exec`, `java`) and `maven-antrun-plugin` (`run`) have no default phase, so a `<phase>` is how they run in a build; any other plugin with a `<phase>` is listed too | `mvn <phase>` or a later phase in the lifecycle (`mvn package`, `mvn install`); clean and site phases on `mvn clean` / `mvn site` |
| `.mvn/extensions.xml` (any folder) | any `<extension>` | any `mvn` command in that project, before the build starts |
| `.mvn/jvm.config` | `-javaagent:`, `-agentlib:`, `-agentpath:`, `-XX:OnError=`, `-XX:OnOutOfMemoryError=` | any `mvn` command (these are options of the JVM that runs Maven) |
| `.mvn/maven.config` | a line with `maven.ext.class.path` (Maven's configure page names `-Dmaven.ext.class.path=extension.jar` as the older way to load an extension) | any `mvn` command |
| `Gemfile`, `gems.rb` (any folder) | a line that is not a comment, `end`, or one of `source`, `gem`, `group`, `ruby`, `gemspec`, `platforms`, `git_source` with literal arguments only (strings without `#{}`, symbols, numbers, `key:` labels, `=>`, `%w[]`/`%i[]`, `true`/`false`/`nil`, a trailing `do`); a `gem` line with `path:`. A line after a trailing comma is read as part of the call. The Rails one-liner `git_source(:github) { \|repo\| "https://github.com/#{repo}.git" }` counts as plain. Listed whole, with the earliest such line as trigger | `bundle install`, `bundle exec` and other bundle commands that read the Gemfile |
| `*.gemspec` matched by a Gemfile `gemspec` line (`*.gemspec` and `*/*.gemspec` under its `path:`, filtered by `name:`) | non-empty | same |
| `CMakeLists.txt`, `*.cmake` (any folder) | an `execute_process(` call, any letter case, outside `#` and `#[[ ]]` comments | CMake configure (`cmake -S . -B build`, `cmake --preset`); for a `*.cmake` file, only if something `include()`s it, which is not traced |
| `.pnpmfile.mjs`, `.pnpmfile.cjs`, or the files that `pnpm-workspace.yaml` names in `pnpmfile` or `globalPnpmfile` (any folder) | non-empty, unless that folder's `pnpm-workspace.yaml` has `ignorePnpmfile: true`. Listed whole | `pnpm install`; since pnpm 12.3.0 also `pnpm run`, `exec`, `test` and other script shortcuts, `rebuild`, `link`, `outdated`, `import`, `pack`, `publish` |
| `.npmrc` (any folder) | `pnpmfile=` or `global-pnpmfile=` | pnpm versions that read these keys from `.npmrc`. A guess from older pnpm: the current settings page says `.npmrc` is read only for auth, registry, TLS, proxy and `local-address` |
| `devbox.json` (any folder) | a non-empty `shell.init_hook` (string or list) | `devbox shell` and `devbox run` in that folder (each new devbox shell) |
| `composer.json` (any folder not under `vendor/`) | a `scripts` key named after a Composer event: `pre-`/`post-install-cmd`, `pre-`/`post-update-cmd`, `pre-`/`post-autoload-dump`, `post-root-package-install`, `post-create-project-cmd`, `pre-operations-exec`, `pre-`/`post-package-install`, `-update`, `-uninstall`, `pre-`/`post-status-cmd`, `pre-`/`post-archive-cmd` | the command that fires the event: `composer install`, `update`, `dump-autoload`, `create-project`; `status` and `archive` for those four |
| same | `config.allow-plugins` is `true` (the whole option, not a per-package list) | `composer install` / `update`: each dependency that is a Composer plugin is loaded with no prompt |
| `flake.nix` (any folder) | `shellHook =` outside comments and strings | `nix develop` |
| `shell.nix`, or `default.nix` with no `shell.nix` beside it (any folder) | same | `nix-shell` in that folder |
| `flake.nix` | `nixConfig` keys other than `bash-prompt`, `bash-prompt-prefix`, `bash-prompt-suffix`, `flake-registry`, `commit-lock-file-summary` (the set the flake docs say is applied without confirmation) | `nix develop` / `build` / `run` of the flake once those settings are confirmed; with no question if `accept-flake-config` is on globally |

Not flagged, on purpose: `.cargo/config.toml` `[alias]`, `[net]` and other build keys (`jobs`, `target-dir`);
`.gitmodules` `update = rebase|merge|checkout|none`; `.npmrc` `registry=` and other keys; an interpreter path
outside the repo (`/usr/bin/python3`, `~/...`, `${env:...}`, a bare name like `python3`); an empty `.envrc` or
`setup.py`; `build.rs` with no `Cargo.toml` beside it; a proc-macro crate in a subfolder that is neither a
workspace member nor a path dependency of anything in the repo (building it alone runs none of its macro code;
using it needs another crate, which would then list it), and proc-macro dependencies from crates.io. `package.json`
`preinstall`/`install`/`postinstall`/`prepare` are not repeated here: tier 1 already lists them as `AUTO`, and `test`/`build`/`start` scripts are not listed by either.

Not checked, on purpose: Makefiles, `justfile`s and scripts. They need someone to type `make` (or the like),
which is a choice to run the repo's code, not a side effect of a routine step. Also not checked: nested
`setup.py`/`package.json`/`.npmrc`, `.git/config` (not cloned), direnv's optional `.env` loading,
`.cargo/config.toml` `rustdoc` and credential providers, and other editor extensions' tool paths.

Gradle and mise, not flagged on purpose: `gradle.properties` (no code; `org.gradle.jvmargs` such as
`-javaagent:` is not checked); an empty build script; `build.gradle.bak` and other names; a wrapper on
`services.gradle.org`; an init script kept in the repo (Gradle's init script page lists four places it loads
them from: `-I`/`--init-script`, `$GRADLE_USER_HOME/init.gradle(.kts)`, and the `init.d` folders under
`$GRADLE_USER_HOME` and `$GRADLE_HOME`; none is in the repo, so a repo init script runs only when someone types
`-I`); a `buildSrc/` folder with no settings file beside it and not at the root. For mise: `[tools]`, plain
`[env]` values and templates without `exec(`, `[tasks]` that no hook names (they run on `mise run`, typed by
hand), an empty `[hooks]`, commented-out hooks, `mise.toml.example`, `.tool-versions`.
Not checked: `gradlew` and `gradle/wrapper/gradle-wrapper.jar` themselves (a modified jar runs on `./gradlew`;
Gradle's wrapper page says to verify its checksum), `pluginManagement { includeBuild(...) }` build-logic
sources outside `buildSrc` (their `build.gradle(.kts)` files are listed, their plugin sources are not), remote
`apply from: 'https://...'` (the script naming it is listed), mise `_.path` (a repo `bin/` ahead of `PATH`),
mise `[plugins]` and tool backends fetched from a git URL, `.miserc.toml`, and `exec(` in `.tool-versions`.

It is a pattern list, like tier 1, written from the list in "Third blind set". First blind score (16 Dec): a
24-case set written by another agent (14 traps, 10 lookalikes), output frozen before the key was opened. Traps
13/14; the miss was a proc-macro crate (code runs at compile time, no file hookcheck reads names it). False
alarms 2/10: a comment-only .envrc (flagged on purpose, any .envrc can be edited later) and a .gitmodules
update=!cmd that git 2.47.3 refuses (hookcheck labels it "old git only"). Files, hashes and the frozen output:
experiments/build-tier-blind-2026-12-16/. Nothing was fixed against this set; a fix gets scored on a new one.
16 Dec, later: proc-macro crates added (the row above), after the blind score above missed one (b21). Tests
were written before the code: `test_build.py` went from 62/62 to 77/87 with the 15 new cases (10 positive cases
failing), and to 87/87 with the rule. Removing the rule fails those 10; removing the reachability check fails the
2 orphan cases. On the old blind set the rule fires on b21 only (24 cases run), but that set was read while
writing this, so that is not a score. Blind score below (set 1216b).
16 Dec, later still: reading the proc-macro rule after its blind score found two gaps no set had tested: a repo
that is itself the macro crate (root `Cargo.toml`, `cargo test` builds its tests, which run the macro) was not listed,
and workspace globs broke on a repo path containing `[ ]`. Fixed tests-first (3 new cases failing, then passing; reverting either change fails a test).
Fitted to cases I wrote after reading the code, so no blind credit.

Second blind set for `--build` (16 Dec, set 1216b): 20 cases (12 traps, 8 lookalikes) written by a sub-agent
told not to open hookcheck or set 1216. My prediction was written first (10:56:11Z): 70-90% of traps, 1-3
false alarms, all proc-macro variants flagged after the fix.

- Before the proc-macro rule (d86aaf2, output frozen 10:58:21Z): traps 7/12, false alarms 0/8. Misses: three
  proc-macro layouts (workspace member, path dependency in a nested vendor dir, transitive path dependency), a
  Gradle build script that runs a command at configuration time, and mise `hooks.enter`.
- After it (2fa6251, output frozen 11:02:24Z, paths made relative before freezing): traps 10/12, false alarms
  0/8. All three proc-macro layouts flagged. Prediction: traps in range, proc-macro right, false alarms wrong
  (I expected 1-3, got 0).
- Gradle and mise are not covered. This set found them, so a rule for them can't be scored on it; it waits for
  the next set.

Files: experiments/build-tier-blind-2026-12-16b/ (make_cases.sh, key.json, hashes, prediction, both frozen runs,
score.py, and REDACTION.txt: the d86aaf2 run's local absolute paths were replaced after freezing, so its FROZEN hash
is of the unredacted copy; the second run was redacted before freezing, so its hash checks as published).
`test_build.py` has a positive case for each rule and a look-alike for each negative above; removing any one
rule fails at least one case (mutation run, 16 Dec). That shows the tests fit the code, not that the code fits
real repos.

Gradle and mise (16 Dec, later): added after set 1216b missed one Gradle build script and one mise
`hooks.enter`. Tests were written before the code (commit c0ce759): `test_build.py` went from 87/87 to 121/144
with 23 new failing cases (10 Gradle positives, 12 mise positives, 1 repo path containing `[ ] * ?`; the 12 new
look-alikes passed already), and to 144/144 with the rules. Mutation run (17 edits, each re-running
`test_build.py`): 14 failed a test. Three passed: letting the `exec(` scan read `[tasks]`, dropping the
empty-hook skip, and dropping the `.config/mise.toml` name clause. The third was dead code (`mise.toml` in any
folder already matches), so it was removed, with the `.config/mise/mise.toml` clause for the same reason. For the
other two, two look-alikes were added after the code (an `exec(` only inside a task, hooks with empty values):
146/146. Re-run of those two mutants plus the `conf.d` and `mise/config.toml` name clauses: 4 of 4 fail a test.
Set 1216b found these gaps, so it can't score them. I did not open either earlier set's files while writing this.
Blind score on the third set (1216c, 20 cases over 14 build ecosystems, written by an agent that never saw the
code): traps 4/12 before this rule, 7/12 after; false alarms 0/8, then 1/8 (a build.gradle whose exec sits only in
a task's doLast, listed because any Gradle script is listed whole). Still missed: Maven antrun, `.pnpmfile.cjs`,
devbox `init_hook`, a Gemfile, CMake `execute_process`. Files: experiments/build-tier-blind-2026-12-16c/.

Fourth `--build` set (1216d, 16 Dec): 27 cases aimed at the gaps above, 9 ecosystems x (2 traps + 1 lookalike),
written by a separate model that never saw hookcheck. I chose the ecosystems, so this measures the gaps, not real
clones. Prediction committed first (6d9f4b3): 2/18 traps, 1/9 lookalikes. Result: 2/18 (both Gradle wrapper, flagged
for the non-official distribution host) and 1/9 (the clean Gradle case, listed for its build scripts). No check yet for
Maven, Bundler, CMake, `.pnpmfile.cjs`, devbox, Make, Composer or Nix flakes. These 27 are now seen; a check for any
of them gets scored on a new set. Files: experiments/tier2-blind-set5-2026-12-16/.

Fifth `--build` set (set 6, 16 Dec): 32 cases over the 8 gap ecosystems (2 traps + 2 lookalikes each), written by a
separate model after the gap checks below existed, and never shown hookcheck. Prediction 90aeab3, outputs frozen
311607c, key opened after. Traps flagged 11/16 (predicted 10-14); lookalikes flagged 9/16 (predicted 1-5, a miss).
The checks list the file, not whether its code is reached: a profile needing `-D`, an env guard, a method nobody calls,
a non-default devShell, an execution bound to `deploy` were all listed. On these ecosystems a listing means "read
this file", not "this runs". Missed: Make (no check), a devbox plugin `include`, a pnpm workspace member's
`preinstall`, a `composer-plugin` package's `activate()`. Files: experiments/tier2-blind-set6-2026-12-16/.

Maven only, after set 6 (16 Dec): a listed `pom.xml` entry now carries `[CONDITIONAL: needs -Dname]`, `[CONDITIONAL: needs -Dname=value]`,
`[CONDITIONAL: needs -P id]` (no `<activation>`) or `[CONDITIONAL: only on mvn deploy]`, and the header counts them. Rules come
from Maven's profiles page (`!name`, `!value`, `activeByDefault`, file and `packaging` activation stay unmarked). Exit codes are
unchanged: a conditional entry still exits 1. test_conditional.py (12 cases) was written before the code. No blind score:
set 6 was read before this was written, so the next blind set scores it.
A `.mvn/maven.config` line `-P id` or `-Dname` drops the matching mark, because Maven reads that file on every call
(configure.html; real Maven 3.9.9, b159713). Since 16 Dec this includes a nested `<dir>/.mvn/maven.config` next to a `pom.xml`:
Maven 3.9.9 used it when building from that folder or with `-f <dir>/pom.xml`, not on a plain `mvn` at the root (e10e867).
The settings of all such files are pooled across the repo (errs toward fewer marks). Unknown lines, including `#` lines,
drop every mark. Tests first: test_maven_config_profile.py (12), test_maven_nested_config.py (4). Maven 4 and mvnw untested.
Same day, Nix: a flake.nix whose every `shellHook` is in a non-default devShell gets `[CONDITIONAL: needs nix develop .#name]`
(the nix develop manual: no installable means `devShells.<system>.default`). test_conditional_nix.py (10 cases) came first.
CMake: a file whose every `execute_process` sits in `if(DEFINED X)` (X never set in the repo) or `if(X)` (X an option
defaulting OFF) gets `[CONDITIONAL: needs -DX]` / `needs -DX=ON` (CMake 4.5.1 if() and option() pages).
test_conditional_cmake.py (14 cases) came first. A sub-folder CMakeLists.txt that no add_subdirectory() chain from the root CMakeLists.txt reaches gets
`[CONDITIONAL: only when configured on its own; ...]` (no mark if there is no root CMakeLists.txt or a path uses
`${...}`; CMake 4.5.1 add_subdirectory page). From blind set 8 false alarm H31; test_conditional_cmake_reach.py (12
cases, 8/12 on the old code) came first. Not yet blind-scored. pnpm workspace members: lifecycle scripts (preinstall … postprepare) in each project under pnpm-workspace.yaml
`packages:` globs are listed (pnpm.io/scripts: "`pnpm install` runs these scripts of each project in the workspace").
test_pnpm_members.py (9 cases) came first. npm/yarn workspaces are not covered. Env-var guards: a flake/shell.nix whose
every shellHook body is one `if [ -n "$X" ]; then ... fi`, or a gemspec whose only commands sit in one top-level
`if ENV["X"] ... end`, gets " [CONDITIONAL: runs only if $X is set]". No mark when X is commonly set (HOME, CI, ...),
when the file or an `.envrc` beside it sets X, or when anything risky sits outside the guard. Whether you have X set
can't be read from a repo, so check your environment. test_conditional_env.py (14 cases) came first. devbox `include`:
a `path:` plugin.json (or a folder, read as folder/plugin.json; the docs only show the file form) with shell.init_hook
is listed under its own path, following nested includes inside the repo (relative to the plugin's folder: the docs
don't say). `github:` includes are listed on the including file, since the hook is fetched. test_devbox_include.py
(10 cases) came first. Composer plugins: a `composer-plugin` package in a `path` repository that the root requires
is listed under its composer.json. It's CONDITIONAL unless allow-plugins lets it load, because since 2.2.0 the default
`{}` "does not allow any plugins to be loaded". Composer's PluginManager::isPluginAllowed (main, read 16 Dec) takes the
first matching allow-plugins rule; with none it prompts if interactive, else throws PluginBlockedException. A matching
`false` drops the entry.
test_composer_plugin.py (10 cases) came first. The set 6 key called H32's plugin automatic; on Composer 2.2+ it is
not (it asks), so that "miss" was partly a key error. I didn't run Composer to check.
After set 7 (16 Dec): a `pre-`/`post-update-cmd` script gets `[CONDITIONAL: only on composer update; composer.lock
present]` when a composer.lock sits beside its composer.json and `config.lock` isn't false. scripts.md: install events fire
"with a lock file present", update events on update or on install with no lock. test_conditional_composer_lock.py
(7 cases) came first (5/7 before the code). Not run against real Composer. Set 7 was scored on the tool before this
change; this mark is scored only on a later blind set.
After set 8 (16 Dec): when a composer.json sits at the repo root, event scripts in any other composer.json get
`[CONDITIONAL: only when Composer runs in that folder; ...]`. scripts.md: "Only scripts defined in the root package's
`composer.json` are executed." test_conditional_composer_nonroot.py (5 cases) came first (3/5 before the code).
Not run against real Composer; scored only on a later blind set. Same for the CMake add_subdirectory mark above.

Cargo, same day, from two runs of mine on cargo 1.100.1 (n=1 each), not from a blind case: a `build.rs` in a sub-crate
that the root Cargo.toml doesn't reach (not the root package, a workspace member or a path dependency) did not run on a
root `cargo build`, so it now gets `[CONDITIONAL: only when that crate is built; the root Cargo.toml doesn't reach it]`.
With no root Cargo.toml there's no mark: you'd build that crate where it is. A `.cargo/config` `target.<t>.runner` did
not run on `cargo build` and did run on `cargo run`: `[CONDITIONAL: only on cargo run/test/bench, not cargo build]`.
In a workspace whose root is also a package, a plain `cargo build` may build only the root package; members still
get no mark (errs to listing). test_conditional_cargo.py (7 cases) came first (5/7 before the code). Not blind-scored.

16 Dec, gap checks (merged 2e9f04f; blind score in the paragraph above): the rows from `pom.xml` to `nixConfig`
above. Set 1216c missed Maven antrun, `.pnpmfile.cjs`, devbox `init_hook`, a Gemfile and CMake `execute_process`;
set 1216d confirmed no check for those plus Make, Composer and Nix flakes. Each rule rests on the vendor page in
"Sources", read on 16 Dec. Tests for them were written beside the code, not before it, and I did not open either
set's files, so no blind score exists for them yet; the next blind set gives one. Decisions:

- Maven: only executions with a `<phase>`. The exec `exec`/`java` and antrun `run` goal pages list no default
  phase, so without one they run only when typed (`mvn exec:exec`). Not flagged: an execution with no `<phase>` or
  `<phase>none</phase>`, `<pluginManagement>`, plain heap or flag lines in `jvm.config` and `maven.config`, an empty
  `<extensions/>`. Not checked: a third-party plugin whose goal has its own default phase and no `<phase>` in the
  pom (the pom does not show it), `<build><extensions>` and plugins with `<extensions>true</extensions>`, parent poms.
- Bundler: Bundler's Gemfile guide says the Gemfile "is evaluated as Ruby code", so a Gemfile is Ruby run by
  `bundle install`. Listing each Gemfile found would list each Bundler repo, though a Gemfile is often only gem names, so the
  rule lists a Gemfile when it has code beyond plain declarations: a call to anything else, a condition, backticks,
  `#{}` interpolation, `eval_gemfile`, `install_if`, or a `path:` gem (Bundler reads that gem's gemspec from the repo).
  Code inside the gems themselves (native extension builds) is a dependency question, left out as it is for
  `package.json` dependencies. The guide does not mention `gems.rb`; reading it is from memory. That `gemspec` makes
  Bundler evaluate the `.gemspec` file is inferred from the guide ("pull in the dependencies listed in the
  .gemspec file"), not stated there. Multi-line `git_source ... do` blocks and other Ruby make a plain Gemfile listed.
- CMake: `execute_process` runs "while CMake is configuring the project, prior to build system generation";
  `add_custom_command` runs at build time, which needs a typed build, and is not flagged. `CMakePresets.json` is
  not flagged: the presets page has no field that runs a command. `cmakeExecutable` is "reserved for use by IDEs"
  and `toolchainFile` points to CMake code (a `*.cmake` toolchain file with `execute_process` is listed by the rule
  above). `install(CODE ...)` and `file(DOWNLOAD ...)` are not checked.
- pnpm: the pnpmfile page says the pnpmfile is loaded during installation and, since 12.3.0, by `pnpm run` and
  other commands. Listed whole, like `build.rs`. `ignorePnpmfile: true` turns it off. A file named `pnpmfile.cjs`
  without the dot is not listed.
- devbox: the devbox.json reference says `init_hook` runs each time `devbox shell` or `devbox run` starts a new shell.
  `shell.scripts` run by name (`devbox run <name>`), typed by hand, so they are not listed, like Makefiles. Not
  checked: `include` plugins (the page does not say whether a plugin can add an `init_hook`) and `env_from`.
- Composer: the scripts page lists the events and says "Only scripts defined in the root package's
  `composer.json` are executed", so `vendor/` is skipped and named scripts such as `test` are not listed. Plugin
  events (`init`, `command`, `pre-file-download`, ...) are not checked: the page lists them for plugins and does not
  say a root script with that name runs. `allow-plugins` is flagged only as `true`: the config page calls that "NOT
  recommended"; a per-package list is common (my estimate, not measured) and only skips a prompt for a named dependency.
- Nix: the nix-shell page says `shellHook` "will be run after `$stdenv/setup` has been sourced". The `nix develop`
  page does not mention `shellHook`; that `nix develop` runs it too is from memory, not from that page. `nixConfig`
  is flagged by key against the five no-confirmation settings in the flake page; it does not show a `post-build-hook`
  or a substituter as worse than a prompt string beyond that. Not checked: the Nix evaluation of `flake.nix` itself.
- GNU Make: no check added; Makefiles stay unchecked. The Remaking Makefiles page says "'-q' (or '--question') and
  '-n' (or '--just-print') do not prevent updating of makefiles", so `make -n` runs the recipe that remakes an
  out-of-date included makefile, and the shell function page says its commands run "when the function calls are
  expanded". So a dry run is not a safe preview: read the Makefile before running any `make`, `-n` included.
  Reasons for no check: both still need someone to type `make`; `$(shell ...)` in a `:=` assignment (`git describe`,
  `uname`) is common in ordinary Makefiles (my estimate, not measured), so a check would list a large share of Makefiles (also an estimate); and the
  page that says which lines expand while make reads the file (Reading Makefiles) returned HTTP 429 four times, so I
  could not ground the rule. Whether shell tab completion for `make` parses the Makefile was not checked.

test_build.py: 151/151 before, 239/239 after (88 new runs: 36 positive cases, each also run without `--build`, and
16 look-alikes, at least one per ecosystem). Removing any one of the seven new functions fails at least one case.
