# BYES 2026 | Context & project handoff

**Snapshot: 11 December 2026 (PKT)**  
**Audience:** organizer, new ChatGPT workspace, and Codex coding agent.  
**Status:** planned development passes 1–10 implemented; final frontend deployed. Operational sign-off is incomplete.

## 1. Summit context and brand

BYES is the Balochistan Youth Entrepreneurship Summit, a student-organized, practical business summit in Quetta. The core promise is learning entrepreneurship by doing, not by attending theory-only lectures. Teams make decisions, execute tasks and pitch or present their work. The three competition modules are Investomania (investment portfolio decisions), Marketing Madness (marketing), and CartCraft (e-commerce / online store). These descriptions are broad; approved rules, judging rubrics, detailed schedules, prizes and study materials still require organizer input. Best ideas may be considered for support; do not promise funding or sponsorship unless explicitly confirmed.

| Current event rule | Value |
|---|---|
| Event dates | 22–23 December 2026 |
| Venue | Not confirmed in the website configuration |
| Capacity | 200 participants |
| Team size | 3–5, including one leader; no solo registration |
| Eligibility | Age 25 or younger on submission date; mixed institutions and private candidates welcome |
| Early-bird fee | PKR 2,500/person through 13 December, inclusive PKT |
| Regular fee | PKR 3,000/person from 14 December |
| Final registration day | 18 December, inclusive PKT |
| Payment | One combined team bank transfer after eligibility approval; submission locks pricing |
| Reservations | On completed submission; waitlist disabled; no automatic payment deadline |
| Refunds / roster | Exceptional refunds only; confirmed team roster locked |

**Older plans are not authoritative.** Earlier discussions used 19–20 December, BUTEMS Takatu Campus, 250/298 places, age 19, 15 December early-bird and 17 December registration deadlines. Do not reintroduce these. The approved current configuration and live registration_info RPC take precedence; venue remains unconfirmed for publication. Exact cutoff instants are 14 and 19 December at 00:00 PKT (13 and 18 December at 19:00 UTC).

### Partnerships, communications and creative direction

- Public partners: Balochistan Board of Investment and Trade (BBoIT) and Chief Minister's Office, Balochistan. Organizer-confirmed collaboration with Digital Balochistan Expo 2026. Expo website: https://www.digitalbalochistanexpo2026.com/?lang=en
- The final homepage has an editorial portrait of Chief Minister Mir Sarfaraz Bugti beside Expo copy. Use respectful, fact-based recognition; do not invent personal endorsements, attendance, financial commitments or quotations.
- Instagram: @balochistanyes. Use the BYES Midnight Copper palette (navy, cream, copper and red), a red origami tie, crisp architectural lines and clean editorial typography. Avoid generic AI-looking art, heavy effects, crowded layouts or copying another page's design verbatim.
- Previous Instagram grid format: one 3240 × 1440 canvas split into three 1080 × 1440 posts; reel cover may need a 1080 × 1920 crop. Keep key text in the visible crop. Earlier fee/date copy must be updated to current values before posting.
- Sponsorship work can offer supporting/automotive partner positioning, brand visibility, youth engagement and entrepreneurship relevance. Toyota was explored; no confirmed Toyota deal or vehicle exhibition. Confirm sponsor benefits and commitments before publishing.

---

## 2. Technical ownership and production snapshot

| Resource | Identifier / location |
|---|---|
| Canonical website | https://www.balochistanyes.site/ |
| GitHub | https://github.com/WockoPayaz/BYES |
| Production branch | main |
| Verified main / live commit | bbb0368e9a2ddc2cb2ea73f12f4583db4085f725 |
| Vercel project | byes-website-2.5 |
| Vercel project ID | prj_iMJLFLaIXMZyWHDENNBWIQF1Ik7X |
| Vercel team slug | bmuncommiitteerooms |
| Live deployment ID | dpl_dcbRKg6bHfEuvZRUjjUViQkqyz21 (READY) |
| Supabase production | byes-2026-prod / rhmekfoitvdvsceffano |
| Supabase development | byes-2026-dev / vtzhmwkhysgnrkhfbsug |
| Domain registrar | Hostinger |
| Local checkout | D:\BYES historically; Codex worktrees may differ |

Stack: React, TypeScript, Vite, Tailwind/CSS, Motion, locally hosted assets; Supabase Postgres, Auth, Storage and Edge Functions; GitHub and Vercel deployment. Google-only OAuth with PKCE, verified leader email, exact canonical callback, server-side staff roles and TOTP MFA. Frontend uses only publishable Supabase keys. Separate dev and production projects. Keep Vercel Hobby/free-tier infrastructure; organizer must confirm hosting eligibility. Never assume workspace connectors or local filesystem access carry over from the original account.

**Verified snapshot, not a forecast:** main and canonical production deployment matched on 11 December. Registration open; 45 applications (38 drafts), 51 named non-cancelled participants, 139 planned non-cancelled places, 0 confirmed participants, 0 attendance records, 0 resources and 0 itinerary sessions. Role assignments: 4 Super Admin, 5 Registration Officer, 4 Finance Officer, 2 Academics Manager, 1 Check-in Officer (assignment counts, not necessarily unique people). External email disabled. Refresh these aggregate values before reporting them in a new session; do not share applicant identities or private files.

### Key routes and data distinctions

| Route | Purpose |
|---|---|
| / | Public homepage, about, Expo, competitions, registration progress |
| /registration/ | Public requirements, pricing, FAQs and guide |
| /login/ and /auth/callback/ | Google authentication |
| /portal/ | Team leader's application, status, payments, notifications, PDF |
| /admin/ | MFA-gated role-specific dashboards |
| /#study and /#itinerary | Published academics and programme |

Public progress uses `registeredSeats`, not `plannedSeats`. The admin Participants total counts saved nonblank names across statuses; the public number excludes cancelled applications. One named member plus two empty slots = one named participant, three intended places. Reservations and confirmed counts remain separate. These names do not establish payment confirmation or actual attendance. Do not inflate the counter or change fee calculations to use named count.

---

## 3. Core workflows and permissions

**Registration lifecycle.** Leader signs in with Google, creates a 3–5-person team, fills member details and uploads a private identity image (CNIC, B-form or passport). Four wizard stages: Team, Participants, Documents, Review. Debounced server autosave, revision checks, exact step resume and file replacement/retry are implemented. Saved fields and committed documents survive refresh; unsaved selected images must be selected again. Completed submission reserves seats and fixes the fee. Eligibility approval unlocks bank instructions. One combined transfer, receipt, transaction reference, amount, date and method are submitted; finance independently verifies the actual credit. Confirmed teams receive a branded A4 admission PDF with opaque QR. Portal notices are durable; external transactional email is intentionally disabled.

### Staff responsibilities

| Role | Normal workflow and boundaries |
|---|---|
| Super Admin | Staff roles, edition settings, bank details, announcements, operational stats and audited synthetic-test purge. Must hold explicit check_in_officer role to use check-in. |
| Registration Officer | View all applications including drafts, roster and identity previews; claim outreach; verify named participants, record multiple corrections and Send all corrections; approve eligible complete team. Can reject an unfinished draft with saved named evidence and required reason. |
| Finance Officer | Read full roster and identity evidence across stages; claim outreach; review receipts and verify actual bank credit, amount and reference. Cannot make eligibility decisions. Registration officers cannot make finance decisions. |
| Academics Manager | Save drafts, manage competition guides/rules/HTTPS links or PDFs (5 MiB), publish/unpublish and edit itinerary sessions (PKT). Editing published items returns them to draft. |
| Check-in Officer | Explicit MFA role; scan QR, manually enter registration ID or search by team/participant; check verified payment; record individual arrival and ID collection separately; export audited attendance/card CSVs. |

Team claiming coordinates communication only; it is not a grant of eligibility or finance write permission. One owner, with release/reassignment rules and My claimed teams. Staff must not review their own applications. Stale decisions require reloading. Multiple named corrections are recorded before sending together; additional corrections can be sent to an already-returned application. A draft rejection closes the whole team, locks editing/submission, preserves the record and gives the leader a named reason; incomplete fields alone are not grounds for rejection.

**Check-in test:** assign yourself `check_in_officer` in Staff roles, verify MFA, refresh and select Check-in (mobile section selector). Test a synthetic confirmed team in isolated development, using its generated admission PDF or registration ID. Do not record arrivals for genuine applicants just to test. Current attendance totals update every 15 seconds while visible; concurrent actions and duplicates are guarded. If network fails, reload the roster before issuing a card. Refunds/unconfirmed payments are excluded. Exports cover the eligible roster, regardless of filter, and are audited.

**Storage:** private buckets `byes-age-proofs`, `byes-payment-receipts` (2 MiB each), and `byes-study-pdfs` (5 MiB). Published study PDFs are accessible under publication RLS, drafts only to authorized academic staff. Replaced PDFs can remain stored; do not start deletion jobs without approval. Keep private identity/receipt images inside the authorized dashboard, not email/chat.

---

## 4. Completed development and post-handoff changes

| Pass | Result |
|---|---|
| 1–2.5.2 | Selected Monument Tie direction; responsive public site, pricing guide, FAQ, stable native-scroll hero and reduced-motion control. |
| 3 | Dev database, private evidence, Google-only OAuth, staff roles, MFA and lifecycle security. |
| 4 | Team wizard, private uploads, recovery, revision checks and atomic submission. |
| 5 | Admin case review, individual eligibility decisions, correction and CSV flows. |
| 6 | Bank instructions, locked team fees, receipt workflow, independent finance verification and duplicate reference guard. |
| 7–7.6 | Durable notices, confirmation, announcements, email templates behind activation; production domain, hosting, authentication and security deployment. |
| 8A–8C | Updated event copy and application UX, three competitions, improved upload workflow, admission PDF/QR and dedicated check-in role. |
| Post-8C | Sponsor logos, loader, admin synthetic-test deletion, sorting, team claiming, exact draft resume, multiple corrections, broader officer visibility, mobile UI, early draft rejection. |
| 9A | Synchronized code, regenerated types, migration crosswalk, finance error messages and focused regressions; PR #18 merged. |
| 9B | Encrypted archive verification, recovery scripts and daily runner skeleton; PR #19 merged. Real backups deferred. |
| 9C | Academics resource/itinerary management, private PDF storage and public published-only catalog; PR #20 merged. |
| Counter fix | Named people rather than blank slots; PR #21 merged. |
| 9D | Searchable mobile check-in, 15-second overview, audited CSV, concurrent guards; recovery now includes study PDFs; PR #22 merged. |
| 10 | Expo collaboration and portrait, accessibility, reduced motion, retry copy, hidden-tab polling, unconfirmed venue removed from admission PDF, staff guides; PR #23 merged and live. |

### Key release checkpoints

- Last pre-9D production main: `fc902441cd92ce6a1b17393dee89c048100a1030` (named participant fix).
- Reviewed Pass 9D head `558fd320`; merged as `a9eefda1a80ad5f04afa155170bc11ecca5c4b63`. Event-day migration applied before frontend.
- Pass 10 original head `42b6ec0`; final documentation head `5bd4877`; merged as `bbb0368e9a2ddc2cb2ea73f12f4583db4085f725`. Canonical alias READY verified in this handoff.
- Do not restart an old pass or revert to historical branches. No Pass 11 planned. Work should now prioritize specific bugs, actual event content and operational tasks.

**Validation boundary:** local/disposable database tests and synthetic browser fixtures passed for registration, corrections, finance, access isolation, claiming, draft rejection, academics, check-in concurrency, PDF rendering/QR decoding, audit, recovery, and mobile layouts. Final public review covered ten widths, overflow, navigation, deadline and accessibility checks; TypeScript, lint and build passed. Real production Google login was verified earlier, but final physical Android/iPhone tests, live signed-in private transfers, actual QR camera scans and end-to-end operator rehearsal remain open. Never describe simulated cameras or synthetic Storage as actual device verification.

---

## 5. Safe maintenance and migration history

**Important:** hosted migrations applied through MCP have differing timestamps from repository filenames. Pass 9A reconciled function/schema definitions, including a development-only missing mail-retry fix; its report matched 306 catalog entries. Do not blindly `supabase db push`, replay already-applied SQL, reset production, or repair timestamps by guesswork. Compare names, definitions and live ledger for each pending change; preserve production data. Latest migration crosswalk follows (all times are version identifiers, not local dates).

| Migration | Repo version | Dev version | Prod version |
|---|---|---|---|
| admission_check_in | 20261207063000 | 20261207122726 | 20261207123604 |
| public_planned_team_places | 20261208115518 | 20261208115504 | 20261208115518 |
| team_contact_claims | 20261209152000 | 20261209152219 | 20261209152500 |
| draft_resume_multi_corrections | 20261209174500 | 20261209174533 | 20261209174831 |
| officer_draft_visibility | 20261209200000 | 20261209175841 | 20261209175906 |
| officer_full_application_read | 20261209203100 | 20261209193259 | 20261209193406 |
| draft_ineligible_review | 20261210000100 | 20261209200951 | 20261209201103 |
| study_resources | 20261210230000 | 20261210142154 | 20261210143747 |
| academics_publication | 20261210230001 | 20261210143141 | 20261210143754 |
| named_participant_count | 20261210233000 | 20261210172932 | 20261210173014 |
| event_day_management | 20261210230002 | 20261210195333 | 20261210201454 |

This is a selective crosswalk, not the complete ledger. See `PROGRESS.md` for test purge and other earlier migrations. Pass 10 adds no migration. The 9D production migration is already installed. Treat old instructions to apply it as historical.

### Developer reference map

- `src/event.ts`, `src/bootstrap.ts`, `src/public/Registration.tsx`: live edition values, named participant counter. `src/public/content.ts`, `Sections.tsx`, `campaign.css`, `src/concepts/A.tsx`: public content, branding, hero and Expo.
- `src/auth/Wizard.tsx`, `ParticipantPortal.tsx`, `Proof.tsx`, `registration.ts`: registration and private uploads. `AdminDashboard.tsx`, `AdminDetail.tsx`, `TeamClaims.tsx`: staff administration and team claims.
- `src/auth/Payment.tsx`, `Finance.tsx`, `Academics.tsx`, `CheckIn.tsx`, `EventDayOverview.tsx`, `pass.ts`: finance, academics, event-day UI and admission PDF. `database.types.ts` generated types.
- `supabase/migrations/`, `supabase/functions/`: server schema/RPCs, evidence worker and purge worker. `scripts/recovery.mjs`, `scripts/daily-backup.ps1`, `scripts/collect-registration-proofs.mjs`: recovery and maintenance tooling. No production backup/scheduled destructive expiry active.
- Local checks: `npm ci`, `npm run dev`, `npm run typecheck`, `npm run lint`, `npm run build`, `npm run test:db`, `npm run test:auth`, `npm run test:registration`, `npm run test:event-day`, `npm run review`. Check README/setup for required test dependencies; use focused regression tests.

---

## 6. Operational priorities and next-account instructions

### Outstanding organizer checklist

- Confirm actual venue and update website/admission passes. Publish approved itinerary, competition rules, study guides, judging information, committee and partner assets. Keep unpublished fields empty instead of inventing content.
- Verify check-in staffing, MFA and event-day volunteer training. Test real phones and pass scanning; rehearse with synthetic paid teams in development. Confirm payment/bank ownership and independent reconciliation. Investigate duplicate references against bank records, never bypass the guard.
- Test Android Chrome and iPhone Safari: Google sign-in, return from Instagram external browser, rotation, session expiry, camera/gallery upload, slow-network retry, receipt upload and private PDF download. Verify support mailbox (contact@balochistanyes.site) and independent administrator recovery.
- Finalize guardian authorization for under-18 participants, safeguarding lead, privacy contact, retention and incident response. Existing leader acknowledgement is not proof of guardian consent. Review already collected minor evidence under restricted access.
- Production recovery remains a known accepted risk. No verified production backup or actual restore exists; encrypted scripts and synthetic restore tests passed only. Proposed D: volume/vault/runner were not provisioned; D: was decrypted. User deferred setup. Do not restart that work automatically, enable destructive cleanup, or claim production recoverability. Revisit before risky schema changes and record the risk. Proposed 30-day encrypted snapshots and independent key custody are documented.

### Source-of-truth documents

Repository: https://github.com/WockoPayaz/BYES (use latest main, not an old copy).

- `PROGRESS.md` — implementation history, migration crosswalks, latest release verification. https://github.com/WockoPayaz/BYES/blob/main/PROGRESS.md
- `STAFF_GUIDES.md` — staff operational instructions. https://github.com/WockoPayaz/BYES/blob/main/STAFF_GUIDES.md
- `LAUNCH_CHECKLIST.md` — organizer actions, policy and recovery tasks. https://github.com/WockoPayaz/BYES/blob/main/LAUNCH_CHECKLIST.md
- `LAUNCH_READINESS.md` — test coverage and remaining risks. https://github.com/WockoPayaz/BYES/blob/main/LAUNCH_READINESS.md
- `PROJECT_SPEC.md`, `DESIGN_SYSTEM.md`, `BACKEND_ARCHITECTURE.md`, `SECURITY_MODEL.md`, `SUPABASE_SETUP.md`, `README.md` — architecture and operating context. Older status statements in these docs may be historical; trust recent entries and live state.

### Instructions for the next ChatGPT workspace / Codex session

Use this document as context, then inspect the latest main and live metadata if relevant. Connect GitHub, Supabase and Vercel using authorized accounts separately; this document grants no access. Preserve live applications, settings, audit logs, payments, permissions and private evidence. Read before changing; test in development using synthetic fixtures. If a local worktree has edits, preserve them before synchronizing. Respect explicit authorization for production releases, database migrations, deletions, emails and financial actions. Never expose keys, passwords, recovery codes, applicant records or identity documents in chat or Git. Keep the free-tier stack and visual identity. Prefer direct practical fixes, focused tests, simple language and minimal repetitive checkpoints. Report exact commit/deployment status and any unverified steps. Do not promise background work or claim a release is live until the canonical deployment is verified.

**Suggested first message in the new account:** “Use this BYES handoff as project context. Do not recreate completed features. Verify the latest repository and deployment state when needed, preserve production data and help me continue with the specific BYES task I ask for.”
