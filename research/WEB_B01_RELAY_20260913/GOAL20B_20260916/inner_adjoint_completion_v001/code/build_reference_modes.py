"""Exact two-sphere auxiliary reference coefficients; not the physical operator.
All n>=128 are ultimately covered: this stage evaluates n=128..511 and keeps full radial tails.
"""
import argparse
from completion_common import *
P3={-3:Fraction(5,16),-1:Fraction(3,16),1:Fraction(3,16),3:Fraction(5,16)}
P32={}
for j,c in P3.items():
 for k,d in P3.items():P32[j+k]=P32.get(j+k,Fraction(0))+c*d
POLYS=[{0:Fraction(1)},P3,P32]

def odd_ratio_bound(n):
 df=math.prod(range(1,2*n,2))*math.prod(range(1,2*n+2,2))
 return Fraction(3*(7**(2*n+1)+2),df)

def even_v(n,r):
 rr=r*r;term=I(1);su=term
 for j in range(48):
  term=term*rr/((2*j+2)*(2*n-2*j-1));su=su+term
 # all subsequent recurrence absolute ratios <= |r|^2/(2n), including j>n.
 t=I(r.absup()**2/Fraction(2*n))
 tail=(t**49/(1-t)).hi()
 return su+I(-tail,tail),tail

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
 v=Path(__file__).resolve().parents[1];validate_inputs(v);src,_,_=read_parents(v)
 assert src['a'].lo()>0 and src['a'].hi()<1 and src['b'].hi()<7
 q=src['a']/src['b'];t=q/A;pw={j:t**j for j in range(-6,512)}
 cb=[comb(2*j,j)for j in range(520)]
 arrays=[np.zeros((384,386),dtype=object)for _ in range(3)];rads=[0,0,0];radials=[]
 for row,n in enumerate(range(128,512)):
  ea,ta=even_v(n,src['a']);eb,tb=even_v(n,src['b']);assert ea.lo()>1 and eb.hi()<2
  odd=odd_ratio_bound(n);rv=eb/ea+I(-4*odd**2,4*odd**2)
  sn=I(Fraction(2*n+1,2)).sqrt();fac=q*sn*rv
  radials.append({'n':n,'E_a':ea.record(),'E_b':eb.record(),'all_even_tail_a':pack(ta),'all_even_tail_b':pack(tb),'full_real_ratio':rv.record(),'strictly_positive_complete_imaginary_ratio_bound':pack(odd)})
  for col,k in enumerate(range(1,387)):
   if k>n+6:continue
   base=fac*pw[n-k]
   for ell,poly in enumerate(POLYS):
    num=0
    for j,c in poly.items():
     idx=k-j
     if abs(idx)<=n and (n-idx)%2==0:
      num+=int(c*256)*cb[(n-idx)//2]*cb[(n+idx)//2]
    if num:
     entry=base*I(Fraction(num,256*(1<<(2*n))))
     mid=(entry.l+entry.u)//2;arrays[ell][row,col]=mid;rads[ell]=max(rads[ell],mid-entry.l,entry.u-mid)
 for name,x,r in zip(['one','P3','P3_squared'],arrays,rads):save_interval(a.out/f'outer_reference_{name}.interval.txt',(x,r))
 jsonout(a.out/'reference_radial_records.json',{'evaluated_modes':[128,511],'all_remaining_modes_not_zeroed':True,'scope':'two-sphere auxiliary reference only','radial_records':radials,'source_intervals':{k:s.record()for k,s in src.items()},'basis_array_radii_units':rads})
 print('REFERENCE modes 128..511, complete radial even remainders and positive odd bounds retained')
if __name__=='__main__':main()
