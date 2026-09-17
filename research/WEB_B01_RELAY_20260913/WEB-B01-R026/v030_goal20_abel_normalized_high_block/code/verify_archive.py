#!/usr/bin/env python3
"""Verify a complete recovery ZIP's CRC and every internal SHA-256 entry."""
import argparse,hashlib,zipfile
from pathlib import PurePosixPath

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive');a=p.parse_args()
    with zipfile.ZipFile(a.archive) as z:
        for name in z.namelist():
            q=PurePosixPath(name)
            if q.is_absolute() or '..' in q.parts:raise ValueError('Unsafe path: '+name)
        bad=z.testzip()
        if bad is not None:raise ValueError('CRC failed: '+bad)
        entries=[]
        for line in z.read('ARCHIVE_CHECKSUMS.sha256').decode('utf-8').splitlines():
            if not line.strip():continue
            expected,name=line.split('  ',1);h=hashlib.sha256()
            with z.open(name) as f:
                for block in iter(lambda:f.read(1<<20),b''):h.update(block)
            if h.hexdigest()!=expected:raise ValueError('SHA mismatch: '+name)
            entries.append(name)
        files={n for n in z.namelist() if not n.endswith('/')}
        if set(entries)!=files-{'ARCHIVE_CHECKSUMS.sha256'}:raise ValueError('Manifest coverage mismatch')
        print('CRC: PASS')
        print('Complete manifest coverage: PASS')
        print('ZIP files:',len(files))
        print('SHA-256 checks:',len(entries),'PASS')
if __name__=='__main__':main()
