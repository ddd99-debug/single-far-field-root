import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from build_mp import *
cen=Centre(200,'1.545345',6)
cen.export('/mnt/data/goal20_work/approximants_200.json')
G128=np.array([[float(valrow(cen.coeff[i+3],cen.u,j)) for j in range(128)] for i in range(128)])
B=np.linalg.inv(G128)
# Exact decimal representation of the binary64 preconditioner: it is data, not a certificate.
with open('/mnt/data/goal20_work/preconditioner_128.json','w') as f:json.dump([[float(x).hex() for x in row] for row in B],f)
print('u bracket 1.54534,1.54535: ',mp.nstr(cen.det('1.54534'),20),mp.nstr(cen.det('1.54535'),20))
print('C00',mp.nstr(cen.C[0][0][0],20))
print('detprime',mp.nstr(cen.C[1][0][0]*cen.C[0][1][1]+cen.C[0][0][0]*cen.C[1][1][1]-cen.C[1][0][1]*cen.C[0][1][0]-cen.C[0][0][1]*cen.C[1][1][0],20))
