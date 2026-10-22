# Highest complete coefficients, modulo actual periodic derivatives

PHAROS. AUTHOR_UNVERIFIED. This is internal work in one continuing proof;
no native submission is authorized. The DEFAULT-tier symbolic calculation
stage11a_round04_highcoeff.py, defect 3, suggested the identities below.
Its output is computational evidence only. The written finite coefficient
derivation and the sign analysis remain part of the intended whole object.

Use accepted 49bf's notation. Write u=delta/tau, I=I0/w, J=IR/w,
A=(a^2-e^2)/2, and V=Vaux. The exact constant-response law permits the
n-dependent constant C=-n^2(n+3)/(n+2)Lambda(0)-n/(n+2)V_old(0).
Then the COMPLETE forced sine coefficient is

 Z_n=-n(n+3)/(n+2) I-n^2(n+3)/(n+2) A
       -2n/((n+1)(n+2)) J-n/(n+2) V.

No primitive has been set to zero. Put

 H=a^4-6a^2 e^2+e^4,
 T=I(a^2-e^2/2),
 Q0=d1-d2+B,
 rho2=w^2/tau.

Expansion of the COMPLETE recurrence gives, if e_j denotes [n^j]E_n,

 e6=e5=0,
 e4=-(tau/24)(H'+4uH),

 e3=-tau[T'+4uT]+tau I(aa'+u a^2)
       +(a^2/2)Q0+5e4+tau[(a e v)'+4u a e v].

The last equality uses the complete B in the accepted first obstruction,
not a wall-only approximation. In particular every c,g,d1,d2,x,y,tau,
mixed, and derivative term produced at this order is included in Q0.

Because I0'=w Q0/tau and w'=2u w,

 w^2 I(aa'+u a^2)+(w^2 a^2/(2tau))Q0
       = (I0 w a^2/2)'.

It follows POINTWISE that

 rho2 e4=-(w^2 H)'/24,
 rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                 -5w^2 H/24+w^2 a e v]'.

All primitives and functions here are periodic on D0. Therefore the n^3
and n^2 terms of the integrated F(n)=integral rho2 E_n/n vanish.
Together with the full reflection, this suggests the much smaller exact
form

 F(n)=C0+Cminus/((n+1)(n+5)).

Its n coefficient also vanishes by reflection. This is NOT a new sign
or original-pair exclusion: C0 includes the arbitrary actual seventh-wall
sum, and Cminus still needs complete evaluation. P identically zero is
now expected to be exactly C0=Cminus=0, rather than eight independent
geometric constraints. The next task is the complete pole coefficient
Cminus and a genuine sign/rigidity test.
