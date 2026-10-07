from dyadic_interval import *
import time
z=I('8.710564338967')+I('-.001','.001')
t=time.time()
T,Td,j,h,rt=translation(z,8)
print('time',time.time()-t,'T00',T[0][0],'dT00',Td[0][0],'j0',j[0],'j8',j[8])
