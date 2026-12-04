"""Repo-DivisionX — the whole Q187 family in ONE repo: all 9,537 divisions.

Repo-DivisionX consolidates the ENTIRE Q187 family registry — the exact
registry of Q187x51 — into a single perfectly functional repo. The
registry is Quantum187's 187 divisions (87 merged live quantum repos on
kimanicollier44-cmyk — 57 quantum-named + 23 quantum physics labs + 7
quantum-adjacent — plus its 100 planned divisions), then the Q187x2
through Q187x51 waves (divisions 188-9537), every added division a
planned repo to create: 9,537 divisions total, 87 merged + 9,450 planned.

The divisions are DIVIDED three ways, all O(1):
  * by GROUP — the 11 family groups (Algorithms & computation, Error
    correction & fault tolerance, Hardware platforms, Photonics &
    networks, Sensing & metrology, Materials & many-body, Chemistry &
    simulation, Quantum AI & ML, Crypto PQC & security, Foundations
    gravity & cosmology, Control software & compilers). A planned
    division's group is the group it was generated in (wave-offset
    rule); an original Quantum187 division takes the group bound to its
    lane. The 28 divisions in the 3 founding lanes (quantum-information,
    simulation-core, adjacent-systems) form the Quantum187 core.
  * by LANE — the 14 thematic lanes of the family.
  * by INDEX — id, name and codename (Q187-001 ... Q187-9537; the
    zero-padded Q187-0001 form resolves too).

Three merges ride along, the family merge pattern (OmniData-X /
omni-agent-traderx):
  * SIx is the CORE: its 5-state Neural Core + hash-chained AuditLedger
    (grounded in six/src/, carried in the family form) drives routing
    and the cycle, with the 14 SIx HOLD gates as the gate layer.
  * sandbox-api is a CHAMBER: sandbox_api.py is the sandbox-api merge
    module VERBATIM (as carried by OmniData-X) — a static chamber where
    samples are data only, never executed, zero network by design.
  * HoneypotX is a LOG-ONLY chamber: honeypotx.py is Darion's HoneypotX
    module (the lte-6g copy OmniData-X patterns from) — it classifies
    recorded trap logs, never listens, never blocks, never grants access.

Gemini Argon 4 sits as the DECIDER seat (tighten-only). Its live
Gemini door is wired into that seat: real generateContent call code,
key-gated — with no GEMINI_API_KEY in the environment the door is OFF
and makes zero network attempts (live-capable, key-gated / NOT
verified-live). Nothing else here calls a live network, chain, model
API or quantum hardware. Planned divisions are a registry of repos
TO CREATE — labelled planned everywhere, never claimed to exist.
"""

import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import re
import statistics
import sys
import time
import urllib.request
from pathlib import Path

PROJECT = "Repo-DivisionX"
OWNER = "Darion Kellar"
SOURCE_ACCOUNT = "kimanicollier44-cmyk"
SEED = "repo-divisionx"
EXPECTED_CYCLE_RECEIPT = \
    "4bfef6f42396cd00f66dbf2a0e9f36aa9795a8f996c3380af1948ef1b921df71"

LANES = ('algorithms', 'error-correction', 'quantum-information', 'hardware', 'photonics-networks', 'sensing', 'materials-many-body', 'quantum-ai', 'crypto-security', 'simulation-core', 'physics-frontier', 'adjacent-systems', 'chemistry-simulation', 'control-software')

LANE_TITLES = {
    "algorithms": "Quantum Algorithms",
    "error-correction": "Error Correction & Fault Tolerance",
    "quantum-information": "Quantum Information",
    "hardware": "Qubit Hardware & Control",
    "photonics-networks": "Photonics & Quantum Networks",
    "sensing": "Quantum Sensing & Imaging",
    "materials-many-body": "Materials & Many-Body Physics",
    "quantum-ai": "Quantum AI & Learning",
    "crypto-security": "Quantum Crypto & Security",
    "simulation-core": "Simulation & Core Engines",
    "physics-frontier": "Physics Frontier",
    "adjacent-systems": "Quantum-Adjacent Systems",
    "chemistry-simulation": "Chemistry & Simulation",
    "control-software": "Control, Software & Compilers",
}

# --------------------------------------------------------------------------
# THE 11 FAMILY GROUPS — (heading, bound lane, names per wave). Every wave
# of 187 planned divisions was generated in exactly these groups, in this
# order, with these sizes (20/16/20/18/16/22/16/14/16/15/14 = 187).
# --------------------------------------------------------------------------

GROUPS = (
    ("Algorithms & computation", "algorithms", 20),
    ("Error correction & fault tolerance", "error-correction", 16),
    ("Hardware platforms", "hardware", 20),
    ("Photonics & networks", "photonics-networks", 18),
    ("Sensing & metrology", "sensing", 16),
    ("Materials & many-body", "materials-many-body", 22),
    ("Chemistry & simulation", "chemistry-simulation", 16),
    ("Quantum AI & ML", "quantum-ai", 14),
    ("Crypto, PQC & security", "crypto-security", 16),
    ("Foundations, gravity & cosmology", "physics-frontier", 15),
    ("Control, software & compilers", "control-software", 14),
)

GROUP_HEADINGS = tuple(heading for heading, _lane, _size in GROUPS)
GROUP_BY_LANE = {lane: heading for heading, lane, _size in GROUPS}
GROUP_LANE = {heading: lane for heading, lane, _size in GROUPS}

# The 3 founding lanes of the original Quantum187 registry: they predate
# the 11 wave groups, so their divisions form the Quantum187 core set.
CORE_LANES = ("quantum-information", "simulation-core", "adjacent-systems")
CORE_GROUP = "Quantum187 core"

DIVISION_KEYS = (
    "id", "lane", "name", "codename", "status", "source_group",
    "purpose", "model_type", "inputs", "outputs", "key_metric",
)

# --------------------------------------------------------------------------
# THE 9537 DIVISIONS — the Q187x51 registry, byte-identical data modules:
# Quantum187's 187 (87 merged A 57 + B 23 + C 7, then 100 planned), then
# the Q187x2..Q187x51 waves (188-9537), all planned.
# --------------------------------------------------------------------------

from divisions_data import DIVISIONS_A
from divisions_data2 import DIVISIONS_B
from divisions_data3 import DIVISIONS_C
from divisions_data4 import DIVISIONS_D

DIVISIONS = DIVISIONS_A + DIVISIONS_B + DIVISIONS_C + DIVISIONS_D

MERGED = tuple(d for d in DIVISIONS if d["status"] == "merged")
PLANNED = tuple(d for d in DIVISIONS if d["status"] == "planned")
MERGED_NAMES = tuple(d["name"] for d in MERGED)
PLANNED_NAMES = tuple(d["name"] for d in PLANNED)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {}
for _d in DIVISIONS:
    BY_CODENAME[_d["codename"].lower()] = _d
    BY_CODENAME.setdefault(f"q187-{_d['id']:04d}", _d)  # Q187-0001 alias form
BY_LANE = {lane: tuple(d for d in DIVISIONS if d["lane"] == lane)
           for lane in LANES}
BY_LANE_IDS = {lane: frozenset(d["id"] for d in divs)
               for lane, divs in BY_LANE.items()}

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["lane"], _d["id"])


# --------------------------------------------------------------------------
# Division by GROUP — the wave-offset rule for planned divisions, the
# lane binding for the original 187, the Quantum187 core for the rest.
# --------------------------------------------------------------------------

def wave_group(div_id):
    """The family group a planned division (id >= 188) was generated in.

    Each wave is 187 divisions laid out in the 11 GROUPS in order; the
    within-wave offset picks the group. Verified exhaustively: this
    heading always equals the group bound to the division's lane.
    """
    offset = (div_id - 188) % 187
    acc = 0
    for heading, _lane, size in GROUPS:
        if acc <= offset < acc + size:
            return heading
        acc += size
    raise ValueError(f"offset {offset} outside the 187-division wave")


def group_of(div):
    """The group one division belongs to (11 family groups or the core)."""
    if div["id"] >= 188:
        return wave_group(div["id"])
    return GROUP_BY_LANE.get(div["lane"], CORE_GROUP)


BY_GROUP = {heading: tuple(d for d in DIVISIONS if group_of(d) == heading)
            for heading in GROUP_HEADINGS}
BY_GROUP[CORE_GROUP] = tuple(
    d for d in DIVISIONS if group_of(d) == CORE_GROUP)
BY_GROUP_IDS = {g: frozenset(d["id"] for d in divs)
                for g, divs in BY_GROUP.items()}
ALL_GROUPS = GROUP_HEADINGS + (CORE_GROUP,)


def divisions_in_group(group):
    """O(1) group lookup by heading or by the group's bound lane."""
    key = GROUP_BY_LANE.get(str(group).strip().lower(),
                            str(group).strip())
    return BY_GROUP[key]


# --------------------------------------------------------------------------
# Routing — O(1) by id, name, codename; keyword route; substring search
# --------------------------------------------------------------------------

def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive).

    Codename accepts any zero-padding: Q187-1, Q187-001 and Q187-0001
    all resolve to division 1.
    """
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    if text.startswith("q187-") and text[5:].isdigit():
        return BY_ID.get(int(text[5:]))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_lane(lane):
    """O(1) lane lookup."""
    return BY_LANE[lane]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


def search_divisions(term, limit=50):
    """Substring search over name, focus, lane and keywords.

    Returns (matches, total_count) in id order; matches is capped at
    `limit` entries, total_count is the full hit count.
    """
    text = str(term).strip().lower()
    if not text:
        return [], 0
    hits = [d for d in DIVISIONS
            if text in d["name"].lower() or text in d["focus"]
            or text in d["lane"] or text in d["codename"].lower()
            or any(text in kw for kw in d["keywords"])]
    return hits[:limit], len(hits)


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 9537 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed=SEED):
    """Deterministic per-division model: same shape and cost for all 9537."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "lane": div["lane"],
        "status": div["status"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def lane_model(lane, seed=SEED):
    results = [division_model(d["id"], seed) for d in BY_LANE[lane]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"lane": lane, "title": LANE_TITLES[lane], "mean_score": mean,
            "divisions": results}


def group_model(group, seed=SEED):
    divs = divisions_in_group(group)
    results = [division_model(d["id"], seed) for d in divs]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    heading = GROUP_BY_LANE.get(str(group).strip().lower(), str(group).strip())
    return {"group": heading, "lane": GROUP_LANE.get(heading),
            "mean_score": mean, "divisions": results}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 9537) + 1]
        _ = BY_NAME["qkd-lab"] if i % 2 else BY_LANE["algorithms"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Deterministic cycle — one pass through all 9537 divisions + sha256 receipt
# --------------------------------------------------------------------------

def repo_cycle(seed=SEED):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "merged_run": sum(1 for r in results if r["status"] == "merged"),
            "planned_run": sum(1 for r in results if r["status"] == "planned"),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "lanes": {lane: lane_model(lane, seed)["mean_score"] for lane in LANES},
            "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def _division_lines(divs):
    return [f"  {d['id']:03d} {d['name']:<52} [{d['status']}] {d['purpose']}"
            for d in divs]


def render_divisions():
    lines = ["REPO-DIVISIONX — 9537 divisions: 87 merged + 9450 planned, one repo", ""]
    for lane in LANES:
        lines.append(f"[{LANE_TITLES[lane]}]")
        lines.extend(_division_lines(BY_LANE[lane]))
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_groups():
    lines = ["REPO-DIVISIONX — the 9537 divisions divided by GROUP "
             "(11 family groups + the Quantum187 core)", ""]
    for heading, lane, size in GROUPS:
        divs = BY_GROUP[heading]
        lines.append(f"{heading}  [{lane}] — {len(divs)} divisions "
                     f"({size} per wave)")
    core = BY_GROUP[CORE_GROUP]
    lines.append(f"{CORE_GROUP}  [{' + '.join(CORE_LANES)}] — "
                 f"{len(core)} divisions (founding Quantum187 lanes)")
    total = sum(len(BY_GROUP[g]) for g in ALL_GROUPS)
    lines.append("")
    lines.append(f"Total divided: {total} divisions "
                 f"({len(GROUP_HEADINGS)} groups + core)")
    return "\n".join(lines)


def render_group(group):
    divs = divisions_in_group(group)
    heading = GROUP_BY_LANE.get(str(group).strip().lower(), str(group).strip())
    model = group_model(heading)
    lines = [f"{heading} — {len(divs)} divisions, mean score {model['mean_score']}"]
    lines.extend(_division_lines(divs))
    return "\n".join(lines)


def render_lanes():
    lines = ["REPO-DIVISIONX — the 9537 divisions divided by LANE (14 lanes)", ""]
    for lane in LANES:
        lines.append(f"{lane:<24} {LANE_TITLES[lane]:<42} "
                     f"{len(BY_LANE[lane])} divisions")
    lines.append(f"{'TOTAL':<24} {'':<42} {len(DIVISIONS)} divisions")
    return "\n".join(lines)


def render_merged():
    lines = [f"MERGED — {len(MERGED)} live repos from {SOURCE_ACCOUNT}"]
    lines.extend(_division_lines(MERGED))
    return "\n".join(lines)


def render_planned():
    lines = [f"PLANNED — {len(PLANNED)} new quantum repos to create (registry only, not yet built)"]
    lines.extend(_division_lines(PLANNED))
    return "\n".join(lines)


def render_lane(lane):
    model = lane_model(lane)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:03d} {r['name']:<52} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:03d} {div['name']} ({div['codename']}) — {LANE_TITLES[div['lane']]}",
             f"Group: {group_of(div)} | Lane: {div['lane']}",
             f"Status: {div['status']} | Source group: {div['source_group']}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_search(term):
    hits, total = search_divisions(term)
    lines = [f"SEARCH {term!r} — {total} division(s) match"
             + (f", showing first {len(hits)}" if total > len(hits) else "")]
    lines.extend(_division_lines(hits))
    return "\n".join(lines)


def render_cycle():
    cycle = repo_cycle()
    return (f"Repo-DivisionX cycle: {cycle['divisions_run']} divisions in id order "
            f"({cycle['merged_run']} merged + {cycle['planned_run']} planned), "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


def render_latency():
    lat = latency_self_test()
    return (f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
            f"p95 {lat['p95_us']} us — zero network latency, local lookups measured "
            f"in microseconds (never claimed as literal 0 ms).")


# --------------------------------------------------------------------------
# SANDBOX-API CHAMBER — the sandbox-api merge (sandbox_api.py VERBATIM,
# as carried by OmniData-X). Samples are DATA ONLY: never executed, the
# chamber imports no socket machinery, network attempts are 0 by design.
# The chamber analyses payloads; it never touches the registry.
# --------------------------------------------------------------------------

import sandbox_api as _sandbox


def _analyse_sample(data: bytes) -> dict:
    """Static analysis fn for the chamber: fingerprint markers + word count."""
    text = data.decode("utf-8", "ignore")
    markers = ("Q187-", "division", "sha256", "HOLD", "receipt", "lane")
    return {"fingerprints": [m for m in markers if m in text],
            "node_count": len(text.split())}


def sandbox_run(name="repo-divisionx-sample", data=None):
    """One chamber run. Default sample: this repo's own registry summary."""
    if data is None:
        data = json.dumps(
            {"engine": PROJECT, "divisions": len(DIVISIONS),
             "merged": len(MERGED), "planned": len(PLANNED),
             "receipt": repo_cycle()["sha256"]},
            sort_keys=True).encode("utf-8")
    return _sandbox.detonate_static(name, data, _analyse_sample)


def render_sandbox():
    out = sandbox_run()
    tele = out["telemetry"]
    lines = ["SANDBOX-API CHAMBER — static detonation, data only, never executed",
             f"Sample: {tele['sample']} ({tele['bytes_in']} bytes in, "
             f"{tele['bytes_read']} read)",
             f"sha256: {tele['sha256']}",
             f"Trace: {' -> '.join(tele['trace'])}",
             f"Steps: {tele['steps']} / {tele['step_budget']} "
             f"(budget ok: {tele['budget_ok']})",
             f"Fingerprint hits: {', '.join(tele['fingerprint_hits']) or 'none'}",
             f"FS diff: {tele['fs_diff_count']} file(s) created in the chamber temp dir",
             f"Network attempts: {tele['network_attempts']} "
             f"(blocked by design: {tele['network_blocked_by_design']})",
             f"Sample code executed: {tele['executed_sample_code']}"]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# HONEYPOTX — the HoneypotX merge (honeypotx.py, Darion's log-only
# module). LOG ANALYSIS ONLY: it classifies recorded trap logs, opens
# NO listener, grants NO access and BLOCKS NOTHING — it only logs.
# --------------------------------------------------------------------------

import honeypotx as _honeypot


def honeypot_summary(entries=None):
    """HoneypotX log-only summary over recorded trap-log entries."""
    return _honeypot.honeypotx_summary(entries)


def render_honeypot():
    summary = honeypot_summary()
    lines = ["HONEYPOTX — log-only honeypot chamber (no listener, no blocking)",
             f"Mode: {summary['mode']} | Listener open: {summary['listener_open']} "
             f"| Access granted: {summary['access_granted']}",
             f"Recorded attempts analysed: {summary['attempts']}",
             "By class: " + ", ".join(
                 f"{cls} x{n}" for cls, n in sorted(summary["by_class"].items())),
             f"Top threat score: {summary['top_threat_score']} "
             f"({summary['top_attempt']['path'] if summary['top_attempt'] else 'n/a'})",
             f"Bursts: {len(summary['bursts'])} | Bait sessions recorded: "
             f"{len(summary['bait_sessions'])} (recorded only, access never granted)"]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# SIX CORE LAYER — sits ABOVE the 9537 divisions (not a 9538th division)
# The SIx merge: SIx is the CORE of Repo-DivisionX. Its Neural Core is a
# 5-state machine + legal-transition map with a hash-chained audit
# ledger and 14 HOLD gates — grounded in six/src/
# (neural_core_interface.py, ledger_audit_logger.py) and carried in the
# family form (the OmniData-X / Q187 form): ANY state may return to
# IDLE, self-transitions are illegal, history uses logical ticks.
# --------------------------------------------------------------------------

SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 9537-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Repo-DivisionX SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)

    @property
    def head_hash(self):
        return self.chain[-1]["hash"]


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


class RepoDivisionXCore:
    """SIx Neural Core pattern driving Repo-DivisionX.

    Starts IDLE; history uses logical ticks — never wall clock.
    route_query() walks LISTENING->THINKING->RESPONDING->IDLE;
    run_cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed=SEED):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = repo_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


# SIx's 14 HOLD gates as this engine's gate layer (names modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_discord_connection",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    lines = [
        "SIx CORE — the core layer above Repo-DivisionX's 9537 divisions",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs",
        "  THINKING, LEARNING appends the cycle receipt to the audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        f"Registry: {len(MERGED)} merged + {len(PLANNED)} planned = {len(DIVISIONS)} divisions",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — Gemini Argon 4 Extended Thinking as the DECIDER seat
# Names-only and offline: MAP -> MODEL -> STRESS -> DECIDE, thinking tiers
# 2048/8192/32768, TIGHTEN-ONLY (may only move a verdict PROCEED ->
# CAUTION -> HOLD, never loosen one, never override an SIx HOLD gate),
# sha256 trace. NO live Gemini API call — a deterministic decision model
# over local cycle data; the key name is presence-checked only.
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    key_name = "GEMINI" + "_API_KEY"
    return bool(os.environ.get(key_name))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(), seed=SEED):
    """Offline deterministic DECIDER over a Repo-DivisionX cycle."""
    if cycle is None:
        cycle = repo_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    lane_means = {lane: lane_model(lane, seed)["mean_score"] for lane in LANES}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "merged_run": cycle["merged_run"],
                 "planned_run": cycle["planned_run"],
                 "mean_score": cycle["mean_score"],
                 "lane_means": lane_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 20 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


def council_verdict(seed=SEED, stakes="final", gated_actions=()):
    """The full council picture: SIx core + Argon DECIDER over one cycle."""
    core = RepoDivisionXCore()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "argon": decision}


# --------------------------------------------------------------------------
# ARGON LIVE DOOR — the Gemini live provider wired INTO the Argon
# DECIDER seat above (the proven OmniData-X door pattern): real
# generateContent call code, stdlib urllib only, against the real
# Google Generative Language API. The key VALUE is never in any file:
# it is read from the environment at call time only, and only its
# NAME is recorded here.
#
# Honest status: "live-capable, key-gated / NOT verified-live" — no
# real call has been made with Darion's real key (the key is his,
# owner-only, and was not available to this build). With no key in
# the environment the door is OFF and makes ZERO network attempts
# (tested by monkeypatching urlopen to raise). The response parser
# is tested with MOCKED responses only, labelled mocked wherever
# they are used. Every door call is DECIDER-bound: it runs through
# argon_decide() first, and its final verdict is tighten-only
# against the DECIDER verdict — a Gemini response can never loosen
# it, never raise a score, and never override an SIx HOLD gate.
# Receipts/ledgers carry hashes only — never the key, never the
# prompt text.
# --------------------------------------------------------------------------

GEMINI_DOOR = {
    "provider": "google-gemini",
    "name": "Gemini (Google Generative Language API)",
    "endpoint": "https://generativelanguage.googleapis.com/v1beta",
    "secret_name": "GEMINI_API_KEY",
    "model_env": "GEMINI_MODEL",
    "default_model": "gemini-2.5-flash",
    "status": "live-capable, key-gated",
    "verified_live": False,
    "seat_id": ARGON_SEAT["seat_id"],
    "note": "Real call code wired into the Argon DECIDER seat; "
            "parser tested with MOCKED responses only. NOT "
            "verified-live: Darion's real key was not available "
            "to this build. Add the key (env var locally, repo "
            "secret on GitHub) to open the door.",
}


def _gemini_key():
    """The key value, read from the environment at call time only.
    Never stored, printed or logged anywhere in this engine."""
    return os.environ.get(GEMINI_DOOR["secret_name"])


def _gemini_model():
    return (os.environ.get(GEMINI_DOOR["model_env"])
            or GEMINI_DOOR["default_model"])


def argon_gemini_status():
    """Door status for the Argon seat's live Gemini provider. Key
    presence is read from the environment — presence only; the
    value is never read out."""
    present = bool(_gemini_key())
    return {"provider": GEMINI_DOOR["provider"],
            "name": GEMINI_DOOR["name"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "key_present": present,
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "seat_id": GEMINI_DOOR["seat_id"],
            "seat_role": ARGON_SEAT["role"],
            "state": ("READY -- key present (a live call is NOT yet "
                      "verified)" if present else
                      "OFF -- no key in environment; zero network "
                      "attempts")}


def _gemini_parse(payload):
    """Extract the text from a generateContent response payload.
    Returns None when the payload carries no text part."""
    try:
        parts = payload["candidates"][0]["content"]["parts"]
    except (KeyError, IndexError, TypeError):
        return None
    texts = [p["text"] for p in parts
             if isinstance(p, dict) and "text" in p]
    return "".join(texts) if texts else None


def argon_gemini_generate(prompt, ledger=None, cycle=None,
                          stakes="final", gated_actions=()):
    """One live-door call cycle, bound by the Argon DECIDER seat.

    The DECIDER runs first (argon_decide over the cycle); the door's
    final verdict is tighten-only against that verdict, so a Gemini
    response can never loosen it. No key in the environment -> OFF
    state, ZERO network attempts, and no fabricated response (text
    is None). Key present -> a real generateContent request via
    stdlib urllib, and the parsed text is returned as-is; a
    network/API failure is reported as ERROR, never replaced with
    invented text. When a ledger is given, the cycle is stamped
    with the request hash + response hash ONLY — never the key,
    never the prompt text.
    """
    decision = argon_decide(cycle, stakes=stakes,
                            gated_actions=gated_actions)
    base = {"provider": GEMINI_DOOR["provider"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "seat_id": GEMINI_DOOR["seat_id"],
            "decider_verdict": decision["verdict"],
            "decider_trace_sha256": decision["trace_hash"]}
    key = _gemini_key()
    if not key:
        return {**base, "state": "OFF", "key_present": False,
                "network_attempts": 0, "live_call_made": False,
                "text": None, "final_verdict": decision["verdict"]}
    url = (f"{GEMINI_DOOR['endpoint']}/models/{base['model']}"
           f":generateContent?key={key}")
    body = json.dumps(
        {"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": "application/json"})
    request_hash = hashlib.sha256(prompt.encode()).hexdigest()
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:  # failure is reported, never faked over
        return {**base, "state": "ERROR", "key_present": True,
                "network_attempts": 1, "live_call_made": False,
                "text": None, "error": type(exc).__name__,
                "request_sha256": request_hash,
                "final_verdict": decision["verdict"]}
    text = _gemini_parse(payload)
    result = {**base,
              "state": ("LIVE_RESPONSE" if text is not None
                        else "EMPTY_RESPONSE"),
              "key_present": True, "network_attempts": 1,
              "live_call_made": True, "text": text,
              "request_sha256": request_hash,
              "response_sha256": hashlib.sha256(
                  (text or "").encode()).hexdigest(),
              "final_verdict": tighten_verdict(decision["verdict"],
                                                "PROCEED")}
    if ledger is not None:
        entry = ledger.append_entry({
            "event": "gemini_call", "provider": base["provider"],
            "model": base["model"], "request_sha256": request_hash,
            "response_sha256": result["response_sha256"],
            "live_call_made": True})
        result["ledger_index"] = entry["index"]
        result["ledger_hash"] = entry["hash"]
    return result


class _MockGeminiResponse:
    """Test double for a urllib response — MOCKED, never real."""

    def __init__(self, payload):
        self._body = json.dumps(payload).encode()

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _argon_gemini_mock_probe():
    """Parser + ledger probe over a MOCKED urlopen, through the
    Argon door. Labelled mocked: the canned payload is a test
    double, NOT a model response, and the probe key is a dummy
    string, NOT a real key. Restores the environment and urlopen
    no matter what happens."""
    canned = {"candidates": [{"content": {"parts": [
        {"text": "mocked gemini reply"}]}}]}
    name = GEMINI_DOOR["secret_name"]
    saved_key = os.environ.get(name)
    saved_open = urllib.request.urlopen
    ledger = AuditLedger()
    os.environ[name] = "probe-dummy-not-a-real-key"
    urllib.request.urlopen = (
        lambda req, timeout=None: _MockGeminiResponse(canned))
    try:
        out = argon_gemini_generate("probe prompt", ledger=ledger)
        held = argon_gemini_generate(
            "probe prompt",
            gated_actions=("financial_transaction",))
    finally:
        urllib.request.urlopen = saved_open
        if saved_key is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = saved_key
    return {"mocked": True, "text": out["text"],
            "live_call_made": out["live_call_made"],
            "ledger_verified": ledger.verify(),
            "request_sha256": out.get("request_sha256"),
            "response_sha256": out.get("response_sha256"),
            "hold_final_verdict": held["final_verdict"]}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["REPO-DIVISIONX COUNCIL — SIx core + Argon DECIDER",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Demo
# --------------------------------------------------------------------------

def demo_text():
    lines = ["REPO-DIVISIONX — all 9,537 Q187 divisions in ONE repo: "
             "87 merged + 9,450 planned, divided by group and by lane.",
             "SIx Core + sandbox-api chamber + HoneypotX log-only merged in.",
             "Zero network latency — local in-memory core, measured microsecond lookups.",
             "",
             render_groups(),
             "",
             render_divisions(),
             render_cycle(),
             render_latency(),
             "",
             render_six(),
             "",
             render_council(),
             "",
             render_sandbox(),
             "",
             render_honeypot()]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# MICRO DIVIDER TOOLKIT — micro-partitions over any selection of the
# registry, each shipped with a partition proof (exhaustive, disjoint,
# ordered, receipt-stamped). A SELECTION is all divisions, one group,
# one lane, or a codename range; a DIVIDER cuts it into balanced
# micro-partitions. Pure functions of the registry: same input, same
# partition, same receipt — on every run, on every machine.
# --------------------------------------------------------------------------

def parse_id_range(text):
    """Parse 'A-B' into (lo, hi) ids. A and B may be plain ids (100-500)
    or codenames (Q187-0100-Q187-0500, any zero-padding)."""
    match = re.match(r"^\s*(?:q187-)?(\d+)\s*-\s*(?:q187-)?(\d+)\s*$",
                     str(text), re.IGNORECASE)
    if not match:
        raise ValueError(f"bad range {text!r}: use A-B with ids or "
                         f"codenames, e.g. Q187-0100-Q187-0500")
    lo, hi = int(match.group(1)), int(match.group(2))
    if lo > hi:
        raise ValueError(f"bad range {text!r}: the start is after the end")
    return lo, hi


def select_divisions(kind="all", value=None):
    """A selection of the registry, always in id order."""
    if kind == "all":
        return list(DIVISIONS)
    if kind == "group":
        return list(divisions_in_group(value))
    if kind == "lane":
        if value not in BY_LANE:
            raise ValueError(f"unknown lane {value!r}")
        return list(BY_LANE[value])
    if kind == "range":
        lo, hi = value
        return [d for d in DIVISIONS if lo <= d["id"] <= hi]
    raise ValueError(f"unknown selection kind {kind!r}")


def _ids(divs):
    return [d["id"] for d in divs]


def divide_by_group(sel):
    """Micro-partition: one part per family group (+ Quantum187 core)."""
    parts = {}
    for heading in ALL_GROUPS:
        members = [d for d in sel if group_of(d) == heading]
        if members:
            parts[heading] = _ids(members)
    return parts


def divide_by_lane(sel):
    """Micro-partition: one part per lane (14 lanes)."""
    parts = {}
    for lane in LANES:
        members = [d for d in sel if d["lane"] == lane]
        if members:
            parts[lane] = _ids(members)
    return parts


def divide_by_baseline_band(sel, width=10):
    """Micro-partition: baseline score bands of `width` points."""
    if width < 1:
        raise ValueError("band width must be >= 1")
    bands = {}
    for d in sel:
        lo = (d["baseline"] // width) * width
        bands.setdefault(lo, []).append(d["id"])
    return {f"{lo}-{lo + width - 1}": bands[lo] for lo in sorted(bands)}


def divide_by_alpha(sel):
    """Micro-partition: buckets by the first letter of the name."""
    buckets = {}
    for d in sel:
        letter = d["name"][:1].upper()
        if not letter.isalpha():
            letter = "#"
        buckets.setdefault(letter, []).append(d["id"])
    return {f"prefix {letter}": buckets[letter]
            for letter in sorted(buckets, key=lambda c: (c == "#", c))}


def division_origin(div):
    """Where a division came from: merged, original Quantum187, or a wave."""
    if div["status"] == "merged":
        return "merged"
    if div["id"] <= 187:
        return "original"
    return f"wave-{(div['id'] - 188) // 187 + 2}"


_ORIGIN_LABELS = {"merged": "merged (Quantum187 live repos)",
                  "original": "original planned (Quantum187)"}


def divide_by_wave(sel):
    """Micro-partition: by origin — merged, original planned, per wave."""
    buckets = {}
    for d in sel:
        buckets.setdefault(division_origin(d), []).append(d["id"])

    def order(key):
        if key == "merged":
            return (0, 0)
        if key == "original":
            return (1, 0)
        return (2, int(key.split("-")[1]))

    parts = {}
    for key in sorted(buckets, key=order):
        if key in _ORIGIN_LABELS:
            label = _ORIGIN_LABELS[key]
        else:
            wave = int(key.split("-")[1])
            label = f"wave {wave} (Q187x{wave})"
        parts[label] = buckets[key]
    return parts


def divide_by_parity(sel):
    """Micro-partition: odd ids vs even ids."""
    parts = {}
    odd = [d["id"] for d in sel if d["id"] % 2 == 1]
    even = [d["id"] for d in sel if d["id"] % 2 == 0]
    if odd:
        parts["odd ids"] = odd
    if even:
        parts["even ids"] = even
    return parts


def divide_by_hash_bucket(sel, n):
    """Micro-partition: deterministic sha256(name) mod N buckets —
    stable across runs and machines (no seed, no randomness)."""
    if n < 1:
        raise ValueError("hash-bucket count must be >= 1")
    buckets = {}
    for d in sel:
        bucket = int(hashlib.sha256(
            d["name"].encode("utf-8")).hexdigest(), 16) % n
        buckets.setdefault(bucket, []).append(d["id"])
    return {f"bucket {b}": buckets[b] for b in sorted(buckets)}


def divide_chunks(sel, n):
    """Micro-partition: N balanced contiguous shards (sizes differ by
    at most 1) — the micro-shard planner's cut. N larger than the
    selection yields one division per shard."""
    if n < 1:
        raise ValueError("chunk count must be >= 1")
    if not sel:
        return {}
    parts = min(n, len(sel))
    base, extra = divmod(len(sel), parts)
    out = {}
    idx = 0
    for k in range(parts):
        size = base + (1 if k < extra else 0)
        out[f"shard {k + 1}"] = _ids(sel[idx:idx + size])
        idx += size
    return out


def divide_round_robin(sel, n):
    """Micro-partition: deal the selection into N interleaved piles
    (division i goes to pile i mod N); pile sizes differ by at most 1."""
    if n < 1:
        raise ValueError("pile count must be >= 1")
    piles = {f"pile {k + 1}": [] for k in range(n)}
    for i, d in enumerate(sel):
        piles[f"pile {i % n + 1}"].append(d["id"])
    return piles


def divide_cells(sel, size, per="group"):
    """Micro-partition: subdivide each group (or lane) of the selection
    into contiguous micro-cells of a target size (last cell smaller)."""
    if size < 1:
        raise ValueError("cell size must be >= 1")
    if per not in ("group", "lane"):
        raise ValueError("cells are per 'group' or 'lane'")
    categories = ALL_GROUPS if per == "group" else LANES
    parts = {}
    for cat in categories:
        if per == "group":
            members = [d for d in sel if group_of(d) == cat]
        else:
            members = [d for d in sel if d["lane"] == cat]
        for k in range(0, len(members), size):
            cell = members[k:k + size]
            parts[f"{cat} · cell {k // size + 1}"] = _ids(cell)
    return parts


def slice_windows(sel, window):
    """Micro-partition: contiguous windows of `window` divisions over
    the selection — the codename range slicer's cut. A window larger
    than the selection yields a single window."""
    if window < 1:
        raise ValueError("window size must be >= 1")
    parts = {}
    for k in range(0, len(sel), window):
        chunk = sel[k:k + window]
        label = (f"window {k // window + 1} "
                 f"({chunk[0]['codename']}..{chunk[-1]['codename']})")
        parts[label] = _ids(chunk)
    return parts


def partition_audit(selection, partition):
    """Verify a micro-partition and stamp it with a receipt.

    exhaustive — the parts cover the selection exactly;
    disjoint   — no division appears twice;
    ordered    — ids ascend inside every part;
    receipt    — sha256 over the canonical partition map.
    """
    sel_ids = _ids(selection)
    flat = [i for ids in partition.values() for i in ids]
    sizes = [len(ids) for ids in partition.values()]
    exhaustive = sorted(flat) == sorted(sel_ids)
    disjoint = len(flat) == len(set(flat))
    ordered = all(list(ids) == sorted(ids) for ids in partition.values())
    canonical = json.dumps(partition, sort_keys=True)
    return {"parts": len(partition), "total": len(flat),
            "expected": len(sel_ids),
            "exhaustive": exhaustive, "disjoint": disjoint,
            "ordered": ordered,
            "min_part": min(sizes) if sizes else 0,
            "max_part": max(sizes) if sizes else 0,
            "receipt": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
            "ok": exhaustive and disjoint and ordered}


def micro_audit_battery():
    """The standard audit battery: every divider over all 9,537
    divisions, plus the range slicer over Q187-001..Q187-2000.
    Returns a list of (label, audit) pairs."""
    full = list(DIVISIONS)
    window_sel = select_divisions("range", (1, 2000))
    cases = [
        ("by group", full, divide_by_group(full)),
        ("by lane", full, divide_by_lane(full)),
        ("by baseline-band", full, divide_by_baseline_band(full)),
        ("by alpha", full, divide_by_alpha(full)),
        ("by wave", full, divide_by_wave(full)),
        ("by parity", full, divide_by_parity(full)),
        ("hash-bucket 8", full, divide_by_hash_bucket(full, 8)),
        ("chunks 10", full, divide_chunks(full, 10)),
        ("round-robin 7", full, divide_round_robin(full, 7)),
        ("group cells 250", full, divide_cells(full, 250, "group")),
        ("lane cells 250", full, divide_cells(full, 250, "lane")),
        ("range windows 500", window_sel, slice_windows(window_sel, 500)),
    ]
    return [(label, partition_audit(sel, part)) for label, sel, part in cases]


# The micro toolkit's 10 recommended features — name, what it does, and
# the exact command that runs it (listed by the `features` mode).
MICRO_FEATURES = (
    ("Micro-shard planner",
     "Plan N balanced contiguous shards for any selection — per-shard "
     "counts with first/last codenames.",
     "python main.py micro --chunks 12"),
    ("Codename range slicer",
     "Slice a codename window (Q187-0100–Q187-0500) into fixed-size "
     "windows.",
     "python main.py micro --range Q187-0100-Q187-0500 --window 100"),
    ("Group micro-partitions",
     "Subdivide each of the 11 groups + the Quantum187 core into "
     "micro-cells of a target size.",
     "python main.py micro --cells 100 --per group"),
    ("Lane micro-partitions",
     "Subdivide each of the 14 lanes into micro-cells of a target size.",
     "python main.py micro --cells 100 --per lane"),
    ("Baseline band divider",
     "Partition by baseline score bands (10-point bands by default, "
     "--band-width to change).",
     "python main.py micro --by baseline-band"),
    ("Hash-bucket divider",
     "Deterministic sha256(name) mod N buckets — stable across runs "
     "and machines.",
     "python main.py micro --by hash-bucket 8"),
    ("Alphabetical prefix divider",
     "Buckets by the first letter of the division name.",
     "python main.py micro --by alpha"),
    ("Wave/origin divider",
     "Merged Quantum187 originals vs the original planned set vs each "
     "planned wave, with per-wave counts and slices.",
     "python main.py micro --by wave"),
    ("Round-robin dealer",
     "Deal a selection into N interleaved piles, with a balance proof "
     "(max − min ≤ 1).",
     "python main.py micro --round-robin 6"),
    ("Partition audit",
     "Verify any partition: exhaustive, disjoint, ordered — and stamp "
     "it with a sha256 receipt over the partition map.",
     "python main.py micro audit"),
    ("Division diff",
     "Compare two selections (group / lane / wave / range) — added, "
     "removed and common counts, with codename samples.",
     "python main.py diff --a wave:merged "
     "--b range:Q187-0001-Q187-0187"),
    ("Export planner",
     "A deterministic export manifest (JSON or CSV: count, order, "
     "receipt) for any selection — plan only; writes a file only when "
     "--out names a path inside the repo dir.",
     "python main.py export --select lane:sensing --format json"),
    ("Duplicate & collision scanner",
     "Scan every name and codename in the registry for exact and "
     "case-insensitive collisions — comes back clean on the real "
     "registry.",
     "python main.py collisions"),
    ("Codename gap finder",
     "Find missing id ranges across Q187-001…Q187-9537 — zero gaps on "
     "the real registry.",
     "python main.py gaps"),
    ("Lane balance report",
     "Per-lane counts with max / min / mean and the imbalance ratio "
     "across the 14 lanes.",
     "python main.py balance"),
    ("Group × lane coverage matrix",
     "The full coverage matrix: 11 groups + the Quantum187 core × 14 "
     "lanes, row and column totals summing to 9,537.",
     "python main.py matrix"),
    ("Baseline statistics",
     "Mean / median / min / max baseline per group and per lane, "
     "deterministic.",
     "python main.py baselines"),
    ("Ranker",
     "Top-N and bottom-N divisions by baseline score, ties broken "
     "stably by id.",
     "python main.py rank --top 10"),
    ("Name pattern search",
     "Count and list divisions whose names match a prefix, substring "
     "or suffix pattern (with a case-insensitive option).",
     "python main.py pattern --prefix Quantum"),
    ("Selection composer",
     "Union, intersection or difference of two selections, with "
     "counts and a partition-style proof.",
     "python main.py compose --a lane:hardware --b lane:sensing "
     "--op union"),
    ("Deterministic sampler",
     "A seeded sample of N divisions from any selection — same seed, "
     "same sample, every run.",
     "python main.py sample --n 10 --seed 42"),
    ("Rotation scheduler",
     "A deterministic rotation plan over a micro-partition: one shard "
     "per day, with the day → shard mapping.",
     "python main.py rotation --chunks 7 --start 2027-01-01"),
    ("Registry health report",
     "One-shot integrity summary: totals, group/lane sums, collision "
     "scan, gap scan, receipt match — and a verdict line.",
     "python main.py health"),
    ("Migration planner",
     "Plan-only moves of divisions between groups/lanes: counts "
     "before/after; the registry and its receipt are never mutated.",
     "python main.py migrate --from lane:hardware --to lane:sensing "
     "--count 25"),
    ("Receipt chain verifier",
     "Chain the cycle receipt together with every partition-audit "
     "receipt and verify each link reproduces from its partition map.",
     "python main.py verify-chain"),
)


def _micro_selection(args):
    """Resolve the CLI selection flags into (label, divisions)."""
    if args.sel_group is not None:
        try:
            divs = divisions_in_group(args.sel_group)
        except KeyError:
            raise ValueError(
                f"unknown group {args.sel_group!r}. Groups: "
                f"{', '.join(ALL_GROUPS)} (or a bound lane name)")
        heading = GROUP_BY_LANE.get(str(args.sel_group).strip().lower(),
                                    str(args.sel_group).strip())
        return f"group {heading}", list(divs)
    if args.sel_lane is not None:
        lane = args.sel_lane.lower()
        if lane not in BY_LANE:
            raise ValueError(f"unknown lane {args.sel_lane!r}. "
                             f"Lanes: {', '.join(LANES)}")
        return f"lane {lane}", list(BY_LANE[lane])
    if args.sel_range is not None:
        lo, hi = parse_id_range(args.sel_range)
        return (f"range Q187-{lo:03d}..Q187-{hi:03d}",
                select_divisions("range", (lo, hi)))
    return "all divisions", list(DIVISIONS)


_BY_CATEGORICAL = ("group", "lane", "baseline-band", "alpha", "wave",
                   "parity")
_BY_PARAMETERIZED = ("hash-bucket", "chunks", "round-robin")


def _micro_partition(args, sel):
    """Resolve the CLI divider flags into (label, partition).

    Two grammars, one toolkit: the parameterized dividers work as
    standalone flags (--hash-bucket 8, --chunks 12, --round-robin 6)
    and in the --by form (--by hash-bucket 8); the categorical ones
    work via --by (group, lane, baseline-band, alpha, wave, parity)
    or the --parity flag.
    """
    by, by_n = None, None
    if args.by:
        by = args.by[0].lower()
        if by not in _BY_CATEGORICAL + _BY_PARAMETERIZED:
            raise ValueError(
                f"unknown divider {args.by[0]!r}: use one of "
                f"{', '.join(_BY_CATEGORICAL)}, or hash-bucket N, "
                f"chunks N, round-robin N")
        if len(args.by) > 1:
            try:
                by_n = int(args.by[1])
            except ValueError:
                raise ValueError(
                    f"divider {by!r} takes a numeric count, got "
                    f"{args.by[1]!r}")
        if by in _BY_PARAMETERIZED and by_n is None:
            raise ValueError(
                f"divider {by!r} needs a count, e.g. --by {by} 8")
        if by in _BY_CATEGORICAL and by_n is not None:
            raise ValueError(f"divider {by!r} takes no count")
    if args.hash_bucket is not None or by == "hash-bucket":
        n = args.hash_bucket if args.hash_bucket is not None else by_n
        return (f"hash-bucket {n}", divide_by_hash_bucket(sel, n))
    if (args.chunks is not None or args.shards is not None
            or by == "chunks"):
        n = (args.chunks if args.chunks is not None
             else args.shards if args.shards is not None else by_n)
        return f"chunks {n} (shard plan)", divide_chunks(sel, n)
    if args.round_robin is not None or by == "round-robin":
        n = args.round_robin if args.round_robin is not None else by_n
        return f"round-robin {n}", divide_round_robin(sel, n)
    if args.cells is not None:
        return (f"cells of {args.cells} per {args.per}",
                divide_cells(sel, args.cells, args.per))
    if args.window is not None:
        return f"windows of {args.window}", slice_windows(sel, args.window)
    if args.parity or by == "parity":
        return "by parity", divide_by_parity(sel)
    by = by or "group"
    if by == "group":
        return "by group", divide_by_group(sel)
    if by == "lane":
        return "by lane", divide_by_lane(sel)
    if by == "baseline-band":
        return (f"by baseline-band (width {args.band_width})",
                divide_by_baseline_band(sel, args.band_width))
    if by == "alpha":
        return "by alpha", divide_by_alpha(sel)
    return "by wave", divide_by_wave(sel)


def render_micro(args):
    sel_label, sel = _micro_selection(args)
    div_label, partition = _micro_partition(args, sel)
    audit = partition_audit(sel, partition)
    lines = [f"MICRO DIVIDER — selection: {sel_label} ({len(sel)} divisions) "
             f"| divider: {div_label}", ""]
    for label, ids in partition.items():
        if ids:
            span = (f"{BY_ID[ids[0]]['codename']} .. "
                    f"{BY_ID[ids[-1]]['codename']}")
        else:
            span = "(empty)"
        lines.append(f"  {label:<58} {len(ids):>5} divisions  {span}")
    lines.append("")
    lines.append(
        f"PARTITION PROOF — parts {audit['parts']} · total "
        f"{audit['total']}/{audit['expected']} · exhaustive "
        f"{'YES' if audit['exhaustive'] else 'NO'} · disjoint "
        f"{'YES' if audit['disjoint'] else 'NO'} · ordered "
        f"{'YES' if audit['ordered'] else 'NO'} · part sizes min "
        f"{audit['min_part']} / max {audit['max_part']}")
    lines.append(f"Audit receipt sha256: {audit['receipt']}")
    return "\n".join(lines)


def render_single_audit(sel_label, div_label, audit):
    lines = [f"MICRO PARTITION AUDIT — selection: {sel_label} "
             f"| divider: {div_label}", "",
             f"  parts {audit['parts']} · total "
             f"{audit['total']}/{audit['expected']} · exhaustive "
             f"{'YES' if audit['exhaustive'] else 'NO'} · disjoint "
             f"{'YES' if audit['disjoint'] else 'NO'} · ordered "
             f"{'YES' if audit['ordered'] else 'NO'} · part sizes min "
             f"{audit['min_part']} / max {audit['max_part']}",
             f"  Audit receipt sha256: {audit['receipt']}", "",
             f"AUDIT {'PASSED' if audit['ok'] else 'FAILED'} — the "
             f"partition is exhaustive, disjoint and ordered, stamped "
             f"with its sha256 receipt."]
    return "\n".join(lines)


def render_micro_audit(battery=None):
    if battery is None:
        battery = micro_audit_battery()
    lines = ["MICRO PARTITION AUDIT — every divider over all 9,537 divisions "
             "(+ the range slicer over Q187-001..Q187-2000)", ""]
    for label, audit in battery:
        lines.append(
            f"  {label:<20} parts {audit['parts']:>3} · total "
            f"{audit['total']}/{audit['expected']} · exhaustive "
            f"{'YES' if audit['exhaustive'] else 'NO'} · disjoint "
            f"{'YES' if audit['disjoint'] else 'NO'} · ordered "
            f"{'YES' if audit['ordered'] else 'NO'} · receipt "
            f"{audit['receipt'][:16]}…")
    all_ok = all(audit["ok"] for _label, audit in battery)
    lines.append("")
    lines.append(f"AUDIT {'PASSED' if all_ok else 'FAILED'} — "
                 f"{len(battery)} dividers proven: every partition is "
                 f"exhaustive, disjoint and ordered, each stamped with "
                 f"its own sha256 receipt.")
    return "\n".join(lines)


def render_features():
    lines = ["REPO-DIVISIONX — the micro toolkit's 25 recommended features",
             ""]
    for i, (name, blurb, command) in enumerate(MICRO_FEATURES, 1):
        lines.append(f"{i:>2}. {name} — {blurb}")
        lines.append(f"     $ {command}")
    lines.append("")
    lines.append("Every partition ships with a partition proof — run "
                 "`python main.py micro audit` for the full battery.")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# SELECTION SPECS — one grammar shared by diff / export / compose /
# sample / migrate:  all | group:<heading-or-lane> | lane:<lane> |
# range:<A-B> | wave:<merged|original|N>
# --------------------------------------------------------------------------

def parse_selection_spec(spec):
    """Parse a selection spec into (label, divisions in id order)."""
    text = str(spec).strip()
    if text in ("", "all"):
        return "all divisions", list(DIVISIONS)
    kind, sep, value = text.partition(":")
    kind, value = kind.strip().lower(), value.strip()
    if not sep or not value:
        raise ValueError(
            f"bad selection spec {spec!r}: use all, group:<name>, "
            f"lane:<lane>, range:<A-B> or wave:<merged|original|N>")
    if kind == "group":
        try:
            divs = divisions_in_group(value)
        except KeyError:
            raise ValueError(
                f"unknown group {value!r} in spec {spec!r}")
        heading = GROUP_BY_LANE.get(value.lower(), value)
        return f"group {heading}", list(divs)
    if kind == "lane":
        lane = value.lower()
        if lane not in BY_LANE:
            raise ValueError(f"unknown lane {value!r} in spec {spec!r}")
        return f"lane {lane}", list(BY_LANE[lane])
    if kind == "range":
        lo, hi = parse_id_range(value)
        return (f"range Q187-{lo:03d}..Q187-{hi:03d}",
                select_divisions("range", (lo, hi)))
    if kind == "wave":
        key = value.lower()
        if key.isdigit():
            key = f"wave-{key}"
        if key not in ("merged", "original") \
                and not (key.startswith("wave-")
                         and key[5:].isdigit()):
            raise ValueError(
                f"bad wave {value!r} in spec {spec!r}: merged, "
                f"original, or a wave number (2..51)")
        return (f"wave {key}",
                [d for d in DIVISIONS if division_origin(d) == key])
    raise ValueError(
        f"bad selection spec {spec!r}: use all, group:<name>, "
        f"lane:<lane>, range:<A-B> or wave:<merged|original|N>")


# --------------------------------------------------------------------------
# FEATURES 11-25 — diff, export, scans, reports, ranker, pattern search,
# composer, sampler, rotation, health, migration, receipt chain. All
# plan-only or read-only: none of them mutates the registry or its
# receipt (the migration planner least of all — it only plans).
# --------------------------------------------------------------------------

def diff_selections(a_divs, b_divs):
    """Compare two selections: counts + samples for only-A (removed),
    only-B (added) and common divisions."""
    a_ids = {d["id"] for d in a_divs}
    b_ids = {d["id"] for d in b_divs}
    only_a = sorted(a_ids - b_ids)
    only_b = sorted(b_ids - a_ids)
    common = sorted(a_ids & b_ids)

    def samples(ids, k=5):
        return [BY_ID[i]["codename"] for i in ids[:k]]

    return {"a_count": len(a_ids), "b_count": len(b_ids),
            "common": len(common), "only_a": len(only_a),
            "only_b": len(only_b), "common_ids": common,
            "only_a_ids": only_a, "only_b_ids": only_b,
            "common_samples": samples(common),
            "only_a_samples": samples(only_a),
            "only_b_samples": samples(only_b)}


def render_diff(a_label, a_divs, b_label, b_divs):
    diff = diff_selections(a_divs, b_divs)
    lines = [f"DIVISION DIFF — A: {a_label} ({diff['a_count']}) "
             f"vs B: {b_label} ({diff['b_count']})", "",
             f"  common to both : {diff['common']:>5}  "
             f"{' '.join(diff['common_samples'])}",
             f"  only in A      : {diff['only_a']:>5}  "
             f"{' '.join(diff['only_a_samples'])}",
             f"  only in B      : {diff['only_b']:>5}  "
             f"{' '.join(diff['only_b_samples'])}", "",
             f"Reading A -> B: {diff['only_b']} added, "
             f"{diff['only_a']} removed, {diff['common']} unchanged."]
    return "\n".join(lines)


def export_plan(label, divs, fmt="json"):
    """A deterministic export manifest for a selection: count, order
    (ids ascending) and a sha256 receipt over the manifest core.
    Returns (text, receipt). Planning only — nothing is written here."""
    ids = [d["id"] for d in divs]
    core = {"project": PROJECT, "selection": label,
            "count": len(ids), "ids": ids}
    receipt = hashlib.sha256(
        json.dumps(core, sort_keys=True).encode("utf-8")).hexdigest()
    if fmt == "json":
        manifest = dict(core)
        manifest["order"] = "id ascending"
        manifest["first"] = divs[0]["codename"] if divs else None
        manifest["last"] = divs[-1]["codename"] if divs else None
        manifest["receipt"] = receipt
        return json.dumps(manifest, indent=2, sort_keys=True), receipt
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["id", "codename", "name", "lane", "group",
                         "baseline", "status"])
        for d in divs:
            writer.writerow([d["id"], d["codename"], d["name"],
                             d["lane"], group_of(d), d["baseline"],
                             d["status"]])
        buf.write(f"# count {len(ids)} · receipt sha256 {receipt}\n")
        return buf.getvalue(), receipt
    raise ValueError(f"unknown export format {fmt!r}: json or csv")


def _duplicates(values):
    seen, dups = set(), set()
    for v in values:
        if v in seen:
            dups.add(v)
        seen.add(v)
    return sorted(dups)


def collision_scan():
    """Exact + case-insensitive duplicate scan over names/codenames."""
    names = [d["name"] for d in DIVISIONS]
    codes = [d["codename"] for d in DIVISIONS]
    result = {
        "name_exact": _duplicates(names),
        "name_casefold": _duplicates([n.lower() for n in names]),
        "codename_exact": _duplicates(codes),
        "codename_casefold": _duplicates([c.lower() for c in codes]),
    }
    result["clean"] = not any(result.values())
    return result


def render_collisions():
    scan = collision_scan()
    lines = ["COLLISION SCAN — exact + case-insensitive duplicates over "
             f"{len(DIVISIONS)} names and {len(DIVISIONS)} codenames", ""]
    for key in ("name_exact", "name_casefold", "codename_exact",
                "codename_casefold"):
        hits = scan[key]
        lines.append(f"  {key:<18} {len(hits)} collision(s)"
                     + (f": {', '.join(hits[:5])}" if hits else ""))
    lines.append("")
    lines.append("SCAN CLEAN — no collisions anywhere in the registry."
                 if scan["clean"] else
                 "SCAN FOUND COLLISIONS — see above.")
    return "\n".join(lines)


def gap_scan():
    """Missing id ranges across the codename space Q187-001..Q187-9537,
    plus codename/id mismatches."""
    max_id = max(BY_ID)
    missing = [i for i in range(1, max_id + 1) if i not in BY_ID]
    ranges = []
    for i in missing:
        if ranges and i == ranges[-1][1] + 1:
            ranges[-1][1] = i
        else:
            ranges.append([i, i])
    mismatches = [d["id"] for d in DIVISIONS
                  if int(d["codename"].split("-")[1]) != d["id"]]
    return {"max_id": max_id, "present": len(BY_ID),
            "missing": missing,
            "ranges": [tuple(r) for r in ranges],
            "gaps": len(ranges), "codename_mismatches": mismatches}


def render_gaps():
    scan = gap_scan()
    lines = [f"GAP SCAN — codename space Q187-001..Q187-{scan['max_id']}",
             "",
             f"  present ids         : {scan['present']}",
             f"  missing ids         : {len(scan['missing'])}",
             f"  missing ranges      : {scan['gaps']}",
             f"  codename mismatches : {len(scan['codename_mismatches'])}",
             ""]
    if scan["gaps"] == 0 and not scan["codename_mismatches"]:
        lines.append("ZERO GAPS — the codename line is unbroken from "
                     "Q187-001 to Q187-9537.")
    else:
        for lo, hi in scan["ranges"]:
            lines.append(f"  gap: Q187-{lo:03d}..Q187-{hi:03d}")
    return "\n".join(lines)


def lane_balance():
    """Per-lane counts with max/min/mean and the imbalance ratio."""
    counts = {lane: len(BY_LANE[lane]) for lane in LANES}
    values = list(counts.values())
    return {"counts": counts, "max": max(values), "min": min(values),
            "mean": round(statistics.mean(values), 2),
            "ratio": round(max(values) / min(values), 3)}


def render_balance():
    bal = lane_balance()
    lines = ["LANE BALANCE REPORT — the 9,537 divisions across 14 lanes",
             ""]
    for lane in LANES:
        lines.append(f"  {lane:<24} {bal['counts'][lane]:>5} divisions")
    lines.append("")
    lines.append(f"  max {bal['max']} · min {bal['min']} · mean "
                 f"{bal['mean']} · imbalance ratio {bal['ratio']} "
                 f"(max/min)")
    return "\n".join(lines)


def coverage_matrix():
    """The group × lane coverage matrix with row/column totals."""
    matrix = {}
    for group in ALL_GROUPS:
        gids = BY_GROUP_IDS[group]
        matrix[group] = {lane: len(gids & BY_LANE_IDS[lane])
                         for lane in LANES}
    row_totals = {g: sum(matrix[g].values()) for g in ALL_GROUPS}
    col_totals = {lane: sum(matrix[g][lane] for g in ALL_GROUPS)
                  for lane in LANES}
    return {"matrix": matrix, "row_totals": row_totals,
            "col_totals": col_totals, "total": sum(row_totals.values())}


def render_matrix():
    cov = coverage_matrix()
    codes = {lane: f"L{i + 1:02d}" for i, lane in enumerate(LANES)}
    lines = ["GROUP × LANE COVERAGE MATRIX — 12 groups × 14 lanes", "",
             f"  {'group':<34}" + "".join(
                 f"{codes[lane]:>6}" for lane in LANES) + f"{'TOTAL':>7}"]
    for group in ALL_GROUPS:
        lines.append(
            f"  {group:<34}"
            + "".join(f"{cov['matrix'][group][lane]:>6}" for lane in LANES)
            + f"{cov['row_totals'][group]:>7}")
    lines.append(
        f"  {'TOTAL':<34}"
        + "".join(f"{cov['col_totals'][lane]:>6}" for lane in LANES)
        + f"{cov['total']:>7}")
    lines.append("")
    for lane in LANES:
        lines.append(f"  {codes[lane]} = {lane}")
    lines.append(f"Grand total: {cov['total']} divisions — rows and "
                 f"columns both sum to the registry.")
    return "\n".join(lines)


def _baseline_stats(values):
    return {"count": len(values),
            "mean": round(statistics.mean(values), 2),
            "median": statistics.median(values),
            "min": min(values), "max": max(values)}


def baseline_stats():
    """Baseline mean/median/min/max per group and per lane."""
    return {
        "per_group": {g: _baseline_stats(
            [d["baseline"] for d in BY_GROUP[g]]) for g in ALL_GROUPS},
        "per_lane": {lane: _baseline_stats(
            [d["baseline"] for d in BY_LANE[lane]]) for lane in LANES},
    }


def render_baselines():
    stats = baseline_stats()
    lines = ["BASELINE STATISTICS — per group and per lane", "",
             "  BY GROUP"]
    for group in ALL_GROUPS:
        s = stats["per_group"][group]
        lines.append(f"  {group:<34} n={s['count']:>5} · mean "
                     f"{s['mean']:.2f} · median {s['median']} · min "
                     f"{s['min']} · max {s['max']}")
    lines.append("")
    lines.append("  BY LANE")
    for lane in LANES:
        s = stats["per_lane"][lane]
        lines.append(f"  {lane:<24} n={s['count']:>5} · mean "
                     f"{s['mean']:.2f} · median {s['median']} · min "
                     f"{s['min']} · max {s['max']}")
    return "\n".join(lines)


def rank_divisions(n=10, bottom=False):
    """Top-N (or bottom-N) divisions by baseline; ties broken by id."""
    if bottom:
        ordered = sorted(DIVISIONS,
                         key=lambda d: (d["baseline"], d["id"]))
    else:
        ordered = sorted(DIVISIONS,
                         key=lambda d: (-d["baseline"], d["id"]))
    return ordered[:n]


def _rank_lines(divs, start=1):
    return [f"  {i:>3}. {d['codename']}  baseline {d['baseline']:>3}  "
            f"{d['name']} [{d['lane']}]"
            for i, d in enumerate(divs, start)]


def render_rank(top_n=None, bottom_n=None):
    lines = ["RANKER — divisions by baseline score (ties by id)", ""]
    if top_n is not None:
        lines.append(f"  TOP {top_n}")
        lines.extend(_rank_lines(rank_divisions(top_n)))
        lines.append("")
    if bottom_n is not None:
        lines.append(f"  BOTTOM {bottom_n}")
        lines.extend(_rank_lines(rank_divisions(bottom_n, bottom=True)))
        lines.append("")
    return "\n".join(lines).rstrip()


def pattern_search(prefix=None, substring=None, suffix=None,
                   ignore_case=False, limit=50):
    """Count + list divisions whose NAME matches all given patterns.
    Returns (matches capped at `limit`, total count)."""
    if prefix is None and substring is None and suffix is None:
        raise ValueError("give at least one of prefix / substring / suffix")

    def norm(text):
        return text.lower() if ignore_case else text

    hits = []
    for d in DIVISIONS:
        name = norm(d["name"])
        if prefix is not None and not name.startswith(norm(prefix)):
            continue
        if substring is not None and norm(substring) not in name:
            continue
        if suffix is not None and not name.endswith(norm(suffix)):
            continue
        hits.append(d)
    return hits[:limit], len(hits)


def render_pattern(prefix, substring, suffix, ignore_case, limit=50):
    hits, total = pattern_search(prefix, substring, suffix,
                                 ignore_case, limit)
    pats = [f"{k}={v!r}" for k, v in
            (("prefix", prefix), ("substring", substring),
             ("suffix", suffix)) if v is not None]
    lines = [f"PATTERN SEARCH — {' · '.join(pats)}"
             f"{' · case-insensitive' if ignore_case else ''}",
             f"  {total} division(s) match"
             + (f", showing first {len(hits)}" if total > len(hits)
                else "")]
    lines.extend(_division_lines(hits))
    return "\n".join(lines)


def compose_selections(a_divs, b_divs, op):
    """Union / intersection / difference of two selections, with a
    partition-style proof (the set identity must hold exactly)."""
    a_ids = {d["id"] for d in a_divs}
    b_ids = {d["id"] for d in b_divs}
    common = len(a_ids & b_ids)
    if op == "union":
        result = sorted(a_ids | b_ids)
        identity = len(a_ids) + len(b_ids) - common == len(result)
    elif op == "intersection":
        result = sorted(a_ids & b_ids)
        identity = len(result) == common
    elif op == "difference":
        result = sorted(a_ids - b_ids)
        identity = len(a_ids) - common == len(result)
    else:
        raise ValueError(f"unknown compose op {op!r}")
    receipt = hashlib.sha256(
        json.dumps(result).encode("utf-8")).hexdigest()
    return {"divs": [BY_ID[i] for i in result],
            "proof": {"a": len(a_ids), "b": len(b_ids),
                      "common": common, "result": len(result),
                      "identity": identity, "receipt": receipt}}


def render_compose(a_label, a_divs, b_label, b_divs, op):
    comp = compose_selections(a_divs, b_divs, op)
    proof = comp["proof"]
    lines = [f"SELECTION COMPOSER — {op}: A = {a_label}, B = {b_label}",
             "",
             f"  |A| {proof['a']} · |B| {proof['b']} · |A∩B| "
             f"{proof['common']} · |result| {proof['result']}",
             f"  set identity holds: "
             f"{'YES' if proof['identity'] else 'NO'}",
             f"  result receipt sha256: {proof['receipt']}",
             ""]
    lines.extend(_division_lines(comp["divs"][:20]))
    if len(comp["divs"]) > 20:
        lines.append(f"  … and {len(comp['divs']) - 20} more")
    return "\n".join(lines)


def deterministic_sample(divs, n, seed="42"):
    """A seeded sample: rank by sha256(seed:codename), take the first
    n, present in id order. Same seed -> same sample, every run."""
    if n < 0:
        raise ValueError("sample size must be >= 0")
    ranked = sorted(
        divs,
        key=lambda d: hashlib.sha256(
            f"{seed}:{d['codename']}".encode("utf-8")).hexdigest())
    picked = ranked[:min(n, len(ranked))]
    return sorted(picked, key=lambda d: d["id"])


def render_sample(label, divs, n, seed):
    picked = deterministic_sample(divs, n, seed)
    lines = [f"DETERMINISTIC SAMPLE — {len(picked)} of {len(divs)} "
             f"divisions from {label} (seed {seed!r})",
             "  Same seed, same sample — ranked by sha256(seed:codename),"
             " shown in id order."]
    lines.extend(_division_lines(picked))
    return "\n".join(lines)


def rotation_plan(partition, start="2027-01-01"):
    """One part per day over a micro-partition, from `start` (ISO
    date). Deterministic: same partition + start -> same plan."""
    start_date = datetime.date.fromisoformat(str(start))
    plan = []
    for i, (label, ids) in enumerate(partition.items()):
        day = start_date + datetime.timedelta(days=i)
        plan.append({"day": i + 1, "date": day.isoformat(), "part": label,
                     "count": len(ids),
                     "first": BY_ID[ids[0]]["codename"] if ids else None,
                     "last": BY_ID[ids[-1]]["codename"] if ids else None})
    return plan


def render_rotation(partition, start, div_label):
    plan = rotation_plan(partition, start)
    total = sum(p["count"] for p in plan)
    lines = [f"ROTATION PLAN — {div_label}: one part per day from "
             f"{start}, {len(plan)} days, {total} divisions", ""]
    for p in plan:
        span = f"{p['first']} .. {p['last']}" if p["first"] else "(empty)"
        lines.append(f"  day {p['day']:>3} · {p['date']} · "
                     f"{p['part']:<40} {p['count']:>5} divisions  {span}")
    return "\n".join(lines)


def health_report():
    """One-shot registry integrity summary with a verdict line."""
    cycle = repo_cycle()
    collisions = collision_scan()
    gaps = gap_scan()
    checks = {
        "total is 9537": len(DIVISIONS) == 9537,
        "merged 87 / planned 9450": len(MERGED) == 87
        and len(PLANNED) == 9450,
        "group buckets sum to 9537":
            sum(len(BY_GROUP[g]) for g in ALL_GROUPS) == 9537,
        "lane buckets sum to 9537":
            sum(len(BY_LANE[lane]) for lane in LANES) == 9537,
        "collision scan clean": collisions["clean"],
        "gap scan zero": gaps["gaps"] == 0
        and not gaps["codename_mismatches"],
        "cycle receipt matches the registry receipt":
            cycle["sha256"] == EXPECTED_CYCLE_RECEIPT,
    }
    return {"checks": checks, "receipt": cycle["sha256"],
            "collisions": collisions, "gaps": gaps,
            "verdict": "PASS" if all(checks.values()) else "FAIL"}


def render_health():
    report = health_report()
    lines = ["REGISTRY HEALTH REPORT — Repo-DivisionX integrity, one shot",
             ""]
    for name, ok in report["checks"].items():
        lines.append(f"  {'✓' if ok else '✗'} {name}")
    lines.append("")
    lines.append(f"  cycle receipt sha256: {report['receipt']}")
    lines.append(f"HEALTH VERDICT: {report['verdict']}")
    return "\n".join(lines)


def migration_plan(from_label, from_divs, to_label, to_divs, count):
    """PLAN-ONLY moves: the first `count` divisions of the source
    selection would move to the target. Counts before/after are pure
    set arithmetic — the registry is never touched."""
    if count < 0:
        raise ValueError("move count must be >= 0")
    moved = list(from_divs[:count])
    moved_ids = {d["id"] for d in moved}
    from_ids = {d["id"] for d in from_divs}
    to_ids = {d["id"] for d in to_divs}
    return {"from_label": from_label, "to_label": to_label,
            "moved": [d["codename"] for d in moved],
            "moved_count": len(moved),
            "from_before": len(from_ids),
            "from_after": len(from_ids - moved_ids),
            "to_before": len(to_ids),
            "to_after": len(to_ids | moved_ids),
            "total_before": len(DIVISIONS),
            "total_after": len(DIVISIONS),
            "plan_only": True}


def render_migration(plan):
    lines = [f"MIGRATION PLAN — move {plan['moved_count']} divisions "
             f"from {plan['from_label']} to {plan['to_label']}", "",
             f"  source: {plan['from_before']} -> {plan['from_after']}",
             f"  target: {plan['to_before']} -> {plan['to_after']}",
             f"  registry total: {plan['total_before']} -> "
             f"{plan['total_after']} (unchanged)",
             f"  moving: {' '.join(plan['moved'][:10])}"
             + (f" … +{plan['moved_count'] - 10} more"
                if plan["moved_count"] > 10 else ""),
             "",
             "PLAN ONLY — nothing was moved; the registry and its "
             "cycle receipt are untouched."]
    return "\n".join(lines)


def receipt_chain():
    """Chain the cycle receipt with every partition-audit receipt:
    link k = sha256(previous link : audit receipt k). Verified by
    rebuilding the whole battery and confirming every audit receipt
    reproduces from its partition map."""
    cycle = repo_cycle()
    battery = micro_audit_battery()
    chain = cycle["sha256"]
    steps = [{"label": "cycle receipt", "receipt": chain, "chain": chain}]
    for label, audit in battery:
        chain = hashlib.sha256(
            f"{chain}:{audit['receipt']}".encode("utf-8")).hexdigest()
        steps.append({"label": label, "receipt": audit["receipt"],
                      "chain": chain})
    rebuilt = micro_audit_battery()
    reproducible = ([a["receipt"] for _l, a in battery]
                    == [a["receipt"] for _l, a in rebuilt])
    cycle_ok = cycle["sha256"] == EXPECTED_CYCLE_RECEIPT
    return {"cycle_receipt": cycle["sha256"], "steps": steps,
            "chain_receipt": chain, "reproducible": reproducible,
            "cycle_matches_expected": cycle_ok,
            "verified": reproducible and cycle_ok}


def render_chain():
    chain = receipt_chain()
    lines = ["RECEIPT CHAIN — cycle receipt + every partition-audit "
             "receipt, chained", ""]
    for step in chain["steps"]:
        lines.append(f"  {step['label']:<20} receipt "
                     f"{step['receipt'][:16]}… -> chain "
                     f"{step['chain'][:16]}…")
    lines.append("")
    lines.append(f"  final chain receipt sha256: "
                 f"{chain['chain_receipt']}")
    lines.append(f"  every audit receipt reproduces from its partition "
                 f"map: {'YES' if chain['reproducible'] else 'NO'}")
    lines.append(f"CHAIN {'VERIFIED' if chain['verified'] else 'BROKEN'}"
                 f" — {len(chain['steps'])} links, anchored on the "
                 f"cycle receipt.")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (19074) + core checks + micro proofs
# --------------------------------------------------------------------------

EXPECTED_LANE_COUNTS = {
    "algorithms": 1019, "error-correction": 815, "quantum-information": 20,
    "hardware": 1024, "photonics-networks": 919, "sensing": 813,
    "materials-many-body": 1133, "quantum-ai": 704, "crypto-security": 814,
    "simulation-core": 6, "physics-frontier": 768, "adjacent-systems": 2,
    "chemistry-simulation": 800, "control-software": 700,
}


def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core registry checks — the 87 / 9450 / 9537 contract
    check("registry has exactly 9537 divisions", len(DIVISIONS) == 9537)
    check("exactly 87 merged divisions", len(MERGED) == 87)
    check("exactly 9450 planned divisions", len(PLANNED) == 9450)
    check("merged source groups A 57 / B 23 / C 7",
          sum(1 for d in MERGED if d["source_group"] == "A") == 57
          and sum(1 for d in MERGED if d["source_group"] == "B") == 23
          and sum(1 for d in MERGED if d["source_group"] == "C") == 7)
    check("ids are sequential 1..9537",
          [d["id"] for d in DIVISIONS] == list(range(1, 9538)))
    check("names are unique", len({d["name"] for d in DIVISIONS}) == 9537)
    check("codenames are unique",
          len({d["codename"] for d in DIVISIONS}) == 9537)
    check("every division has the full 14-key shape",
          all(set(DIVISION_KEYS) <= set(d) and len(d) == 14 for d in DIVISIONS))
    check("lane counts match the Q187x51 registry exactly",
          {lane: len(BY_LANE[lane]) for lane in LANES} == EXPECTED_LANE_COUNTS)
    check("lane counts sum to 9537",
          sum(len(BY_LANE[lane]) for lane in LANES) == 9537)
    check("each family group's divisions equal its bound lane's divisions",
          all(BY_GROUP_IDS[h] == BY_LANE_IDS[lane] for h, lane, _s in GROUPS))
    check("Quantum187 core equals the 3 founding lanes (28 divisions)",
          BY_GROUP_IDS[CORE_GROUP]
          == frozenset().union(*(BY_LANE_IDS[l] for l in CORE_LANES))
          and len(BY_GROUP[CORE_GROUP]) == 28)
    check("group buckets partition the registry (sum 9537, no overlap)",
          sum(len(BY_GROUP[g]) for g in ALL_GROUPS) == 9537
          and len(frozenset().union(*(BY_GROUP_IDS[g] for g in ALL_GROUPS))) == 9537)
    check("planned wave divisions: wave group equals the lane-bound group",
          all(wave_group(d["id"]) == GROUP_BY_LANE[d["lane"]]
              for d in PLANNED if d["id"] >= 188))
    check("planned baselines follow 70 + ((11*(id-13)) mod 25)",
          all(d["baseline"] == 70 + ((11 * (d["id"] - 13)) % 25)
              for d in PLANNED if d["id"] >= 188))
    check("division 1 is ACD-QUANTUM (simulation-core, baseline 83)",
          BY_ID[1]["name"] == "ACD-QUANTUM"
          and BY_ID[1]["lane"] == "simulation-core"
          and BY_ID[1]["baseline"] == 83)
    check("division 188 opens the waves (QuantumQuery-Lab, algorithms, 70)",
          BY_ID[188]["name"] == "QuantumQuery-Lab"
          and BY_ID[188]["lane"] == "algorithms"
          and BY_ID[188]["baseline"] == 70)
    check("division 9537 closes the registry (control-software, baseline 84)",
          BY_ID[9537]["name"] == "QuantumRealTimeModularCompositePulser-Lab"
          and BY_ID[9537]["lane"] == "control-software"
          and BY_ID[9537]["baseline"] == 84)
    check("codename Q187-0001 (4-digit alias) resolves to division 1",
          find_division("Q187-0001") is BY_ID[1])
    check("codename Q187-9537 resolves to division 9537",
          find_division("Q187-9537") is BY_ID[9537])
    check("group_of spots: 188 Algorithms, 9537 Control, 1 Quantum187 core",
          group_of(BY_ID[188]) == "Algorithms & computation"
          and group_of(BY_ID[9537]) == "Control, software & compilers"
          and group_of(BY_ID[1]) == CORE_GROUP)
    hits, total_hits = search_divisions("grover")
    check("search 'grover' finds divisions in id order",
          total_hits >= 1 and [d["id"] for d in hits]
          == sorted(d["id"] for d in hits))
    check("search with an empty term finds nothing",
          search_divisions("") == ([], 0))
    check("route('ACD-QUANTUM') lands on division 1",
          route("ACD-QUANTUM")["id"] == 1)

    # Per-division checks — exactly 2 per division
    for d in DIVISIONS:
        check(f"division {d['id']}: id/name/codename indexes roundtrip",
              BY_ID[d["id"]] is d
              and BY_NAME[d["name"].lower()] is d
              and BY_CODENAME[d["codename"].lower()] is d)
        check(f"division {d['id']}: sits in its lane and group buckets",
              d["id"] in BY_LANE_IDS[d["lane"]]
              and d["id"] in BY_GROUP_IDS[group_of(d)])

    # SIx core checks
    core = RepoDivisionXCore()
    outcome = core.run_cycle()
    check("SIx core run_cycle rests at IDLE", outcome["resting_state"] == "IDLE")
    check("SIx ledger verifies after a cycle", outcome["ledger_verified"])
    probe = RepoDivisionXCore()
    raised = False
    try:
        probe.transition("THINKING")
    except IllegalTransitionError:
        raised = True
    check("SIx illegal transition IDLE->THINKING raises", raised)
    tampered = [dict(e) for e in core.ledger.chain]
    tampered[0]["data"] = "tampered"
    check("ledger verify fails on a tampered chain",
          not verify_ledger(tampered))
    check("exactly 14 HOLD gates", len(HOLD_GATES) == 14)
    check("gate_check hits financial_transaction, misses a benign action",
          gate_check("financial_transaction") is not None
          and gate_check("read_the_docs") is None)

    # Argon DECIDER checks
    check("tighten-only: HOLD never loosens to PROCEED",
          tighten_verdict("HOLD", "PROCEED") == "HOLD")
    check("tighten-only: PROCEED tightens to HOLD",
          tighten_verdict("PROCEED", "HOLD") == "HOLD")
    check("tiers map standard/high/final to 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    cycle = repo_cycle()
    decision = argon_decide(cycle)
    check("DECIDER verdict never loosens the base verdict",
          _VERDICT_RANK[decision["verdict"]] >= _VERDICT_RANK[decision["base_verdict"]])
    gated = argon_decide(cycle, gated_actions=("financial_transaction",))
    check("a gated action forces HOLD and is reported blocked",
          gated["verdict"] == "HOLD"
          and gated["gated_actions_blocked"] == ["financial_transaction"])
    check("Argon trace hash is deterministic",
          argon_decide(cycle)["trace_hash"] == decision["trace_hash"])

    # Argon live Gemini door checks — the provider wired INTO the
    # DECIDER seat. The env key is held out for the whole block so
    # the OFF state is what is measured; the mock probe restores
    # whatever it touches itself.
    _saved_key = os.environ.pop(GEMINI_DOOR["secret_name"], None)
    try:
        check("gemini door provider is google-gemini",
              GEMINI_DOOR["provider"] == "google-gemini")
        check("gemini door endpoint is the Generative Language API",
              GEMINI_DOOR["endpoint"]
              == "https://generativelanguage.googleapis.com/v1beta")
        check("gemini door records the secret NAME only",
              GEMINI_DOOR["secret_name"] == "GEMINI_API_KEY")
        check("gemini door default model is gemini-2.5-flash",
              GEMINI_DOOR["default_model"] == "gemini-2.5-flash")
        check("gemini door is live-capable, key-gated, NOT verified-live",
              GEMINI_DOOR["status"] == "live-capable, key-gated"
              and GEMINI_DOOR["verified_live"] is False)
        check("gemini door is wired into the Argon DECIDER seat",
              GEMINI_DOOR["seat_id"] == ARGON_SEAT["seat_id"])
        door_off = argon_gemini_generate("checks probe", cycle=cycle)
        check("gemini door with no key is OFF, zero network attempts",
              door_off["state"] == "OFF"
              and door_off["network_attempts"] == 0
              and door_off["live_call_made"] is False
              and door_off["text"] is None)
        check("gemini door OFF verdict is the DECIDER verdict",
              door_off["final_verdict"] == door_off["decider_verdict"])
        check("gemini door status reports the key absent",
              argon_gemini_status()["key_present"] is False)
        door_probe = _argon_gemini_mock_probe()
        check("gemini door mock probe is labelled mocked, parses text",
              door_probe["mocked"] is True
              and door_probe["text"] == "mocked gemini reply"
              and door_probe["live_call_made"] is True)
        check("gemini door mock probe ledger verifies, hashes only",
              door_probe["ledger_verified"] is True
              and len(door_probe["response_sha256"]) == 64)
        check("gemini door can never loosen a DECIDER HOLD",
              door_probe["hold_final_verdict"] == "HOLD")
    finally:
        if _saved_key is not None:
            os.environ[GEMINI_DOOR["secret_name"]] = _saved_key

    # Cycle / receipt checks
    again = repo_cycle()
    check("cycle receipt is stable across runs",
          again["sha256"] == cycle["sha256"])
    check("cycle runs all 9537 divisions in id order",
          cycle["divisions_run"] == 9537
          and cycle["order"] == list(range(1, 9538)))
    check("latency self-test reports mean and p95",
          latency_self_test(200)["mean_us"] >= 0
          and latency_self_test(200)["p95_us"] >= 0)

    # sandbox-api chamber checks (merge)
    sample = b"Q187-0001 division sha256 HOLD receipt lane"
    tele = sandbox_run("checks-sample", sample)["telemetry"]
    check("sandbox chamber: sample sha256 matches, fingerprints hit",
          tele["sha256"] == hashlib.sha256(sample).hexdigest()
          and "Q187-" in tele["fingerprint_hits"])
    check("sandbox chamber: zero network, code never executed, budget ok",
          tele["network_attempts"] == 0
          and tele["executed_sample_code"] is False
          and tele["budget_ok"] is True)

    # HoneypotX checks (merge — log-only)
    summary = honeypot_summary()
    check("honeypot: listener closed, access never granted, 12 entries",
          summary["listener_open"] is False
          and summary["access_granted"] is False
          and summary["attempts"] == 12)
    check("honeypot: classes sum to the entry count, bait never grants",
          sum(summary["by_class"].values()) == summary["attempts"]
          and all(not s["access_granted"] for s in summary["bait_sessions"]))
    check("honeypot classifier spots a SQLi probe",
          _honeypot.classify_attempt(
              {"path": "/status", "query": "id=1 UNION SELECT username",
               "agent": "sqlmap"}) == "sqli_probe")

    # The merges never touch the registry or its receipt
    check("merges leave the cycle receipt unchanged",
          repo_cycle()["sha256"] == cycle["sha256"])

    # Micro divider toolkit checks — one partition proof per divider,
    # plus balance, determinism and edge-case proofs
    battery = micro_audit_battery()
    for label, audit in battery:
        check(f"micro audit: {label} partition proves "
              f"exhaustive/disjoint/ordered",
              audit["ok"] and audit["total"] == audit["expected"])
    full = list(DIVISIONS)
    chunks10 = divide_chunks(full, 10)
    check("micro chunks are balanced (sizes differ by at most 1)",
          max(len(v) for v in chunks10.values())
          - min(len(v) for v in chunks10.values()) <= 1)
    rr7 = divide_round_robin(full, 7)
    check("micro round-robin deals balanced piles (max-min <= 1)",
          max(len(v) for v in rr7.values())
          - min(len(v) for v in rr7.values()) <= 1)
    check("micro hash-bucket divider is deterministic across runs",
          divide_by_hash_bucket(full, 8) == divide_by_hash_bucket(full, 8))
    small = full[:5]
    check("micro edge: chunks N larger than the selection still proves",
          len(divide_chunks(small, 10)) == 5
          and partition_audit(small, divide_chunks(small, 10))["ok"])
    check("micro edge: an empty selection proves clean",
          partition_audit([], divide_by_group([]))["ok"]
          and partition_audit([], {})["total"] == 0)
    hundred = select_divisions("range", (100, 199))
    check("micro edge: a window larger than the range gives one window",
          len(slice_windows(hundred, 500)) == 1
          and partition_audit(hundred, slice_windows(hundred, 500))["ok"])
    check("micro features list carries exactly 25 features",
          len(MICRO_FEATURES) == 25)

    # Feature proofs (features 11-25) — scans, matrix, health, chain,
    # composer, sampler, export, migration, diff, ranker, patterns
    check("collision scan comes back clean on the registry",
          collision_scan()["clean"])
    gap_result = gap_scan()
    check("gap scan finds zero gaps in Q187-001..Q187-9537",
          gap_result["gaps"] == 0
          and not gap_result["codename_mismatches"])
    matrix = coverage_matrix()
    check("coverage matrix row and column totals sum to 9537",
          matrix["total"] == 9537
          and sum(matrix["col_totals"].values()) == 9537
          and matrix["matrix"]["Hardware platforms"]["hardware"] == 1024)
    balance = lane_balance()
    check("lane balance: max 1133, min 2, imbalance ratio 566.5",
          balance["max"] == 1133 and balance["min"] == 2
          and balance["ratio"] == 566.5)
    check("health report verdict is PASS",
          health_report()["verdict"] == "PASS")
    check("receipt chain verifies end to end",
          receipt_chain()["verified"])
    check("deterministic sampler: same seed, same sample",
          [d["id"] for d in deterministic_sample(full, 10, "42")]
          == [d["id"] for d in deterministic_sample(full, 10, "42")])
    comp = compose_selections(list(BY_LANE["hardware"]),
                              list(BY_LANE["sensing"]), "union")
    check("selection composer union identity holds",
          comp["proof"]["identity"]
          and comp["proof"]["result"] == 1024 + 813)
    _plan_text, plan_receipt = export_plan("checks", full[:10], "json")
    check("export plan receipt is reproducible",
          export_plan("checks", full[:10], "json")[1] == plan_receipt)
    mig = migration_plan("lane hardware", list(BY_LANE["hardware"]),
                         "lane sensing", list(BY_LANE["sensing"]), 25)
    check("migration plan never mutates totals",
          mig["total_before"] == mig["total_after"] == 9537
          and mig["from_after"] == mig["from_before"] - 25
          and mig["plan_only"] is True)
    self_diff = diff_selections(list(BY_LANE["sensing"]),
                                list(BY_LANE["sensing"]))
    check("division diff of a selection with itself is empty",
          self_diff["only_a"] == 0 and self_diff["only_b"] == 0
          and self_diff["common"] == len(BY_LANE["sensing"]))
    check("ranker extremes hit the baseline ceiling and floor",
          rank_divisions(1)[0]["baseline"] == 94
          and rank_divisions(1, bottom=True)[0]["baseline"] == 70)
    _hits, pattern_total = pattern_search(prefix="Quantum")
    check("pattern search: prefix Quantum matches over 9000 divisions",
          pattern_total > 9000)
    base_stats = baseline_stats()
    check("baseline statistics stay inside the 70..94 envelope",
          all(70 <= s["min"] and s["max"] <= 94
              for s in base_stats["per_lane"].values())
          and base_stats["per_group"]["Hardware platforms"]["count"]
          == 1024)

    passed = sum(1 for _n, ok in checks if ok)
    for name, ok in checks:
        if not ok:
            print(f"FAIL: {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


def demo():
    print(demo_text())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="repo-divisionx",
        description="Repo-DivisionX: all 9,537 Q187 divisions in one repo — "
                    "87 merged + 9,450 planned, divided by group and lane.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    sub.add_parser("merged")
    sub.add_parser("planned")
    sub.add_parser("lanes")
    lane_p = sub.add_parser("lane")
    lane_p.add_argument("name")
    sub.add_parser("groups")
    group_p = sub.add_parser("group")
    group_p.add_argument("name")
    show_p = sub.add_parser("show")
    show_p.add_argument("query")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    search_p = sub.add_parser("search")
    search_p.add_argument("term", nargs="+")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    query_p = sub.add_parser("query")
    query_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    sub.add_parser("six")
    sub.add_parser("core")
    sub.add_parser("council")
    sub.add_parser("argon")
    sub.add_parser("decider")
    gemini_p = sub.add_parser("gemini")
    gemini_p.add_argument("text", nargs="*")
    sub.add_parser("sandbox")
    sub.add_parser("honeypot")
    micro_p = sub.add_parser("micro")
    micro_p.add_argument("action", nargs="?", choices=["audit"],
                         help="'audit' runs the partition-audit battery")
    micro_p.add_argument("--group", dest="sel_group",
                         help="select one group (heading or bound lane)")
    micro_p.add_argument("--lane", dest="sel_lane",
                         help="select one lane")
    micro_p.add_argument("--range", dest="sel_range",
                         help="select a codename/id range, "
                              "e.g. Q187-0100-Q187-0500")
    micro_p.add_argument("--by", nargs="+", metavar="DIVIDER",
                         help="divider: group | lane | baseline-band | "
                              "alpha | wave | parity, or a parameterized "
                              "form: hash-bucket N | chunks N | "
                              "round-robin N (default: group)")
    micro_p.add_argument("--parity", action="store_true",
                         help="even/odd id split (same as --by parity)")
    micro_p.add_argument("--band-width", type=int, default=10,
                         help="baseline band width (default 10)")
    micro_p.add_argument("--hash-bucket", type=int, metavar="N",
                         help="sha256(name) mod N buckets")
    micro_p.add_argument("--chunks", type=int, metavar="N",
                         help="N balanced contiguous shards (shard plan)")
    micro_p.add_argument("--shards", type=int, metavar="N",
                         help="alias of --chunks (micro-shard planner)")
    micro_p.add_argument("--round-robin", type=int, metavar="N",
                         help="deal into N interleaved piles")
    micro_p.add_argument("--cells", type=int, metavar="SIZE",
                         help="micro-cells of a target size, per group "
                              "or lane (see --per)")
    micro_p.add_argument("--per", choices=["group", "lane"],
                         default="group", help="cell category (default "
                                               "group)")
    micro_p.add_argument("--window", type=int, metavar="SIZE",
                         help="slice the selection into windows of SIZE")
    sub.add_parser("features")
    diff_p = sub.add_parser("diff")
    diff_p.add_argument("--a", required=True,
                        help="selection spec A (see features)")
    diff_p.add_argument("--b", required=True,
                        help="selection spec B")
    export_p = sub.add_parser("export")
    export_p.add_argument("--select", default="all",
                          help="selection spec (default: all)")
    export_p.add_argument("--format", choices=["json", "csv"],
                          default="json")
    export_p.add_argument("--out", default=None,
                          help="write the plan to this path (must be "
                               "inside the repo dir); default: print it")
    sub.add_parser("collisions")
    sub.add_parser("gaps")
    sub.add_parser("balance")
    sub.add_parser("matrix")
    sub.add_parser("baselines")
    rank_p = sub.add_parser("rank")
    rank_p.add_argument("--top", type=int, default=None,
                        help="top N by baseline (default 10)")
    rank_p.add_argument("--bottom", type=int, default=None,
                        help="bottom N by baseline")
    pattern_p = sub.add_parser("pattern")
    pattern_p.add_argument("--prefix", default=None)
    pattern_p.add_argument("--substring", default=None)
    pattern_p.add_argument("--suffix", default=None)
    pattern_p.add_argument("--ignore-case", action="store_true")
    pattern_p.add_argument("--limit", type=int, default=50)
    compose_p = sub.add_parser("compose")
    compose_p.add_argument("--a", required=True, help="selection spec A")
    compose_p.add_argument("--b", required=True, help="selection spec B")
    compose_p.add_argument("--op", required=True,
                           choices=["union", "intersection",
                                    "difference"])
    sample_p = sub.add_parser("sample")
    sample_p.add_argument("--n", type=int, default=10)
    sample_p.add_argument("--seed", default="42")
    sample_p.add_argument("--select", default="all",
                          help="selection spec (default: all)")
    rotation_p = sub.add_parser("rotation")
    rotation_p.add_argument("--chunks", type=int, default=None)
    rotation_p.add_argument("--round-robin", type=int, default=None)
    rotation_p.add_argument("--by", choices=list(_BY_CATEGORICAL),
                            default=None)
    rotation_p.add_argument("--select", default="all",
                            help="selection spec (default: all)")
    rotation_p.add_argument("--start", default="2027-01-01",
                            help="first day, ISO date (default "
                                 "2027-01-01)")
    sub.add_parser("health")
    migrate_p = sub.add_parser("migrate")
    migrate_p.add_argument("--from", dest="from_spec", required=True,
                           help="source selection spec")
    migrate_p.add_argument("--to", dest="to_spec", required=True,
                           help="target selection spec")
    migrate_p.add_argument("--count", type=int, default=10,
                           help="divisions to plan moving (default 10)")
    sub.add_parser("verify-chain")
    sub.add_parser("checks")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command == "merged":
        print(render_merged())
    elif args.command == "planned":
        print(render_planned())
    elif args.command == "lanes":
        print(render_lanes())
    elif args.command == "lane":
        name = args.name.lower()
        if name not in BY_LANE:
            print(f"Unknown lane {args.name!r}. Lanes: {', '.join(LANES)}")
            return 1
        print(render_lane(name))
    elif args.command == "groups":
        print(render_groups())
    elif args.command == "group":
        try:
            print(render_group(args.name))
        except KeyError:
            print(f"Unknown group {args.name!r}. Groups: "
                  f"{', '.join(ALL_GROUPS)} (or a bound lane name)")
            return 1
    elif args.command in ("show", "division"):
        print(render_division(args.query))
    elif args.command == "search":
        print(render_search(" ".join(args.term)))
    elif args.command in ("route", "query"):
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command == "council":
        print(render_council())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "gemini":
        if args.text:
            led = AuditLedger()
            print(json.dumps(
                argon_gemini_generate(" ".join(args.text), ledger=led),
                indent=2))
        else:
            print(json.dumps(argon_gemini_status(), indent=2))
    elif args.command == "sandbox":
        print(render_sandbox())
    elif args.command == "honeypot":
        print(render_honeypot())
    elif args.command == "micro":
        if args.action == "audit":
            divider_given = any([
                args.by, args.parity, args.hash_bucket is not None,
                args.chunks is not None, args.shards is not None,
                args.round_robin is not None, args.cells is not None,
                args.window is not None])
            if divider_given:
                try:
                    sel_label, sel = _micro_selection(args)
                    div_label, partition = _micro_partition(args, sel)
                except ValueError as exc:
                    print(f"micro: {exc}")
                    return 1
                audit = partition_audit(sel, partition)
                print(render_single_audit(sel_label, div_label, audit))
                return 0 if audit["ok"] else 1
            battery = micro_audit_battery()
            print(render_micro_audit(battery))
            return 0 if all(a["ok"] for _l, a in battery) else 1
        try:
            print(render_micro(args))
        except ValueError as exc:
            print(f"micro: {exc}")
            return 1
    elif args.command == "features":
        print(render_features())
    elif args.command == "diff":
        try:
            a_label, a_divs = parse_selection_spec(args.a)
            b_label, b_divs = parse_selection_spec(args.b)
        except ValueError as exc:
            print(f"diff: {exc}")
            return 1
        print(render_diff(a_label, a_divs, b_label, b_divs))
    elif args.command == "export":
        try:
            label, divs = parse_selection_spec(args.select)
            text, receipt = export_plan(label, divs, args.format)
        except ValueError as exc:
            print(f"export: {exc}")
            return 1
        if args.out:
            root = Path(__file__).resolve().parent
            out_path = Path(args.out).resolve()
            if out_path.parent != root and root not in out_path.parents:
                print(f"export: --out must be inside the repo dir "
                      f"({root})")
                return 1
            out_path.write_text(text, encoding="utf-8")
            print(f"EXPORT PLAN — wrote {out_path} "
                  f"({len(divs)} divisions, {args.format})")
            print(f"Receipt sha256: {receipt}")
        else:
            print(text)
            if args.format == "json":
                print(f"Receipt sha256: {receipt}")
    elif args.command == "collisions":
        print(render_collisions())
        return 0 if collision_scan()["clean"] else 1
    elif args.command == "gaps":
        print(render_gaps())
        return 0 if gap_scan()["gaps"] == 0 else 1
    elif args.command == "balance":
        print(render_balance())
    elif args.command == "matrix":
        print(render_matrix())
    elif args.command == "baselines":
        print(render_baselines())
    elif args.command == "rank":
        top_n = args.top if args.top is not None else (
            None if args.bottom is not None else 10)
        print(render_rank(top_n, args.bottom))
    elif args.command == "pattern":
        try:
            print(render_pattern(args.prefix, args.substring,
                                 args.suffix, args.ignore_case,
                                 args.limit))
        except ValueError as exc:
            print(f"pattern: {exc}")
            return 1
    elif args.command == "compose":
        try:
            a_label, a_divs = parse_selection_spec(args.a)
            b_label, b_divs = parse_selection_spec(args.b)
            print(render_compose(a_label, a_divs, b_label, b_divs,
                                 args.op))
        except ValueError as exc:
            print(f"compose: {exc}")
            return 1
    elif args.command == "sample":
        try:
            label, divs = parse_selection_spec(args.select)
            print(render_sample(label, divs, args.n, args.seed))
        except ValueError as exc:
            print(f"sample: {exc}")
            return 1
    elif args.command == "rotation":
        try:
            _label, divs = parse_selection_spec(args.select)
            if args.round_robin is not None:
                partition = divide_round_robin(divs, args.round_robin)
                div_label = f"round-robin {args.round_robin}"
            elif args.by is not None:
                by_dispatch = {"group": divide_by_group,
                               "lane": divide_by_lane,
                               "baseline-band": divide_by_baseline_band,
                               "alpha": divide_by_alpha,
                               "wave": divide_by_wave,
                               "parity": divide_by_parity}
                partition = by_dispatch[args.by](divs)
                div_label = f"by {args.by}"
            else:
                n = args.chunks if args.chunks is not None else 7
                partition = divide_chunks(divs, n)
                div_label = f"chunks {n}"
            print(render_rotation(partition, args.start, div_label))
        except ValueError as exc:
            print(f"rotation: {exc}")
            return 1
    elif args.command == "health":
        print(render_health())
        return 0 if health_report()["verdict"] == "PASS" else 1
    elif args.command == "migrate":
        try:
            from_label, from_divs = parse_selection_spec(args.from_spec)
            to_label, to_divs = parse_selection_spec(args.to_spec)
            plan = migration_plan(from_label, from_divs, to_label,
                                  to_divs, args.count)
        except ValueError as exc:
            print(f"migrate: {exc}")
            return 1
        print(render_migration(plan))
    elif args.command == "verify-chain":
        print(render_chain())
        return 0 if receipt_chain()["verified"] else 1
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
