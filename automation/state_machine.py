"""Crash-safe local state and finite transition rules for the autopilot."""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import json
import os
from pathlib import Path
import tempfile
from typing import Any, Iterator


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
    # A commit-bound human gate is revocable when its PR HEAD or controlling
    # owner review changes.  This is not a merge action; it is stale-authority
    # cleanup after a previously valid approval.
    "merge-ready": {"blocked", "completed"},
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
    model_checkpoint: dict[str, object] | None = None
    counter_reservations: dict[str, dict[str, object]] | None = None
    merge_cursor: dict[str, object] | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "state": self.state, "mutations": self.mutations or [],
            "repair_cycles": self.repair_cycles, "chain_count": self.chain_count,
            "head": self.head, "model_checkpoint": self.model_checkpoint,
            "counter_reservations": self.counter_reservations or {},
            "merge_cursor": self.merge_cursor,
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
        known = {
            "state", "mutations", "repair_cycles", "chain_count", "head",
            "model_checkpoint", "counter_reservations", "merge_cursor",
        }
        if set(raw) - known:
            raise StateError("ledger record contains unknown fields")
        state = raw.get("state", "queued")
        mutations = raw.get("mutations", [])
        repair_cycles = raw.get("repair_cycles", 0)
        chain_count = raw.get("chain_count", 0)
        head = raw.get("head", "")
        model_checkpoint = raw.get("model_checkpoint")
        reservations = raw.get("counter_reservations", {})
        merge_cursor = raw.get("merge_cursor")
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
        if model_checkpoint is not None:
            if not isinstance(model_checkpoint, dict) or set(model_checkpoint) != {
                    "action", "input_sha256", "worktree_head", "result", "result_sha256"}:
                raise StateError("ledger model checkpoint is malformed")
            action = model_checkpoint.get("action")
            input_sha = model_checkpoint.get("input_sha256")
            worktree_head = model_checkpoint.get("worktree_head")
            result = model_checkpoint.get("result")
            result_sha = model_checkpoint.get("result_sha256")
            if (not isinstance(action, str) or not action or len(action) > 80 or
                    not isinstance(input_sha, str) or len(input_sha) != 64 or
                    any(character not in "0123456789abcdef" for character in input_sha) or
                    not isinstance(worktree_head, str) or len(worktree_head) != 40 or
                    any(character not in "0123456789abcdef" for character in worktree_head) or
                    not isinstance(result, dict) or
                    not isinstance(result_sha, str) or len(result_sha) != 64 or
                    any(character not in "0123456789abcdef" for character in result_sha)):
                raise StateError("ledger model checkpoint fields are malformed")
            try:
                encoded_result = json.dumps(
                    result, sort_keys=True, separators=(",", ":"), allow_nan=False,
                ).encode("utf-8")
            except (TypeError, ValueError) as error:
                raise StateError("ledger model checkpoint result is malformed") from error
            if len(encoded_result) > 250_000:
                raise StateError("ledger model checkpoint result is too large")
            import hashlib
            if hashlib.sha256(encoded_result).hexdigest() != result_sha:
                raise StateError("ledger model checkpoint digest did not verify")
        if not isinstance(reservations, dict) or set(reservations) - {"repair_cycles", "chain_count"}:
            raise StateError("ledger counter reservations are malformed")
        for field, reservation in reservations.items():
            if (not isinstance(reservation, dict) or
                    set(reservation) not in (
                        {"marker_sha256", "value"},
                        {"marker", "marker_sha256", "value"},
                        {"marker", "marker_sha256", "phase", "value"},
                    )):
                raise StateError("ledger counter reservation is malformed")
            marker = reservation.get("marker")
            marker_sha = reservation.get("marker_sha256")
            phase = reservation.get("phase", "reserved")
            value = reservation.get("value")
            if (not isinstance(marker_sha, str) or len(marker_sha) != 64 or
                    any(character not in "0123456789abcdef" for character in marker_sha) or
                    not isinstance(value, int) or isinstance(value, bool) or value < 1 or
                    phase not in {"reserved", "committed"}):
                raise StateError("ledger counter reservation fields are malformed")
            current = raw.get(field, 0)
            if ((phase == "reserved" and value != current + 1) or
                    (phase == "committed" and value != current)):
                raise StateError("ledger counter reservation value is malformed")
            if marker is not None:
                if (not isinstance(marker, str) or not marker or len(marker) > 1000 or
                        JobLedger._marker_digest(marker) != marker_sha):
                    raise StateError("ledger counter reservation marker did not verify")
            if phase == "committed":
                completion = JobLedger._counter_completion(field, value, marker_sha)
                if completion not in mutations:
                    raise StateError("committed counter reservation lacks its completion")
        if merge_cursor is not None:
            if not isinstance(merge_cursor, dict) or set(merge_cursor) != {
                    "version", "merged_at", "number", "merge_sha"}:
                raise StateError("ledger merge cursor is malformed")
            merged_at = merge_cursor.get("merged_at")
            number = merge_cursor.get("number")
            merge_sha = merge_cursor.get("merge_sha")
            if (merge_cursor.get("version") != "v1" or
                    not isinstance(merged_at, str) or not merged_at or len(merged_at) > 80 or
                    not isinstance(number, int) or isinstance(number, bool) or number < 1 or
                    not isinstance(merge_sha, str) or len(merge_sha) != 40 or
                    any(character not in "0123456789abcdef" for character in merge_sha)):
                raise StateError("ledger merge cursor fields are malformed")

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
            model_checkpoint=(dict(raw["model_checkpoint"])
                              if isinstance(raw.get("model_checkpoint"), dict) else None),
            counter_reservations={
                str(name): dict(value) for name, value in raw.get("counter_reservations", {}).items()
            },
            merge_cursor=(dict(raw["merge_cursor"])
                          if isinstance(raw.get("merge_cursor"), dict) else None),
        )

    def contains(self, key: str) -> bool:
        with process_lock(self.lock_path):
            return key in self._load()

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

    @staticmethod
    def _marker_digest(marker: str) -> str:
        if not isinstance(marker, str) or not marker or len(marker) > 1000:
            raise StateError("counter reservation marker is invalid")
        import hashlib
        return hashlib.sha256(marker.encode("utf-8")).hexdigest()

    @staticmethod
    def _counter_completion(field: str, value: int, marker_sha: str) -> str:
        return "counter:{}:{}:{}".format(field, value, marker_sha)

    def reserve_counter(self, key: str, field: str, marker: str, maximum: int) -> int:
        """Reserve a bounded slot without consuming it until object readback.

        The reservation and its eventual completion are atomic ledger writes.
        A process crash before GitHub creation reuses the same slot; a crash
        after creation commits that slot only after the canonical object is
        found and validated on the next run.
        """
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        if not isinstance(maximum, int) or isinstance(maximum, bool) or maximum < 1:
            raise StateError("maximum bounded counter must be a positive integer")
        marker_sha = self._marker_digest(marker)
        prefix = "counter:{}:".format(field)
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            self._validate_record(raw)
            for mutation in raw.get("mutations", []):
                if mutation.startswith(prefix) and mutation.endswith(":" + marker_sha):
                    parts = mutation.split(":")
                    if len(parts) != 4 or not parts[2].isdigit():
                        raise StateError("completed counter reservation is malformed")
                    return int(parts[2])
            reservations = dict(raw.get("counter_reservations", {}))
            pending = reservations.get(field)
            if pending is not None:
                if pending.get("marker_sha256") != marker_sha:
                    raise StateError("a different bounded counter reservation is still pending")
                return int(pending["value"])
            current = raw.get(field, 0)
            if not isinstance(current, int) or isinstance(current, bool) or current < 0:
                raise StateError("bounded counter is malformed")
            if current >= maximum:
                raise StateError("maximum bounded counter reached")
            value = current + 1
            reservations[field] = {
                "marker": marker, "marker_sha256": marker_sha,
                "phase": "reserved", "value": value,
            }
            raw["counter_reservations"] = reservations
            raw.setdefault("state", "queued")
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
            return value

    def pending_counter_reservations(self, field: str) -> list[dict[str, object]]:
        """Return bounded plaintext identities needed for cold reconciliation."""
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        with process_lock(self.lock_path):
            ledger = self._load()
        pending: list[dict[str, object]] = []
        for key, raw in sorted(ledger.items()):
            reservation = raw.get("counter_reservations", {}).get(field)
            if reservation is None:
                continue
            marker = reservation.get("marker")
            if not isinstance(marker, str):
                raise StateError(
                    "legacy pending counter lacks a recoverable marker identity",
                )
            pending.append({
                "key": key, "field": field, "marker": marker,
                "phase": str(reservation.get("phase", "reserved")),
                "value": int(reservation["value"]),
            })
        return pending

    def committed_counter_value(self, key: str, field: str,
                                marker: str) -> int | None:
        """Return the exact completed value for one marker, if it exists."""
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        marker_sha = self._marker_digest(marker)
        prefix = "counter:{}:".format(field)
        with process_lock(self.lock_path):
            raw = self._load().get(key, {})
            self._validate_record(raw)
        matches: list[int] = []
        for mutation in raw.get("mutations", []):
            if mutation.startswith(prefix) and mutation.endswith(":" + marker_sha):
                parts = mutation.split(":")
                if len(parts) != 4 or not parts[2].isdigit():
                    raise StateError("completed counter reservation is malformed")
                matches.append(int(parts[2]))
        if len(matches) > 1:
            raise StateError("completed counter reservation was duplicated")
        return matches[0] if matches else None

    def commit_counter(self, key: str, field: str, marker: str) -> int:
        """Commit one reserved slot exactly once after canonical readback."""
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        marker_sha = self._marker_digest(marker)
        prefix = "counter:{}:".format(field)
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            self._validate_record(raw)
            for mutation in raw.get("mutations", []):
                if mutation.startswith(prefix) and mutation.endswith(":" + marker_sha):
                    parts = mutation.split(":")
                    if len(parts) != 4 or not parts[2].isdigit():
                        raise StateError("completed counter reservation is malformed")
                    return int(parts[2])
            reservations = dict(raw.get("counter_reservations", {}))
            pending = reservations.get(field)
            if (not isinstance(pending, dict) or
                    pending.get("marker_sha256") != marker_sha):
                raise StateError("bounded counter has no matching reservation")
            value = int(pending["value"])
            if value != int(raw.get(field, 0)) + 1:
                raise StateError("bounded counter reservation is not the next slot")
            raw[field] = value
            mutations = list(raw.get("mutations", []))
            mutations.append(self._counter_completion(field, value, marker_sha))
            raw["mutations"] = mutations
            pending["phase"] = "committed"
            reservations[field] = pending
            raw["counter_reservations"] = reservations
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
            return value

    def finalize_counter(self, key: str, field: str, marker: str) -> int:
        """Forget a reconciled publication journal after post-commit readback."""
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        marker_sha = self._marker_digest(marker)
        prefix = "counter:{}:".format(field)
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            self._validate_record(raw)
            completion_value: int | None = None
            for mutation in raw.get("mutations", []):
                if mutation.startswith(prefix) and mutation.endswith(":" + marker_sha):
                    parts = mutation.split(":")
                    if len(parts) != 4 or not parts[2].isdigit():
                        raise StateError("completed counter reservation is malformed")
                    completion_value = int(parts[2])
                    break
            if completion_value is None:
                raise StateError("bounded counter publication was not committed")
            reservations = dict(raw.get("counter_reservations", {}))
            pending = reservations.get(field)
            if pending is None:
                return completion_value
            if (not isinstance(pending, dict) or
                    pending.get("marker_sha256") != marker_sha or
                    pending.get("phase") != "committed" or
                    int(pending.get("value", 0)) != completion_value):
                raise StateError("bounded counter publication is not ready to finalize")
            del reservations[field]
            raw["counter_reservations"] = reservations
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
            return completion_value

    def release_counter(self, key: str, field: str, marker: str) -> bool:
        """Release one exact pending or latest committed slot after invalidation.

        A completed slot may be rolled back only while it is the newest value;
        this is used when post-mutation authority reread proves that a child was
        stale at its publication boundary.  It cannot rewrite older history.
        """
        if field not in {"repair_cycles", "chain_count"}:
            raise StateError("unknown bounded counter")
        marker_sha = self._marker_digest(marker)
        prefix = "counter:{}:".format(field)
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            self._validate_record(raw)
            reservations = dict(raw.get("counter_reservations", {}))
            pending = reservations.get(field)
            if isinstance(pending, dict) and pending.get("marker_sha256") == marker_sha:
                phase = pending.get("phase", "reserved")
                del reservations[field]
                raw["counter_reservations"] = reservations
                if phase == "committed":
                    current = raw.get(field, 0)
                    value = pending.get("value")
                    completion = self._counter_completion(field, int(value), marker_sha)
                    mutations = list(raw.get("mutations", []))
                    if current != value or completion not in mutations:
                        raise StateError("committed counter publication cannot be released")
                    mutations.remove(completion)
                    raw["mutations"] = mutations
                    raw[field] = int(current) - 1
                ledger[key] = raw
                self._validate_record(raw)
                self._save(ledger)
                return True
            current = raw.get(field, 0)
            if not isinstance(current, int) or isinstance(current, bool) or current < 1:
                return False
            completion = self._counter_completion(field, current, marker_sha)
            mutations = list(raw.get("mutations", []))
            if completion not in mutations:
                return False
            mutations.remove(completion)
            raw["mutations"] = mutations
            raw[field] = current - 1
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
            return True

    def advance_merge_cursor(self, key: str, merged_at: str, number: int,
                             merge_sha: str) -> dict[str, object]:
        """Atomically advance the repository merge scan after full handling."""
        candidate: dict[str, object] = {
            "version": "v1", "merged_at": merged_at,
            "number": number, "merge_sha": merge_sha,
        }
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            proposed = dict(raw)
            proposed["merge_cursor"] = candidate
            proposed.setdefault("state", "queued")
            self._validate_record(proposed)
            existing = raw.get("merge_cursor")
            if isinstance(existing, dict):
                old_position = (str(existing["merged_at"]), int(existing["number"]))
                new_position = (merged_at, number)
                if new_position < old_position:
                    raise StateError("merge cursor cannot move backwards")
                if new_position == old_position:
                    if existing != candidate:
                        raise StateError("merge cursor identity changed at one position")
                    return dict(existing)
            raw["merge_cursor"] = candidate
            raw.setdefault("state", "queued")
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
            return candidate

    def store_model_checkpoint(self, key: str, action: str, input_sha256: str,
                               worktree_head: str, result: dict[str, Any]) -> None:
        """Atomically retain one schema-validated model decision for restart."""
        import hashlib
        encoded = json.dumps(
            result, sort_keys=True, separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
        checkpoint: dict[str, object] = {
            "action": action, "input_sha256": input_sha256,
            "worktree_head": worktree_head, "result": result,
            "result_sha256": hashlib.sha256(encoded).hexdigest(),
        }
        with process_lock(self.lock_path):
            ledger = self._load()
            raw = ledger.get(key, {})
            existing = raw.get("model_checkpoint")
            if existing is not None and existing != checkpoint:
                raise StateError("a different model decision is already checkpointed")
            raw["model_checkpoint"] = checkpoint
            raw.setdefault("state", "queued")
            ledger[key] = raw
            self._validate_record(raw)
            self._save(ledger)
