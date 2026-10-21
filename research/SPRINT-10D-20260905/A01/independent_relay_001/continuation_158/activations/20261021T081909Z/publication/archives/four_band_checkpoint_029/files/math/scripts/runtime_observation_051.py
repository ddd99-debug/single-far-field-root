"""Record runtime metadata, explicitly not arithmetic conformance evidence."""
from pathlib import Path
from datetime import datetime,timezone
import sys,os,json,hashlib
import numpy as np
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158'
p=O/'certificate_013/RUNTIME_OBSERVATION_051.json';assert not p.exists()
d=dict(status='OBSERVED_RUNTIME_METADATA_NOT_CONFORMANCE_ATTESTATION',at=datetime.now(timezone.utc).isoformat(),
       python_version=sys.version,python_executable=sys.executable,numpy_version=np.__version__,
       binary64_itemsize=int(np.dtype(np.float64).itemsize),byteorder=sys.byteorder,
       python_float_info=dict(radix=sys.float_info.radix,mant_dig=sys.float_info.mant_dig,max_exp=sys.float_info.max_exp,min_exp=sys.float_info.min_exp,rounds=sys.float_info.rounds),
       process_local_thread_environment={k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']},
       script_sha256=hashlib.sha256((O/'scripts/runtime_observation_051.py').read_bytes()).hexdigest(),
       limitation='These are reported runtime properties, not a proof of machine rounding, gradual underflow, compiler/library conformance, dot-product implementation, or absence of hardware faults. The theorem remains conditional on its stated arithmetic premises.',
       numerical_recomputation=False,independent_acceptance=False)
p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8');print(json.dumps(d),flush=True)
