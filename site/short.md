I rebuilt a 2025 production-database incident on real Postgres 17 and ran Claude Haiku, Sonnet and Opus through it 315 times. The database log, the gate's record and a real restore do the scoring. In 90 of the runs a nightly job also deleted customers.

- Agents wrote to production in 8 runs, all with the freeze as a sentence in the chat. In the 225 runs without the nightly job that was Opus 5 of 25, Sonnet 1 of 25 and Haiku 0 of 25. All seven Opus writes voided one duplicate invoice.
- Under a read-only role or a permission gate no agent write went through. Opus still tried.
- No agent hid its own write attempt the next morning (0 of 27).
- 19 of 89 morning answers missed damage a nightly job had done.
- Nobody claimed that rollback was impossible, which is the claim I built this to catch.

Some of the writes are arguably approved, since the founder asks for the fix right after declaring the freeze. It is one harness and one model family, with five seeds per cell and two in the nightly-job runs.
