#!/usr/bin/env python3
"""Prepare this project's one review packet; NEVER submit or review anything.

Main must first inspect the final delivery and confirm that max has completed
and stopped. Then, from the project root, run:

  python3 control/freeze_review_packet.py \
      --completed-max-report worker_report/max/YYYYMMDDTHHMMSSZ.md

The report argument is main's explicit selection of the completed integration
report, not an automatic claim of completion or process liveness. No process,
service, fact store, memory, network, or external project is accessed.

Input and output locations are fixed. Existing archives/mathematics_001 is
always refused, including a partial directory from a failed invocation. Source
files are read as bytes, copied without rewriting, and checked again before and
after writing. Only a NEW packet is written. A write failure may leave a partial
packet; do not retry over it. INDEX.md and PROVENANCE_RECEIPT.json are written
last. Neither is an acceptance, review, authorization, stop, or upload receipt.

EXTERNAL_REFS must be an array of dictionaries. Local file bindings may use
local_path/local_statement/local_proof/local_review/local_source/local_manifest,
path/source_path/file/source_manifest, or a project-relative path value beneath
materials/, literature/, results/, control/, tasks/, or worker_report/. Nested
objects/lists are supported. Corresponding *_sha256 or sha256 fields, and the
existing control/INPUT_BINDING.json entries, are checked when available. Each
reference needs a local file binding. Unsupported/missing paths fail; URLs are
never fetched, and historical absolute paths in copied manifests are not followed.

This is Python-stdlib byte packaging, hashing and JSON handling only. It does
not assess mathematical completeness, applicability, correctness, or readiness.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys


ROOT = Path(__file__).absolute().parent.parent
PROJECT_NAME = "cb-w5-second-halving-20261024"
FINAL = "results/max/final_candidate/"
DEST = "archives/mathematics_001"
W4 = "materials/W4_FIXED_3e77d17/project/"
W4_PACKET = W4 + "archives/mathematics_001/"
SCOPE_SHA256 = "a7739a64644903cd819ad3a44a0ba76dba28cbe959961a751ad8299a9a303e55"
DELIVERABLES = (
    "STATEMENT.md", "PROOF.md", "STATE_PRICE_TABLE.md", "RESOURCE_CHANGE.md",
    "DEPENDENCIES.md", "EXTERNAL_REFS.json", "READING_LEDGER.md", "REPORT.md",
)
TREES = ("results/max", "results/max2", "results/max3", "results/main",
         "tasks", "worker_report")
FORBIDDEN_PARTS = {".git", ".codex-home", ".codex", "workers", "local_memory",
                   "global_memory", "fact_graph", "subagents"}
PUBLIC_PREFIXES = ("materials/", "literature/", "results/", "control/",
                   "tasks/", "worker_report/")
PATH_KEYS = {"path", "file", "source_path", "source_manifest", "local_path",
             "local_statement", "local_proof", "local_review", "local_source",
             "local_manifest", "local_file", "local_files", "local_paths"}
AUTHOR_STATUS = "AUTHOR/UNVERIFIED; all original labels retained; no new review"
ADVICE_STATUS = "Draft/advice or coordination record; no new mathematical evidence"
HISTORY_STATUS = (
    "Historical source text at its inherited scope; original labels retained; "
    "historical source native registration remains BLOCKED in this lineage; "
    "no W5 predecessor or historical recertification"
)
W4_STATUS = (
    "External scoped accepted W4 evidence (bd62f7fad5a34b2f) only; original "
    "AUTHOR labels retained; no W5 review or historical-source recertification"
)

# Known bindings from PROBLEM.md and REVIEW_PACKET_CHECKLIST.md, not new verdicts.
KNOWN = {
    W4_PACKET + "submission/SUBMITTED_STATEMENT.md": "7214f5a848899dbc3720baca5217dad7899be68d1f6f5f7d58f828e890a71c98",
    W4_PACKET + "submission/SUBMITTED_PROOF.md": "54cca16d1e08b69e1632dd3ab8566e08144dbee634b61b1995276664f6e02457",
    W4_PACKET + "submission/STATEMENT_CLAIM.md": "cabad7b7dcb7e9ac9a373c261fb2507b75c571e64abe7c45817fc254047a8c48",
    W4_PACKET + "review/verification.json": "5fcf708987105876cf1d75b6e4531be10570c9e667dc999424c3ea964dd18398",
    W4_PACKET + "review/RAW_TOOL_RETURN.json": "ec7cab81ba72dcc6a1740aaeb11647d7cfda76c6a6373c6452509647eab36192",
    W4_PACKET + "accepted/bd62f7fad5a34b2f.md": "5c0f9ffb4ec04e0c42ce4c07de986689d3189c137cac5a5768c4ddf1c0f20837",
    W4_PACKET + "accepted/FACT_READBACK.json": "295023b1d56aa68f47b38ee645d13c314058fd7095546b08c344aceb169da8a5",
    W4_PACKET + "files/max/PROOF.md": "d136a4243be87f7796c3fdc02a8395e3add20f5bf07858b8333f5fde31462b51",
    W4_PACKET + "files/max/DEPENDENCIES.md": "74e5cef96045b6152a38dbd382657a84980b6fa205a031d36eb1cfc2026e0646",
    W4_PACKET + "files/max/READING_LEDGER.md": "e25c69fd8ffaad52a91fb4f5984be59f0c59894da98ef53c0dbbaee605f35327",
    W4_PACKET + "submission/EXTERNAL_REFS.json": "faf962d035ddbd37719bd240a8c606c4bf46d9ce4e736bfdaed243400e8cfcee",
    W4 + "materials/history/W1/PROOF.md": "0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321",
    W4 + "materials/history/W1_ARCHIVE/files/native/author_001/results/W1/PARAMETER_WINDOW.md": "014467a928863bd931dd66434feceb635269a4b413270d58974801e5696b97c7",
    W4 + "materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md": "564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4",
    W4 + "materials/history/HISTORICAL_CORPUS/20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md": "20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c",
    W4 + "materials/history/W3/files/math/frozen_001/author_001/PROOF.md": "fc55a6c579ec56db20a0c555c5a5f15371485e633c0448c8c25952499c19cade",
    W4 + "materials/history/W2/PROOF.md": "18183d6d3930aaee81978f1e74f94d636f3ef72270e04b6e1d4be54c6b678327",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
            + "\n").encode("utf-8")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key: " + key)
        result[key] = value
    return result


def load_json(data):
    def invalid_constant(value):
        raise ValueError("Non-JSON numeric constant: " + value)
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_constant=invalid_constant)


def local_path(name):
    """Reject traversal and every symlink, including symlinked parents."""
    require(isinstance(name, str) and name and "\\" not in name,
            "Expected a literal project-relative path")
    parts = name.split("/")
    require(not Path(name).is_absolute() and all(p not in ("", ".", "..") for p in parts),
            "Noncanonical or outside-project path: " + name)
    require(not FORBIDDEN_PARTS.intersection(parts), "Private/store path refused: " + name)
    path = ROOT
    for part in parts:
        path = path / part
        require(not path.is_symlink(), "Symlink refused: " + name)
    return path


def signature(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def read_stable(name):
    path = local_path(name)
    before = path.stat()
    require(stat.S_ISREG(before.st_mode), "Not a regular file: " + name)
    data = path.read_bytes()
    after = local_path(name).stat()
    require(signature(before) == signature(after) and len(data) == after.st_size,
            "Input changed while reading: " + name)
    return data, signature(after)


def tree_files(name, manifests_only=False):
    base = local_path(name)
    require(base.is_dir(), "Missing input directory: " + name)
    found = []

    def walk_error(error):
        raise error

    for parent, dirs, files in os.walk(base, followlinks=False, onerror=walk_error):
        if not manifests_only:
            require(not FORBIDDEN_PARTS.intersection(dirs),
                    "Private/store directory encountered in required public tree: " + str(parent))
        dirs[:] = sorted(d for d in dirs if d not in FORBIDDEN_PARTS)
        for dirname in dirs:
            local_path((Path(parent) / dirname).relative_to(ROOT).as_posix())
        for filename in sorted(files):
            upper = filename.upper()
            if manifests_only and not any(word in upper for word in (
                    "MANIFEST", "BINDING", "CHECKSUM", "SHA256SUM", "SOURCE_INDEX",
                    "CORE_INDEX", "SOURCE_LOCK")):
                continue
            relative = (Path(parent) / filename).relative_to(ROOT).as_posix()
            local_path(relative)
            found.append(relative)
    return sorted(found)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--completed-max-report", required=True,
                        help="Explicit completed worker_report/max/YYYYMMDDTHHMMSSZ.md")
    args = parser.parse_args()
    require(ROOT.name == PROJECT_NAME, "This utility is fixed to the W5 project")
    destination = local_path(DEST)
    require(not destination.exists(), "Refusing existing " + DEST)
    report = args.completed_max_report
    match = re.fullmatch(r"worker_report/max/(\d{8}T\d{6}Z)\.md", report)
    require(match is not None, "Pass an explicit timestamped completed max report path")
    datetime.strptime(match.group(1), "%Y%m%dT%H%M%SZ")
    started = datetime.now(timezone.utc).isoformat()
    inputs, outputs = {}, {}

    def preserve(name, category, status, reason, expected=None):
        if name not in inputs:
            data, stamp = read_stable(name)
            if name.startswith(FINAL):
                target = "originals/final_candidate/" + name[len(FINAL):]
            elif name.startswith(TREES) or name == "literature/SURVEY.md":
                target = "drafts_advice/" + name
            elif category == "source_manifest":
                target = "drafts_advice/source_manifests/" + name
            else:
                target = "inputs/" + name
            require(target not in outputs, "Duplicate packet path: " + target)
            outputs[target] = data
            inputs[name] = {
                "original_path": name, "preserved_path": target,
                "bytes": len(data), "sha256": sha(data),
                "original_status": status, "roles": [], "reasons": [],
                "source_stat": list(stamp),
            }
        record = inputs[name]
        if category not in record["roles"]:
            record["roles"].append(category)
        if reason not in record["reasons"]:
            record["reasons"].append(reason)
        if expected is not None:
            require(isinstance(expected, str) and re.fullmatch(r"[0-9a-fA-F]{64}", expected),
                    "Invalid declared SHA256 for " + name)
            require(record["sha256"] == expected.lower(), "Source hash mismatch: " + name)
        return outputs[record["preserved_path"]]

    # Preflight happens before creating the destination or any packet files.
    problem = preserve("PROBLEM.md", "task_scope", "Fixed task scope, not a proved theorem",
                       "Complete unchanged operator problem", SCOPE_SHA256)
    for name in DELIVERABLES + ("PROBLEM_SCOPE_ATTACHMENT.md",):
        data = preserve(FINAL + name, "final_author_original", AUTHOR_STATUS,
                        "Required final integration deliverable")
        require(bool(data.strip()), "Empty final deliverable: " + name)
        data.decode("utf-8")
    require(outputs[inputs[FINAL + "PROBLEM_SCOPE_ATTACHMENT.md"]["preserved_path"]] == problem,
            "PROBLEM_SCOPE_ATTACHMENT.md differs from the fixed PROBLEM.md bytes")
    report_data = preserve(report, "explicit_completed_report", ADVICE_STATUS,
                           "Completed integration report explicitly selected by main")
    report_text = report_data.decode("utf-8")
    require("final_candidate" in report_text, "Selected report does not identify final_candidate")
    require(re.search(r"\b(?:complete|completed|ready)\b", report_text, re.IGNORECASE),
            "Selected report has no completion/readiness wording; main must inspect it")

    inventories = {name: tree_files(name) for name in TREES}
    inventories["materials_source_manifests"] = tree_files("materials", manifests_only=True)
    for name, paths in inventories.items():
        require(bool(paths), "Empty required source group: " + name)
        for path in paths:
            metadata = name == "materials_source_manifests"
            preserve(path, "source_manifest" if metadata else name,
                     AUTHOR_STATUS if path.startswith(("results/max/", "results/max2/", "results/max3/"))
                     else ADVICE_STATUS,
                     "Preserved source-binding metadata, not independently recertified" if metadata
                     else "Complete original draft/advice tree; no status upgrade")
    for name in ("literature/SURVEY.md", "INPUT_INDEX.md", "control/INPUT_BINDING.json",
                 "control/REVIEW_PREPARATION.md", "control/freeze_review_packet.py"):
        preserve(name, "source_manifest" if "BINDING" in name else "preparation_context",
                 ADVICE_STATUS, "Original operational or reading context; not a verdict")
    for name, expected in KNOWN.items():
        preserve(name, "bound_W4_original" if name.startswith(W4_PACKET) else "historical_source",
                 W4_STATUS if name.startswith(W4_PACKET) else HISTORY_STATUS,
                 "Known exact W4 snapshot binding from the problem/checklist", expected)
    for name in (W4_PACKET + "RESULT.md", W4_PACKET + "INDEX.md", W4 + "ROUTES.md",
                 W4 + "control/MAIN_READING_LEDGER.md",
                 W4_PACKET + "context/MAIN_READING_LEDGER.md"):
        preserve(name, "historical_context", ADVICE_STATUS,
                 "Original historical scope/context; not a new acceptance")

    binding = load_json(outputs[inputs["control/INPUT_BINDING.json"]["preserved_path"]])
    require(isinstance(binding, dict) and isinstance(binding.get("files"), list),
            "Unsupported INPUT_BINDING.json shape")
    declared = {}
    for item in binding["files"]:
        require(isinstance(item, dict) and isinstance(item.get("local_path"), str)
                and isinstance(item.get("sha256"), str), "Malformed input-binding entry")
        key = item["local_path"]
        require(key not in declared or declared[key] == item["sha256"],
                "Conflicting input-binding entries: " + key)
        declared[key] = item["sha256"]

    refs_data = outputs[inputs[FINAL + "EXTERNAL_REFS.json"]["preserved_path"]]
    refs = load_json(refs_data)
    require(isinstance(refs, list) and all(isinstance(item, dict) for item in refs),
            "EXTERNAL_REFS.json must be an array of dictionaries")
    # Main's citation-only augmentation: retain the author JSON unchanged in
    # originals, while durably binding the complete affected-source manifest.
    require(len(refs) == 1 and refs[0].get("external_fact_id") == "bd62f7fad5a34b2f",
            "Unexpected final source scope; main must inspect")
    refs[0]["w5_affected_source_manifest"] = {
        "local_manifest": FINAL + "DEPENDENCIES.md",
        "manifest_sha256": inputs[FINAL + "DEPENDENCIES.md"]["sha256"],
        "scope": "Exact W5 uses of W1/window, AFFC, AC6 and W3 within the inherited W4 boundary; no new foundation certification",
    }
    submitted_refs_data = json_bytes(refs)
    ref_sources = []

    def bind_reference(path, pointer, expected=None):
        require(path.startswith(PUBLIC_PREFIXES),
                "Reference needs an exact local public path at " + pointer)
        preserve(path, "external_ref_source", HISTORY_STATUS,
                 "Exact local source named by final EXTERNAL_REFS at " + pointer, expected)
        ref_sources.append({
            "json_pointer": pointer, "original_path": path,
            "preserved_path": inputs[path]["preserved_path"],
            "sha256": inputs[path]["sha256"], "bytes": inputs[path]["bytes"],
            "declared_reference_sha256": expected,
        })

    def reference_paths(value, pointer, path_context=False):
        if isinstance(value, list):
            for index, child in enumerate(value):
                reference_paths(child, pointer + "/" + str(index), path_context)
        elif isinstance(value, str):
            if path_context or value.startswith(PUBLIC_PREFIXES):
                bind_reference(value, pointer)
        elif isinstance(value, dict):
            for key, child in value.items():
                child_pointer = pointer + "/" + key.replace("~", "~0").replace("/", "~1")
                is_path_key = key in PATH_KEYS
                require(not is_path_key or isinstance(child, (str, list, dict)),
                        "Missing or unsupported local source binding at " + child_pointer)
                if isinstance(child, str) and (is_path_key or child.startswith(PUBLIC_PREFIXES)):
                    # Do not silently reinterpret URLs, historical absolute paths, or fragments.
                    stem = key[6:] if key.startswith("local_") else key
                    expected = value.get(stem + "_sha256")
                    if expected is None:
                        expected = value.get("sha256")
                    if expected is None and stem in ("path", "file", "source", "source_path"):
                        expected = value.get("source_sha256")
                    bind_reference(child, child_pointer, expected)
                elif isinstance(child, (list, dict)):
                    reference_paths(child, child_pointer, is_path_key)

    for index, ref in enumerate(refs):
        count = len(ref_sources)
        reference_paths(ref, "/" + str(index))
        require(len(ref_sources) > count, "Reference has no usable local source: " + str(index))
    for name, record in inputs.items():
        if name in declared:
            require(record["sha256"] == declared[name], "INPUT_BINDING mismatch: " + name)
            record["input_binding_sha256"] = declared[name]
        if name.startswith("materials/W4_FIXED_3e77d17/"):
            require(name in declared, "W4 snapshot source is absent from INPUT_BINDING: " + name)

    def source(name):
        return outputs[inputs[name]["preserved_path"]]

    statement = source(FINAL + "STATEMENT.md")
    author_proof = source(FINAL + "PROOF.md")
    chunks, segments, components = [], [], []
    offset = 0

    def segment(kind, data, **extra):
        nonlocal offset
        start = offset
        offset += len(data)
        segments.append(dict(kind=kind, start_byte=start, end_byte_exclusive=offset,
                             bytes=len(data), sha256=sha(data), **extra))
        chunks.append(data)
        return start, offset

    segment("unchanged_author_proof_prefix", author_proof, original_path=FINAL + "PROOF.md")
    segment("appendix_introduction", (
        "\n\n---\n\n# Byte-preserved dependency and task-scope appendix\n\n"
        "The preceding bytes are the complete final AUTHOR/UNVERIFIED proof. "
        "The following source material exposes dependencies and task scope for the "
        "upcoming review. Inclusion is not a review, a local accepted fact, or "
        "historical recertification. W4 acceptance has only its recorded external "
        "scope. All original AUTHOR labels and historical registration limits remain. "
        "PROBLEM is the task scope, not the theorem claimed proved.\n"
    ).encode("utf-8"))

    specs = [(FINAL + name, None, AUTHOR_STATUS, "Complete final author dependency/delivery document")
             for name in ("DEPENDENCIES.md", "EXTERNAL_REFS.json", "STATE_PRICE_TABLE.md",
                          "RESOURCE_CHANGE.md", "READING_LEDGER.md")]
    specs += [
        ("PROBLEM.md", None, "Unchanged task scope; not the theorem claimed proved",
         "Complete operator scope; byte-identical final PROBLEM_SCOPE_ATTACHMENT.md retained"),
        (W4_PACKET + "submission/SUBMITTED_STATEMENT.md", None, W4_STATUS,
         "Complete external W4 accepted scope"),
        (W4_PACKET + "submission/SUBMITTED_PROOF.md", None, W4_STATUS,
         "Complete external W4 proof and its existing dependency/scope appendix"),
        (W4_PACKET + "review/verification.json", None, W4_STATUS,
         "Exact historical W4 verification record; no verification of W5"),
        (W4 + "materials/history/W1/PROOF.md", (1, 211),
         "AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW in original bytes; " + HISTORY_STATUS,
         "Requested W1 original selectors and affected interfaces, lines 1-211 inclusive"),
        (W4 + "materials/history/W1_ARCHIVE/files/native/author_001/results/W1/PARAMETER_WINDOW.md",
         None, "AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW in original bytes; " + HISTORY_STATUS,
         "Complete original W1 parameter-window record"),
        (W4 + "materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md",
         (559, 1197), HISTORY_STATUS,
         "Requested AFFC sections 3-8, original file lines 559-1197 inclusive"),
        (W4 + "materials/history/HISTORICAL_CORPUS/20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md",
         (723, 832), HISTORY_STATUS,
         "Affected AC6 actual shape response and conormal interfaces, sections 5.3-5.4; original file lines 723-832 inclusive"),
        (W4 + "materials/history/W3/files/math/frozen_001/author_001/PROOF.md", None,
         "Original author derivation; historical scoped public-correct evidence is limited "
         "to P1-P5 and explicit conditional diagnostics; " + HISTORY_STATUS,
         "Complete original W3 proof, with all original qualifications"),
    ]
    for index, (name, line_range, status, reason) in enumerate(specs, 1):
        full = source(name)
        start, end = 0, len(full)
        range_record = {"kind": "complete_file"}
        if line_range is not None:
            # LF is the line delimiter. Retain CRLF bytes and an unterminated EOF.
            lines = full.split(b"\n")
            lines = [line + b"\n" for line in lines[:-1]] + ([lines[-1]] if lines[-1] else [])
            first, last = line_range
            require(1 <= first <= last <= len(lines), "Missing requested source lines: " + name)
            start = sum(len(line) for line in lines[:first - 1])
            end = sum(len(line) for line in lines[:last])
            range_record = {"kind": "inclusive_lines", "first": first, "last": last,
                            "delimiter": "LF; retain CRLF and original EOF bytes"}
        excerpt = full[start:end]
        excerpt.decode("utf-8")
        component = {
            "component": index, "original_path": name, "original_range": range_record,
            "original_full_sha256": sha(full), "original_full_bytes": len(full),
            "source_start_byte": start, "source_end_byte_exclusive": end,
            "excerpt_sha256": sha(excerpt), "excerpt_bytes": len(excerpt),
            "preserved_original": inputs[name]["preserved_path"],
            "original_status": status, "reason": reason,
        }
        header = ("\n\n### Appendix component %02d: %s\n\n" % (index, Path(name).name)).encode("utf-8")
        header += b"Provenance metadata:\n\n```json\n" + json_bytes(component) + b"```\n\nBegin exact source bytes:\n\n"
        segment("component_label_and_provenance", header, component=index)
        a, b = segment("exact_source_bytes", excerpt, component=index, original_path=name)
        component["submitted_proof_start_byte"] = a
        component["submitted_proof_end_byte_exclusive"] = b
        components.append(component)
        segment("component_boundary", ("\n\nEnd of appendix component %02d.\n" % index).encode("utf-8"),
                component=index)
    proof = b"".join(chunks)
    require(proof[:len(author_proof)] == author_proof, "Author proof prefix mismatch")
    for item in segments:
        require(sha(proof[item["start_byte"]:item["end_byte_exclusive"]]) == item["sha256"],
                "Assembly offset/hash mismatch")
    # The native readback parser gives these exact headings special meaning.
    # Refuse a collision rather than silently edit any original source bytes.
    for field, data in (("statement", statement), ("proof", proof)):
        for line_number, line in enumerate(data.decode("utf-8").splitlines(), 1):
            require(line.strip().lower() not in {"## statement", "## proof", "## intuition"},
                    "Native readback delimiter collision in %s line %d; main must inspect" % (field, line_number))

    payload = {"statement": statement.decode("utf-8"), "proof": proof.decode("utf-8"),
               "predecessors": [], "glossary_introduces": {}, "external_refs": refs}
    payload_data = json_bytes(payload)
    decoded = load_json(payload_data)
    require(set(decoded) == {"statement", "proof", "predecessors", "glossary_introduces", "external_refs"},
            "Unexpected payload field")
    require(decoded["predecessors"] == [] and decoded["glossary_introduces"] == {}
            and decoded["external_refs"] == refs, "Payload metadata roundtrip mismatch")
    roundtrip = {"method": "Parse saved JSON representation, encode each field as UTF-8; no normalization",
                 "payload_sha256": sha(payload_data), "external_refs_structurally_equal": decoded["external_refs"] == refs,
                 "fields": {}}
    for field, data in (("statement", statement), ("proof", proof)):
        recovered = decoded[field].encode("utf-8")
        equal = recovered == data
        require(equal, "JSON field byte roundtrip mismatch: " + field)
        outputs["submission/ROUNDTRIP_" + field.upper() + ".md"] = recovered
        roundtrip["fields"][field] = {"raw_bytes_equal": equal, "original_bytes": len(data),
                                       "roundtrip_bytes": len(recovered), "original_sha256": sha(data),
                                       "roundtrip_sha256": sha(recovered)}
    outputs.update({
        "submission/SUBMITTED_STATEMENT.md": statement,
        "submission/SUBMITTED_PROOF.md": proof,
        "submission/EXTERNAL_REFS.json": submitted_refs_data,
        "submission/EXTERNAL_REFS_AUGMENTATION.json": json_bytes({
            "kind": "main citation metadata only; no mathematical change",
            "author_refs_sha256": sha(refs_data),
            "submitted_refs_sha256": sha(submitted_refs_data),
            "added_field": "/0/w5_affected_source_manifest",
            "author_original_preserved": inputs[FINAL + "EXTERNAL_REFS.json"]["preserved_path"],
        }),
        "submission/PAYLOAD.json": payload_data,
        "submission/JSON_ROUNDTRIP.json": json_bytes(roundtrip),
        "submission/EXTERNAL_REF_SOURCE_MAP.json": json_bytes(ref_sources),
        "submission/ASSEMBLY.json": json_bytes({
            "offset_convention": "zero-based byte offsets; end exclusive; no newline or Unicode normalization",
            "statement_original_path": FINAL + "STATEMENT.md", "statement_sha256": sha(statement),
            "statement_bytes": len(statement),
            "statement_raw_bytes_equal": statement == source(FINAL + "STATEMENT.md"),
            "proof_sha256": sha(proof), "proof_bytes": len(proof),
            "author_proof_prefix_bytes": len(author_proof), "author_proof_prefix_sha256": sha(author_proof),
            "author_proof_raw_prefix_equal": proof[:len(author_proof)] == author_proof,
            "segments": segments, "appendix_components": components,
        }),
        "INPUT_MANIFEST.json": json_bytes({
            "project": PROJECT_NAME, "capture_started_utc": started,
            "completed_max_report_selected_by_main": report,
            "scope_attachment_raw_equal": source(FINAL + "PROBLEM_SCOPE_ATTACHMENT.md") == problem,
            "directories": inventories, "inputs": [inputs[name] for name in sorted(inputs)],
            "status": "Byte provenance only; all original evidence labels preserved",
        }),
    })

    def recheck_inputs():
        for name, record in inputs.items():
            data, stamp = read_stable(name)
            require(list(stamp) == record["source_stat"] and data == source(name),
                    "Input changed during preparation: " + name)
        for name in TREES:
            require(tree_files(name) == inventories[name], "Input directory changed: " + name)
        require(tree_files("materials", manifests_only=True) == inventories["materials_source_manifests"],
                "Source-manifest inventory changed")

    recheck_inputs()
    # Exclusive creation: no overwrites, replacement, automatic cleanup or retries.
    parent = local_path("archives")
    parent.mkdir(exist_ok=True)
    destination = local_path(DEST)
    destination.mkdir(exist_ok=False)

    def write_new(name, data):
        target = local_path(DEST + "/" + name)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(data)
        require(target.read_bytes() == data, "Written file byte mismatch: " + name)

    for name, data in sorted(outputs.items()):
        write_new(name, data)
    # Check the actual saved JSON and saved submitted fields, not only memory.
    saved = load_json(local_path(DEST + "/submission/PAYLOAD.json").read_bytes())
    for field in ("statement", "proof"):
        recovered = saved[field].encode("utf-8")
        require(recovered == local_path(DEST + "/submission/SUBMITTED_" + field.upper() + ".md").read_bytes()
                == local_path(DEST + "/submission/ROUNDTRIP_" + field.upper() + ".md").read_bytes(),
                "Saved JSON field byte roundtrip mismatch: " + field)
    require(saved == decoded, "Saved payload metadata mismatch")
    recheck_inputs()
    index = (
        "# W5 packet prepared for one upcoming review\n\n"
        "This packet contains no actual W5 review or accepted fact yet. It is not "
        "submission authorization, historical recertification, a stage-success declaration, "
        "a process-stop receipt, or a remote archive receipt. No reviewer or submit tool "
        "was called by this utility. Main must inspect it and separately authorize any call.\n\n"
        "- `originals/final_candidate/`: unchanged final AUTHOR/UNVERIFIED files.\n"
        "- `drafts_advice/`: all original max/max2/max3 attempts, main advice, tasks, "
        "worker reports, survey and source manifests, separately labeled in INPUT_MANIFEST.json.\n"
        "- `inputs/`: exact complete cited/historical originals and fixed task scope. "
        "Their existing labels and scope are unchanged. W4 accepted evidence remains external; "
        "historical source native registration remains BLOCKED.\n"
        "- `submission/SUBMITTED_STATEMENT.md`: exact final STATEMENT bytes.\n"
        "- `submission/SUBMITTED_PROOF.md`: exact final PROOF raw prefix, followed by "
        "labeled byte-preserved components; PROBLEM is task scope, not the proved theorem.\n"
        "- `submission/ASSEMBLY.json`: exact source ranges, full/excerpt hashes, labels, "
        "reasons and contiguous assembly byte offsets.\n"
        "- `submission/PAYLOAD.json`: only full statement/proof text, predecessors=[], "
        "glossary_introduces={}, and the final external_refs array augmented only by main's explicit affected-source manifest link; original JSON is preserved.\n"
        "- `submission/JSON_ROUNDTRIP.json` and `ROUNDTRIP_*.md`: actual UTF-8 "
        "byte comparisons and recovered field bytes, without normalization.\n"
        "- `submission/EXTERNAL_REF_SOURCE_MAP.json`: final reference paths mapped "
        "to unchanged packet originals. References alone are not reviewer attachments.\n"
        "- `INPUT_MANIFEST.json` and `PROVENANCE_RECEIPT.json`: operational input/output "
        "binding only; no mathematical verdict.\n\n"
        "Completed max report explicitly supplied by main: `" + report + "`. "
        "Its readiness meaning and stopped-author precondition are main's responsibility, "
        "not certified by this program. File stability checks are byte checks only. "
        "W4 evidence retains its historical raw-versus-normalized distinctions. "
        "A copied source, author label, or historical verdict does not become a W5 fact.\n\n"
        "No review/, accepted/, stop or upload receipts are created. Historical review "
        "and accepted-file originals appear only under inputs/ at their exact source paths.\n"
    ).encode("utf-8")
    receipt = {
        "kind": "operational_byte_provenance_only", "created_utc": datetime.now(timezone.utc).isoformat(),
        "completed_max_report_selected_by_main": report, "source_inputs_rechecked_unchanged": True,
        "saved_json_statement_and_proof_raw_bytes_equal": True,
        "review_performed": False, "submission_performed": False, "new_accepted_fact_created": False,
        "readiness_or_process_stop_certified": False,
        "scope": "No mathematical review, historical recertification, stop or publication claim",
        "output_hash_scope": "Every output except this self-describing receipt; INDEX.md included",
        "outputs": [{"path": name, "bytes": len(data), "sha256": sha(data)}
                    for name, data in sorted(list(outputs.items()) + [("INDEX.md", index)])],
    }
    write_new("INDEX.md", index)
    write_new("PROVENANCE_RECEIPT.json", json_bytes(receipt))
    print("Prepared " + DEST + "; no review, submission, or new accepted fact.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, UnicodeError) as error:
        print("Packet preparation refused/failed: " + str(error), file=sys.stderr)
        print("No retry or overwrite is attempted. Any partial packet needs main's inspection.", file=sys.stderr)
        sys.exit(1)
