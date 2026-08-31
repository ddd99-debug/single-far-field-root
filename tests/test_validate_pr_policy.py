from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate_pr_policy.py"
REPO = "ddd99-debug/single-far-field-root"

def git(directory, *args):
    return subprocess.run(["git", *args], cwd=directory, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()

def body(base, **updates):
    fields = {"TASK_ID":"TEST-001", "DEVICE":"B", "ACCOUNT":"yuezidd-eng", "MODEL":"Terra", "REASONING_LEVEL":"HIGH", "ROLE":"test", "BASE_COMMIT":base, "BRANCH_CLASS":"infra", "RETHLAS_REQUIRED":"FALSE", "CANONICAL_CONTROL_WRITE":"FORBIDDEN", "NEW_MATHEMATICS":"FORBIDDEN"}
    fields.update(updates)
    return "\n".join("{} = {}".format(key, value) for key, value in fields.items()) + "\n\n## Exact objective\nFixture\n"

class PolicyTests(unittest.TestCase):
    def execute(self, branch="infra/test", files=None, update=None, author="yuezidd-eng", owner="ddd99-debug", base_repo=REPO, head_repo=REPO):
        files = files or {"collaboration/WORKFLOW.md": b"fixture\n"}
        update = update or {}
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary); git(root, "init", "--initial-branch=main"); git(root, "config", "user.name", "fixture"); git(root, "config", "user.email", "fixture@example.invalid")
            git(root, "commit", "--allow-empty", "-m", "base"); base = git(root, "rev-parse", "HEAD"); git(root, "checkout", "-b", branch)
            for path, content in files.items():
                destination = root / path; destination.parent.mkdir(parents=True, exist_ok=True); destination.write_bytes(content)
            git(root, "add", "."); git(root, "commit", "-m", "fixture")
            (root / "pr.md").write_text(body(base, **update), encoding="utf-8")
            return subprocess.run([sys.executable, str(VALIDATOR), "--base", "main", "--head", "HEAD", "--branch", branch, "--pr-body-file", "pr.md", "--pr-author", author, "--repository-owner", owner, "--base-repository", base_repo, "--head-repository", head_repo], cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    def passes(self, **kwargs):
        result = self.execute(**kwargs); self.assertEqual(result.returncode, 0, result.stdout)
    def fails(self, phrase, **kwargs):
        result = self.execute(**kwargs); self.assertNotEqual(result.returncode, 0); self.assertIn(phrase, result.stdout)
    def test_positive_infrastructure(self): self.passes()
    def test_audit_author_result(self): self.fails("audit branch", branch="audit/test", files={"results/author-result.md":b"x"}, update={"BRANCH_CLASS":"audit"})
    def test_nonroot_control(self): self.fails("control/**", files={"control/x.json":b"{}"})
    def test_malformed_json(self): self.fails("invalid JSON", files={"bad.json":b"{"})
    def test_duplicate_claim_id(self): self.fails("duplicate claim_id", files={"claims.csv":b"claim_id,status\na,open\na,closed\n"})
    def test_empty_claim_id(self): self.fails("empty claim_id", files={"claims.csv":b"claim_id,status\n,open\n"})
    def test_missing_field(self): self.fails("missing a non-empty required field: MODEL", update={"MODEL":""})
    def test_ordinary_zip(self): self.fails("may not add archive/binary", files={"exchange/x.zip":b"PK\x03\x04"})
    def test_fake_root_control(self): self.fails("control/**", branch="root/fake", files={"control/x.json":b"{}"}, update={"BRANCH_CLASS":"root", "CANONICAL_CONTROL_WRITE":"ALLOWED"})
    def test_fake_rethlas(self): self.fails("rethlas/* requires", branch="rethlas/fake", update={"BRANCH_CLASS":"rethlas", "RETHLAS_REQUIRED":"TRUE"})
    def test_branch_class_spoof(self): self.fails("BRANCH_CLASS does not match", update={"BRANCH_CLASS":"root"})
    def test_fabricated_base(self): self.fails("BASE_COMMIT must equal", update={"BASE_COMMIT":"0" * 40})
    def test_archive_path_smuggling(self): self.fails("may not add archive/binary", files={"archives/final/x.zip":b"PK\x03\x04"})
    def test_blind_archive_missing_hash(self): self.fails("lacks a valid companion", branch="blind/test", files={"blind-packets/x.zip":b"PK\x03\x04", "blind-packets/MANIFEST.md":b"note"}, update={"BRANCH_CLASS":"blind"})
    def test_root_archive_missing_hash(self): self.fails("lacks a valid companion", branch="root/test", author=OWNER, files={"archives/final/x.zip":b"PK\x03\x04", "archives/final/MANIFEST.md":b"note"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"root"})
    def test_authorized_root(self):
        payload=b"PK\x03\x04final"; digest=hashlib.sha256(payload).hexdigest(); self.passes(branch="root/test", author=OWNER, files={"control/x.json":b"{}", "archives/final/final.zip":payload, "archives/final/final.zip.sha256":(digest+"  final.zip\n").encode(), "archives/final/MANIFEST.md":b"reproducible"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"root", "CANONICAL_CONTROL_WRITE":"ALLOWED"})
    def test_archive_checksum_wrong_filename(self):
        payload=b"PK\x03\x04final"; digest=hashlib.sha256(payload).hexdigest(); self.fails("lacks a valid companion", branch="root/test", author=OWNER, files={"archives/final/final.zip":payload, "archives/final/final.zip.sha256":(digest+"  other.zip\n").encode(), "archives/final/MANIFEST.md":b"reproducible"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"root"})
    def test_rethlas_checksum_malformed(self): self.fails("lacks a valid CHECKSUMS.sha256 entry", branch="rethlas/test", author=OWNER, files={"certs/run.certificate":b"certificate", "certs/CHECKSUMS.sha256":b"not a checksum\n", "certs/REPRODUCE.md":b"replay"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"rethlas", "RETHLAS_REQUIRED":"TRUE"})
    def test_rethlas_checksum_wrong_digest(self): self.fails("lacks a valid CHECKSUMS.sha256 entry", branch="rethlas/test", author=OWNER, files={"certs/run.certificate":b"certificate", "certs/CHECKSUMS.sha256":(("0"*64)+"  run.certificate\n").encode(), "certs/REPRODUCE.md":b"replay"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"rethlas", "RETHLAS_REQUIRED":"TRUE"})
    def test_rethlas_checksum_wrong_filename(self):
        digest=hashlib.sha256(b"certificate").hexdigest(); self.fails("lacks a valid CHECKSUMS.sha256 entry", branch="rethlas/test", author=OWNER, files={"certs/run.certificate":b"certificate", "certs/CHECKSUMS.sha256":(digest+"  other.certificate\n").encode(), "certs/REPRODUCE.md":b"replay"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"rethlas", "RETHLAS_REQUIRED":"TRUE"})
    def test_authorized_rethlas(self):
        digest=hashlib.sha256(b"certificate").hexdigest(); self.passes(branch="rethlas/test", author=OWNER, files={"certs/run.certificate":b"certificate", "certs/CHECKSUMS.sha256":(digest+"  certs/run.certificate\n").encode(), "certs/REPRODUCE.md":b"replay"}, update={"DEVICE":"A", "ACCOUNT":OWNER, "BRANCH_CLASS":"rethlas", "RETHLAS_REQUIRED":"TRUE"})

OWNER = "ddd99-debug"
if __name__ == "__main__": unittest.main()
