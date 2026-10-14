# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.
