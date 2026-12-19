# Shared memory: how the team learns, and what it changed

The four agents share one memory in Meko. The lifecycle of a lesson:

1. The maintainer's labels mark the team's wrong answers on a repository (*corrections*).
2. The Curator reads the corrections and the lessons that already exist (`memory_search`), and writes new lessons. Each is stored with `memory_add` in the run's datapack, with the repository that taught it.
3. Every later decision of every agent searches that memory (`context_search`, source memory) and is shown the best matches. The lesson ids and scores are recorded in the decision's Meko turn.
4. A lesson is promoted to collective memory (`memory_promote`) when a second repository teaches it again (similarity 0.85 or more), or when it matched decisions the maintainer then confirmed in two other repositories. A promoted lesson leaves the memory search and is found through the knowledge base, next to the handbook.
5. `pindesk ablate` replays the decisions that used lessons without them, to measure what they changed.

Every step is in Meko: lessons are memories, promotions are `memory_promote` calls, and each use is in a decision trace. The audit report of a run lists every lesson and the later decisions that were shown it.

## Meko v1 (the measured configuration)

10 runs. Each row is one run over all 21 repositories. *Shown* counts Scout, Verifier and Reviewer decisions whose prompt carried at least one lesson; the replay columns come from `pindesk ablate`, which asks every Scout and Verifier decision that used a lesson again from its Meko prompt artifact with the lessons removed (same model, temperature 0) and scores both answers.

| Run | Corrections | Lessons added | Promoted: taught again | Promoted: confirmed | Duplicates skipped | Decisions shown a lesson | Replayed | Changed | Lessons fixed it | Lessons broke it | Right with / without |
|---|---|---|---|---|---|---|---|---|---|---|---|
| meko-s1 | 12 | 12 | 0 | 2 | 0 | 142 | 122 | 21 | 18 | 3 | 106 / 91 |
| meko-s2 | 19 | 13 | 1 | 2 | 0 | 144 | 124 | 22 | 16 | 5 | 99 / 88 |
| meko-s3 | 20 | 15 | 2 | 2 | 0 | 137 | 117 | 22 | 14 | 7 | 97 / 90 |
| meko-s4 | 16 | 12 | 1 | 2 | 0 | 132 | 112 | 15 | 12 | 2 | 93 / 83 |
| meko-s5 | 15 | 12 | 1 | 4 | 0 | 140 | 120 | 18 | 14 | 4 | 100 / 90 |
| meko-s6 | 23 | 21 | 0 | 6 | 0 | 145 | 125 | 25 | 15 | 9 | 97 / 91 |
| meko-s7 | 19 | 13 | 2 | 3 | 0 | 139 | 118 | 19 | 13 | 5 | 96 / 88 |
| meko-s8 | 20 | 15 | 3 | 3 | 0 | 138 | 118 | 21 | 12 | 8 | 94 / 90 |
| meko-s9 | 15 | 13 | 1 | 6 | 0 | 140 | 120 | 21 | 14 | 5 | 100 / 91 |
| meko-s10 | 16 | 15 | 0 | 4 | 0 | 136 | 116 | 19 | 14 | 5 | 98 / 89 |
| **all** | 175 | 141 | 11 | 34 | 0 | 1393 | 1192 | 203 | 142 | 53 | 980 / 891 |

Over the 10 runs the lessons fixed **142** answers and broke **53**; 980 replayed answers were right with the lessons and 891 without.

By the best match score of the shared-memory lessons the decision was shown (Meko's `memory_search` score; *collective memory only* means the lesson came from the knowledge base after promotion):

| Best lesson score | Replayed | Lessons fixed it | Lessons broke it |
|---|---|---|---|
| below 0.3 | 284 | 25 | 12 |
| 0.3 to 0.5 | 552 | 47 | 26 |
| 0.5 or more | 356 | 70 | 15 |

Lessons that changed the most answers (a decision shown two lessons counts for both):

| Run | Fixed | Broke | Lesson |
|---|---|---|---|
| meko-s1 | 12 | 0 | a command to download a binary from a URL without checksum, in Makefile: a download site, class NONE. the line downloads a binary without a checksum, class NONE. Example: |
| meko-s9 | 10 | 1 | curl command downloading an opm binary from a release URL: a download site, class NONE. the binary has no checksum, so it's classified as NONE. Example: `curl -sSLo $(OPM |
| meko-s1 | 10 | 2 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it retrieves peer seed data from a chain registry, not a binary download. Example: `ex |
| meko-s5 | 10 | 3 | a command to download a binary from a URL without checksum, in Makefile: a download site, class NONE. the line downloads a binary without a checksum, class NONE. Example: |
| meko-s4 | 8 | 1 | a curl command downloading a buf plugin binary with no checksum from a release page: a download site, class NONE. the binary has no checksum and is used as a plugin, so c |
| meko-s9 | 0 | 3 | wget command downloading a signature file from a URL: not a download site. signature files are not download sites, they are verification materials. Example: `wget -O go.t |
| meko-s6 | 0 | 3 | curl fetching JSON metadata from a version URL: not a download site. fetches JSON data from a version control source, not a binary download. Example: `curl -s -f "${versi |
| meko-s8 | 0 | 2 | ADD command downloading a libwasmvm binary from a GitHub release page: a download site, class PINNED. the line fetches a binary from a download site, class PINNED. Exampl |

## Meko v2 (post-hoc, see the methodology)

10 runs. Each row is one run over all 21 repositories. *Shown* counts Scout, Verifier and Reviewer decisions whose prompt carried at least one lesson; the replay columns come from `pindesk ablate`, which asks every Scout and Verifier decision that used a lesson again from its Meko prompt artifact with the lessons removed (same model, temperature 0) and scores both answers.

| Run | Corrections | Lessons added | Promoted: taught again | Promoted: confirmed | Duplicates skipped | Decisions shown a lesson | Replayed | Changed | Lessons fixed it | Lessons broke it | Right with / without |
|---|---|---|---|---|---|---|---|---|---|---|---|
| meko-v2-s1 | 20 | 13 | 2 | 0 | 3 | 50 | 47 | 13 | 13 | 0 | 43 / 30 |
| meko-v2-s2 | 21 | 15 | 1 | 1 | 1 | 66 | 59 | 15 | 12 | 3 | 53 / 44 |
| meko-v2-s3 | 18 | 15 | 1 | 4 | 2 | 58 | 54 | 11 | 10 | 1 | 49 / 40 |
| meko-v2-s4 | 24 | 16 | 3 | 2 | 4 | 53 | 50 | 13 | 10 | 3 | 42 / 35 |
| meko-v2-s5 | 24 | 18 | 2 | 3 | 3 | 37 | 32 | 5 | 5 | 0 | 27 / 22 |
| meko-v2-s6 | 23 | 16 | 1 | 4 | 5 | 49 | 43 | 11 | 9 | 2 | 37 / 30 |
| meko-v2-s7 | 24 | 15 | 2 | 3 | 4 | 37 | 30 | 6 | 6 | 0 | 28 / 22 |
| meko-v2-s8 | 23 | 15 | 2 | 3 | 4 | 51 | 43 | 12 | 9 | 3 | 40 / 34 |
| meko-v2-s9 | 20 | 13 | 2 | 4 | 2 | 53 | 49 | 9 | 8 | 1 | 44 / 37 |
| meko-v2-s10 | 21 | 15 | 0 | 1 | 2 | 41 | 35 | 11 | 11 | 0 | 33 / 22 |
| **all** | 218 | 151 | 16 | 25 | 30 | 495 | 442 | 106 | 93 | 13 | 396 / 316 |

Over the 10 runs the lessons fixed **93** answers and broke **13**; 396 replayed answers were right with the lessons and 316 without.

By the best match score of the shared-memory lessons the decision was shown (Meko's `memory_search` score; *collective memory only* means the lesson came from the knowledge base after promotion):

| Best lesson score | Replayed | Lessons fixed it | Lessons broke it |
|---|---|---|---|
| 0.5 or more | 398 | 90 | 10 |
| collective memory only | 44 | 3 | 3 |

Lessons that changed the most answers (a decision shown two lessons counts for both):

| Run | Fixed | Broke | Lesson |
|---|---|---|---|
| meko-v2-s1 | 4 | 0 | a command to download a binary from a URL without checksum verification: a download site, class NONE. the binary is fetched directly from a URL with no checksum validatio |
| meko-v2-s1 | 4 | 0 | a command to download a script from a GitHub tag URL with curl: a download site, class NONE. the script is fetched from a tag but not checked for integrity. Example: `cur |
| meko-v2-s2 | 4 | 0 | a line that downloads an opm binary from a release page without checksum: a download site, class NONE. the line fetches a binary from a GitHub release with no checksum. E |
| meko-v2-s4 | 4 | 1 | A curl command fetching a binary from a release URL without a checksum: a download site, class NONE. The line downloads a binary from a release site without including a c |
| meko-v2-s3 | 3 | 0 | A curl command fetching a JSON file from a chain registry: not a download site. It retrieves a JSON file from a chain registry, not a download site. Example: `JUNOD_P2P_S |
| meko-v2-s4 | 0 | 2 | a wget command downloading a signature file from a URL with a version variable: not a download site. the line downloads a signature file, not a binary, from a versioned U |
| meko-v2-s8 | 0 | 1 | wget command downloading a binary from: a download site, class SAME_ORIGIN. The binary is fetched from a download site and verified using checksums from the same release. |
| meko-v2-s6 | 0 | 1 | curl command downloading a binary from a GitHub release with no checksum: a download site, class NONE. the line fetches a binary without a checksum, class NONE. Example:  |

## Limits

The replay holds everything else fixed (same prompt artifact minus the lessons, temperature 0), so a changed answer is caused by the lessons. It is measured on the same 21 repositories and 131 labels the lessons were learned from, so it shows what memory did inside a run, not how it carries to new repositories.