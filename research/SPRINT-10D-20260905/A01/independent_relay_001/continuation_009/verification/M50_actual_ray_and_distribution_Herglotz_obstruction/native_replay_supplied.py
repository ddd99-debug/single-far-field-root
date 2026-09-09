"""Replay named supplied checks without modifying any source or environment."""
from pathlib import Path
import subprocess, sys, json, hashlib, datetime

RUN = Path(__file__).resolve().parent
BASE = RUN.parents[3]
SOURCES = [
 ('first_order', 'continuation_006/shape_incidence_continuation/certify_complex_dipole.py'),
 ('range_angular', 'continuation_006/second_order_independent_attack/exact_angular_checks.py'),
 ('output_coefficients', 'continuation_007/output_transfer_analysis/exact_coefficient_checks_stdlib.py'),
 ('localized_kernel', 'continuation_008/actual_endpoint_attack/exact_localized_kernel_checks.py'),
 ('shifted_kernel', 'continuation_008/actual_endpoint_attack/final_contrast/exact_shifted_kernel_checks.py'),
 ('angular_closure', 'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/exact_angular_checks.py'),
 ('watson', 'continuation_008/ideal_cubic_sector/exact_watson_checks.py'),
 ('completed_kernel', 'continuation_008/completed_transfer_interface/exact_kernel_checks.py'),
 ('actual_N', 'continuation_007/actual_defect_countertest/actual_N_interval_evaluation_v3.py'),
]

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    bindings=[]
    for relative in ('continuation_009/herglotz_curvature/SOURCE_BINDING.json', 'continuation_009/physical_ray_stokes/SOURCE_BINDING.json'):
        manifest = json.loads((BASE/relative).read_text(encoding='utf-8-sig'))
        for item in manifest['sources']:
            # Hash named source bytes; no historical verdict content is read.
            p=BASE/item['path']
            actual=digest(p) if p.exists() else None
            bindings.append({'manifest':relative,'path':item['path'],'expected':item['sha256'],'actual':actual,'match':actual==item['sha256']})
    (RUN/'source_bindings_checked.json').write_text(json.dumps(bindings,indent=2)+'\n',encoding='utf-8')
    records=[]
    for label, relative in SOURCES:
        original=BASE/relative
        record={'label':label,'source':str(original),'exists':original.exists()}
        if original.exists():
            folder=RUN/'replays'/label
            folder.mkdir(parents=True,exist_ok=False)
            copied=folder/original.name
            copied.write_bytes(original.read_bytes())
            record['source_sha256']=digest(original)
            record['copy_sha256']=digest(copied)
            command=[sys.executable,'-X','utf8',str(copied)]
            record['command']=command
            start=datetime.datetime.now(datetime.timezone.utc)
            with (folder/'stdout.log').open('wb') as stdout, (folder/'stderr.log').open('wb') as stderr:
                result=subprocess.run(command,cwd=folder,stdout=stdout,stderr=stderr,check=False)
            record.update(exit_code=result.returncode,elapsed_seconds=(datetime.datetime.now(datetime.timezone.utc)-start).total_seconds())
            record['artifacts']=[{'path':str(p.relative_to(RUN)),'sha256':digest(p)} for p in sorted(folder.iterdir()) if p.is_file()]
        records.append(record)
        (RUN/'replay_manifest.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({k:record[k] for k in ('label','exists','exit_code','elapsed_seconds') if k in record}),flush=True)
    print(json.dumps({'source_bindings':len(bindings),'all_bindings_match':all(x['match'] for x in bindings),'replays':len(records)}),flush=True)

if __name__=='__main__': main()
