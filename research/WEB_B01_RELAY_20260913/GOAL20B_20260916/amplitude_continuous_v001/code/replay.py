#!/usr/bin/env python3
"""Finite, foreground replay of this increment only; never a publisher or RH task."""
from pathlib import Path
import argparse,subprocess,sys,json

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ar=ap.parse_args();out=ar.out.resolve();web=ar.web_root.resolve();code=Path(__file__).resolve().parent
    if out.exists() and any(out.iterdir()):raise ValueError('replay output must be empty')
    out.mkdir(parents=True,exist_ok=True);log=[]
    def run(stage,script,args):
        cmd=[sys.executable,str(code/script),*map(str,args)]
        with (out/(stage+'.stdout')).open('wb') as f,(out/(stage+'.stderr')).open('wb') as g:
            r=subprocess.run(cmd,stdout=f,stderr=g)
        log.append({'stage':stage,'command':cmd,'returncode':r.returncode})
        (out/'EXECUTION.json').write_text(json.dumps(log,indent=2)+'\n')
        if r.returncode:raise RuntimeError('stage failed: '+stage+'; see saved stderr')
        print('COMPLETE',stage,flush=True)
    run('domain','certify_amplitude_bounds.py',['--web-root',web,'--out',out/'domain'])
    bounds=out/'domain/amplitude_domain_certificate.json'
    for start,count in [(0,16),(16,64),(80,64),(144,64),(208,64),(272,64),(336,64),(400,64),(464,48)]:
        name=f'nodes_{start:03}_{start+count-1:03}'
        run(name,'certify_amplitude_nodes.py',['--web-root',web,'--bounds',bounds,'--out',out/name,'--start',start,'--count',count])
    run('acceptance','assemble_amplitude.py',['--web-root',web,'--bounds',bounds,'--nodes-root',out,'--out',out/'acceptance'])
    run('identities','verify_identities.py',['--out',out/'identities'])
    print('COMPLETE_FIXED_TRIAL_AMPLITUDE_CHANNEL_ONLY; FULL_SCHUR_AND_PHYSICAL_ZERO_NOT_CERTIFIED')
if __name__=='__main__':main()
