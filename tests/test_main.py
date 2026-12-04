"""Repo-DivisionX pytest suite.

Asserts: the 9,537-division registry is identical to Q187x51's (content
and order, plus byte-identical data modules), the O(1) indexes are
correct, the group/lane division is exhaustive (sums to 9,537), every
CLI mode smokes, and the three merges behave — SIx core cycle, sandbox
chamber (data only, zero network), HoneypotX (log-only, never blocks).
"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

import main as M

ROOT = Path(__file__).resolve().parent.parent
X51 = Path("/home/hatch/workspace/q187x51")


def _load_x51():
    """Load Q187x51's main.py for the registry identity comparison."""
    spec = importlib.util.spec_from_file_location("q187x51_main",
                                                   X51 / "main.py")
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(X51))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.remove(str(X51))
    return mod


X51M = _load_x51()


# ----------------------------------------------------------------------
# Registry identity vs Q187x51
# ----------------------------------------------------------------------

def test_total_is_9537():
    assert len(M.DIVISIONS) == 9537
    assert len(M.MERGED) == 87
    assert len(M.PLANNED) == 9450


def test_registry_identical_to_q187x51():
    assert len(X51M.DIVISIONS) == 9537
    assert list(M.DIVISIONS) == list(X51M.DIVISIONS)


def test_data_modules_byte_identical_to_q187x51():
    for name in ("divisions_data.py", "divisions_data2.py",
                 "divisions_data3.py", "divisions_data4.py"):
        ours = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        theirs = hashlib.sha256((X51 / name).read_bytes()).hexdigest()
        assert ours == theirs, name


def test_merge_modules_are_the_verbatim_sources():
    sandbox = hashlib.sha256((ROOT / "sandbox_api.py").read_bytes()).hexdigest()
    omni = hashlib.sha256(
        Path("/home/hatch/workspace/omnidata-x/sandbox_api.py")
        .read_bytes()).hexdigest()
    assert sandbox == omni
    honey = hashlib.sha256((ROOT / "honeypotx.py").read_bytes()).hexdigest()
    lte = hashlib.sha256(
        Path("/home/hatch/workspace/lte-6g/lte6g/honeypotx.py")
        .read_bytes()).hexdigest()
    assert honey == lte


def test_ids_sequential_and_names_unique():
    assert [d["id"] for d in M.DIVISIONS] == list(range(1, 9538))
    assert len({d["name"] for d in M.DIVISIONS}) == 9537
    assert len({d["codename"] for d in M.DIVISIONS}) == 9537


def test_merged_source_groups():
    counts = {g: sum(1 for d in M.MERGED if d["source_group"] == g)
              for g in "ABC"}
    assert counts == {"A": 57, "B": 23, "C": 7}


# ----------------------------------------------------------------------
# Indexes
# ----------------------------------------------------------------------

def test_index_spot_checks():
    assert M.BY_ID[1]["name"] == "ACD-QUANTUM"
    assert M.BY_ID[188]["name"] == "QuantumQuery-Lab"
    assert M.BY_ID[9537]["name"] == "QuantumRealTimeModularCompositePulser-Lab"
    assert M.find_division("acd-quantum")["id"] == 1
    assert M.find_division("Q187-001")["id"] == 1
    assert M.find_division("Q187-0001")["id"] == 1
    assert M.find_division("q187-9537")["id"] == 9537
    assert M.find_division("188")["name"] == "QuantumQuery-Lab"
    assert M.find_division("no-such-division") is None


def test_index_roundtrip_exhaustive():
    for d in M.DIVISIONS:
        assert M.BY_ID[d["id"]] is d
        assert M.BY_NAME[d["name"].lower()] is d
        assert M.BY_CODENAME[d["codename"].lower()] is d


def test_search_and_route():
    hits, total = M.search_divisions("grover")
    assert total >= 11 and hits[0]["id"] == 749
    assert [d["id"] for d in hits] == sorted(d["id"] for d in hits)
    assert M.search_divisions("") == ([], 0)
    assert M.route("ACD-QUANTUM")["id"] == 1
    assert M.route("definitely-not-a-division-zzz") is None


# ----------------------------------------------------------------------
# Division by lane and by group — exhaustive, sums to 9,537
# ----------------------------------------------------------------------

def test_lane_counts_exact_and_sum():
    assert {lane: len(M.BY_LANE[lane]) for lane in M.LANES} \
        == M.EXPECTED_LANE_COUNTS
    assert sum(len(v) for v in M.BY_LANE.values()) == 9537
    assert len(M.LANES) == 14


def test_group_division_is_exhaustive():
    assert len(M.GROUP_HEADINGS) == 11
    total = sum(len(M.BY_GROUP[g]) for g in M.ALL_GROUPS)
    union = set().union(*(M.BY_GROUP_IDS[g] for g in M.ALL_GROUPS))
    assert total == 9537 and len(union) == 9537


def test_groups_equal_bound_lanes_and_core():
    for heading, lane, _size in M.GROUPS:
        assert M.BY_GROUP_IDS[heading] == M.BY_LANE_IDS[lane]
    core = set().union(*(M.BY_LANE_IDS[l] for l in M.CORE_LANES))
    assert M.BY_GROUP_IDS[M.CORE_GROUP] == core
    assert len(M.BY_GROUP[M.CORE_GROUP]) == 28


def test_wave_group_matches_lane_group_for_all_waves():
    for d in M.PLANNED:
        if d["id"] >= 188:
            assert M.wave_group(d["id"]) == M.GROUP_BY_LANE[d["lane"]]


def test_group_of_spots():
    assert M.group_of(M.BY_ID[188]) == "Algorithms & computation"
    assert M.group_of(M.BY_ID[9537]) == "Control, software & compilers"
    assert M.group_of(M.BY_ID[1]) == M.CORE_GROUP
    assert M.divisions_in_group("algorithms") == M.BY_GROUP[
        "Algorithms & computation"]


def test_planned_baseline_formula():
    for d in M.PLANNED:
        if d["id"] >= 188:
            assert d["baseline"] == 70 + ((11 * (d["id"] - 13)) % 25)


# ----------------------------------------------------------------------
# Cycle + receipt
# ----------------------------------------------------------------------

def test_cycle_receipt_stable_and_complete():
    a, b = M.repo_cycle(), M.repo_cycle()
    assert a["sha256"] == b["sha256"]
    assert a["divisions_run"] == 9537
    assert a["merged_run"] == 87 and a["planned_run"] == 9450
    assert a["order"] == list(range(1, 9538))


def test_merges_do_not_touch_registry_or_receipt():
    before = M.repo_cycle()["sha256"]
    M.sandbox_run()
    M.honeypot_summary()
    assert M.repo_cycle()["sha256"] == before
    assert len(M.DIVISIONS) == 9537


# ----------------------------------------------------------------------
# SIx merge — the CORE
# ----------------------------------------------------------------------

def test_six_full_cycle_and_ledger():
    core = M.RepoDivisionXCore()
    outcome = core.run_cycle()
    assert outcome["resting_state"] == "IDLE"
    assert outcome["ledger_verified"] is True
    assert core.ledger.verify() is True
    states = [h[2] for h in core.history]
    assert states == ["IDLE", "LISTENING", "THINKING", "RESPONDING",
                      "LEARNING", "IDLE"]


def test_six_route_query_walks_states():
    core = M.RepoDivisionXCore()
    found = core.route_query("ACD-QUANTUM")
    assert found["id"] == 1 and core.state == "IDLE"


def test_six_illegal_transition_raises():
    core = M.RepoDivisionXCore()
    with pytest.raises(M.IllegalTransitionError):
        core.transition("THINKING")
    with pytest.raises(ValueError):
        core.transition("BOGUS")


def test_six_ledger_tamper_fails_verify():
    ledger = M.AuditLedger()
    ledger.append_entry({"kind": "test", "n": 1})
    assert ledger.verify() is True
    chain = [dict(e) for e in ledger.chain]
    chain[1]["data"] = {"kind": "forged"}
    assert M.verify_ledger(chain) is False


def test_six_hold_gates():
    assert len(M.HOLD_GATES) == 14
    assert M.gate_check("financial_transaction")["name"] \
        == "financial_transaction"
    assert M.gate_check("live_quantum_hardware") is not None
    assert M.gate_check("read_the_docs") is None


# ----------------------------------------------------------------------
# Argon 4 DECIDER
# ----------------------------------------------------------------------

def test_argon_tighten_only():
    assert M.tighten_verdict("HOLD", "PROCEED") == "HOLD"
    assert M.tighten_verdict("PROCEED", "HOLD") == "HOLD"
    assert M.tighten_verdict("PROCEED", "CAUTION") == "CAUTION"
    assert M.tighten_verdict("CAUTION", "PROCEED") == "CAUTION"


def test_argon_decide_deterministic_and_never_loosens():
    cycle = M.repo_cycle()
    d1, d2 = M.argon_decide(cycle), M.argon_decide(cycle)
    assert d1["trace_hash"] == d2["trace_hash"]
    assert M._VERDICT_RANK[d1["verdict"]] >= M._VERDICT_RANK[d1["base_verdict"]]
    assert d1["seat"]["live_calls"] is False
    assert d1["seat"]["can_override"] is False


def test_argon_gated_action_forces_hold():
    cycle = M.repo_cycle()
    d = M.argon_decide(cycle, gated_actions=("financial_transaction",))
    assert d["verdict"] == "HOLD"
    assert d["gated_actions_blocked"] == ["financial_transaction"]


def test_argon_tiers():
    assert M.argon_tier("standard") == 2048
    assert M.argon_tier("high") == 8192
    assert M.argon_tier("final") == 32768


# ----------------------------------------------------------------------
# sandbox-api merge — the chamber
# ----------------------------------------------------------------------

def test_sandbox_chamber_telemetry():
    data = b"Q187-0001 division sha256 HOLD receipt lane"
    out = M.sandbox_run("pytest-sample", data)
    tele = out["telemetry"]
    assert tele["sha256"] == hashlib.sha256(data).hexdigest()
    assert tele["network_attempts"] == 0
    assert tele["network_blocked_by_design"] is True
    assert tele["executed_sample_code"] is False
    assert tele["budget_ok"] is True
    assert tele["fs_diff_created"] == ["sample.bin"]
    assert "Q187-" in tele["fingerprint_hits"]


def test_sandbox_chamber_step_budget():
    chamber = M._sandbox.Chamber(step_budget=1)
    out = chamber.run("tiny", b"x", lambda b: {"fingerprints": []})
    assert out["telemetry"]["budget_ok"] is False
    assert "budget" in (out["telemetry"]["error"] or "")


def test_sandbox_default_sample_runs_clean():
    tele = M.sandbox_run()["telemetry"]
    assert tele["sample"] == "repo-divisionx-sample"
    assert tele["error"] is None


# ----------------------------------------------------------------------
# HoneypotX merge — log-only, never blocks
# ----------------------------------------------------------------------

def test_honeypot_log_only_invariants():
    s = M.honeypot_summary()
    assert s["mode"] == "log-analysis-only"
    assert s["listener_open"] is False
    assert s["access_granted"] is False
    assert s["attempts"] == len(M._honeypot.LOG_ENTRIES) == 12
    assert sum(s["by_class"].values()) == 12
    assert all(sess["access_granted"] is False
               for sess in s["bait_sessions"])
    assert all(sess["recorded"] is True for sess in s["bait_sessions"])


def test_honeypot_classifier_and_scores():
    hp = M._honeypot
    assert hp.classify_attempt(
        {"path": "/status", "query": "id=1 UNION SELECT username,password",
         "agent": "sqlmap"}) == "sqli_probe"
    assert hp.classify_attempt(
        {"path": "/firmware/upload.php", "query": "", "agent": "curl",
         "filename": "x.bin"}) == "upload_attempt"
    assert hp.classify_attempt(
        {"path": "/.env", "query": "", "agent": "curl"}) == "env_harvest"
    assert hp.classify_attempt(
        {"path": "/convert", "query": "file=../../etc/passwd",
         "agent": "Nikto"}) == "lfi_probe"
    for entry in hp.LOG_ENTRIES:
        assert 0 <= hp.threat_score(entry) <= 100


def test_honeypot_never_blocks_it_only_logs():
    # Log-only contract: the summary carries no blocking verdict at all —
    # entries are classified and scored, sessions recorded, nothing denied.
    s = M.honeypot_summary()
    assert "verdict" not in s and "blocked" not in s
    assert all("class" in e and "threat_score" in e for e in s["entries"])


# ----------------------------------------------------------------------
# CLI modes — every mode smokes
# ----------------------------------------------------------------------

def _run(capsys, argv):
    rc = M.main(argv)
    out = capsys.readouterr().out
    return rc, out


def test_cli_checks(capsys):
    rc, out = _run(capsys, ["checks"])
    assert rc == 0 and "CHECKS" in out


@pytest.mark.parametrize("mode,fragment", [
    ("six", "SIx CORE"),
    ("argon", "ARGON DECIDER"),
    ("cycle", "receipt sha256"),
    ("groups", "Algorithms & computation"),
    ("lanes", "TOTAL"),
    ("sandbox", "SANDBOX-API CHAMBER"),
    ("honeypot", "HONEYPOTX"),
    ("council", "COUNCIL"),
])
def test_cli_modes(capsys, mode, fragment):
    rc, out = _run(capsys, [mode])
    assert rc == 0 and fragment in out


def test_cli_latency(capsys):
    rc, out = _run(capsys, ["latency"])
    payload = json.loads(out)
    assert rc == 0 and payload["lookups"] == 2000


def test_cli_show_search_group_lane(capsys):
    rc, out = _run(capsys, ["show", "Q187-0001"])
    assert rc == 0 and "ACD-QUANTUM" in out
    rc, out = _run(capsys, ["show", "9537"])
    assert rc == 0 and "CompositePulser" in out
    rc, out = _run(capsys, ["search", "grover"])
    assert rc == 0 and "SEARCH" in out
    rc, out = _run(capsys, ["group", "algorithms"])
    assert rc == 0 and "Algorithms & computation" in out
    rc, out = _run(capsys, ["lane", "sensing"])
    assert rc == 0 and "Quantum Sensing" in out
    rc, out = _run(capsys, ["lane", "bogus"])
    assert rc == 1


def test_cli_big_renders(capsys):
    rc, out = _run(capsys, ["divisions"])
    assert rc == 0 and "9537 divisions" in out
    rc, out = _run(capsys, ["merged"])
    assert rc == 0 and "MERGED — 87" in out
    rc, out = _run(capsys, ["planned"])
    assert rc == 0 and "PLANNED — 9450" in out


def test_cli_demo_and_default(capsys):
    rc, out = _run(capsys, ["demo"])
    assert rc == 0 and "REPO-DIVISIONX" in out
    rc, out = _run(capsys, [])
    assert rc == 0 and "REPO-DIVISIONX" in out


def test_run_checks_all_pass():
    passed, total = M.run_checks()
    assert passed == total
