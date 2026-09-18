from response_search import *
def jl(l,z):
    df=1
    for j in range(l+1):df*=2*j+1
    t=z**l/df;s=t
    for n in range(1,120):
        t*=-z*z/(2*n*(2*l+2*n+1));s+=t
        if abs(t)<1e-18*max(1,abs(s)):break
    return s
def hl(l,z):
    term=(-1j)**(l+1)/z;s=term
    for j in range(1,l+1):
        term*=1j*(l+j)*(l-j+1)/(2*j*z);s+=term
    return cmath.exp(1j*z)*s
def ball(a,r,mu,N=40):
    p=leg(mu,N);v=cmath.exp(1j*r*mu)
    for l in range(N+1):v-=(2*l+1)*1j**l*jl(l,a)*hl(l,r)/hl(l,a)*p[l]
    return v
rows=[];x=[math.log(2.5),0,0,0,0,math.log(2),0,0,0,0]
for ns,nphi in [(20,64),(28,128),(40,192)]:
    m=Model(4,ns,2*ns+17,33,nphi,.65,1e-16);v=m.values(x,[-1,-.75,0,.4,1],1)
    dif=[abs(z-ball(2.5,5.5,mu)) for z,mu in zip(v,[-1,-.75,0,.4,1])]
    ir=m.values(x,[-1+2*j/128 for j in range(129)],0)
    rows.append({'ns':ns,'nphi':nphi,'ball_max_difference':max(dif),'inner_sample_max':max(map(abs,ir))})
out={'purpose':'New solver calibration only, not a mathematical certificate or a prior unchanged replay','ball_series_modes':41,'rows':rows}
(ROOT/'SOLVER_CHECKS.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
