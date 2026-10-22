"""Prepared nonmodel receipt publication, after a payload has passed readback."""
from pathlib import Path
import json,datetime as dt,hashlib,argparse
from publish_progress import publish
O=Path(__file__).resolve().parent;c=json.loads((O/'stage.json').read_text());R=Path(c['worktree'])
ap=argparse.ArgumentParser();ap.add_argument('--payload-label',required=True);ap.add_argument('--label',required=True);a=ap.parse_args()
rb=json.loads((O/(a.payload_label+'_REMOTE_READBACK.json')).read_text());assert rb['all_paths_readback']
stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ');rel='research/PHAROS_CB_STAGE11_12H/'+c['stage_id']+'/progress_'+stamp;D=R/rel;D.mkdir(parents=True)
(D/'REMOTE_READBACK.json').write_bytes((O/(a.payload_label+'_REMOTE_READBACK.json')).read_bytes())
(D/'PRIOR_PUBLICATIONS.json').write_bytes((O/'PUBLISHED_SNAPSHOTS.json').read_bytes())
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+rb['payload_commit']+'/'+rb['archive_relative_path']+'/'
(D/'PROGRESS.md').write_text('# Exact payload remote receipt\n\n[Payload]('+base+'PROGRESS.md), [dependencies]('+base+'BASELINE_USE.md), [manifest]('+base+'MANIFEST.json).\n\n'+str(rb['files_count'])+' exact paths passed authenticated originalbyte, SHA256 and gitblob/path binding. This is receipt-only, no new proof or acceptance.\n')
(D/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in sorted(D.iterdir())))
result=publish(rel,'Record Stage11 fixed payload authenticated remote readback',a.label)
latest={'at_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'payload':{k:v for k,v in rb.items() if k!='files'},'receipt':result}
(O/'LATEST_DELIVERY.json').write_text(json.dumps(latest,indent=2)+'\n')
with (O/'CONTINUATION_HANDOFF.md').open('a') as f:f.write('\n## Latest exact payload and independently read-back receipt\n'+json.dumps(latest,indent=2)+'\n')
print(json.dumps(latest))
