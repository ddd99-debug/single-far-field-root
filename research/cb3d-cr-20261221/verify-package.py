#!/usr/bin/env python3
"""Verify the CB-CR-20261221 snapshot offline with the Python standard library.

Run python -I -B verify-package.py in the published or extracted package.
No files are written. No external process, repository, network service or
private transcript is used. This checks byte integrity and consistency of the
public review records. Independent authentication needs a trusted copy of the
repository commit or its digests. No mathematical proof is checked here.
"""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import stat
import sys
import zipfile


MANIFEST = "SHA256SUMS.txt"
ARCHIVE = "CB-CR-20261221.zip"
PROMPT_SHA256 = "8e1f2c04c5fe58a019e81935694c2d6610ca3731bdc0cf9fb60fb31aa09910f2"
BASELINE = "27d5735e82224fea3a5ded11f7f2afac92c53b02"
TOP = {"README.md", "problem.md", "prompt.txt", "reading-guide.md",
       "physical-gap.md", "audit.md", "work-log.md", "status.json", "verify-package.py"}
INPUTS = {"scope.json", "statement.md", "manuscript.md", "request.json"}
START = {"started.json"}
PROMPT = {"prompt.md"}
REPORTS = {"response-body.json", "verification.json", "return.json"}
BOUND = INPUTS | START | PROMPT | REPORTS
ERRORS = {"error.json", "transport.json"}
KNOWN = BOUND | ERRORS | {"binding.json"}
VERDICTS = ("correct", "wrong")
HASH_RE = re.compile(r"[0-9a-f]{64}")
RUN_RE = re.compile(r"([0-9]{8}T[0-9]{6}Z)_([0-9a-f]{12})")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def file_digest(stream):
    digest = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(block)
    return digest.hexdigest()


def invalid_constant(_value):
    raise ValueError("non-standard JSON numeric constant")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def parse_json(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_constant=invalid_constant)


def json_object(raw, label):
    try:
        obj = parse_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise ValueError(label + " malformed UTF-8 JSON") from exc
    check(isinstance(obj, dict), label + " expected a JSON object")
    return obj


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def sha_field(value):
    return isinstance(value, str) and HASH_RE.fullmatch(value) is not None


def utc(text):
    check(isinstance(text, str), "invalid timestamp type")
    dt = datetime.fromisoformat(text[:-1] + "+00:00" if text.endswith("Z") else text)
    check(dt.tzinfo is not None and dt.utcoffset() is not None, "timestamp without UTC offset")
    return dt.astimezone(timezone.utc)


def safe_name(name):
    parts = name.split("/")
    check(name and "\\" not in name and ":" not in name and
          all(ord(ch) >= 32 and ch != "\x7f" for ch in name) and
          all(part not in ("", ".", "..") and part == part.rstrip(" .") for part in parts),
          "invalid relative path")
    for part in parts:
        check(part.casefold() not in {"log.md", "__pycache__", ".pytest_cache", ".git"} and
              not part.casefold().endswith((".pyc", ".pyo")), "private log or cache in package")


def inventory(root):
    """List the package before reading any payload. Never follow tree links."""
    files, names = {}, set()
    todo = [root]
    while todo:
        for item in todo.pop().iterdir():
            name = item.relative_to(root).as_posix()
            safe_name(name)
            check(name.casefold() not in names, "case collision at " + name)
            names.add(name.casefold())
            attrs = getattr(item.lstat(), "st_file_attributes", 0)
            check(not item.is_symlink() and not attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0),
                  "linked path " + name)
            if item.is_dir():
                todo.append(item)
            else:
                check(item.is_file(), "non-regular file " + name)
                files[name] = item
    return files


def parse_manifest(raw):
    entries = {}
    for number, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        digest, separator, name = line.partition("  ")
        check(separator and sha_field(digest), "bad checksum line " + str(number))
        safe_name(name)
        check(name not in entries and name not in {ARCHIVE, MANIFEST},
              "duplicate or excluded checksum entry " + name)
        entries[name] = digest
    return entries


def verify_hashes(files):
    check(MANIFEST in files, "missing " + MANIFEST)
    raw = files[MANIFEST].read_bytes()
    expected = parse_manifest(raw)
    actual = set(files) - {ARCHIVE, MANIFEST}
    check(set(expected) == actual, "checksum file set mismatch " +
          repr(sorted(set(expected) ^ actual)[:8]))
    check(TOP <= actual, "missing top-level files " + repr(sorted(TOP - actual)))
    check(expected["prompt.txt"] == PROMPT_SHA256, "different stage prompt")
    for name, digest in expected.items():
        with files[name].open("rb") as src:
            check(file_digest(src) == digest, "SHA-256 mismatch at " + name)
    return {**expected, MANIFEST: sha(raw)}


def verify_archive(source, digests, sizes):
    """The working copy has a ZIP. Its extracted directory omits the ZIP itself."""
    prefix = ARCHIVE[:-4] + "/"
    seen = set()
    with zipfile.ZipFile(source, "r") as archive:
        for entry in archive.infolist():
            check(entry.filename == entry.orig_filename and entry.filename.startswith(prefix)
                  and not entry.is_dir(), "bad archive member prefix or name")
            name = entry.filename[len(prefix):]
            safe_name(name)
            check(name in digests and name not in seen, "unexpected or repeated ZIP member " + name)
            seen.add(name)
            check(entry.file_size == sizes[name] and
                  ((entry.external_attr >> 16) & 0o170000) in (0, 0o100000),
                  "ZIP size or type mismatch at " + name)
            with archive.open(entry, "r") as stream:
                check(file_digest(stream) == digests[name], "ZIP hash mismatch at " + name)
    check(seen == set(digests), "ZIP file set incomplete")


def check_jsonl(path):
    count = 0
    with path.open("rb") as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                parse_json(line)
            except (ValueError, UnicodeError) as exc:
                raise ValueError("bad JSONL at line " + str(number)) from exc
            count += 1
    return count


def review_inputs(tag, data):
    check(INPUTS <= set(data), "incomplete prepared review")
    check(set(data) <= KNOWN, "unrecognized review files " + repr(sorted(set(data) - KNOWN)))
    scope = json_object(data["scope.json"], "scope.json")
    req = json_object(data["request.json"], "request.json")
    check(scope.get("problem_id") == "cb3d/cr-20261221-" + tag and nonempty(scope.get("scope")),
          "scope or problem_id mismatch")
    utc(scope["prepared_utc"])
    check(set(req) == {"statement", "proof"}, "request field set")
    for part, filename in (("statement", "statement.md"), ("proof", "manuscript.md")):
        check(nonempty(req[part]) and req[part].encode("utf-8") == data[filename],
              part + " differs from request")
        check(scope[part + "_sha256"] == sha(data[filename]), part + " differs from scope")
    header, sep, content = req["proof"].partition("\n\n## statement\n")
    check(sep and re.fullmatch(r"# theorem thm:\S+", header) and
          content.startswith(req["statement"].rstrip() + "\n\n## proof\n") and
          req["proof"].endswith("\n"), "manuscript does not state the requested theorem")
    return scope, req


def review_launch(data, scope, req):
    if "started.json" not in data:
        check(set(data) == INPUTS, "records beyond preparation without started.json")
        return None, None
    start = json_object(data["started.json"], "started.json")
    stamp = utc(start["started"])
    check(stamp >= utc(scope["prepared_utc"]), "started before preparation")
    check(start.get("endpoint") == "http://127.0.0.1:8092/verify" and
          type(start.get("timeout")) is int and start["timeout"] == (1960 if scope["problem_id"].endswith(("-review-diagnostic","-review-diagnostic-02")) else 1290 if scope["problem_id"].endswith(("-review-log","-review-log-02")) else 3600),
          "unexpected native endpoint or timeout")
    run_id = None
    if "prompt.md" in data:
        # The service may store CRLF on Windows. Normalize only the prompt comparison;
        # the binding SHA-256 always covers the original, unmodified bytes.
        prompt = data["prompt.md"].decode("utf-8").replace("\r\n", "\n")
        first, sep, _ = prompt.partition(". Statement: ")
        check(sep and first.startswith("Run_id: "), "invalid native prompt header")
        run_id = first[len("Run_id: "):]
        match = RUN_RE.fullmatch(run_id)
        check(match and match.group(2) == scope["statement_sha256"][:12],
              "run ID statement digest mismatch")
        server = datetime.strptime(match.group(1), "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
        # The loopback service creates its directory on receipt, with second precision.
        check(stamp.replace(microsecond=0) <= server and
              (server - stamp).total_seconds() <= start["timeout"],
              "native run ID time incompatible with request")
        expected = ("Run_id: " + run_id + ". Statement: " + req["statement"] +
                    ". Proof:\n" + req["proof"] +
                    "\n\nUse AGENTS.md to verify the above proof for the statement.")
        check(prompt == expected.replace("\r\n", "\n"), "prompt and request differ")
    return start, run_id


def review_response(data, scope, req, start, run_id):
    check(set(data) == BOUND | {"binding.json"}, "incomplete or mixed review output")
    binding = json_object(data["binding.json"], "binding.json")
    response = json_object(data["response-body.json"], "response-body.json")
    native = json_object(data["verification.json"], "verification.json")
    returned = json_object(data["return.json"], "return.json")
    check(binding.get("file_sha256") == {name: sha(data[name]) for name in BOUND},
          "binding file set or file hash mismatch")
    check(binding.get("scope") == scope["scope"] and binding.get("run_id") == run_id,
          "binding scope or run ID mismatch")
    check(binding.get("input_strings_in_prompt") is True and
          binding.get("response_matches_native") is True, "missing affirmative binding checks")
    check(sha_field(binding.get("local_log_sha256")), "invalid private log digest declaration")
    check(utc(binding["finished"]) >= utc(start["started"]), "finished before start")
    check(set(response) == {"verification_report", "verdict", "repair_hints"} and
          response == native, "response does not agree with native result")
    check(returned == {**response, "statement": req["statement"], "endpoint": start["endpoint"]},
          "return does not bind this request, endpoint and response")
    report = response["verification_report"]
    check(isinstance(report, dict) and isinstance(report.get("summary"), str) and
          isinstance(report.get("critical_errors"), list) and isinstance(report.get("gaps"), list)
          and isinstance(response["repair_hints"], str), "malformed verification report")
    check(response["verdict"] in VERDICTS and binding.get("verdict") == response["verdict"],
          "invalid or inconsistent verdict")
    return response["verdict"], binding["finished"]


def review_error(data, start, run_id):
    check("error.json" in data, "transport record without error receipt")
    check(("prompt.md" in data) == ("transport.json" in data),
          "unpaired prompt and transport records")
    failure = json_object(data["error.json"], "error.json")
    check(nonempty(failure.get("error")) and utc(failure["time"]) >= utc(start["started"]),
          "invalid error receipt")
    if "transport.json" in data:
        transport = json_object(data["transport.json"], "transport.json")
        if transport.get("no_verdict") is False:
            check("verification.json" in data and transport.get("worker_sha256")==sha(data["verification.json"]) and json_object(data["verification.json"],"worker")["verdict"] in VERDICTS,"worker file mismatch")
        else:
            check(transport.get("no_verdict") is True and "verification.json" not in data,"unexpected worker result")
        check("verdict" not in transport,
              "transport error cannot certify a verdict")
        check(run_id and transport.get("run_id") == run_id and
              transport.get("prompt_sha256") == sha(data["prompt.md"]),
              "transport and prompt disagree")
        check(sha_field(transport.get("local_log_sha256")), "invalid private log digest declaration")
        check("diagnostic" not in transport or nonempty(transport["diagnostic"]),
              "invalid transport diagnostic")
    return failure["time"]


def verify_review(tag, meta, data):
    """Conclusive results require the complete response chain and matching public status."""
    check(isinstance(meta, dict), "review status is not an object")
    scope, req = review_inputs(tag, data)
    start, run_id = review_launch(data, scope, req)
    finished = None
    if ((REPORTS - {"verification.json"}) | {"binding.json"}) & set(data):
        state, finished = review_response(data, scope, req, start, run_id)
    elif ERRORS & set(data):
        finished = review_error(data, start, run_id)
        state = "error"
    else:
        state = "started" if start else "prepared"
    if run_id and finished:
        received = datetime.strptime(run_id.split("_")[0], "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
        check(received <= utc(finished), "run ID time after recorded finish")
    verdict = meta.get("verdict")
    if state in VERDICTS:
        check(verdict == state, "missing or conflicting conclusive status")
    elif verdict not in (None, ""):
        allowed = {"error"} if state == "error" else {"prepared", "pending"}
        if state == "started":
            allowed.add("started")
        check(verdict in allowed, "public status disagrees with non-conclusive records")
    for key in ("scope", "problem_id", "proof_sha256", "statement_sha256"):
        if key in meta:
            check(meta[key] == scope[key], "status mismatch for " + key)
    if "run_id" in meta:
        check((meta["run_id"] or None) == run_id, "public status run ID mismatch")
    for key, raw in (("prepared_utc", scope["prepared_utc"]),
                     ("started_utc", start["started"] if start else None),
                     ("finished_utc", finished)):
        if meta.get(key):
            check(raw and utc(meta[key]) == utc(raw), "status mismatch for " + key)
    for key in ("binding", "transport"):
        if meta.get(key):
            filename = key + ".json"
            check(filename in data and meta[key] == tag + "/" + filename,
                  "status mismatch for " + key + " path")
    return state


def verify_status(status, digests):
    for key, expected in (("baseline", BASELINE),
                          ("branch", "refs/heads/author/cb3d-rethlas-20261213"),
                          ("archive", "research/cb3d-cr-20261221")):
        if key in status:
            check(status[key] == expected, "status.json mismatch for " + key)
    inputs = status.get("inputs")
    if isinstance(inputs, dict):
        for key, filename in (("prompt", "prompt.txt"), ("problem", "problem.md")):
            if sha_field(inputs.get(key)):
                check(inputs[key] == digests[filename], "status input mismatch for " + filename)
    check(status["status"] == "paused_open" and status["problem"] == "INCOMPLETE — OPEN"
          and not status["terminal_proof"] and set(status["scope"].values()) == {"OPEN"}
          and status["formalization"] == "NOT_LEAN_FORMALIZED", "scope/status mismatch")
    entries = status.get("reviews")
    check(isinstance(entries, dict) and entries, "missing status.json reviews")
    return entries


# These archival navigation pointers are never included in the verdict scope.
LINK_PAGES = {}

def verify_tables(files, digests, status, stats):
    """Check internal cross-references independently of the release tooling."""
    def table(name, header):
        lines = files[name].read_text("utf8").splitlines()
        keys = header.split()
        check(lines and lines[0].split("\t") == keys, "unexpected table header " + name)
        seen = set()
        for line in lines[1:]:
            values = line.split("\t")
            check(len(values) == len(keys) and values[0] not in seen,
                  "malformed or duplicate row in " + name)
            seen.add(values[0])
            yield dict(zip(keys, values))

    def ledger(label):
        path = "native/" + label + "/verification_reports.jsonl"
        entries = []
        for line in files[path].read_bytes().splitlines():
            if not line.strip():
                continue
            record = json_object(line, path)
            check(record["channel"] == "verification_reports", "unexpected report channel")
            entries.append(record["record"])
        return entries

    checks=set()
    for row in table("check-files.tsv","path run_id sha256"):
        path = row["path"]
        tag = path.split("/")[1]
        check(path.startswith("checks/") and row["run_id"] == status["reviews"][tag]["run_id"]
              and row["sha256"] == digests[path], "check file mismatch "+path)
        checks.add(path)
    check(checks == {p for p in files if p.startswith("checks/")}, "missing review attachment")
    for row in table("replay/records.tsv","script source_sha256 exit output output_sha256"):
        check(row["exit"]=="0" and digests[row["script"]] == row["source_sha256"]
              and digests[row["output"]] == row["output_sha256"], "replay mismatch")
    author = set()
    for row in table("author-files.tsv", "path source_relative_to_generation bytes sha256"):
        path = row["path"]
        check(row["source_relative_to_generation"] == "results/cb3d/" + path[7:] and
              digests[path] == row["sha256"] and int(row["bytes"]) == files[path].stat().st_size,
              "author file mismatch " + path)
        author.add(path)
    check(author == {name for name in files if name.startswith("author/")} and
          status["author_count"] == len(author), "author table coverage")

    native, total = set(), 0
    for row in table("native-files.tsv", "path entries sha256"):
        path = row["path"]
        count = check_jsonl(files[path]) if path.endswith(".jsonl") else 0
        check(int(row["entries"]) == count and digests[path] == row["sha256"],
              "native file mismatch " + path)
        total += count
        native.add(path)
    check(native == {name for name in files if name.startswith("native/")} and
          total == status["native_record_count"], "native table coverage")
    stats["native_rows"] = total

    tags, parent = set(), ledger("cr-20261221")
    for row in table("native-inputs.tsv",
                     "problem_id source_blueprint manuscript sha256 source_data statement statement_sha256"):
        tag = row["manuscript"].split("/")[0]
        info = status["reviews"][tag]
        rid = "cb3d/cr-20261221-" + tag
        signed = info["verdict"] == "correct"
        source = "blueprint_verified.md" if signed else "blueprint.md"
        check(rid == row["problem_id"] == info["problem_id"] and
              row["source_blueprint"] == "results/" + rid + "/" + source and
              row["source_data"] == "data/" + rid + ".md", "problem ID mismatch " + tag)
        for key, digest_key in (("manuscript", "sha256"), ("statement", "statement_sha256")):
            check(row[key] == tag + "/" + key + ".md" and
                  row[digest_key] == digests[row[key]], "native input mismatch " + tag)
        reports = ledger(rid.split("/", 1)[1])
        if info["verdict"] in VERDICTS:
            response = json_object(files[tag + "/return.json"].read_bytes(), tag)
            check(reports == [response] and response in parent, "missing report copy " + tag)
            parent.remove(response)
            stats["copies"] += 2
        else:
            check(not reports, "unexpected review report " + tag)
        tags.add(tag)
    # In addition to exact copies the parent channel contains eleven author notes.
    # Verify their pointers separately. They do not count as additional service reports.
    notes = {"CR-EQ-pass":"review-exact-paired","CR-HS-pass":"review-phase-step-02",
             "CR-LT-pass":"review-transform"}
    notes.update({"CR-CHECK-"+x:"review-"+x for x in
                 ("wide","rings","ports","six","intersection","fluxrank","amplification","observe")})
    for record in parent[:]:
        tag = notes.pop(record["id"])
        check(status["reviews"][tag]["verdict"] == "correct", "memo verdict reference")
        if "receipt" in record:
            check(record["receipt"].replace(chr(92),"/").endswith("/"+tag+"/response-body.json")
                  and record["verdict"] == "correct", "memo path")
        else:
            check(tag in record["detail"], "memo reference")
        parent.remove(record)
    check(not notes, "missing author memos")
    check(not parent and tags == set(status["reviews"]), "review ledger coverage")
    counts = {key: stats[key] for key in ("correct", "wrong", "error", "started", "prepared")
              if stats[key]}
    check(counts == status["counts"], "incorrect status totals")


def verify_records(files, digests):
    status = json_object(files["status.json"].read_bytes(), "status.json")
    entries = verify_status(status, digests)
    check(all(digests.get(p) == h for p,h in LINK_PAGES.items()), "changed or missing reference pages")
    groups, stats = {}, Counter()
    for name, path in files.items():
        folder, slash, child = name.partition("/")
        if not slash:
            continue
        if name in LINK_PAGES:
            check(hashlib.sha256(path.read_bytes()).hexdigest() == LINK_PAGES[name], "bad reference")
            continue
        if folder.startswith("review-"):
            check("/" not in child, "review originals must be flat " + name)
            groups.setdefault(folder, {})[child] = path
        elif folder in {"author", "native"}:
            stats[folder] += 1
            if name.endswith(".jsonl"):
                try:
                    stats["rows"] += check_jsonl(path)
                except ValueError as exc:
                    raise ValueError(name + " " + str(exc)) from exc
                stats["jsonl"] += 1
    check(set(groups) == set(entries), "review directory/status mismatch " +
          repr(sorted(set(groups) ^ set(entries))))
    check(stats["author"] and stats["native"] and stats["jsonl"],
          "expected author material and native ledgers")
    for tag, paths in sorted(groups.items()):
        try:
            data = {name: item.read_bytes() for name, item in paths.items()}
            state = verify_review(tag, entries[tag], data)
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise ValueError(tag + " " + str(exc)) from exc
        stats[state] += 1
        stats["reviews"] += 1
        stats["transport"] += int("transport.json" in data)
    verify_tables(files, digests, status, stats)
    return stats


def verify(root):
    files = inventory(root)
    digests = verify_hashes(files)
    if ARCHIVE in files:
        verify_archive(files[ARCHIVE], digests, {n: files[n].stat().st_size for n in digests})
    stats = verify_records(files, digests)
    stats["originals"] = len(digests) - 1
    stats["archive"] = int(ARCHIVE in files)
    return stats


def main():
    stats = verify(Path(__file__).resolve().parent)
    print("CB-CR-20261221 offline integrity and public review bindings passed")
    print("SHA-256 originals =", stats["originals"],
          "| ZIP =", "matched" if stats["archive"] else "absent (extracted tree)")
    print("Author files =", stats["author"], "| native files =", stats["native"],
          "| JSONL files =", stats["jsonl"], "| JSONL records =", stats["rows"])
    print("Reviews =", stats["reviews"], "| " +
          ", ".join(key + "=" + str(stats[key]) for key in
                    ("correct", "wrong", "error", "prepared", "started")))
    print("Native entries =", stats["native_rows"], "| verified parent/child copies =", stats["copies"])
    print("Transport receipts =", stats["transport"])
    print("Only correct and wrong are review verdicts. They apply to the exact input in each scope.")
    print("Private log digests are declarations only. No mathematical conclusion follows from this check.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, zipfile.BadZipFile) as exc:
        print("CB-CR-20261221 integrity check FAILED", str(exc), file=sys.stderr)
        sys.exit(1)
