# One question for the fold's tests: which of the three actions does norms.rego refuse on this history?
# 2026.12.14 · derived/topak-norm-fold-2026.12.14/ · AN ILLUSTRATION
#
# Why this file exists: fold_test.py and conform.py ask the policy of
# derived/topak-norm-records-illustration-2026.12.14/ about a history the fold lifted, and one request for the
# three actions is a third of the requests. It adds no rule of its own: each member is norms.refused, asked
# with input.action replaced.
package fold.ask

import data.illustration.norms

actions := {"Consult", "Actuate", "Report"}

refused contains a if {
	some a in actions
	norms.refused with input.action as a
}
