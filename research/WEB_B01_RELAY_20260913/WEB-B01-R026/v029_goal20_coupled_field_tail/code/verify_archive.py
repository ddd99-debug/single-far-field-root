#!/usr/bin/env python3
"""Verify the complete checksum manifest and CRC of a delivered archive."""
from pathlib import Path
import argparse,hashlib,zipfile,json

def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
    with zipfile.ZipFile(a.archive) as z:
        if len(z.namelist())!=len(set(z.namelist())):raise ValueError('Duplicate ZIP names')
        bad=z.testzip()
        if bad is not None:raise ValueError('CRC failure: '+bad)
        lines=z.read('ARCHIVE_CHECKSUMS.sha256').decode('utf-8').splitlines()
        checked=set()
        for line in lines:
            if not line.strip():continue
            digest,name=line.split(None,1);name=name.lstrip('* ')
            if name in checked:raise ValueError('Duplicate manifest name')
            if hashlib.sha256(z.read(name)).hexdigest()!=digest:raise ValueError('SHA mismatch: '+name)
            checked.add(name)
        expected={i.filename for i in z.infolist() if not i.is_dir()}-{'ARCHIVE_CHECKSUMS.sha256'}
        if checked!=expected:raise ValueError('Manifest coverage failure')
    print(json.dumps({'archive':a.archive.name,'members':len(checked)+1,'checked_items':len(checked),
        'crc':'PASS','all_sha256':'PASS','archive_sha256':hashlib.sha256(a.archive.read_bytes()).hexdigest()},indent=2))
if __name__=='__main__':main()
