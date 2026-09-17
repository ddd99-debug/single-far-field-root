#!/usr/bin/env python3
"""Check a WEB_GIT_PAYLOAD_V1 ZIP locally. No publishing or credentials."""
import argparse,hashlib,json,zipfile
from pathlib import PurePosixPath
p=argparse.ArgumentParser();p.add_argument('archive');a=p.parse_args()
with zipfile.ZipFile(a.archive) as z:
 names=[x.filename for x in z.infolist() if not x.is_dir()]
 assert len(names)==len(set(names))
 assert z.testzip() is None
 m=json.loads(z.read('PUBLISH_MANIFEST.json'))
 assert m['format']=='WEB_GIT_PAYLOAD_V1'
 assert m['repository']=='ddd99-debug/single-far-field-root'
 assert m['branch']=='author/web-b01-relay-20260913'
 assert {x['path'] for x in m['files']}==set(names)-{'PUBLISH_MANIFEST.json'}
 for x in m['files']:
  q=PurePosixPath(x['path']);assert not q.is_absolute() and '..' not in q.parts
  assert x['path'].startswith('research/WEB_B01_RELAY_20260913/')
  b=z.read(x['path']);assert len(b)==x['bytes']<100*1024*1024
  assert hashlib.sha256(b).hexdigest()==x['sha256']
 print('PAYLOAD_CRC_PATHS_SIZES_SHA256_OK',len(m['files']))
