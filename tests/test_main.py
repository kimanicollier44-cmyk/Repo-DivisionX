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
# Argon live Gemini door — the provider wired INTO the DECIDER seat.
# Honest status: live-capable, key-gated / NOT verified-live. Parser
# tests use MOCKED responses only, labelled mocked.
# ----------------------------------------------------------------------

def test_gemini_door_registry():
    door = M.GEMINI_DOOR
    assert door["provider"] == "google-gemini"
    assert door["endpoint"] == \
        "https://generativelanguage.googleapis.com/v1beta"
    assert door["secret_name"] == "GEMINI_API_KEY"
    assert door["default_model"] == "gemini-2.5-flash"
    assert door["status"] == "live-capable, key-gated"
    assert door["verified_live"] is False
    # wired into the single existing DECIDER seat, not a parallel one
    assert door["seat_id"] == M.ARGON_SEAT["seat_id"]


def test_gemini_door_no_key_is_off_and_makes_zero_network_attempts(
        monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    def _raise(*args, **kwargs):
        raise AssertionError("urlopen must not be called with no key")

    monkeypatch.setattr(M.urllib.request, "urlopen", _raise)
    out = M.argon_gemini_generate("pytest probe")
    assert out["state"] == "OFF"
    assert out["key_present"] is False
    assert out["network_attempts"] == 0
    assert out["live_call_made"] is False
    assert out["text"] is None
    # the OFF verdict is exactly the DECIDER verdict — nothing loosened
    assert out["final_verdict"] == out["decider_verdict"]
    status = M.argon_gemini_status()
    assert status["key_present"] is False
    assert status["state"].startswith("OFF")


def test_gemini_door_mocked_response_parses_and_stamps_hashes_only(
        monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "pytest-dummy-not-a-real-key")
    canned = {"candidates": [{"content": {"parts": [
        {"text": "mocked gemini reply"}]}}]}
    monkeypatch.setattr(
        M.urllib.request, "urlopen",
        lambda req, timeout=None: M._MockGeminiResponse(canned))
    ledger = M.AuditLedger()
    out = M.argon_gemini_generate("pytest probe", ledger=ledger)
    assert out["state"] == "LIVE_RESPONSE"
    assert out["text"] == "mocked gemini reply"
    assert out["live_call_made"] is True
    assert out["network_attempts"] == 1
    assert len(out["request_sha256"]) == 64
    assert len(out["response_sha256"]) == 64
    assert ledger.verify()
    # the ledger entry carries hashes only — no key, no prompt text
    entry = ledger.chain[out["ledger_index"]]
    assert "pytest probe" not in json.dumps(entry)
    assert "pytest-dummy-not-a-real-key" not in json.dumps(entry)


def test_gemini_door_cannot_loosen_a_decider_hold(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "pytest-dummy-not-a-real-key")
    canned = {"candidates": [{"content": {"parts": [
        {"text": "mocked gemini reply"}]}}]}
    monkeypatch.setattr(
        M.urllib.request, "urlopen",
        lambda req, timeout=None: M._MockGeminiResponse(canned))
    out = M.argon_gemini_generate(
        "pytest probe", gated_actions=("financial_transaction",))
    assert out["decider_verdict"] == "HOLD"
    assert out["final_verdict"] == "HOLD"


def test_gemini_door_mock_probe_is_labelled_mocked():
    probe = M._argon_gemini_mock_probe()
    assert probe["mocked"] is True
    assert probe["text"] == "mocked gemini reply"
    assert probe["live_call_made"] is True
    assert probe["ledger_verified"] is True
    assert len(probe["response_sha256"]) == 64
    assert probe["hold_final_verdict"] == "HOLD"


def test_gemini_parse_handles_empty_payloads():
    assert M._gemini_parse({}) is None
    assert M._gemini_parse({"candidates": []}) is None
    assert M._gemini_parse({"candidates": [{"content": {"parts": [
        {"text": "a"}, {"text": "b"}]}}]}) == "ab"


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


# ----------------------------------------------------------------------
# Micro divider toolkit — dividers (features 1-10)
# ----------------------------------------------------------------------

def _audit_ok(sel, part):
    audit = M.partition_audit(sel, part)
    assert audit["ok"] and audit["total"] == len(sel)
    assert audit["expected"] == len(sel)
    return audit


def test_micro_by_group_and_lane():
    full = list(M.DIVISIONS)
    by_group = M.divide_by_group(full)
    assert set(by_group) == set(M.ALL_GROUPS)
    _audit_ok(full, by_group)
    by_lane = M.divide_by_lane(full)
    assert set(by_lane) == set(M.LANES)
    _audit_ok(full, by_lane)


def test_micro_baseline_bands():
    full = list(M.DIVISIONS)
    bands = M.divide_by_baseline_band(full)
    assert set(bands) == {"70-79", "80-89", "90-99"}
    _audit_ok(full, bands)
    for label, ids in bands.items():
        lo, hi = (int(x) for x in label.split("-"))
        assert all(lo <= M.BY_ID[i]["baseline"] <= hi for i in ids)
    narrow = M.divide_by_baseline_band(full, width=5)
    _audit_ok(full, narrow)


def test_micro_alpha_prefix():
    full = list(M.DIVISIONS)
    alpha = M.divide_by_alpha(full)
    assert len(alpha["prefix Q"]) == 9466
    assert all(M.BY_ID[i]["name"].upper().startswith(label[-1])
               for label, ids in alpha.items() for i in ids)
    _audit_ok(full, alpha)


def test_micro_wave_origin():
    full = list(M.DIVISIONS)
    waves = M.divide_by_wave(full)
    assert len(waves) == 52
    assert waves["merged (Quantum187 live repos)"] == list(range(1, 88))
    assert waves["original planned (Quantum187)"] \
        == list(range(88, 188))
    assert all(len(v) == 187 for k, v in waves.items()
               if k.startswith("wave"))
    assert M.division_origin(M.BY_ID[1]) == "merged"
    assert M.division_origin(M.BY_ID[100]) == "original"
    assert M.division_origin(M.BY_ID[188]) == "wave-2"
    assert M.division_origin(M.BY_ID[9537]) == "wave-51"
    _audit_ok(full, waves)


def test_micro_parity():
    full = list(M.DIVISIONS)
    parity = M.divide_by_parity(full)
    assert all(i % 2 == 1 for i in parity["odd ids"])
    assert all(i % 2 == 0 for i in parity["even ids"])
    assert len(parity["odd ids"]) == 4769
    assert len(parity["even ids"]) == 4768
    _audit_ok(full, parity)


def test_micro_hash_bucket_deterministic():
    full = list(M.DIVISIONS)
    a = M.divide_by_hash_bucket(full, 8)
    b = M.divide_by_hash_bucket(full, 8)
    assert a == b and len(a) == 8
    for label, ids in a.items():
        idx = int(label.split()[1])
        assert all(int(hashlib.sha256(
            M.BY_ID[i]["name"].encode("utf-8")).hexdigest(), 16) % 8 == idx
            for i in ids)
    _audit_ok(full, a)


def test_micro_chunks_shard_planner():
    full = list(M.DIVISIONS)
    shards = M.divide_chunks(full, 12)
    assert len(shards) == 12
    sizes = [len(v) for v in shards.values()]
    assert max(sizes) - min(sizes) <= 1
    flat = [i for v in shards.values() for i in v]
    assert flat == list(range(1, 9538))
    first = shards["shard 1"]
    assert M.BY_ID[first[0]]["codename"] == "Q187-001"
    assert M.BY_ID[first[-1]]["id"] == first[-1]
    _audit_ok(full, shards)


def test_micro_round_robin_balance():
    full = list(M.DIVISIONS)
    piles = M.divide_round_robin(full, 6)
    assert len(piles) == 6
    sizes = [len(v) for v in piles.values()]
    assert max(sizes) - min(sizes) <= 1
    assert piles["pile 1"][:3] == [1, 7, 13]
    _audit_ok(full, piles)


def test_micro_cells_per_group_and_lane():
    full = list(M.DIVISIONS)
    cells = M.divide_cells(full, 100, "group")
    assert all(len(v) <= 100 for v in cells.values())
    assert any(k.startswith("Algorithms & computation")
               for k in cells)
    assert any(k.startswith("Quantum187 core") for k in cells)
    _audit_ok(full, cells)
    lane_cells = M.divide_cells(full, 100, "lane")
    assert all(len(v) <= 100 for v in lane_cells.values())
    assert any(k.startswith("hardware") for k in lane_cells)
    _audit_ok(full, lane_cells)


def test_micro_range_slicer():
    sel = M.select_divisions(
        "range", M.parse_id_range("Q187-0100-Q187-0499"))
    assert [d["id"] for d in sel] == list(range(100, 500))
    windows = M.slice_windows(sel, 100)
    assert len(windows) == 4
    _audit_ok(sel, windows)
    assert M.parse_id_range("100-500") == (100, 500)
    assert M.parse_id_range("Q187-1-Q187-9537") == (1, 9537)
    with pytest.raises(ValueError):
        M.parse_id_range("bogus")
    with pytest.raises(ValueError):
        M.parse_id_range("Q187-0500-Q187-0100")


def test_micro_window_larger_than_range():
    sel = M.select_divisions("range", (100, 199))
    windows = M.slice_windows(sel, 500)
    assert len(windows) == 1
    _audit_ok(sel, windows)


def test_micro_n_larger_than_selection():
    small = list(M.DIVISIONS)[:5]
    shards = M.divide_chunks(small, 10)
    assert len(shards) == 5
    assert all(len(v) == 1 for v in shards.values())
    _audit_ok(small, shards)
    piles = M.divide_round_robin(small, 8)
    assert len(piles) == 8
    sizes = [len(v) for v in piles.values()]
    assert max(sizes) - min(sizes) <= 1
    _audit_ok(small, piles)
    buckets = M.divide_by_hash_bucket(small, 64)
    _audit_ok(small, buckets)


def test_micro_empty_selection():
    empty = M.select_divisions("range", (9990, 9999))
    assert empty == []
    assert M.divide_by_group(empty) == {}
    assert M.divide_by_lane(empty) == {}
    assert M.divide_chunks(empty, 4) == {}
    assert M.divide_cells(empty, 10, "group") == {}
    assert M.slice_windows(empty, 10) == {}
    audit = M.partition_audit(empty, {})
    assert audit["ok"] and audit["total"] == 0
    rr = M.divide_round_robin(empty, 3)
    assert M.partition_audit(empty, rr)["ok"]


def test_micro_audit_receipt_and_tamper():
    full = list(M.DIVISIONS)
    part = M.divide_by_group(full)
    a1 = M.partition_audit(full, part)
    a2 = M.partition_audit(full, M.divide_by_group(full))
    assert a1["receipt"] == a2["receipt"]
    broken = {k: list(v) for k, v in part.items()}
    first = next(iter(broken))
    broken[first] = broken[first][:-1]
    bad = M.partition_audit(full, broken)
    assert bad["ok"] is False and bad["exhaustive"] is False
    dup = {k: list(v) for k, v in part.items()}
    dup[first] = dup[first] + [dup[first][0]]
    assert M.partition_audit(full, dup)["disjoint"] is False


def test_micro_battery_all_prove():
    battery = M.micro_audit_battery()
    assert len(battery) == 12
    for label, audit in battery:
        assert audit["ok"], label
        assert audit["total"] == audit["expected"]


def test_micro_features_list_is_25():
    assert len(M.MICRO_FEATURES) == 25
    for name, blurb, command in M.MICRO_FEATURES:
        assert name and blurb
        assert command.startswith("python main.py")


def test_cli_micro_and_features(capsys):
    rc, out = _run(capsys, ["micro", "--by", "hash-bucket", "8"])
    assert rc == 0 and "PARTITION PROOF" in out and "bucket 0" in out
    rc, out = _run(capsys, ["micro", "--hash-bucket", "8"])
    assert rc == 0 and "bucket 7" in out
    rc, out = _run(capsys, ["micro"])
    assert rc == 0 and "Algorithms & computation" in out
    rc, out = _run(capsys, ["micro", "--by", "wave"])
    assert rc == 0 and "wave 51 (Q187x51)" in out
    rc, out = _run(capsys, ["micro", "audit"])
    assert rc == 0 and "AUDIT PASSED" in out
    rc, out = _run(capsys, ["micro", "audit", "--by", "parity"])
    assert rc == 0 and "AUDIT PASSED" in out
    rc, out = _run(capsys, ["micro", "--range",
                            "Q187-0100-Q187-0499", "--window", "100"])
    assert rc == 0 and "window 4" in out
    rc, out = _run(capsys, ["micro", "--lane", "sensing",
                            "--round-robin", "4"])
    assert rc == 0 and "pile 4" in out and "813 divisions" in out
    rc, out = _run(capsys, ["micro", "--group", "hardware",
                            "--by", "baseline-band"])
    assert rc == 0 and "Hardware platforms" in out
    rc, out = _run(capsys, ["micro", "--by", "bogus"])
    assert rc == 1
    rc, out = _run(capsys, ["features"])
    assert rc == 0 and "Micro-shard planner" in out
    assert "Receipt chain verifier" in out
    assert "25 recommended features" in out


# ----------------------------------------------------------------------
# Features 11-25 — diff, export, scans, reports, composer, sampler,
# rotation, health, migration, receipt chain
# ----------------------------------------------------------------------

def test_diff_selections():
    sensing = list(M.BY_LANE["sensing"])
    self_diff = M.diff_selections(sensing, sensing)
    assert self_diff["only_a"] == 0 and self_diff["only_b"] == 0
    assert self_diff["common"] == len(sensing)
    merged = [d for d in M.DIVISIONS if d["status"] == "merged"]
    first187 = list(M.DIVISIONS)[:187]
    diff = M.diff_selections(merged, first187)
    assert diff["common"] == 87 and diff["only_a"] == 0
    assert diff["only_b"] == 100
    assert diff["only_b_samples"][0] == "Q187-088"


def test_export_plan_json_and_csv():
    sel = list(M.DIVISIONS)[:10]
    text, receipt = M.export_plan("test", sel, "json")
    manifest = json.loads(text)
    assert manifest["count"] == 10 and manifest["receipt"] == receipt
    assert manifest["first"] == "Q187-001"
    assert M.export_plan("test", sel, "json")[1] == receipt
    csv_text, csv_receipt = M.export_plan("test", sel, "csv")
    assert csv_receipt == receipt
    lines = csv_text.splitlines()
    assert lines[0].startswith("id,codename,name")
    assert len(lines) == 1 + 10 + 1
    with pytest.raises(ValueError):
        M.export_plan("test", sel, "yaml")


def test_export_cli_out_must_stay_in_repo(capsys):
    rc, _out = _run(capsys, ["export", "--select",
                             "range:Q187-0001-Q187-0005",
                             "--out", "/tmp/escape.json"])
    assert rc == 1
    target = ROOT / "export-plan-test.json"
    try:
        rc, out = _run(capsys, ["export", "--select",
                                "range:Q187-0001-Q187-0005",
                                "--out", str(target)])
        assert rc == 0 and target.exists()
        assert json.loads(target.read_text())["count"] == 5
    finally:
        target.unlink(missing_ok=True)


def test_collision_scan_clean():
    scan = M.collision_scan()
    assert scan["clean"] is True
    assert scan["name_exact"] == [] and scan["codename_exact"] == []
    assert scan["name_casefold"] == []
    assert scan["codename_casefold"] == []


def test_gap_scan_zero():
    scan = M.gap_scan()
    assert scan["gaps"] == 0 and scan["missing"] == []
    assert scan["present"] == 9537 and scan["max_id"] == 9537
    assert scan["codename_mismatches"] == []


def test_lane_balance():
    bal = M.lane_balance()
    assert bal["max"] == 1133 and bal["min"] == 2
    assert bal["ratio"] == 566.5
    assert bal["mean"] == round(9537 / 14, 2)
    assert sum(bal["counts"].values()) == 9537


def test_coverage_matrix():
    cov = M.coverage_matrix()
    assert cov["total"] == 9537
    assert cov["matrix"]["Hardware platforms"]["hardware"] == 1024
    assert cov["matrix"]["Hardware platforms"]["sensing"] == 0
    core = cov["matrix"][M.CORE_GROUP]
    assert core["quantum-information"] == 20
    assert core["simulation-core"] == 6
    assert core["adjacent-systems"] == 2
    assert cov["row_totals"][M.CORE_GROUP] == 28
    assert cov["col_totals"]["materials-many-body"] == 1133
    assert sum(cov["col_totals"].values()) == 9537


def test_baseline_stats():
    stats = M.baseline_stats()
    hw = stats["per_lane"]["hardware"]
    values = [d["baseline"] for d in M.BY_LANE["hardware"]]
    assert hw["count"] == 1024
    assert hw["mean"] == round(sum(values) / len(values), 2)
    assert hw["min"] == min(values) and hw["max"] == max(values)
    assert all(70 <= s["min"] and s["max"] <= 94
               for s in stats["per_group"].values())


def test_ranker():
    top = M.rank_divisions(10)
    assert all(d["baseline"] == 94 for d in top)
    assert [d["id"] for d in top] == sorted(d["id"] for d in top)
    assert top[0]["codename"] == "Q187-023"
    bottom = M.rank_divisions(10, bottom=True)
    assert all(d["baseline"] == 70 for d in bottom)
    assert bottom[0]["codename"] == "Q187-025"
    assert M.rank_divisions(10) == top


def test_pattern_search():
    _hits, total = M.pattern_search(prefix="Quantum")
    assert total == 9463
    _hits, total = M.pattern_search(suffix="-Lab")
    assert total == 9525
    _hits, sensitive = M.pattern_search(substring="quantum")
    _hits, icase = M.pattern_search(substring="quantum",
                                    ignore_case=True)
    assert sensitive == 0 and icase == 9466
    hits, total = M.pattern_search(prefix="Quantum", suffix="-Lab",
                                   limit=5)
    assert total > 9000 and len(hits) == 5
    with pytest.raises(ValueError):
        M.pattern_search()


def test_compose_selections():
    hw = list(M.BY_LANE["hardware"])
    se = list(M.BY_LANE["sensing"])
    union = M.compose_selections(hw, se, "union")
    assert union["proof"]["identity"] is True
    assert union["proof"]["result"] == 1024 + 813
    inter = M.compose_selections(hw, se, "intersection")
    assert inter["proof"]["result"] == 0
    diff = M.compose_selections(hw, hw, "difference")
    assert diff["proof"]["result"] == 0
    overlap = M.compose_selections(hw, hw, "union")
    assert overlap["proof"]["common"] == 1024
    assert overlap["proof"]["result"] == 1024
    with pytest.raises(ValueError):
        M.compose_selections(hw, se, "xor")


def test_deterministic_sampler():
    full = list(M.DIVISIONS)
    a = M.deterministic_sample(full, 25, "42")
    b = M.deterministic_sample(full, 25, "42")
    assert [d["id"] for d in a] == [d["id"] for d in b]
    assert len(a) == 25
    c = M.deterministic_sample(full, 25, "7")
    assert [d["id"] for d in a] != [d["id"] for d in c]
    assert [d["id"] for d in a] == sorted(d["id"] for d in a)
    small = M.deterministic_sample(full[:3], 10, "42")
    assert len(small) == 3


def test_rotation_scheduler():
    partition = M.divide_chunks(list(M.DIVISIONS), 7)
    plan = M.rotation_plan(partition, "2027-01-01")
    assert len(plan) == 7
    assert plan[0]["date"] == "2027-01-01"
    assert plan[1]["date"] == "2027-01-02"
    assert plan[-1]["date"] == "2027-01-07"
    assert sum(p["count"] for p in plan) == 9537
    assert plan[0]["first"] == "Q187-001"
    assert M.rotation_plan(partition, "2027-01-01") == plan
    with pytest.raises(ValueError):
        M.rotation_plan(partition, "01/01/2027")


def test_health_report():
    report = M.health_report()
    assert report["verdict"] == "PASS"
    assert all(report["checks"].values())
    assert report["receipt"] == M.EXPECTED_CYCLE_RECEIPT


def test_migration_planner_is_plan_only():
    before = M.repo_cycle()["sha256"]
    hw = list(M.BY_LANE["hardware"])
    se = list(M.BY_LANE["sensing"])
    plan = M.migration_plan("lane hardware", hw, "lane sensing", se, 25)
    assert plan["plan_only"] is True
    assert plan["from_before"] == 1024 and plan["from_after"] == 999
    assert plan["to_before"] == 813 and plan["to_after"] == 838
    assert plan["total_before"] == plan["total_after"] == 9537
    assert len(plan["moved"]) == 25
    assert len(M.DIVISIONS) == 9537
    assert M.repo_cycle()["sha256"] == before


def test_receipt_chain_verifies():
    chain = M.receipt_chain()
    assert chain["verified"] is True
    assert chain["reproducible"] is True
    assert chain["cycle_receipt"] == M.EXPECTED_CYCLE_RECEIPT
    assert len(chain["steps"]) == 13
    assert chain["steps"][0]["label"] == "cycle receipt"
    assert M.receipt_chain()["chain_receipt"] == chain["chain_receipt"]


def test_selection_spec_parser():
    label, divs = M.parse_selection_spec("all")
    assert len(divs) == 9537
    label, divs = M.parse_selection_spec("lane:sensing")
    assert len(divs) == 813 and "sensing" in label
    label, divs = M.parse_selection_spec("group:hardware")
    assert len(divs) == 1024 and "Hardware platforms" in label
    label, divs = M.parse_selection_spec("wave:merged")
    assert len(divs) == 87
    label, divs = M.parse_selection_spec("wave:51")
    assert len(divs) == 187
    label, divs = M.parse_selection_spec("range:Q187-0001-Q187-0187")
    assert len(divs) == 187
    with pytest.raises(ValueError):
        M.parse_selection_spec("bogus:thing")
    with pytest.raises(ValueError):
        M.parse_selection_spec("lane:bogus")


@pytest.mark.parametrize("argv,fragment", [
    (["collisions"], "SCAN CLEAN"),
    (["gaps"], "ZERO GAPS"),
    (["balance"], "imbalance ratio 566.5"),
    (["matrix"], "Grand total: 9537"),
    (["baselines"], "BASELINE STATISTICS"),
    (["health"], "HEALTH VERDICT: PASS"),
    (["verify-chain"], "CHAIN VERIFIED"),
    (["diff", "--a", "wave:merged", "--b", "wave:original"],
     "DIVISION DIFF"),
    (["compose", "--a", "lane:hardware", "--b", "lane:sensing",
      "--op", "union"], "SELECTION COMPOSER"),
    (["sample", "--n", "3", "--seed", "42"], "DETERMINISTIC SAMPLE"),
    (["rotation", "--chunks", "3"], "ROTATION PLAN"),
    (["rank", "--top", "3"], "TOP 3"),
    (["rank", "--bottom", "3"], "BOTTOM 3"),
    (["pattern", "--prefix", "Quantum"], "PATTERN SEARCH"),
    (["migrate", "--from", "lane:hardware", "--to", "lane:sensing",
      "--count", "3"], "PLAN ONLY"),
    (["export", "--select", "range:Q187-0001-Q187-0003"],
     '"count": 3'),
])
def test_cli_feature_modes(capsys, argv, fragment):
    rc, out = _run(capsys, argv)
    assert rc == 0 and fragment in out
