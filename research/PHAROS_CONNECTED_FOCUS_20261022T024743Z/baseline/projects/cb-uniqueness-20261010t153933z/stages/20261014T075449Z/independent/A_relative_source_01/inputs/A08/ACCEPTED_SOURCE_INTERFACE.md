# Exact accepted interface carried for A08

The following is the complete native fact_get statement for fact
19b5305b7bbd1e8b, read in this round. Historical AUTHOR_UNVERIFIED labels
inside its accepted payload are preserved, not reinterpreted as its current
native status. A08 uses this accepted fact and does not resubmit or regenerate
its coefficients. Its exact full source consumer was also read separately.

# Complete third-period remainder and original two-origin source restriction

Stage 20261014T075449Z, author A, controlled round06. PHAROS.
AUTHOR_UNVERIFIED: a complete candidate derivation, not an accepted fact.
No fact_submit, helper or independent review is made in this round.
Accepted inputs: 49bf9327e2f93d1d, ca96da6a801f83a9,
aa913544e84338bb, e134fee5ad2d6fa8, 2c98210dc59fde04.
The sealed A07 is a candidate being reconstructed, not a predecessor fact.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Their materials are path connected; their complete
boundaries Gamma_i are connected, compact, embedded, one-sided and
C-infinity; their own exteriors G_i=R^3 minus closure(D_i) are connected.
The prescribed incident wave is p(x)=exp(ik d dot x), with coefficient
one. The actual fields U_i=p+s_i solve (Delta+k^2)U_i=0 in their own
G_i, vanish on their entire Gamma_i, and have outgoing s_i. The full
complex far-field convention is

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose the
original walls have a smooth embedded closed curve gamma in
Gamma_1 intersect Gamma_2 intersect boundary(E), with orthogonal
material-to-own-fluid unit normals nu_1,nu_2 there. Use arclength s
modulo L>0, orientation T=gamma'=nu_1 cross nu_2, and e_1=nu_2,e_2=nu_1.
Define real smooth periodic x,y,tau by

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Assume tau is nowhere zero. The actual wall graphs in
gamma(s)+X e_1(s)+Y e_2(s) are (t,f_1(s,t)) and (-f_2(s,t),t),
where f_i(s,t)=O(t^2). Write f_(i,r)=[t^r]f_i, including Taylor
factorials, and put

    a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
    c=f_(1,4), g=f_(2,4), d1=f_(1,5), d2=f_(2,5),
    delta=b+f, u=delta/tau, v=(f-b)/2, l=-tau'/(2tau),
    psi(s)=integral_0^s u, psi(L)=0, w=exp(2psi),
    rho_j=w^j/tau, A_j H=tau H'+2j tau u H,
    h_n=sqrt(|tau(0)|/|tau|)exp(-(n+1)psi).

Every derivative means d/ds. h_n at a negative parameter is an
algebraic test normalization, never a physical origin.

Here are the full geometric source definitions:

    Kc=x^2+y^2, V0=k^2+Kc/4, Vstar=V0-tau^2+l'+l^2,
    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    Jop z=z''+4lz'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi2+y xi1)l
          +tau(x xi1-y xi2)+Kc xy/4+(x eta2+y eta1)/4+5xi1xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
                         +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2(-2ae-ax+ey+v+xy/2)
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,
    Q=d1-d2+B,
    V=[(ae)'+(a'x-e'y)/2-v'/2+u(2ae+ax-ey-v-xy/2)]/tau
                              +3(ay+ex)/2+(x^2-y^2)/2,
    Lambda=(a^2-e^2)/2, H4=a^4-6a^2e^2+e^4.

Assume D0: integral rho_1 Q=integral rho_1 R=0.
Define the based INTERVAL operator for any smooth load

    T_j H=w^-j integral_0^s rho_j H,
    I=T_1 Q, J=T_1 R.

It is periodic only when its complete load has zero rho_j-period.
It obeys T_j A_j H=H-w^-j H(0) on periodic H. In particular I,J
are periodic on D0. This convention retains every basepoint term.

Define the complete rational parameter prescription as follows. A
relative-degree-r array V_r has cosine/sine pairs at tags q representing
frequency n+q. V_0 has pair (0,1) at q=0; for r=1 only q=1 occurs;
for r>=2 the tags are 2-r,4-r,...,r. Put

    T_q(C,S)=(C'+[l-(n+1)u]C-tau(n+q)S,
              S'+[l-(n+1)u]S+tau(n+q)C).

The multiplication map M(B0,C0) sends a pair (P,Q0) at q to
((B0P-C0Q0)/2,(C0P+B0Q0)/2) at q+1 and
((B0P+C0Q0)/2,(-C0P+B0Q0)/2) at q-1. Write M_r=M(x,y),
M_b=M(xi1,xi2), M_e=M(eta1,eta2), and, in the printed order,

    Qhat_j=(j+1)M_r^j T^2+j(j+1)M_r^(j-1)M_b T
           +(j+1)Kc M_r^j/4+j(j+1)M_r^(j-1)M_e/4
           +5j(j-1)(j+1)M_r^(j-2)M_b^2/24+k^2 1_(j=0).

Terms with zero prefactor are omitted before a negative power is read.
All derivatives act on complete coefficients to their right.
For r<k and 1<=h<=k-r define finite polynomials

    d_(r,q,h)=sum_(z=0)^h (-1)^(h-z)
                  binom(n+(r+q)/2,z)binom((r-q)/2,h-z),
    a_(i,m,h)=sum_(j1+...+jh=m; all jv>=1) product_v f_(i,jv+1),
    U_(1,k)=sum_(r<k,q,h) a_(1,k-r,h)d_(r,q,h)
                       [cos(hpi/2)c_(r,q)+sin(hpi/2)s_(r,q)],
    U_(2,k)=sum_(r<k,q,h) a_(2,k-r,h)d_(r,q,h)
                 [cos((q+h)pi/2)c_(r,q)+sin((q+h)pi/2)s_(r,q)].

Binomials have their finite falling-factorial meaning. Form
G_r=-sum_(j=0)^(r-2)Qhat_j V_(r-2-j). At q<r the particular pair is
G_(r,q)/[(r-q)(2n+r+q)]. The top cosine is minus U_(1,r) minus
the sum of particular cosines. At odd r the top sine is
-sin(rpi/2)[U_(2,r)+sum_(q<r)sin(qpi/2)p_(r,q)^s].
The even top sines are prescribed below. Every rebuild retains both
entire wall sums, every Qhat_0,...,Qhat_6, and the full old functions.

Set

    Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
                         -2nJ/[(n+1)(n+2)]-nV/(n+2).

Build through degree five with s_(2,2)=Z1,s_(4,4)=0 and define

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(n+1)]
                      +G_(6,0)^c/[6(n+3)]+G_(6,4)^c/[2(n+5)].

Assume the entire second polynomial P of fact 49bf9327e2f93d1d is
identically zero, equivalently all full second periods vanish. Put

    C4(n)=n^4 H4(0)/24+n^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    Z2=C4(n)w^-2-(n+5)/(n+4)T_2 E2.

Rebuild through degree seven with s_(2,2)=Z1,s_(4,4)=Z2,s_(6,6)=0.
Define

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(n+1)]
          +G_(8,-2)^c/[10(n+3)]+G_(8,2)^c/[6(n+5)]
                                      +G_(8,6)^c/[2(n+7)],
    G(n)=integral_0^L rho_3 E3(n;s)/n ds,
    e_j=[n^j]_(infinity)E3,
    C0=integral rho_3(e1-16e3),
    C9=6 Res_(n=-1)G, C1=2 Res_(n=-3)G,
    Delta(n)=G(n)-C0-C9/[(n+1)(n+7)]-C1/[(n+3)(n+5)].

Coincident signed modes at actual even n are combined as polynomials;
zero sine modes vanish. Negative poles are only algebraic parameter
residues. These prescriptions use all wall coefficients through nine.

For the source conclusion define, using these SAME finite arrays,

    S5=d1+d2, D5=d1-d2, I_R=wJ,
    (Pc,Ps)=-(1/4)[Qhat_0 V_2+Qhat_1 V_1+Qhat_2 Vlead]_(tag2,n=-3),
    R2=Res_(n=-3)E2, K=-2T_2 R2, R3=Res_(n=-3)E3,
    H3=R3+Ps S5-K D5, Ps0=Ps+(3/4)Vstar J,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The Vlead,V_1,V_2 in the Ps formula are the regular lower first-state
arrays at n=-3. Thus Vlead has (0,1) at tag0, V_1 has (3a,3e) at tag1,
and V_2 has (3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8) at tag0 and
(3(2ae-v),3(J-V)) at tag2.

Let Rminus=Res_(n=-1)E2, let H0 be its full coefficient independent
of J,J',J'',J''' BEFORE substituting their source equations, and put

    H00=H0-Vstar S5/4, L5=H00-HcR-2IR,
    Q5=Vstar S5+4L5,
    g1=[n]_(infinity)E2, S7=f_(1,7)+f_(2,7),
    D7=f_(1,7)-f_(2,7), B6=g1-S7, Q7=S7+B6,
    J5(s)=integral_0^s rho_2 Q5, T7(s)=integral_0^s rho_2 Q7,
    C9low=C9+(3/2)integral rho_3 Vstar D7+12integral rho_3 J S7,
    C0low=C0-integral rho_3[6(e f_(1,8)+a f_(2,8))
                                           +f_(1,9)-f_(2,9)].

The lower accepted P-zero identities make J5,T7 periodic and zero
at 0,L. The labels "low" are these complete specified coefficient
extractions; no residual is omitted. For any positive even n<m let
z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), and define

    J_nm=(D9/2)J5+12D1 T7, p_nm=integral rho_1 R J_nm,
    R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
           +2D9 integral rho_2 I_R L5
           +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6].

All these functions and scalars are fixed by the original complete
recurrence. They are not independent physical source choices.

**Candidate theorem.** The complete parameter remainder is identically
zero as a rational function: Delta(n)=0. In particular

    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],
    C0=integral rho_3 e1.

This is independent of both earlier homogeneous constants, with all
their forced descendants included. It holds for arbitrary smooth
geometric data at the stated D0/P-zero scope, including actual origin
n=2. No convergence of a formal tower is used.

If the original full far fields are equal, the two actual real phases
give distinct positive even origins n<m. Put z_j=(j+4)^2,
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1). Then

    D9 C1+D1 C9=0, D9 C0-8C9=0.

Either C0=C1=C9=0, so G is identically zero, or all three coefficients
are nonzero and

    C0=8C9/D9=-8C1/D1, C1 C9<0,
    -C1/C9=[(z_n-1)/(z_n-9)][(z_m-1)/(z_m-9)],
    1<-C1/C9<=49/33.

The endpoint 49/33 occurs exactly at n=2,m=4; the ratio belongs to
the displayed discrete set. No division by a possibly zero coefficient
is needed for the first two equations or the case split.

The complete original-source meaning is the pair of equations

    R_nm+p_nm=0,
    D9{C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                               +f_(1,9)-f_(2,9)]}-8C9=0,

where all quantities have the ENTIRE finite definitions above and are
expanded and derived in SOURCE_COMPARISON.md. In particular R_nm is
the retained A05(11.4) remainder; it is not set to zero separately.
The source comparison tests the actual lower identities and retains
the signed terms integral rho_1 R J5, integral rho_1 R T7, and the
seventh-wall difference weighted by Vstar. It establishes no
additional sign or pointwise rigidity on the all-zero branch.

The proof corrects the sealed raw n^3 wall/bulk tables by retaining
K0=[n^0]Z2: the wall column gains ae(u^2-tau^2)K0/2 and the bulk
column its negative. These terms cancel in the complete E3. All
requested combined generation and primitive residuals vanish exactly.

This candidate is a finite identity and necessary actual-source
restriction. It does not exclude P=0, construct a physical counterpair,
identify hidden-fluid fields, extend a physical PDE through material,
or prove general N/X/CB/SC uniqueness. Native acceptance remains absent.
