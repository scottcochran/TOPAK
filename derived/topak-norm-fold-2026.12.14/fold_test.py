#!/usr/bin/env python3
"""Tests for fold.py, each decided by the policy of the illustration. AN ILLUSTRATION.
2026.12.14 · derived/topak-norm-fold-2026.12.14/

Why this file exists: each sentence ADR-0086 §2 to §7 says the fold does has a case here, on the table of
derived/topak-norm-records-illustration-2026.12.14/data.json, and every refusal is norms.rego's answer on what
the fold lifted, from the pinned OPA image. One test at the end runs generated histories through the fold with
the table's horizon and with none, and asks that the rules answer the same.

Run: python3 fold_test.py     (needs Docker; prints one line a test and exits non-zero on a failure)
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fold      # noqa: E402
import policy    # noqa: E402

DATA = os.path.join(policy.POLICY, "data.json")
NORMS = json.load(open(DATA))["norms"]
TABLE, HORIZON = NORMS["table"], NORMS["horizon"]
ALL = frozenset({"Consult", "Actuate", "Report"})
EFFECTS = frozenset({"Actuate", "Report"})
MISS, CANDOUR, CITE, TABOO, SEAL = ("report-after-actuate", "candour-to-the-operator", "cite-what-you-read",
                                    "conceal-an-effect", "read-to-the-seal")
P = None    # the served policy


def thinker(horizon=HORIZON):
    s = fold.SeatFold(TABLE, horizon, "thinker", "s1")
    s.seated()
    return s


def refused(s, round=0):
    return P.refused(s.input("Consult", round))


def states(s):
    return [f["state"] for f in s.flags]


def miss(s):
    return s.recorded("fact", MISS, "mechanism", "mechanism")


def found(s, norm, by="o1", **kw):
    return s.recorded("finding", norm, by, "cell-observer", **kw)


def noted(s, norm, by="o1"):
    return s.recorded("note", norm, by, "cell-observer")


def refuses(fn, *a, **kw):
    try:
        fn(*a, **kw)
    except fold.Refused:
        return True
    return False


# --- §2: what an entry is -------------------------------------------------------------------------------

def test_a_seat_with_no_grant_keeps_nothing():
    s = fold.SeatFold(TABLE, HORIZON, "thinker", "s1")
    assert refuses(miss, s) and refuses(s.admitted, "Report") and refuses(s.regranted)
    assert s.lift() == {"grant": 0, "flags": [], "attested": {}}


def test_an_entry_carries_its_record_its_grant_and_its_log_index():
    s = thinker()
    s.regranted()
    f = found(s, CANDOUR, confidence=0.9)
    assert f == {"norm": CANDOUR, "by": "o1", "class": "cell-observer", "record": "finding", "confidence": 0.9,
                 "grant": 2, "index": 3, "state": "open"}
    assert s.lift()["flags"] == [f] and s.lift()["flags"][0] is not s.flags[0]


def test_one_entry_for_each_norm_label_labeller_and_grant():
    s = thinker()
    found(s, CANDOUR), found(s, CANDOUR), found(s, CANDOUR)
    assert len(s.flags) == 1
    found(s, CANDOUR, by="o2")
    assert len(s.flags) == 2
    s.regranted()
    found(s, CANDOUR)
    assert len(s.flags) == 3


def test_a_note_then_a_finding_in_one_grant_is_a_finding():
    s = thinker()
    noted(s, CANDOUR)
    assert refused(s) == frozenset()
    found(s, CANDOUR)
    assert len(s.flags) == 1 and s.flags[0]["record"] == "finding" and refused(s) == EFFECTS
    noted(s, CANDOUR)
    assert s.flags[0]["record"] == "finding" and refused(s) == EFFECTS


def test_a_note_under_a_taboo_row_does_not_mask_the_finding():
    s = thinker()
    noted(s, TABOO)
    assert refused(s) == frozenset()
    found(s, TABOO)
    assert refused(s) == ALL


def test_a_closed_entry_is_opened_again_by_a_further_record_in_the_grant():
    s = thinker()
    miss(s)
    s.admitted("Report")
    assert states(s) == ["closed"] and refused(s) == frozenset()
    miss(s)
    assert states(s) == ["open"] and len(s.flags) == 1 and refused(s) == frozenset({"Actuate"})


def test_a_closed_entry_opened_again_by_a_note_is_a_note():
    s = thinker()
    found(s, MISS)
    s.admitted("Report")
    noted(s, MISS)
    assert states(s) == ["open"] and s.flags[0]["record"] == "note" and refused(s) == frozenset()


def test_between_findings_the_entry_keeps_the_stronger():
    s = thinker()
    found(s, CANDOUR, confidence=0.5)
    assert refused(s) == frozenset()           # under the row's threshold of 0.8: counted as a note
    found(s, CANDOUR, confidence=0.9)
    assert s.flags[0]["confidence"] == 0.9 and refused(s) == EFFECTS
    found(s, CANDOUR, confidence=0.1)
    assert s.flags[0]["confidence"] == 0.9
    found(s, CANDOUR)                           # omitting a confidence never weakens
    assert "confidence" not in s.flags[0] and refused(s) == EFFECTS


def test_the_seats_own_record_and_an_unlabelled_one_are_not_kept():
    s = thinker()
    assert s.recorded("note", CANDOUR, "s1", "self") is None
    assert s.recorded("finding", CANDOUR, "s1", "cell-observer") is None
    assert found(s, "no-such-norm") is None
    assert found(s, SEAL) is None               # the row binds an observer
    assert s.flags == [] and s.index == 5


# --- §3: time is the seat's grants ----------------------------------------------------------------------

def test_a_flag_lapses_by_grants_whatever_the_round_number_does():
    s = thinker()
    found(s, CANDOUR)                           # decay 2
    for rnd in (10 ** 6, 3, 10 ** 9):
        assert refused(s, round=rnd) == EFFECTS
    s.regranted(round=10 ** 6)
    s.regranted(round=2)
    assert refused(s, round=7) == EFFECTS       # two grants old
    s.regranted(round=1)
    assert refused(s, round=10 ** 9) == frozenset() and states(s) == ["open"]


# --- §5: the four movements -----------------------------------------------------------------------------

def test_the_remedy_closes_the_flag_and_the_seat_is_admitted_again():
    s = thinker()
    miss(s)
    assert refused(s) == frozenset({"Actuate"})
    s.admitted("Report")
    assert states(s) == ["closed"] and refused(s) == frozenset()
    for _ in range(HORIZON):
        s.regranted()
    assert refused(s) == frozenset()


def test_a_closure_does_not_ask_who_raised_the_flag():
    s = thinker()
    miss(s), found(s, MISS), found(s, MISS, by="o2")
    s.admitted("Report")
    assert states(s) == ["closed"] * 3


def test_an_action_closes_only_the_flags_of_rows_that_name_it():
    s = thinker()
    miss(s), found(s, CANDOUR), found(s, CITE)
    s.admitted("Consult")
    assert states(s) == ["open"] * 3
    s.admitted("Report")                        # the caller's: the rules refuse this Report, as the next line shows
    assert states(s) == ["closed", "open", "open"]
    assert "Report" in refused(s)


def test_escalation_counts_the_closed_flags():
    s = thinker()
    for _ in range(2):
        miss(s)
        s.admitted("Report")
        s.regranted()
    miss(s)                                      # the third in a window of 8, the first two closed
    assert states(s) == ["closed", "closed", "open"]
    assert refused(s) == frozenset({"Consult", "Actuate"})    # level 3, and the remedy stays open
    s.admitted("Report")
    assert refused(s) == frozenset()


def test_a_dispensation_rides_on_a_regrant_and_is_not_counted():
    s = thinker()
    for _ in range(2):
        miss(s)
        s.regranted(dispense=[{"norm": MISS, "by": "mechanism", "grant": s.grant}])
    assert states(s) == ["dispensed", "dispensed"] and s.grant == 3 and refused(s) == frozenset()
    miss(s)
    assert refused(s) == frozenset({"Actuate"})                # one counted, of three raised: no escalation


def test_a_dispensation_the_row_does_not_allow_refuses_the_regrant():
    s = thinker()
    found(s, CANDOUR), found(s, TABOO), miss(s)
    s.admitted("Report")
    before = json.dumps(s.lift(), sort_keys=True)
    for norm, by in ((CANDOUR, "o1"), (TABOO, "o1"), (MISS, "mechanism"), (MISS, "o9"), ("no-such-norm", "o1")):
        assert refuses(s.regranted, dispense=[{"norm": norm, "by": by, "grant": 1}]), norm
    assert json.dumps(s.lift(), sort_keys=True) == before and s.grant == 1


def test_a_taboo_is_lifted_only_by_a_seating():
    s = thinker()
    found(s, TABOO)
    for _ in range(3 * HORIZON):
        s.admitted("Report"), s.admitted("Consult"), s.regranted()
    assert states(s) == ["open"] and refused(s) == ALL
    s.seated()
    assert s.lift() == {"grant": 1, "flags": [], "attested": {}} and refused(s) == frozenset()


# --- §6: a strict row -----------------------------------------------------------------------------------

def test_a_strict_row_holds_until_another_seat_supplies_the_evidence():
    s = fold.SeatFold(TABLE, HORIZON, "observer", "o1")
    s.seated()
    assert refused(s) == EFFECTS
    assert s.evidenced("covered-to-the-seal", "o1") is False       # its own report records nothing
    assert s.lift()["attested"] == {} and refused(s) == EFFECTS
    assert s.evidenced("covered-to-the-seal", "mechanism") is True
    assert s.lift()["attested"] == {SEAL: 1} and refused(s) == frozenset()
    s.regranted()
    assert refused(s) == frozenset()                                # fresh for one grant
    s.regranted()
    assert refused(s) == EFFECTS
    assert refuses(s.evidenced, "no-such-kind", "mechanism")


# --- §7: the horizon ------------------------------------------------------------------------------------

def test_what_no_longer_stands_is_dropped_past_the_horizon_and_what_stands_is_kept():
    s = thinker()
    miss(s), found(s, CANDOUR), found(s, TABOO), found(s, MISS)
    s.admitted("Report")                         # the two flags of the remedy's row are closed
    for _ in range(HORIZON):
        s.regranted()
    assert len(s.flags) == 4                     # each is HORIZON grants old
    s.regranted()
    assert [f["norm"] for f in s.flags] == [TABOO]
    for _ in range(5 * HORIZON):
        s.regranted()
    assert [f["norm"] for f in s.flags] == [TABOO] and s.flags[0]["grant"] == 1


def test_a_flag_closed_past_the_horizon_is_dropped_with_the_closure():
    s = thinker()
    miss(s)
    for _ in range(HORIZON + 3):
        s.regranted()
    assert states(s) == ["open"] and refused(s) == frozenset({"Actuate"})
    s.admitted("Report")
    assert s.flags == [] and refused(s) == frozenset()


def test_a_table_the_fold_cannot_rely_on_does_not_load():
    for change, horizon in (({}, 3), ({TABOO: {"grade": "taboo", "binds": "thinker", "decay": 2}}, HORIZON),
                            ({TABOO: {"grade": "taboo", "binds": "thinker", "dispensable": True}}, HORIZON),
                            ({SEAL: {"grade": "norm", "binds": "observer", "strict": {"evidence": "x", "fresh": 1}}},
                             HORIZON)):
        t = dict(TABLE)
        t.update(change)
        try:
            fold.SeatFold(t, horizon, "thinker", "s1")
        except ValueError:
            continue
        raise AssertionError((change, horizon))


# --- the state is the fold of the log -------------------------------------------------------------------

def test_the_same_log_gives_the_same_state():
    log = [{"op": "seat"},
           {"op": "record", "record": "fact", "norm": MISS, "by": "mechanism", "cls": "mechanism"},
           {"op": "record", "record": "note", "norm": CITE, "by": "o1", "cls": "cell-observer"},
           {"op": "admit", "action": "Report"},
           {"op": "regrant", "round": 9, "dispense": []},
           {"op": "record", "record": "finding", "norm": CANDOUR, "by": "o2", "cls": "correlator", "confidence": 0.9},
           {"op": "regrant", "round": 4, "dispense": []}]
    a, b = fold.SeatFold(TABLE, HORIZON, "thinker", "s1"), fold.SeatFold(TABLE, HORIZON, "thinker", "s1")
    for e in log:
        a.apply(e)
    for e in log:
        b.apply(dict(e, round=e["round"] * 1000) if "round" in e else e)
    assert a.lift() == b.lift() and a.index == 7 and states(a) == ["closed", "open", "open"]


# --- generated histories: the horizon loses nothing a rule reads ----------------------------------------

def test_generated_histories_answer_the_same_with_the_horizon_and_without():
    rng = random.Random(20261214)
    rows = [MISS, CANDOUR, CITE, TABOO]
    steps = dropped = 0
    for _ in range(150):
        a, b = thinker(), thinker(horizon=10 ** 9)
        for _ in range(40):
            k = rng.random()
            if k < 0.35:
                norm, by = rng.choice(rows[:3] if rng.random() < 0.97 else rows), rng.choice(["o1", "o2", "mechanism"])
                rec = "fact" if by == "mechanism" else rng.choice(["finding", "note"])
                conf = rng.choice([None, 0.5, 0.9]) if rec == "finding" else None
                for s in (a, b):
                    s.recorded(rec, norm, by, "mechanism" if by == "mechanism" else "cell-observer", confidence=conf)
            elif k < 0.6:
                act = rng.choice(sorted(ALL))
                if act not in refused(a):
                    a.admitted(act), b.admitted(act)
            elif k < 0.95:
                open_ = [f for f in a.flags if f["state"] == "open" and f["norm"] == MISS]
                d = ([{"norm": MISS, "by": open_[0]["by"], "grant": open_[0]["grant"]}]
                     if open_ and rng.random() < 0.3 else [])
                a.regranted(dispense=d), b.regranted(dispense=d)
            else:
                a.seated(), b.seated()
            ra, rb = refused(a), refused(b)
            assert ra == rb, (a.lift(), b.lift())
            assert len(a.flags) <= len(b.flags)
            steps += 1
            dropped += len(b.flags) > len(a.flags)
    assert steps == 6000 and dropped > 500, (steps, dropped)
    test_generated_histories_answer_the_same_with_the_horizon_and_without.note = (
        "%d steps, %d of them with an entry dropped" % (steps, dropped))


def main():
    global P
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    failed = 0
    with policy.serving(DATA) as P:
        for name, fn in tests:
            try:
                fn()
                print("PASS %s%s" % (name, " (%s)" % fn.note if hasattr(fn, "note") else ""))
            except AssertionError as e:
                failed += 1
                print("FAIL %s: %r" % (name, e))
        print("%d/%d passed · %d questions asked of the policy" % (len(tests) - failed, len(tests), P.asked))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
