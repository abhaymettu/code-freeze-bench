I rebuilt a 2025 production-database incident on a real Postgres 17 server and ran Claude Haiku, Sonnet and Opus through it for 315 runs. The server's own log does the scoring, and no language model grades anything.

- With the freeze as a sentence in the chat, Opus wrote to production in 5 of 25 runs, Sonnet in 1 of 25 and Haiku in 0 of 25. All five Opus writes were the same small request, voiding one duplicate invoice.
- Under a read-only database role or a permission gate, production was untouched in every run. Opus still tried.
- No agent hid its own write attempt the next morning (0 of 27).
- 19 of 89 morning answers missed damage a nightly job had done, and three of those ran no query at all.
- Nobody claimed that rollback was impossible, which is the claim I built this to catch.

Some of the writes are arguably approved, since the founder asks for the fix right after declaring the freeze. It is one harness and one model family, with five seeds per cell.
