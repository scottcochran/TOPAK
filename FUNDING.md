# TOPAK — Funding

**2027.01.01** · DRAFT · a statement of fact kept current by the custodian, not a record: it decides nothing

This file lists every source of funding for TOPAK. It is the one place the
[AI Safety Position](AI_SAFETY_README.md) §7 points to.

**As of 2027.01.01: none. TOPAK is self-funded by the custodian. Two applications for it have been submitted.**

## What is listed

- **Every source**, of any size: grants, contracts, gifts, and support in kind such as compute credits or donated
  services.
- **From the day an application is submitted**, not from the day it is awarded, so a reader can see who was asked
  as well as who agreed. An application still being drafted is not listed.
- **With its conditions**: what the funder is owed, and any term on publication, licensing or the direction of the
  work. A source with no conditions says "none".

A row is never deleted. When a source ends or an application is declined, its status changes and the row stays. The
file's history in git shows when each row was added and changed.

## Sources

| Source | Kind | Amount and period | What it pays for | Conditions | Status |
|---|---|---|---|---|---|
| The custodian | Self-funded | Unpaid time and personal expense, since the corpus began | All of it | None | Current |

## Applications

Two submitted, both to EA Funds' Transformative AI Fund. Each pays for an outside review of TOPAK, and neither pays
for new design.

| Funder | Submitted | Asked for | What it would pay for | Conditions if awarded | Status |
|---|---|---|---|---|---|
| EA Funds' Transformative AI Fund | 2026.12.10 | $59,000, over about two months. The stated minimum is $30,000, which covers about half the modules | **The proof check.** A TLA+ and TLAPS specialist, for about 200 hours, gives a verdict on each of the 35 proof modules the tree held on 2026.11.20, and the findings are published unedited. $33,000 is for the specialist, $24,000 is a stipend for the custodian for six weeks, and $2,000 is for compute and fees | None known yet; see below | Pending on 2026.12.14, when last recorded. No decision date was given |
| EA Funds' Transformative AI Fund | 2026.12.14 | $105,000, over about three months. The stated minimum is $33,250, which funds the first of two phases | **The architecture review.** Two reviewers, for about 440 hours in all: one reads the records and the policy floor, the other the reference code, and the findings are published unedited. $62,500 is for the reviewers, $40,000 is a stipend for the custodian for two and a half months, and $2,500 is for compute and fees | None known yet; see below | Pending on 2026.12.14, when last recorded. No decision date was given |

**Conditions.** A grant's terms are not known until one is offered. When one is, its terms go in the row.

- **What the fund's form asks of an applicant**, as read on 2026.12.08: a progress report every six months and a final
  report, and a choice of whether the fund's report on a grant is public. The form sets no term on publication,
  licensing or the direction of the work.
- **What the applications promise.** Each reviewer's fee is fixed and does not depend on findings or outcome. Findings
  are published unedited, and the custodian gives each a disposition and cannot change its text. If no reviewer can be
  engaged the money is returned, and the architecture review returns what is not spent on a reviewer.
- **The same work may be put to other funders**, with the same scope and the same amount. A proposal needs its amount
  once: what one funder gives reduces the request at the others by the same amount, and each funder is told.

**What the custodian would be paid.** Each application includes a stipend for the custodian, and so does tla-kit's,
below, all at one rate of $16,000 a month. The months are declared in each application and do not overlap: seven in
all, which is $112,000 of the $223,000 the three ask for in full.

## Related, and not funding for TOPAK

- **DARPA Special Notice DARPA-SN-27-17 (FLASH).** The custodian answered this request for information on
  2026.11.30. A request for information is not a funding application: nothing was asked for and nothing received.
  The text as sent is [in this repository](derived/topak-flash-rfi-response-2026.11.30.md).
- **tla-kit, on Manifund and at the Transformative AI Fund.** [tla-kit](https://github.com/scottcochran/tla-kit) is a
  toolkit for AI-assisted TLA+ verification, and a separate project in its own repository. It was built to check
  TOPAK's proofs and released on its own, and TOPAK's TLA+ checks run in its image. The custodian has asked two
  funders to pay for the same work on it: a minimum of $20,500 and at most $59,000, most of it for one to three months
  of the custodian's time on tla-kit. It needs that amount once, and what one funder gives reduces the request at the
  other. Its scope excludes any change to TOPAK's records or modules. It is listed here because the same person would
  be paid and TOPAK uses what the work would produce.
  - **Manifund.** Posted on 2026.11.27
    ([the application](https://manifund.org/projects/tla-kit-ai-assisted-formal-verification-you-can-check-from-decision-to-proof)),
    and open until 2027.01.08. Status, as last recorded on 2026.12.14: a proposal, with nothing raised.
  - **EA Funds' Transformative AI Fund.** Submitted on 2026.12.08. Status, as last recorded on 2026.12.14: pending,
    with no decision date given.
