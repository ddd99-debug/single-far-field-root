from pathlib import Path
import numpy as np, json, hashlib, time
base=Path('/mnt/data/goal20b17_work/old_inputs');out=Path('/mnt/data/GOAL20B_round17_payload/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/phase_forcing_lift_v001/inputs');S=160
names=['mixed384/mixed_matrix.txt','feedback256/schur_inverse.txt','feedback256/schur_Y.txt']
M,R,Yc=[np.loadtxt(base/x,skiprows=1) for x in names];Y=Yc.T
weights=np.r_[np.full(128,8.),np.ones(128),1e6,100.,10.];Rph=(R/weights[:,None])[:,:258]
lo=list(range(128))+list(range(384,514));hi=list(range(128,384))+list(range(514,770));co=list(range(128,384))+list(range(512,768))
D=M[np.ix_(hi,co)]
B=M[np.ix_(lo,co)]
Yext=np.zeros((258,512));Yext[:,:128]=Y[:258,:128];Yext[:,256:384]=Y[:258,128:]
H=Rph@(B-Yext@D)
K=np.linalg.solve(D,np.eye(512))
T=np.linalg.solve(D.T,H.T).T

def write(path,a):
 if path.exists(): raise FileExistsError(path)
 def quant(x):
  n,d=float(x).as_integer_ratio();return (n*(1<<S))//d
 with path.open('w') as f:
  f.write(f'DYADIC_MATRIX_V1 {a.shape[0]} {a.shape[1]} {S}\n')
  for row in a:f.write(' '.join(str(quant(x)) for x in row)+'\n')
 return {'path':path.name,'rows':a.shape[0],'columns':a.shape[1],'binary_scale':S,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
report={'status':'PROPOSAL_ONLY_NOT_A_CERTIFICATE','numpy_version':np.__version__,'arithmetic':'binary64 proposal, then exact downward dyadic quantization of each finite binary64 value; accepted object is the resulting exact rational array','source_files':{x:hashlib.sha256((base/x).read_bytes()).hexdigest() for x in names},'physical_point_updated':False,'outputs':[write(out/'phase_response_T384.dyadic.txt',T),write(out/'finite_high_inverse_K384.dyadic.txt',K)]}
(out/'PROPOSAL.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
