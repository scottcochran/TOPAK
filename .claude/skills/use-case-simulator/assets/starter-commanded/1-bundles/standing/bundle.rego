# The bundle tier's entrypoint for this bundle. The mechanism evaluates `data.topak.bundle.allow`, and anything
# but an affirmative `true` is a deny (ADR-0030 §1). A bundle can only refuse.
package topak.bundle

import data.topak.standing

default allow := false

allow if not refused

# A missing rules package must refuse. Without this line `standing.violations` is undefined, `refused` is
# undefined, and `not refused` admits everything the floor permits.
refused if not standing.violations

refused if count(standing.violations) > 0

violations := standing.violations
