# TOPAK bundle tier, deployment cryoem-night: the INSTRUMENT bundle. Entrypoint.
# Voted at ib1 with the campaign. Third on ap1's chain, evaluated in Wasm on all seven governors.
# ILLUSTRATIVE · 2026.12.06 · not promoted · a use-case configuration under ADR-0030 and ADR-0067 (Proposed)
package topak.bundle

import data.topak.instrument

default allow := false

allow if not refused

refused if count(instrument.violations) > 0

# Reasons for a refusal, for the decision log. `allow` is what the mechanism reads.
violations := instrument.violations
