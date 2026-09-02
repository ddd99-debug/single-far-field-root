"""Crash-safe local state and finite transition rules for the autopilot."""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import json
import os
from pathlib import Path
import tempfile
from typing import Iterator


class StateError(ValueError):
    pass


STATES = frozenset({
    "queued", "claimed", "running", "review", "repair", "merge-ready",
    "blocked", "completed",
})
_ALLOWED = {
    "queued": {"claimed", "blocked"},
    "claimed": {"running", "blocked"},
    "running": {"review", "repair", "merge-ready", "blocked", "completed"},
    "review": {"repair", "merge-ready", "blocked", "completed"},
    "repair": {"claimed", "blocked", "review"},
    "merge-ready": {"completed"},
    "blocked": set(),
    "completed": set(),
}


def transition(current: str, target: str) -> str:
    if current not in STATES or target not in STATES:
        raise StateError("unknown autopilot state")
    if target not in _ALLOWED[current]:
        raise StateError("invalid transition {} -> {}".format(current, target))
    return target


@contextmanager
def process_lock(path: Path) -> Iterator[None]:
    """One local process lock on both Linux/WSL and Windows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = path.open("a+", encoding="utf-8")
    locked = False
    try:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            handle.write("0")
            handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        locked = True
        yield
    except OSError as error:
        raise StateError("another autopilot process holds " + str(path)) from error
    finally:
        try:
            if locked and os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            elif locked:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        finally:
            handle.close()


@dataclass
class JobRecord:
    state: str = "queued"
    mutations: list[str] | None = None
    repair_cycles: int = 0
    chain_count: int = 0
    head: str = ""

    def as_dict(self) -> dict[str, object]:
        return {
            "state": self.state, "mutations": self.mutations or [],
            "repair_cycles": self.repair_cycles, "chain_count": self.chain_count,
            "head": self.head,
        }


class JobLedger:
    """An atomic JSON ledger keyed by repository/issue/task/role/target head."""

    def __init__(self, state_dir: Path, role: str):
        self.state_dir = state_dir
        self.role = role
        self.path = state_dir / ("ledger-{}.json".format(role))
        self.lock_path = state_dir / ("{}.lock".format(role))

    def _load(self) -> dict[str, dict[str, object]]:
        if not self.path.exists():
            return {}
        try:
            value = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise StateError("ledger is unreadable: " + str(self.path)) from error
        if not isinstance(value, dict):
            raise StateError("ledger root must be an object")
        for key, record in value.items():
            if not isinstance(key, str) or not key:
                raise StateError("ledger key must be a non-empty string")
            self._validate_record(record)
        return value

    @staticmethod
    def _validate_record(raw: object) -> None:
        """Reject corrupted counters or states before they can grant a replay."""
        if not isinstance(raw, dict):
            raise StateError("ledger record must be an object")
        known = {"state", "mutations", "repair_cycles", "chain_count", "head"}
        if set(raw) - known:
            raise StateError("ledger record contains unknown fields")
        state = raw.get("state", "queued")
        mutations = raw.get("mutations", [])
        repair_cycles = raw.get("repair_cycles", 0)
        chain_count = raw.get("chain_count", 0)
        head = raw.get("head", "")
        if not isinstance(state, str) or state not in STATES:
            raise StateError("ledger record has an unknown state")
        if (not isinstance(mutations, list) or
                any(not isinstance(item, str) or not item or len(item) > 240 for item in mutations) or
                len(mutations) != len(set(mutations))):
            raise StateError("ledger mutation history is malformed")
        for name, count in (("repair_cycles", repair_cycles), ("chain_count", chain_count)):
            if not isinstance(count, int) or isinstance(count, bool) or count < 0:
                raise StateError("ledger {} is malformed".format(name))
        if (not isinstance(head, str) or
                (head and (len(head) != 40 or any(character not in "0123456789abcdef" for character in head)))):
            raise StateError("ledger head is malformed")

    def _save(self, value: dict[str, dict[str, object]]) -> None:
        self.state_dir.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix="ledger-", suffix=".tmp", dir=self.state_dir)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as destination:
                json.dump(value, destination, sort_keys=True, indent=2)
                destination.write("\n")
                destination.flush()
                os.fsync(destination.fileno())
            os.replace(temporary, self.path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    @staticmethod
    def key(repository: str, issue_number: int, task_id: str, role: str, target_head: str = "") -> str:
        return "|".join((repository, str(issue_number), task_id, role, target_head))

    def get(self, key: str) -> JobRecord:
        with process_lock(self.lock_path):
            raw = self._load().get(key, {})
        return JobRecord(
            state=str(raw.get("state", "queued")), mutations=list(raw.get("mutations", [])),
            repair_cycles=int(raw.get("repair_cycles", 0)), chain_count=int(raw.get("chain_count", 0)),
            head=str(raw.get("head", "")),
        )

    def update(self, key: str, record: JobRecord) -> None:
        if record.state not in STATES:
            raise StateError("cannot store an unknown state")
        self._validate_record(record.as_dict())
        with process_lock(self.lock_path):
            ledger = self._load()
            ledger[key] = record.as_dict()
            self._save(ledger)

    def move(self, key: str, target: str) -> JobRecord:
        record = self.get(key)
        record.state = transition(record.state, target)
        self.update(key, record)
        return record

    def mark_mutation(self, key: str, mutation: str) -> bool:
        """Return true once only; later calls report an already-recorded action."""
        if not mutation or len(mutation) > 240:
            raise StateError("invalid idempotency marker")
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            mutations = list(raw.get("mutations", []))
            if mutation in mutations:
                return False
            mutations.append(mutation)
            raw["mutations"] = mutations
            raw.setdefault("state", "queued")
            ledger[key] = raw
            self._save(ledger)
            return True

    def bump_repair(self, key: str, maximum: int) -> int:
        if not isinstance(maximum, int) or isinstance(maximum, bool) or maximum < 1:
            raise StateError("maximum repair cycles must be a positive integer")
        record = self.get(key)
        if record.repair_cycles >= maximum:
            raise StateError("maximum repair cycles reached")
        record.repair_cycles += 1
        self.update(key, record)
        return record.repair_cycles

    def bump_chain(self, key: str, maximum: int) -> int:
        if not isinstance(maximum, int) or isinstance(maximum, bool) or maximum < 1:
            raise StateError("maximum automatic chain must be a positive integer")
        record = self.get(key)
        if record.chain_count >= maximum:
            raise StateError("maximum automatic chain reached; human checkpoint required")
        record.chain_count += 1
        self.update(key, record)
        return record.chain_count
