from pathlib import Path
import zipfile,numpy as np,io,json,hashlib
z=zipfile.ZipFile('/mnt/data/WEB_B01_GOAL20_ROUND18_SCHUR_FEEDBACK.zip')
base='WEB_B01_RELAY_20260913/WEB-B01-R026/v031_goal20_schur_feedback/run1/'
sha={}
def mat(p):
 b=z.read(base+p);sha[p]=hashlib.sha256(b).hexdigest();lines=b.decode().splitlines();print(p, lines[0],len(lines));
 arr=np.loadtxt(io.StringIO('\n'.join(lines[1:])));print('shape',arr.shape);return arr
M=mat('mixed384/mixed_matrix.txt');Yc=mat('feedback256/schur_Y.txt');R=mat('feedback256/schur_inverse.txt')
lo=list(range(128))+list(range(384,514))+[770]
hi=list(range(128,256))+list(range(514,642))
co=list(range(128,384))+list(range(512,768))
w=np.r_[np.full(128,8.),np.ones(128),1e6,100,10]
E=R/w[:,None]
# Split amplitude at LOW OUTPUT before left multiplication.
Er=E[:,:258]; Y=Yc.T[:258,:]
H=Er@(M[np.ix_(lo[:258],co)]-Y@M[np.ix_(hi,co)])
for start,stop in [(0,128),(128,256)]:
 ny=np.linalg.norm(H[:,start:stop],axis=1);nx=np.linalg.norm(H[:,256+start:256+stop],axis=1)
 print('input n',128+start,'..',127+stop,'phase dual max',np.max(8*ny+nx),'y',ny.max(),'x',nx.max())
print('max raw norm',np.max(np.linalg.norm(H,axis=1)))
report={'scope':'FLOAT64_DIAGNOSTIC_ONLY_NO_PDE_OR_INTERVAL_ACCEPTANCE','inputs':sha,
 'finite_shell_128_255_phase_dual_upper_NOT_CERTIFIED':float(np.max(8*np.linalg.norm(H[:,:128],axis=1)+np.linalg.norm(H[:,256:384],axis=1))),
 'finite_shell_256_383_phase_dual_norm_NOT_CERTIFIED':float(np.max(8*np.linalg.norm(H[:,128:256],axis=1)+np.linalg.norm(H[:,384:512],axis=1)))}
Path('/mnt/data/goal20b16_work/diagnostic_shell.json').write_text(json.dumps(report,indent=2))
