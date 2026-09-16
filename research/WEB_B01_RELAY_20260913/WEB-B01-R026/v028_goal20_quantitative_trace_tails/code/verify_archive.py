#!/usr/bin/env python3
"""Verify exact ZIP membership, CRC and every SHA-256 content entry."""
import argparse, hashlib, zipfile
from pathlib import PurePosixPath
p=argparse.ArgumentParser(description=__doc__);p.add_argument("archive");a=p.parse_args()
with zipfile.ZipFile(a.archive) as z:
    names=z.namelist()
    if len(names)!=len(set(names)):raise ValueError("duplicate ZIP member")
    if any(PurePosixPath(n).is_absolute() or ".." in PurePosixPath(n).parts for n in names):
        raise ValueError("unsafe ZIP member")
    if z.testzip() is not None:raise ValueError("ZIP CRC failed")
    ms=[n for n in names if n.endswith("ARCHIVE_CHECKSUMS.sha256")]
    if len(ms)!=1:raise ValueError("expected one archive manifest")
    entries={}
    for line in z.read(ms[0]).decode("utf-8").splitlines():
        if not line.strip():continue
        h,n=line.split(None,1);n=n.lstrip("* ")
        if n in entries:raise ValueError("duplicate manifest entry")
        entries[n]=h
    if set(entries)!=(set(names)-{ms[0]}):raise ValueError("incomplete or extra manifest entries")
    for n,h in entries.items():
        if hashlib.sha256(z.read(n)).hexdigest()!=h:raise ValueError("SHA256 mismatch: "+n)
    print("ZIP_CRC_AND_SHA256_PASSED",len(names),"files",len(entries),"content hashes")
