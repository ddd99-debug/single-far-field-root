"""One fixed phase interval from the saved numerical original-field probe."""
import json
from pathlib import Path
import numpy as np
from scipy.signal import resample
BASE=Path(__file__).resolve().parent/"stage11r2b_r54_torus_probe"
data=np.load(BASE/"probe_192.npz")
theta=data["theta"]; q=data["q"]
qq=resample(q,65536); ts=theta[0]+2*np.pi*np.arange(len(qq))/len(qq)
phase=np.unwrap(np.angle(qq))
qp=np.fft.ifft(1j*np.fft.fftfreq(len(qq),1/len(qq))*np.fft.fft(qq))
rows=[]
for ta,tb in [(0.0,0.2),(5.5,5.7),(5.0,5.3),(4.8,5.2)]:
    ix=np.where((ts>=ta)&(ts<=tb))[0]
    rows.append({"interval":[ta,tb],"sample_actual_endpoints":[float(ts[ix[0]]),float(ts[ix[-1]])],
         "phase_rise":float(phase[ix[-1]]-phase[ix[0]]),
         "interval_min_abs_q":float(np.min(np.abs(qq[ix]))),
         "interval_min_phase_derivative":float(np.min(np.imag(qp[ix]/qq[ix]))),
         "interval_min_current":float(np.min(np.imag(np.conj(qq[ix])*qp[ix])))})
result={"status":"NUMERICAL_EVIDENCE_ONLY_NOT_AN_ERROR_CERTIFICATE", "intervals":rows}
(BASE/"barrier.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result),flush=True)
