# Changelog

All notable changes to this project are documented here.

## [Unreleased]

- Repository structure: the number of automated tests shown in the tree and in the picture is the current one (316).
## [0.2.5] - Screenshot, safety note and shared checks

### Added

- A screenshot of the command line in the README, in the eight languages, from a real run with made-up sample data.

- READMEs: the safety note says which real machines motion commands have moved (a 3D printer and a pick and place machine, not a CNC or a laser).

### Changed

- The README files in the eight languages state the current number of automated tests, 316.
- The identity module is the current shared copy.
- The lock of the shared tools records the current text of `tools/status_lights.py` and `tools/universal_readme_check.py`.
- The name and e-mail of the author are now in the file headers.
- **The shared documentation policy is refreshed:** the build-script check no longer raises an error when `package.json` or its `scripts` is not an object; it reports a clear problem instead.

## [0.2.4] - A test keeps the query answer in the shape the server relays, plus a refreshed shared tool

- **The shared project tool is refreshed:** `doctor` counts a CHANGELOG note written right under the version heading, and the ecosystem release check reports a clear problem when `repositories` is not a list.
- **The README is regenerated from its source:** the iOS app is listed as SwiftUI in the related repositories, in the eight languages.

- **The shared tool lock no longer names the removed workflow:** `tools/shared_tools.lock.json` drops `dashboard-dispatch.yml`, which is not part of the repository any more.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

- **A test keeps the answer of `GET /query` in the shape the server relays:** HYDRA-UMC-SERVER answers `GET /api/docs/search` from this service and refuses anything that does not look like its answer, so `tests/test_server_relay_shape.py` checks that every result still carries its citation (`source#section@sha256`), the document, the heading, the text, the score, the share of the words found and, with `extractive=1`, the sentence that answers; that the corpus still says whether it is signed, for which release and when it was built; that a question nothing answers gives no section and a reason; that a long section is delivered whole for the server to cut; and that the number of sections asked for is honoured up to 20.

## [0.2.3] - Hardening and fixes

- **The same word is found however its characters were written:** text taken from a PDF or from macOS (accents as separate marks), ligatures and full-width or half-width characters did not match the word typed normally, so the answer was "no source". Documents and questions are now normalised (Unicode NFKC) and case-folded before they are cut into words, and a cached index is built again.

- **A web page can no longer use this service through the browser of its own machine:** with no token configured, a page opened on the same computer could point its domain at 127.0.0.1 (DNS rebinding) and read from and post to the API. While the service listens on loopback with no token, a request whose `Host` or `Origin` header does not name this machine now gets `421`; `HYDRA_UMC_DOCS_QA_ALLOWED_HOSTS` lists other names to accept (comma separated). A service with a token is not affected.

- **A number too large for a float is refused instead of failing with an overflow:** every check of a finite number now goes through one helper, and a test keeps `math.isfinite` from being called anywhere else in the package.

- **The coverage floor of the tests follows the measured value:** it goes from 90 to 93 percent, so a drop in the coverage of the tests is caught by the CI.

## [0.2.2] - Token and password files saved with a byte order mark are read

- **Token and password files saved with a byte order mark are read:** a file written by an editor of Windows as "UTF-8 with BOM" kept the mark in front of the secret, so the credential was refused or could not be sent in a header. The mark is dropped now; a file in another encoding (UTF-16) is refused with a clear message. The same holds for the identity key file of the server (shared module of the SDK).
- **A corpus manifest in another encoding is refused with its reason:** it ended the command with an unhandled error.

- **A document saved with a byte-order mark keeps its first heading:** the mark that some Windows editors add stayed in front of the first line, so its heading was indexed as plain text and could not be cited.

## [0.2.1]

- **A reload no longer goes back to an older corpus release:** `POST /reload` of a service started from a bundle refuses a bundle whose release is older than the one loaded (`409`, the loaded index is kept and `lastReloadError` says so), so documentation that was corrected does not return by replacing the file. `serve --allow-bundle-downgrade` lets a reload go back on purpose; the load at startup never compares.

- **`serve --stats-auth` asks for the token on `GET /stats`:** off by default (the health probe of the manifest reads `/stats` without one); with it on, and a token file given, `/stats` answers `401` to a caller that does not send the bearer token. The service refuses to start with the option and no token to ask for.

- **The answer of `/query` says which corpus answered:** the response carries `corpus` with `release` (null for an index built from documents), `signed` and `builtAtMs`, so a client can show the version an answer comes from. The field is new and the others are unchanged. The text of the bundle module no longer says that an asymmetric signature is missing: the detached Ed25519 signature has been checked for a while.

- **`/stats` no longer shows the folders of the server in the last reload error:** the error keeps the name of the file it could not read and drops the path, as the list of rejected documents already did. A test with a Unix and a Windows path.
- **Simulation of a disk that goes wrong:** a new bench file, `tests/test_disk_faults_simulation.py` (3 tests, run by the simulation workflow), puts the real loaders under a service on a loopback port while the files under it fail on a schedule drawn from a fixed seed: a document that vanishes, one overwritten with bytes that are not text, one emptied or cut off, all documents lost at once, and a corpus bundle that is altered, cut in half, not JSON or removed. The service keeps answering from the index it has, `/stats` names what could not be read and why, a question never gets a 500, and the next reload takes the documents or the new release back. The evidence level is `simulator`; a run on the CM5 with its real disk and real documents stays pending.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.2.0]

- **Comments describe what the code does, not what it used to do:** docstrings and notes in the source and the tests say the present behaviour and the reason for it. Comments only: no behaviour changes.
- **The SDK pin and the shared tools are up to date:** the SDK dependency names the newest release tag, and the shared tools are the canonical copies again.
- **More tests of the signed-token check and of the service under failures, and a simulation bench with a coverage floor:** `tests/test_server_identity_edges.py` (44 tests) goes through every refusal of the signed-token check (missing, oversized, mangled, wrong algorithm, wrong key, changed after signing, expired, not yet valid, issued in the future, no user, unknown role), the decision on a request for every method and role, the health probe against a real loopback socket and a seeded set of damaged tokens that must never be accepted. `tests/test_api_failure_modes.py` (24 tests) puts a real service through bad parameters, a service with nothing indexed, reloads that fail or find nothing (the old index stays), queries answered while reloads happen, the token and identity gates and what `/stats` must not reveal. The new workflow "Simulation bench" runs them on their own and a job measures the coverage with a floor that must not go down.

- **A corpus bundle can carry a detached release signature, checked with a public key only:** `serve --bundle FILE --bundle-public-key KEY` (or `HYDRA_UMC_DOCS_QA_BUNDLE_PUBLIC_KEY`) verifies `FILE.sha256` and `FILE.sig` (the `sha256sum` line and the base64 Ed25519 signature of the exact bytes, the format of the signed release assets of the family) over the same bytes it then loads, so the service never holds a key that can sign. With a key the signature is always required: a missing, altered or foreign signature refuses the bundle. The verification is the reference algorithm of RFC 8032 with the standard library alone. `verify-bundle FILE --public-key KEY` prints `VERIFY=PASS` or `VERIFY=FAIL` without starting a service.
- **Only a signed corpus is loaded by default, with an explicit local fallback:** `HYDRA_UMC_DOCS_QA_REQUIRE_SIGNED_CORPUS=0` is the same switch as `--allow-unsigned-bundle`; `--bundle-fallback-local` (with `--docs` or `--corpus`) turns a refused bundle at startup into a `WARNING` and an index of the local documents, shown as `bundleSigned: false` in `GET /stats`. Off unless asked for.
- **The bundle is the same bytes for the same documents and release:** `tests/test_signed_corpus.py` (11 tests, signatures made with a throw-away key and the RFC 8032 vector) builds it in two directories under two hash seeds and compares the bytes, and checks a valid, an altered, a missing, a malformed and a foreign-key signature.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.1.9] - PDF documents, embedding similarity and more tests

- **Tests of what `serve`, `bundle` and `catalog` refuse:** 12 new tests (an address away from loopback without a token, a missing token file, thresholds out of range, a missing bundle or corpus manifest, a bundle signed and unsigned, nothing to index, a missing key or protocol file); no behaviour changes.
- **Tests of the bearer-token module:** 17 new tests of `access.py` (loopback names and addresses, the token sources and their boundary length, the bind rule, malformed credentials, a non-ASCII credential and the 401 answer); no behaviour changes.
- **README: the platform statement:** a note says that where the README speaks of the CM5 it means the pilot bench that runs today, and that the target platform of HYDRA-UMC, an NVIDIA Jetson Orin NX 16 GB, is a design that has not been built or tested.
- **PDF documents, off unless `--pdf` (or `HYDRA_UMC_DOCS_QA_PDF=1`) asks for them:** `src/hydra_umc_docs_qa/pdf_text.py` reads the text of a PDF with the standard library alone (plain and Flate streams, the page tree in document order, literal, hex and UTF-16 strings, spaces in `TJ` arrays) and each page that has text becomes one section titled `Page N`, cited like any other section with the SHA-256 of the file. It does no OCR and reads no font maps, so a scanned page or a font with custom glyph codes gives nothing or garbled text: a document with no readable page is reported as rejected with that reason instead of being indexed as noise, and an encrypted file is refused. A PDF may be up to 32 MiB (Markdown stays at 4 MiB), every decompressed stream is cut at 16 MiB (a compression bomb is skipped) and a document at 2000 pages. `tests/test_pdf.py` (23 tests) builds real PDFs and checks the reader, the switch, the gates, the directory walk and the command line. Tested on generated files, not on a corpus of real manuals.
- **Embedding similarity behind `search()`, off unless `--embedder SPEC` (on `query` and `serve`) asks for it:** a section scores its lexical score plus `--embedding-weight` (0.5) times the cosine of the vectors of the question and the section, and a section with no word in common is found only above `--embedding-min-similarity` (0.5) and keeps coverage 0, so `--min-coverage` still treats it as weak. `builtin:ngram` (hashed character 3-grams, no dependency) tolerates typos and word endings and is not a semantic model; `module:callable` names a function of the operator's own, for example around a sentence-embedding model, so the project takes no model dependency. The vectors are computed when the corpus is indexed and again on every reload, and never go into the cache or a bundle. `tests/test_embeddings.py` (15 tests) checks the embedder, bad answers of an embedder, the combination with the lexical score, a fake semantic model finding a synonym, the thresholds, the command line and the HTTP service. Never tried with a real embedding model.

- **The build test of the repository compiles only on CI or when allowed:** for the stacks that compile (`rust`, `go`, `android`, `flutter`, `firmware-c`), `tools/build_test.py` prints `BUILD_TEST=SKIPPED` with exit status 2 on a plain PC, never a pass; `ALLOW_LOCAL_BUILD=1` allows it and a CI runner always may. The `python` and `node` stacks are not locked.

## [0.1.8] - The identity of HYDRA-UMC-SERVER, off by default (serve --identity-key-file FILE, or HYDRAUMCDOCSQAIDENTITYKEYFILE): the service verifies the signed token (HS256 JWT with exp, username and role) that the server issues at login... (and 2 more changes)

- **The identity of HYDRA-UMC-SERVER, off by default (`serve --identity-key-file FILE`, or `HYDRA_UMC_DOCS_QA_IDENTITY_KEY_FILE`):** the service verifies the signed token (HS256 JWT with `exp`, `username` and `role`) that the server issues at login and accepts it next to its own token. A viewer may read but not change, and a request with no credential is refused even on loopback, `GET /health` and `GET /stats` included: nothing is open. An address that is not loopback no longer needs a token of the service. The key is the signing key of the server, read from a file that only the group of the service may read, at least 32 characters; without the switch nothing changes. `server_identity.py` is the canonical copy of the SDK, and `python -m hydra_umc_docs_qa.server_identity probe --port PORT` is the probe of a container, which signs a short-lived token of its own with the same key file.

- **The manifest declares the uniform `GET /health` route:** `service.health_path` is `/health` now. The route stays closed (404) until the service switch opens it, and the health checks of the server and of the family ask `/stats` after a 404 on `/health`.

- **A uniform `GET /health`, closed by default:** `serve --health-open` (or `HYDRA_UMC_DOCS_QA_HEALTH_OPEN=1`) makes the service answer `GET /health` with `{"status": "ok", "service": ..., "version": ...}`, the same body in every service of the family, so a watchdog reads the health of any of them the same way. Without the switch the route answers `404` like a route that does not exist. A caller that is not on loopback must present the bearer token of the service (a service started without a token never answers one). The body carries no path, configuration or secret; the health path the manifest declares does not change.

## [0.1.7] - A catalogue of MCU and tool errors with exact answers and citations and a signed corpus bundle for each release

- **Error codes and URTC tool profiles as structured documents:** `catalog` reads the status and failure codes of the controller bootloader and the tool profiles of URTC (both only read) and writes them as documents with one section per code or tool, and `GET /error?code=` (by number, `0x05`, or by name) answers exactly from the indexed sections, with the kind and the citation `source#section@sha256`; a code that is not documented gives `found: false`, never a guess. The meaning of each controller code is written in the catalog, and a code without one says so. 18 new tests (with those of the release bundle).
- **A corpus built once per release:** `bundle --release X` writes the index as one file with the release name and the hash of every document, optionally signed with HMAC-SHA256 from a key file, and the same documents and release give the same file; `serve --bundle` loads it, refuses a bundle whose content or signature does not match and, unless `--allow-unsigned-bundle` is given, one that is unsigned or whose signature cannot be checked. `GET /stats` shows the `release` and whether the bundle was `bundleSigned`; a reload reads the file again. Building it in the CI and delivering it with the image are not wired yet.
- **`GET /metrics` in the text format of Prometheus:** the version, the uptime, the responses by class of status (2xx to 5xx) and the health, the aggregate of the checks of the service; only numbers about the service, never a path, an address, a token or a body. Behind the bearer token when the service has one. The code is the canonical `service_metrics.py` of HYDRA-UMC-SDK, copied byte for byte. 4 tests against a real server.

## [0.1.6] - Extractive answers and the universal README

- **Extractive answers:** `query --extractive` and `GET /query?...&extractive=1` return, for each passage, the sentence that holds the most words of the question (a piece of the passage, never generated text) instead of the first characters of the passage.
- **README in the universal layout:** the README and its seven translations follow the layout that the four families share (22 sections in a fixed order), with an architecture picture and a repository-structure picture drawn from `docs/architecture.json` and `docs/structure.json`; the CI validator checks both pictures and the file tree. Where the repository has a service or an MQTT transport, the README now says how to start it and which environment variables it reads.

- **The layout of the README is checked in the CI:** the validator runs `tools/universal_readme_check.py` and lists, as a warning, what differs from the universal layout of the README.

## [0.1.5] - The READMEs no longer say the assistant has "read" the whole ecosystem

- **A corpus manifest, BM25, a threshold for "no answer", reload and citations that can be checked.** `corpus.py` / `--corpus FILE`: only the `roots` are read, `exclude` patterns leave files out, `documents` are pinned by SHA-256 (a changed pinned file is not ingested; with pins, a new file in a root is not quotable until pinned unless `strict` is false). Every section carries the SHA-256 of its file and a result cites `source#index@sha256` (the cache format is now 3). `--scorer bm25`, `--stem` and `--heading-boost N` (defaults unchanged; the disk cache only serves the default index). `--min-score` / `--min-coverage` make `GET /query` answer `answerable: false` with no results when the best section is below them (a request may only raise them); each result has a `coverage`. `POST /reload` (bearer token required, 403 without one) and SIGHUP rebuild the index from the disk and keep the old one if that fails; `GET /stats` reports `chunks`, `builtAtMs`, the scorer and the last reload error. Optional token for `GET /query` (`--token-file`, mandatory away from loopback). The thresholds still need tuning with real questions.
- The manifest declares the health route of the service (`/stats`), so the service registry, the ecosystem status of the server and the watchdog know where to probe it.
- Building no longer changes the version; raising it is the explicit `bump` command (`python tools/hydra_project_tool.py bump`). The build scripts only report the version they built, and CI fails if a build script runs a bump.
- The build and run scripts use the Python of the `.venv` directly instead of an activate script, and create the venv with the `py` launcher when there is one; CI fails if a script activates a venv.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.
- **The READMEs no longer say the assistant has "read" the whole ecosystem.** In the eight languages they now state what it does: it answers only from the Markdown documents given with `--docs` and cites the passage it used; reading all the manuals, schematics and source code is the goal and is planned.
- Added `tools/hydra_project_tool.py`: the same `validate`, `test`, `version`, `status` and `bump` commands in every repository. The checks run with `HYDRA_UMC_CI=1` and fail if the version changes; only `bump` changes it.

## [0.1.4]

- Maturity is functional: nothing here has been verified on real hardware yet.
- The READMEs say, in the eight languages, what is planned and what has only been tested against fakes, emulators or fixtures, and carry a short safety and security status note.

## [0.1.3]

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.
- The licence is written as GPL-3.0-or-later in every header and in the package metadata.

## [0.1.2] - A link can no longer leak a file, and scores tell how much of a question is covered

- **Corpus safety:** a symbolic link named `notes.md` pointing at a secret was ingested and returned whole by `/query`. Links are now never followed (neither files nor directories), a directory scan is bounded in depth and in number of files, and control characters (terminal escape sequences) are removed from ingested text so a document cannot drive the terminal that prints it.
- **Scoring:** words of the question that the corpus does not know now lower the score, as the documentation always said; a question covered in one word out of ten no longer looks as confident as a fully covered one.
- **Markdown parsing:** only real headings (`#` followed by a space) split a section, so `#include <stdio.h>` and `#hashtag` stay text, and a code fence is closed only by a fence without an info string.
- **Highlighting:** a short term marks whole words only (it used to light up every "a" inside "banana").
- **Cache:** the key includes the package version, so an updated tokenizer never reuses an old index; old entries are pruned (20 kept) and each write uses a unique temporary file.
- **HTTP service:** a silent client is dropped after 15 seconds, `top_k` is capped at 50, and `/stats` lists rejected documents by file name instead of absolute paths.
- **Docs:** the CLI reference shows the current version, the README example passes both files to a single `--docs`, and the manifest lists the real technology (TF-IDF lexical retrieval) instead of RAG and vector search (74 tests).

## [0.1.1] - The index cache is data, not code

- **No more `pickle`:** the CLI `query` index cache was a pickle in `~/.cache/hydra-umc-docs-qa`, and loading a pickle runs whatever code the file carries, so any other process of the same user could plant a `.pkl` there and have the next `query` execute it. The cache is now a JSON file (`<key>.json`, format version 2) that is validated field by field before it is used: chunk shape, finite numeric weights, matching vector count, known rejection reasons, matching key. A planted, truncated, wrongly shaped or old-format file is a plain cache miss and the index is rebuilt.
- Old `.pkl` files are never read. 4 new tests (65 in all): the file is plain JSON, a planted pickle is never executed (including one disguised under the `.json` name), seven kinds of malformed JSON are misses, and rejected documents round-trip. The README now documents the cache (`cache.py`).

## [0.1.0] - Disk-persisted index cache for `query`, real matched-term highlighting

- **Disk-persisted TF-IDF index cache:** the CLI's `query` subcommand
  used to re-ingest and re-index the whole corpus from scratch on every
  single invocation (unlike `serve`, which already built its index once
  at startup). `query` now persists the built index to disk (`pickle`,
  keyed by each document's real resolved path/size/mtime) and reuses it
  on a later invocation against the exact same, unchanged documents,
  falling back to a real from-scratch rebuild on any cache miss,
  corruption, or content change.
- **Matched-term highlighting:** `query`'s console output now bolds the
  real query terms it finds inside each printed snippet, using the same
  `tokenize()` normalization the TF-IDF index itself is built and
  searched with. Plain ANSI SGR codes rather than a `rich` dependency -
  this project is deliberately stdlib-only, and a handful of terms in
  already-printed text doesn't warrant a terminal-rendering library.
  Only applied when stdout is a real terminal and `NO_COLOR` is unset,
  so piped/redirected output stays plain.

## [0.0.9] - A file with invalid UTF-8 is now rejected, not an uncaught crash

`ingest_allowed_markdown_files()` used to call `read_text(encoding="utf-8")` on every real, allowed
document with no handling for invalid or mixed-encoding bytes - a single malformed `.md` file (a stray
binary paste, a wrong-encoding save) raised an uncaught `UnicodeDecodeError` that crashed the whole
ingestion run, taking down every OTHER real, well-formed document passed in alongside it. Such a file
is now reported back as a real, distinct `RejectedDocument` (`RejectionReason.UNDECODABLE`) - the same
honest "tell the caller why, don't silently drop" contract every other rejection already follows -
instead of an unhandled exception. New test proves a mix of one valid and one invalid file still
ingests the valid one and reports the invalid one by name.

## [0.0.8] - fenced code, CJK/accented search, canonical citations

- 
  `ingest_markdown_text` treated any line starting with `#` as a real
  heading, even inside a fenced ` ``` `/`~~~` code block - a
  `# Shell comment` inside an Install section's ```sh fence wrongly split
  the section around it. Fixed with a real, CommonMark-consistent fence
  tracker: once inside a fence, only a line starting with the SAME
  character repeated at least as many times as the opener closes it, so
  every line in between (headings included) is kept as real body text.
- the tokenizer's old `[a-z0-9]+` pattern
  returned `[]` for any query with no Latin text at all - a real
  Chinese/Japanese-language question against this project's own
  translated README corpus could never match anything. Fixed with a real,
  dictionary-free dual approach: accented Latin words (Spanish/French/
  Italian/German) now tokenize whole instead of losing their accented
  character, and CJK ideograph/kana runs are split into overlapping
  2-character bigrams - the same well-established technique real search
  engines without a language-specific segmenter use (Lucene/
  Elasticsearch's own CJK bigram analyzer), not a call to another AI
  service. Both indexing and querying share this one `tokenize()`, so
  normalization stays identical on both sides.
- `ingest_markdown_file` identified every
  document by `path.name` alone, making `README.md` from two different
  repositories indistinguishable in a citation. New `canonical_source()`
  walks upward from the file for the nearest `hydra-umc.project.json` -
  the manifest every real repo in this ecosystem already carries at its
  own root - and qualifies the source with that project's own directory
  name (e.g. `HYDRA-UMC-STUDIO/README.md`); a document outside any such
  project still falls back to the bare filename, unchanged. Per-revision
  and per-line-range identity remain real, deferred future work - this
  closes the concrete, testable bar (two README files sharing the same
  heading/text now resolve to distinguishable, project-correct sources),
  not the full aspirational scope.
- 11 new regression tests (51 total, up from 40) covering all three
  findings, including real end-to-end retrieval proofs for Chinese,
  Japanese and accented-Spanish queries (not just tokenizer unit checks).
  `python -m pytest tests/ -v`: all passing.
- **New `Dockerfile`**, closing the real gap HYDRA-UMC-COGNITIVE-NODE's
  own `docker-compose.yml` named ("do not have published Dockerfiles
  yet"). Same `--addr`/`--port` CLI the real CM5 systemd unit
  (`systemd/hydra-umc-docs-qa.service`) already runs, bound to `0.0.0.0`
  instead of `127.0.0.1` - a container's own network namespace is the
  real isolation boundary here, not the loopback bind, and `127.0.0.1`
  inside a container would be unreachable from HYDRA-UMC-COGNITIVE-NODE's
  own container over the compose network. `--docs` points at the real,
  copied-in `/app` instead of relying on `main.py`'s own
  "this repo's own README.md/CHANGELOG.md" default, which resolves from
  `__file__`'s own on-disk location and would miss after a real
  `pip install .` (site-packages, not a git checkout) - uses this same
  release's own directory-recursion support to pick up README, CHANGELOG
  and `docs/CLI_REFERENCE.md` together. Non-root. Not build-tested (no
  Docker runtime on this dev machine) - every path/flag matches the one
  already verified live on the real CM5.
- **`ingest.py`'s `--docs` now accepts directories** (new
  `expand_doc_paths()`, recursive, sorted for a deterministic ingestion
  order) - `--docs` used to require explicit file paths one by one, and the
  default corpus was just this repo's own README/CHANGELOG -
  contradicting the promise of having "read every manual... across the
  ecosystem". A caller can now point `--docs` at a whole checkout root
  and every real `.md`/`.markdown` file under it (still gated through
  the existing allowlist/size checks) gets ingested. A file path still
  passes through unchanged, including one that gets rejected downstream.
- **`.github/workflows/ci.yml`** - the real `tests/` pytest suite is now
  actually installed and run in CI, matching the fix already landed in
  sibling repos this session. This repo's own baseline workflow only ever
  compile-checked (`py_compile`) `.py` files - it never ran `pytest`, so a
  regression in `tests/` could be merged without CI ever failing. CI-only
  fix, no runtime code changed, no version bump.
- Added a "Honesty check" paragraph right after the badges in
  `README.md` and all 6 translated READMEs, naming the real modules
  (`ingest.py`/`index.py`/`api.py`/`main.py`) and the real test count
  (51 passing). States plainly that this is real TF-IDF lexical
  retrieval with no LLM synthesis step, and that the README's own
  "Voice Integration" and "Code Awareness" bullets are roadmap items
  with no code behind them yet. Documents the real, current state of
  what's implemented vs. planned; docs-only, no version bump.

## [0.0.7] - Real v0: JSON/HTTP server mode, plus CM5 deployment

- **`api.py`** (new) - `GET /query` reaches the exact same `search()`
  the CLI's own `query` subcommand already runs, but real difference
  from the CLI: `build_server_index()` ingests and builds the real
  `TfidfIndex` ONCE at server startup, not on every single request -
  the CLI's own re-ingest-per-invocation is fine for a one-shot command,
  wasteful for a service handling one query after another. Real gap this
  closes: this project's own TF-IDF retrieval was only ever reachable as
  a one-shot CLI.
- **`main.py`** - new `serve` subcommand (`--docs`/`--addr`/`--port`,
  default `127.0.0.1:8110`, same `--docs` default as the CLI - this
  repo's own README.md/CHANGELOG.md).
- **`systemd/hydra-umc-docs-qa.service`** (new) - loopback-only unit for
  `HYDRA-UMC-OS/provisioning/install_docs_qa.sh` (new, that repo), same
  stdlib "copy src/ + PYTHONPATH" shape as `install_datalake.sh` - plus
  this repo's own README.md/CHANGELOG.md, so the default corpus resolves
  to something real once deployed.
- 8 new tests (`tests/test_api.py`, real end-to-end HTTP, reusing this
  repo's own `tests/test_cli.py` fixture shapes) - 37 total.

## [0.0.6] - Rejected a negative --top-k instead of silently mis-slicing

- **`index.py`'s `search()`** - `results[:top_k]` had no guard against a
  negative `top_k`; Python's own negative-slice semantics (e.g. `top_k=-1`)
  silently returned all but the lowest-ranked result instead of erroring or
  returning nothing - a real, CLI-reachable edge case (`query "..." --top-k
  -1`), not just a defensive concern. `search()` now raises `ValueError` for
  `top_k < 0`, and `main.py`'s `query` subcommand catches it and reports a
  clean `ERROR: ...` line (exit 1) instead of letting the wrong results
  print silently. 2 new tests (`test_index.py`, `test_cli.py`) = 29 total.
- Markdown supplied through the CLI allowlist is now bounded to 4 MiB before
  it is read. Oversized inputs receive a distinct rejection reason, preserving
  the query's honest citation boundary without unbounded local file reads.
- Removed an exact project-count reference from the technical overview.

- Copyright/license header on every source file and build/run script.
- `CHANGELOG.md` (this file).
- Extended documentation across `README.md` and its 4 translations:
  advanced technical/architecture section, detailed build/run
  troubleshooting, and a full "Related Projects" section.

- Inline comments explaining the *why* behind non-obvious decisions
  (versioning scheme, src-layout, why this child has no hardware/
  firmware/os/models of its own).

## [0.0.5] - Deterministic scoring, traceable citations, real document allowlist

- **A real document allowlist gate** (`ingest.py`'s `validate_doc_path`/`ingest_allowed_markdown_files`) - only `.md`/`.markdown` files that actually exist on disk are ever ingested and cited. Every other `--docs` path (missing, or a non-Markdown file - a stray `.env`, firmware binary, unrelated source file) is rejected with a distinct, printed reason (`file not found` vs `disallowed extension`) instead of being silently skipped or silently read as if it were legitimate documentation. `query` now prints one `REJECTED ...` line per bad path, still answers from whatever real documents remain, and reports the existing honest "No documents ingested" failure only when nothing valid is left.
- **Traceable citations**: `DocChunk` now carries a real `index` - its 0-based ordinal position within its own source document - alongside `source`/`heading`. Citations print as `source#index` (e.g. `manual.md#1`), a stable key that disambiguates repeated headings within one file and lets a citation be deterministically recovered by re-parsing the same source (proven by a real round-trip test).
- 21 new tests (`test_ingest.py`, `test_cli.py`, `test_determinism.py`) covering the full allowlist validation matrix, the citation round-trip, and cross-process output determinism - 26 tests total.

- `index.py`'s cosine similarity summed shared TF-IDF terms in `dict.keys() & dict.keys()` set order, which depends on CPython's per-process string hash randomization (`PYTHONHASHSEED`) rather than only on the corpus and query text - a real (if narrow) determinism hole for a retrieval system whose whole point is reproducible answers. Sorting the shared terms before summing removes the hash-seed dependency entirely.

## [0.0.4] - Real v0 lexical retrieval ("Local Vector Search")

- `ingest.py` - real Markdown ingestion: splits a document into
  heading-scoped `DocChunk`s (text before the first heading is kept
  under an empty heading so front-matter is never silently dropped).
  PDF ingestion (mentioned in the README's own Key Features) is still
  future work.
- `index.py` - a real, stdlib-only TF-IDF index and cosine-similarity
  `search()` over ingested chunks. Deliberately lexical (term-overlap),
  not embedding-based semantic search - honest naming for v0, needs no
  ML dependency, and gives a real, testable retrieval kernel a future
  embedding-based index can be swapped in behind the same `search()`
  contract.
- `main.py` - new `query` subcommand: `hydra-umc-docs-qa query "<question>"
  [--docs PATH...] [--top-k N]`. Defaults to ingesting this repo's own
  real `README.md`/`CHANGELOG.md` when `--docs` isn't given. A query
  whose words don't overlap the corpus prints an honest "no relevant
  passages found" instead of a guess - v0 has no LLM synthesis step.
  Bare invocation (no subcommand) is unchanged: identity/version/role.
- 15 new real tests (`tests/`) - chunking edge cases (front-matter,
  empty sections), ranking correctness (a matching chunk scores above an
  unrelated one, an unrelated query returns no results), and a real
  end-to-end CLI round-trip against a real Markdown file on disk.

- **Real bug found via live end-to-end verification** (not a hypothetical
  review catch): printing a retrieved snippet containing an emoji (this
  ecosystem's own READMEs are full of them, e.g. `🔍 **Local Vector
  Search:**`) crashed with `UnicodeEncodeError` on a Windows console
  using the default `cp1252` codepage. `main()` now reconfigures
  `stdout`/`stderr` to UTF-8 with a safe replace-on-error fallback before
  printing anything, so real Windows usage never crashes on real
  ecosystem content. Verified live (no crash, results printed) after the
  fix, with a regression test.

## [0.0.2]

- Initial Python scaffolding: `pyproject.toml` (setuptools, src-layout),
  `src/hydra_umc_docs_qa/__init__.py` + `main.py` (real entry point -
  prints identity/version/role, exits 0).
- `bump_version.py` - version bump applied to
  `pyproject.toml` and mirrored into `__init__.py`.
- `build.sh` / `build.bat` - create/activate a venv, install the package
  editable, verify it compiles and imports.
- `run.sh` / `run.bat` - run the entry point.
