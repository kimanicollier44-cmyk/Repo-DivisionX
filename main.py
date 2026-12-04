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

Gemini Argon 4 sits as the DECIDER seat (names-only, tighten-only,
offline). Nothing here calls a live network, chain, model API or
quantum hardware. Planned divisions are a registry of repos TO CREATE —
labelled planned everywhere, never claimed to exist.
"""

import argparse
import hashlib
import json
import os
import statistics
import sys
import time

PROJECT = "Repo-DivisionX"
OWNER = "Darion Kellar"
SOURCE_ACCOUNT = "kimanicollier44-cmyk"
SEED = "repo-divisionx"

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
# Checks — exactly 2 per division (19074) + core checks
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
    sub.add_parser("sandbox")
    sub.add_parser("honeypot")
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
    elif args.command == "sandbox":
        print(render_sandbox())
    elif args.command == "honeypot":
        print(render_honeypot())
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
