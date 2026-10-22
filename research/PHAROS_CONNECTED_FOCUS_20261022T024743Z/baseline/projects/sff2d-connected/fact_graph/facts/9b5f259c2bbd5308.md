---
fact_id: 9b5f259c2bbd5308
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "NAA19", "authors": ["Matthew A. Nethercote", "Raphael C. Assier", "I. David Abrahams"], "title": "Analytical methods for perfect wedge diffraction: a review", "arxiv": "1905.10562", "year": 2019, "doi": "10.1016/j.wavemoti.2019.102479", "cited_for": "Exact coefficient-one Dirichlet wedge Sommerfeld contour and convergent plane series, full slit Fresnel solution, and line-source Bessel Green series. Full formulas and time/source/normal/finite-energy conventions are expanded in the proof. No uniform finite-screen theorem or GTD/UTD estimate is imported.", "grounding": "Two search_arxiv_theorems queries, for the complete wedge Green assertion and the exact author/title/Macdonald mechanism, returned unrelated results; no Matlas theorem ID is invented. The specified primary PDF and TXT were read directly, and the official arXiv page confirmed v1 is the listed version.", "journal": "Wave Motion 93 (2020), 102479", "paper_id": "arXiv:1905.10562v1", "source_pdf_sha256": "56e9ae2a4dcbe4a09b79fbebb7906fac6f557c44da8fa9a6ae254401fe2a20f0", "theorem_id": "Equations (2.13)-(2.14), (5.1)-(5.16), Appendix A (A.1)-(A.11)", "url": "https://arxiv.org/abs/1905.10562v1", "version": "v1"}, {"key": "DLMF-Bessel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions, Chapter 10", "cited_for": "10.32.4: the exact two-integral representation of I_l for real positive argument, displayed in the cone-kernel derivation; 10.6.1: C_(l-1)+C_(l+1)=2l C_l/z for J and H; 10.16.1: J_(1/2)=sqrt(2/(pi z))sin z and J_(-1/2)=sqrt(2/(pi z))cos z with the corresponding Y formulas; 10.17.5 and 10.17(ii)-(iii): fixed-order outgoing Hankel expansion and differentiated remainders giving e^(-ir)Phi and e^(-ir)Phi' symbols of order -1/2 on r>=c>0. Uses are restricted to these displayed scalar identities, not angular-order-uniform estimates.", "url": "https://dlmf.nist.gov/10", "urls": ["https://dlmf.nist.gov/10.32.E4", "https://dlmf.nist.gov/10.6.E1", "https://dlmf.nist.gov/10.16.E1", "https://dlmf.nist.gov/10.17.E5", "https://dlmf.nist.gov/10.17.ii", "https://dlmf.nist.gov/10.17.iii"]}]
---

## statement
Fix k>0, d in S^1, T0>0, and a closed interval I_theta contained in
(pi/6,pi/3). Let O be the rotation with O(1,0)=d. The definitions below
are in normalized coordinates y=k O^T x, at frequency one; the physical
objects are their images under k^(-1)O. Choose theta in I_theta and
L_minus,L_plus in [1/32,1/16]. All constants below can be chosen uniformly
in these choices and in |tau|<=T0. Put

 phi=theta/2, eta=cos(phi), h=sin(phi),
 n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
 r=R/(1+cos(theta)), P=r u, ell=sqrt(r)/(4eta), D=2ell,
 A=P-ell t, B=P+ell t,
 e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
 M_e=L_e R, V_minus=A, V_plus=B, E_e=V_e+M_e e_e.

Here e ranges over minus,plus, and R is a sufficiently large positive
parameter. Define the complete three-edge arc

 Gamma0=[A,B], Gamma_e=V_e+[0,M_e]e_e,
 T_R=Gamma0 union Gamma_minus union Gamma_plus,
 T_(R,tau)=T_R+tau n, Omega_R=R^2\T_R.

The incident field is p(y)=exp(iy1), with coefficient one. Set
Phi(x,y)=i H_0^(1)(|x-y|)/4, so (Delta_x+1)Phi=-delta_y.
J_l, Y_l, H_l^(1)=J_l+iY_l denote the usual Bessel and outgoing Hankel
functions. For an arclength density q on an arc or ray E, write
S_E q(x)=integral_E Phi(x,y)q(y)ds_y, using the dual pairing for a
distributional density and the outgoing improper/Abel limit on infinite rays.

The common trace space V_R is the range of Tr_T:H^1(R^2)->Tr_T H^1(R^2),
with its quotient norm inf{||v||_H1(R2):Tr_T v=f}. Write V_R' for its
continuous complex-linear dual, with bilinear pairing <q,f> and no
complex conjugation. The single-layer trace map is
A_R:V_R'->V_R, A_R q=Tr_T S_T q. The Dirichlet problem uses the Friedrichs
energy condition: after subtracting a local common H^1 lift, a solution
has zero trace on both faces and, after compact localization, lies in the
closure of C_c^infinity(Omega_R) in H^1(Omega_R). At the nodes and tips
the locally finite-energy branch is required. Outgoing means the
two-dimensional Sommerfeld radiation condition. D_T[f] denotes the
outgoing homogeneous Helmholtz solution with common trace f, and
s_T[p]=D_T[-p]. The existence and uniqueness of these objects for each
finite R, and invertibility of A_R, are included in the assertion below;
no uniform estimate of A_R^(-1) as R grows is asserted. For x off T set
Phi_x=Phi(.,x)|T and mu_(R,x)=A_R^(-1)Phi_x.

Here are the exact canonical fields used to specify the finite source.
At V=A,B define the fluid angular interval (mu_V-a_V,mu_V+a_V) by

 mu_A=9pi/8+phi/2, a_A=5pi/8-phi/2, I_A=-pi/8-phi/2,
 mu_B=7pi/8+phi/2, a_B=5pi/8+phi/2, I_B= pi/8-phi/2,
 nu_V=pi/(2a_V), Omega_V=2a_V.

On that sector, in coordinates s=|x-V| and vartheta=arg(x-V)-mu_V, let

 U_V(x)=4nu_V p(V) sum_(m>=1) exp(-i pi nu_V m/2) J_(nu_V m)(s)
       sin(nu_V m(vartheta-a_V)) sin(nu_V m(I_V-a_V)).

The series converges locally in s. Set U_V=0 in the complementary
sector. It is the exact Dirichlet incoming-plane wedge total field,
including its geometric waves. The rays at A are +t,e_minus and at B
are -t,e_plus. Its current j_V,v(s) is the derivative into its nonzero
fluid sector on the ray V+s v. The shadow-side normals of the panel,
lower leg and upper leg are respectively N0=n,N_minus=e_plus,N_plus=e_minus.
On the corresponding supporting line put j0=-2i(e1.N)p, e1=(1,0), and
define the ray defects

 b_V,v(s)=p(V)^(-1)exp(-is)[j_V,v(s)-j0(V+s v)].

In particular b_A=b_A,t and b_B=b_B,-t.

At a free tip E_e put X=(-e_e).(x-E_e), Y=(-N_e).(x-E_e),
rho=sqrt(X^2+Y^2), and omega=arg(X+iY) in (0,2pi). The two choices
of (X,Y) can have opposite orientation in the global plane. Put

 C_F=exp(-i pi/4)/sqrt(pi),
 F(z)=1/2+C_F integral_0^z exp(iv^2)dv, alpha0=pi/4,
 a_-=sqrt(2rho)cos((omega-alpha0)/2),
 a_+=sqrt(2rho)cos((omega+alpha0)/2),
 U_He(x)=p(E_e)[exp(-i rho cos(omega-alpha0))F(a_-)
                  -exp(-i rho cos(omega+alpha0))F(a_+)].

It is the exact slit total field for the ray H_e=E_e-[0,infinity)e_e.
Its current j_He is the sum of the derivatives into the two fluid sides
of the ray. With c=-1/sqrt(2), beta=1/sqrt(2), it is

 j_He(s)=p(E_e)exp(ics){-2i beta[2F(sqrt((1-c)s))-1]
              +2C_F sqrt((1+c)/s)exp(i(1-c)s)}.

Define b_He(s)=p(E_e)^(-1)exp(-is)[j_He(s)-j0(E_e-s e_e)].
For each of the three full supporting lines L, U_L denotes zero on
its shadow side N.(x-V)>0, and p minus its reflection in L on its
exposed side. The reflected plane is p(x-2[N.(x-V)]N).
Write h_e=(U_He-U_Le)|T_R, where L_e supports Gamma_e.

Define a finite current j_* and field v_*=-S_T j_* by

 j_*(A+s t)=j0(A+s t)+p(A)exp(is)b_A(s)
                          +p(B)exp(i(D-s))b_B(D-s), 0<s<D,
 j_*(V_e+s e_e)=j0(V_e+s e_e)+p(V_e)exp(is)b_Ve,e_e(s)
                     +p(E_e)exp(i(M_e-s))b_He(M_e-s), 0<s<M_e.

Define the two original short-panel continuation potentials and their trace

 E_A(x)=p(A)exp(iD) integral_0^infinity Phi(x,B+w t)exp(iw)b_A(D+w)dw,
 E_B(x)=p(B)exp(iD) integral_0^infinity Phi(x,A-w t)exp(iw)b_B(D+w)dw,
 e_cl=(E_A+E_B)|T_R,

and define the four original leg tails by

 e_far=sum_(e=minus,plus) [
   integral_Me^infinity Phi(.,V_e+s e_e)p(V_e)exp(is)b_Ve,e_e(s)ds
  +integral_Me^infinity Phi(.,E_e-s e_e)p(E_e)exp(is)b_He(s)ds ]|T_R.

We also specify the canonical transfer operator independently of this geometry.
For pi<Omega<2pi set nu=pi/Omega and let W_Omega be the wedge
{s>0,0<vartheta<Omega}. Its Friedrichs outgoing Dirichlet Green kernel is

 G_Omega(s,vartheta;w,beta)
   =i nu sum_(m>=1) J_(nu m)(min(s,w))H_(nu m)^(1)(max(s,w))
                              sin(nu m vartheta)sin(nu m beta),

with the distributional or Abel value when necessary. Put
Q_0(s,w)=s^(-1)partial_vartheta G_Omega(s,0;w,pi) and
Q_Omega(s,w)=-s^(-1)partial_vartheta G_Omega(s,Omega;w,pi).
For D>=1, b in C^infinity([D,infinity)), and nonnegative integer m define

 B_m(b)=max_(0<=l<=m) sup_(v>=D) v^(3/2+l)|b^(l)(v)|,
 f_D(w)=exp(iw)b(D+w),
 q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw, j=0,Omega,
 J_N(q)=integral_0^1 |q(s)|ds
    +max_(0<=l<=N) sup_(s>=1) s^(3/2+l)|partial_s^l(exp(-is)q(s))|.

Only B_(N+3)<infinity is needed for the Nth estimate. Constants for this
operator are uniform when Omega ranges in any fixed compact subinterval
of (pi,2pi).

Apply the transfer at B in the orientation whose panel face is -t,
source direction is +t and other face is e_plus, multiplying the two
currents by p(A)exp(iD) and using b_A. Denote the resulting currents by
q_B,0 and q_B,+. Apply it at A with panel +t, source -t, other face
e_minus, multiplier p(B)exp(iD) and b_B; call its currents q_A,0 and q_A,-.
The fluid angular orientation is chosen into the exposed sector at each
node; these two local orientations are opposite. Define the finite correction

 F_R(x)=-integral_0^D Phi(x,B-s t)q_B,0(s)ds
        -integral_0^Mplus Phi(x,B+s e_plus)q_B,+(s)ds
        -integral_0^D Phi(x,A+s t)q_A,0(s)ds
        -integral_0^Mminus Phi(x,A+s e_minus)q_A,-(s)ds.

The new residual e_cl^(1) is the restriction to T_R of the sum of exactly
the following four positive tail potentials:

 integral_D^infinity Phi(.,B-s t)q_B,0(s)ds,
 integral_Mplus^infinity Phi(.,B+s e_plus)q_B,+(s)ds,
 integral_D^infinity Phi(.,A+s t)q_A,0(s)ds,
 integral_Mminus^infinity Phi(.,A+s e_minus)q_A,-(s)ds.

These four tails are additional to, and distinct from, e_far.

For a common continuous edge trace f, ||f||_H1(T)^2 denotes the sum of
integral_edge (|f|^2+|partial_s f|^2)ds over the three edges; finite norm
requires common values at the two nodes. For a regular Helmholtz solution
on a central ball, write its full signed expansion

 f=sum_(j in Z) c_j psi_j, psi_j=2^|j| |j|! J_|j|(|x|)exp(ij arg x),
 ||f||_X_a=sum_(j in Z)|c_j|a^|j|, a>0.

Positive and negative coefficients are independent complex numbers.
Let ||f||_Z_K=sup_(z in C^2, |z|<=K)|f(z)| for the holomorphic extension
given by that series, where |z|^2=|z1|^2+|z2|^2 and K>0 is fixed.
The C^1 norm in tau is the supremum of the value norm plus the first
derivative norm. Set

 m=exp(-i pi/4)/sqrt(2pi) integral_(-1/4)^(1/4) exp(iv^2/2)dv,
 g_R(tau,x)=-m exp(i[R+2eta tau])exp(-iu.x),
 M_R=s_T[p]-v_*.

All plane-generated fields, traces and currents at tau are obtained by
translating their arguments by tau n and multiplying by exp(i eta tau).
The layer operator pulls back to A_R without a phase; specifically
mu_(R,tau,x)(y+tau n)=mu_(R,0,x-tau n)(y).

The exact grazing-source correction theorem is the following.

(i) The canonical sources and finite-screen objects just defined exist
in their stated energy/trace classes. Each primary ray defect is locally
integrable, with |b^(l)(s)|<=C_l s^(-3/2-l) for s>=1. For every fixed
N>=0 the entire two-face transfer satisfies

 J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2)B_(N+3)(b),
 |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.

(ii) The exact complete physical trace and correction identities are

 (p+v_*)|T_R=h_minus+h_plus+e_far+e_cl,
 e_cl+F_R|T_R=e_cl^(1),
 M_R(x)=F_R(x)-<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

More generally, for every H in V_R,
 -<mu_(R,x),H+e_cl>=F_R(x)-<mu_(R,x),H+e_cl^(1)>.
The inverse in these formulas is on the whole finite three-edge screen.

(iii) For every b>0 and every preselected integer N>=0 there are constants
C_(b,N),R_(b,N) such that, for R>=R_(b,N),

 max_(|gamma|<=N) sup_(|x|<=b)|partial_x^gamma F_R(x)|<=C_(b,N)R^(-5/4),
 ||e_cl^(1)||_H1(T_R)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)),
 ||e_far||_H1(T_R)<=C R^(-3/2)sqrt(log(2+R)).

There is a common H^1(R^2) lift with norm at most C||f||_H1(T_R),
uniformly for this family. In particular the second bound controls
||e_cl^(1)||_V_R and is O(R^(-3/2)sqrt(log(2+R))). The material trace
derivative for rigid translation is exactly i eta times the trace after
pullback, so the same trace and lift bounds hold with one such derivative.

(iv) Exactly F_(R,tau)(x)=exp(i eta tau)F_R(x-tau n), and
partial_tau F_(R,tau)=exp(i eta tau)(i eta-n.grad)F_R(x-tau n).
For every fixed a,K>0 these imply

 ||F_R||_C1([-T0,T0];X_a)+||F_R||_C1([-T0,T0];Z_K)<=C_(a,K)R^(-5/4).

There is no mode cutoff. The original primary finite source also satisfies
||v_*-g_R||_C1(X_a)+||v_*-g_R||_C1(Z_K)=O(R^(-1/2)). Consequently

 s_T[p]-g_R=(v_*-g_R)+F_R
              -<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

M_R is s_T[p]-v_*, not s_T[p]-g_R. It has the same exact translation
covariance as F_R, without an asserted smallness estimate.

(v) All conclusions hold at the originally fixed physical k,d under
y=kO^T x. The physical unit plane remains exp(ikd.x), the physical
fundamental solution is (i/4)H_0^(1)(k|x-z|), and physical densities are
k times their normalized counterparts. Physical displacement is
sigma=tau/k along On; differentiating a field gives
k exp(i eta tau)(i eta-n.grad_y) times its untranslated normalized field.
Every fixed number of physical spatial derivatives, and all fixed
physical X_a or complex-ball observation norms, obey the same powers of R,
with constants also depending on k. No uniformity in k->0, in all derivative
orders at once, or at the excluded angle endpoints is asserted.

This is one finite correction with a three-symbol-derivative loss. It
asserts no contraction on an arbitrary trace Banach space, no O(R) bound
for the full three-edge inverse, no estimate forcing the actual paired
response of h_minus+h_plus to zero, and no limit M_R->0. Those inverse
and tip-response estimates, positive thickness, and a pair of physical
smooth obstacles satisfying the original full-far-field problem are
separate, unpaid conclusions.

## proof
This proof has no fact-graph predecessors. All geometric, current and
residual inputs are proved inside this unit. The external canonical
formulas used below are from [NAA]: M. A. Nethercote, R. C. Assier and
I. D. Abrahams, Analytical methods for perfect wedge diffraction: a review,
arXiv:1905.10562v1 (2019), Wave Motion 93 (2020), 102479,
DOI 10.1016/j.wavemoti.2019.102479, Sections 1, 2.1, 5.1--5.2 and
Appendix A. That exact version is the sole version listed on the arXiv
page checked for this proof. Its source convention is expanded below.
Only exact one-vertex formulas are imported, not a finite-screen estimate
or a GTD/UTD approximation. [DLMF] denotes NIST Digital Library of
Mathematical Functions, the exact Bessel identities quoted where used.

1. The finite screen, common traces, and the actual inverse.

Traverse T from E_minus to E_plus. Its graph x1=f(x2) has successive
slopes -1,-tan(phi),1. Thus f is convex and Lipschitz with constant at
most one. It is an embedded arc. The two open graph sides connect around
its endpoints, so its complement is connected. In particular this finite
screen encloses no bounded fluid component. Its points lie at distances
between cR and CR from each fixed central ball, for all sufficiently
large R: the panel center is r u, the panel length is O(sqrt(R)), and
the two legs have positive first component and length at most R/16.
All constants in this paragraph are uniform on I_theta and the stated
length intervals. The three finite lengths tend to infinity.

The following finite-R argument supplies the meaning of the inverse;
none of its operator constants is claimed uniform in R. A common trace
in V_R has a global H^1 lift by its definition. Traces on the two sides
agree. For a solution with that trace, subtracting the lift leaves the
zero-trace Friedrichs form condition in the statement. The local sector
description of a polygonal arc has the same condition: extend by zero
across a zero face, use the half-plane trace criterion there, and near
vertices first truncate the function to be bounded, then use polar
cutoffs of arbitrarily small energy and smooth away from the faces.
Take a diagonal limit after removing the truncation. A point has zero H^1 capacity in two
dimensions, as is seen by the cutoff which is linear in log r on an
annulus; its squared gradient integral is 2pi/|log epsilon|. This does
not permit logarithmically singular solutions, whose gradient energy
is infinite. It supplies the density characterization of the form
condition at the finitely many endpoints and nodes.

For clarity one can obtain A_R by a compact perturbation of the modified
Helmholtz layer. Let A_i be the trace of (-Delta+1)^(-1) applied to
a source supported on T. The quotient Hilbert norm on V_R identifies
V_R' isometrically with the H^1-minimal lift through this Riesz map.
Equivalently, for q in V_R', solve

 integral (grad u.grad conjugate(v)+u conjugate(v))
                   =<q,Tr_T conjugate(v)> for all v in H^1(R^2).

The trace A_i q is the Riesz inverse on the trace quotient. Thus A_i is
an isomorphism V_R'->V_R. Complex conjugation in this energy argument
does not change the bilinear convention for the subsequent layer pairing.

A_R-A_i is compact in these spaces. Here is a local verification of
the smoothing needed for this assertion. A trace-dual source supported
on the compact T is an H^(-1)(R^2) distribution. At high Fourier
frequencies, the difference of the free multipliers
(|xi|^2-1)^(-1) and (|xi|^2+1)^(-1) is of order -4. It therefore maps
H^(-1) to H^3 locally after fixed cutoffs. Near the frequency circle
|xi|=1 the outgoing prescription is the distributional boundary value
(|xi|^2-1-i0)^(-1). The Fourier transform of a compactly supported
H^(-1) distribution is smooth, with every fixed derivative bounded on
compact frequency sets by its H^(-1) norm times a constant depending
on the source support. Pairing this smooth transform with the compact
frequency distribution gives a smooth kernel, with every fixed local
derivative bounded. Consequently the localized difference maps bounded
sets of V_R' to bounded sets of H^3 near T. A further cutoff and the
compact inclusion H^3 into H^1 on a bounded ball make its trace compact
in the quotient V_R. The same description, using the common logarithmic
singularity of the two kernels, gives S_T q in H^1_loc for every q.

It remains to check injectivity. If A_R q=0, u=S_T q has zero common
trace, finite local energy and is outgoing. Testing its weak equation
with a radial cutoff times conjugate(u) gives zero imaginary flux
through every sufficiently large circle. The inner faces contribute
zero because of the Friedrichs condition; the test follows by density
without a vertex boundary term. Outside such a circle u has a convergent
outgoing Fourier-Hankel expansion. Its flux is a positive constant times
the sum of the squared modal coefficients: this follows from
J_n Y_n'-J_n'Y_n=2/(pi r), angular orthogonality and passage from finite
partial sums in the circle energy norms. Zero flux therefore makes all
coefficients zero. The constant-coefficient Helmholtz equation makes u
real analytic in the complement (local separation in a disk retains
only the regular Bessel modes and their convergent power series);
continuation along its connected
complement gives u=0 there. Since u is H^1_loc, it is zero as a whole-plane
distribution. Finally (-Delta-1)S_T q=q as a supported distribution,
so q=0. Fredholm index zero now proves that A_R is an isomorphism.

It follows that D_T[f]=S_T A_R^(-1)f exists, has exactly the prescribed
common trace, and is the unique outgoing energy solution. The same
flux argument proves uniqueness without assuming a layer representation.
Symmetry Phi(x,y)=Phi(y,x), first for smooth sources and then by dual
continuity, implies the bilinear transpose symmetry of A_R and its inverse.
Thus

 D_T[-f](x)=-<A_R^(-1)Phi_x,f>.                         (P1)

No full resolvent smoothing of arbitrary domain indices has been used.
Only a localized difference of two free kernels gained extra regularity
in the compactness argument, not the full Helmholtz resolvent itself.

2. Canonical source and normal conventions, with complete primary residual.

In [NAA] the time factor is exp(-i omega t), the fluid region is
-a<vartheta<a, and its incident plane is exp[-is cos(vartheta-I)].
The total field obeys the finite-energy vertex branch and the outgoing
condition after its geometric waves are removed. For Dirichlet faces,
the exact residue-one spectral function and solution, equations
(2.13)--(2.14), are

 S(z)=nu cos(nu I)/(sin(nu z)-sin(nu I)), nu=pi/(2a),
 U=p(V)/(2pi i) integral_(gamma_++gamma_-)
                        exp(-is cos z)S(vartheta+z)dz.    (P2)

The Sommerfeld contours lie in the decay half-strips of exp(-is cos z),
pass on the incoming-residue side of the single pole at I, and deform
to the two outgoing steepest contours through -pi and pi. The equivalent
locally convergent formula from Appendix A is exactly the U_V series
in the statement. Its coefficient is 4nu and its radial phase coefficient
is exp(-i pi nu m/2). These conditions or that series specify the contour
solution without an arbitrary added incident component.

These formulas also show the locally convergent radial branch is the
Friedrichs branch, not a solution with an added singular vertex source.

The angular intervals in the statement have endpoints
pi/2+phi,7pi/4 at A and pi/4,3pi/2+phi at B. They are the exposed
sectors between their actual rays. In each case mu_V+I_V=pi, so the
unit-vertex solution has incident field p(x)/p(V), and the factor p(V)
in (P2) restores exactly p(x). Also |I_V|<pi-a_V, uniformly
away from equality in this compact parameter set. Both faces are strictly
illuminated. On each exposed side the residue is p minus its reflected
plane. Its derivative into that fluid side, namely in direction -N,
is -2i(e1.N)p. The other sector has zero total field. Therefore the
distributional normal-current source is positive j delta_ray, and the
layer representation has the sign U=p-Sj because (Delta+1)Phi=-delta.

For later use, here is the exact remainder estimate behind the primary
symbols, rather than only a far-field diffraction coefficient. Removing
the geometric residues in (P2) and setting
z=v+i log(sec v-tan v), -pi/2<v<pi/2, gives [NAA (5.1)--(5.5)]

 p(V)exp(is)/(2pi i) integral_(-pi/2)^(pi/2)
  exp[-s sin v tan v]
  [S(vartheta+pi+z)-S(vartheta-pi+z)](1-i sec v)dv.        (P3)

In a fixed neighborhood of either face the remaining spectral factors
and their angular derivatives are pole-free. Normal differentiation
introduces 1/s. On |v|<=s^(-2/5), expand the analytic factor and rescale
v=s^(-1/2)t; sin v tan v=v^2+O(v^4). Gaussian moment integrals bound
each Taylor remainder and its fixed s derivatives. On the complement,
sin v tan v>=c s^(-4/5); the exponential bounds the endpoint growth of
the spectral factor and sec v. Derivatives with respect to s insert
powers of sin v tan v, hence each costs precisely s^(-1). After removing
exp(is) this proves, for every fixed l,

 |b_V,v^(l)(s)|<=C_l s^(-3/2-l), s>=1.                 (P4)

The Bessel series at zero gives U_V=O(s^nu_V) and current
O(s^(nu_V-1)); consequently its defect is locally integrable and lies
in L^p near zero for some p>1. Each whole primary defect has bounded L^1
norm, uniformly in the fixed geometric parameters.

The exact source identity U_V=p-S_WV j_V holds on both sectors, using
zero extension on the complementary sector. One way to justify the
infinite-ray meaning is Green's formula on the wedge with inner radius
epsilon and outer radius H, or first at outgoing complex frequency.
At epsilon the finite-energy Bessel branch makes the Green term tend to
zero. At infinity the single incoming stationary ray has residue one;
the outgoing terms cancel in the Green difference. The pole part of
(P2) must be retained across a geometric transition. Equivalently use
the wedge point-source Green function below and send its source to
infinity in direction I, dividing by its free incident amplitude as
in [NAA Appendix A (A.10)]. This produces (P2), its currents and the
same whole-plane layer identity. For the ray tails in that passage the
combined phase speed is bounded below by 1+e1.v>0, where v is the
ray direction; its range here is a compact subset of (-1,1) after
taking e1.v. A cutoff at ray length H followed by integration in that
combined phase makes the discarded Green tails tend to zero. Thus the
identity is an Abel/improper identity of complete sources, not an identity
for a plane wave cut off on only part of an infinite boundary.

At a tip, [NAA Section 5.1, (5.8)--(5.13)] gives the exact Fresnel
solution in the statement after shifting its slit from angles +-pi
to 0,2pi. In its (X,Y) frame e1=c(-e_e)-beta(-N_e), so the incident
factor is p(E_e)exp[-i rho cos(omega-pi/4)], as required. The two
face values are zero. Direct differentiation using F'=C_F exp(iz^2)
gives the stated sum j_He of the two inward normal derivatives. The
identity F''=2izF' verifies the Helmholtz equation in parabolic
coordinates, and the difference of the two terms is O(sqrt(rho)) at
the tip. Its full incoming source has coefficient one, either by the
same contour residue or by the slit case of the preceding Green formula.
In particular U_He=p-S_He j_He as a complete ray identity.

The Fresnel tail, derived by integration by parts with an Abel factor,
is

 1-F(z)=-C_F exp(iz^2)/(2iz)+exp(iz^2)O(z^(-3)), z->+infinity,

with a differentiated asymptotic expansion to every fixed order. In
j_He-j0 the two s^(-1/2) terms cancel because
beta/sqrt(1-c)=sqrt(1+c). The remaining demodulated term and its lth
derivative have bounds C_l s^(-3/2-l). At zero it is O(s^(-1/2)).
This proves the asserted tip-defect estimates and its bounded whole-ray
L^1 norm. A full line has identity U_L=p-S_Lj0, verified by solving
the one-dimensional normal equation at tangential frequency e1.v:
on the shadow side the layer is p, and on the other side it is the
reflected plane. The sign agrees with the preceding current convention.

There is a crucial actual-geometry cancellation. Put
a=(eta+h)/sqrt(2), b0=(eta-h)/sqrt(2), both in (0,1).
Then t.e_minus=-a, t.e_plus=b0 and e_minus.e_plus=0.
At B, the opposite-leg vector is -D t+s e_minus, s>=0.
Since
 e_minus=(1/a)(-t)+(b0/a)e_plus,
it is in the positive cone between -t and e_plus, which is the
complementary zero sector of U_B. At A the opposite-leg vector is
D t+s e_plus, and
 e_plus=(1/b0)t+(a/b0)e_minus,
so it is in the zero sector of U_A. At the nodes the boundary value is
zero. Both legs also lie on the shadow side of the panel line, since
n.e_minus>0 and n.e_plus>0.

Add the four full canonical source identities at A,B,E_minus,E_plus
and subtract the three full-line identities. On each finite edge their
current is exactly j_* as defined in the statement. Beyond its finite
ends, the geometric line-current parts cancel. What remain are exactly
the two panel defect tails E_A,E_B and the four displayed tails e_far.
Counting the incoming coefficients gives 4-3=1. Consequently, as a
field identity wherever the layers are evaluated (in this line e_far
means its full potential before taking the trace),

 p+v_*=U_A+U_B+U_Hminus+U_Hplus
                  -U_L0-U_Lminus-U_Lplus+E_A+E_B+e_far.  (P5)

On the panel U_A,U_B,U_L0 vanish. On either leg its own node field,
tip field and line field vanish; the other node field and the panel
line field vanish by the proved zero-sector geometry. Taking common
traces in (P5) therefore gives

 (p+v_*)|T=h_minus+h_plus+e_far+e_cl.                    (P6)

These are legitimate common energy traces. The primary densities are
locally L^p for some p>1, hence define the common trace dual by the
one-dimensional H^(1/2) embeddings into each finite L^q. Their finite
layers are H^1_loc by part 1. The h_e are restrictions of the locally
finite-energy canonical fields with their zero face traces, and the
tail traces are proved H^1 below. The source definitions do not introduce
an independent value or point source at a node.

3. Exact two-face transfer and its full finite-regularity estimate.

The proof of the transfer estimate follows. Symbols and numbered
formulas (8)--(19) in this part are local to this part; they will not be
used to cite any other manuscript.

Fix pi<Omega<2pi with Omega in a compact subinterval and put nu=pi/Omega.
In polar coordinates let the fluid wedge be 0<vartheta<Omega, let its
panel face be vartheta=0, and put the source ray at vartheta=pi. Thus the
source ray is the continuation opposite the panel face; it lies in the
fluid sector. The other face is at angle Omega. Write alpha=Omega-pi.

Let G_Omega(x,y) be the outgoing Dirichlet Green kernel, normalized by
(Delta_x+1)G_Omega=-delta_y and the Friedrichs condition at the vertex.
With s_< =min(s,w), s_> =max(s,w), its exact series is

    G_Omega(s,vartheta;w,beta)
       =i nu sum_(m>=1) J_(nu m)(s_<)H_(nu m)^(1)(s_>)
                         sin(nu m vartheta)sin(nu m beta). (8)

The coefficient follows by angular orthogonality and
J_l H_l'-J_l'H_l=2i/(pi s). The radial derivative jump is -1 after
the angular delta is inserted. This is Appendix A (A.8) of [NAA] with its source strength A=-1, in coordinates (0,Omega).

Let Q_0(s,w) and Q_Omega(s,w) be its inward normal derivatives on the
two faces, with source (w,pi). For D>=1 and a smooth b on [D,infinity)
set

    f_D(w)=e^(iw)b(D+w),
    q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw,
                           j in {0,Omega}.                (9)

The source amplitude has norm

    B_m(b)=max_(0<=j<=m) sup_(v>=D) v^(3/2+j)|b^(j)(v)|.

For an outgoing current q on a ray define

    J_N(q)=integral_0^1 |q(s)|ds
           +max_(0<=j<=N) sup_(s>=1)
                     s^(3/2+j)|partial_s^j(e^(-is)q(s))|.

The transfer estimate proved below is

    J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2) B_(N+3)(b),
    |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.           (10)

It controls the whole source ray and both complete receiving rays.
The constants are uniform on the stated compact interval of Omega.
They do not depend on an artificial cutoff of either long ray.

3a. Exact grazing kernel, complete geometric term, and zero moments.

Write Phi(r)=i H0^(1)(r)/4 and

    rho_+(s,w,v)=sqrt(s^2+w^2+2sw cosh v),
    C_nu(v)=cosh(nu v),
    H_nu(beta,v)=[cos(nu beta)C_nu(v)-1]
                        /[C_nu(v)-cos(nu beta)]^2.

Define two smooth functions on v>=0 by

    c_0(v)=(1/pi){nu^2[H_nu(2pi,v)-1/(C_nu(v)-1)]
          -(1/4)[H_(1/2)(2pi,v)-1/(cosh(v/2)-1)]},
    c_1(v)=(nu^2/pi)[H_nu(pi+alpha,v)-H_nu(pi-alpha,v)].    (11)

The apparent singularity of c_0 at zero is removable: each subtracted
bracket after multiplication by its squared frequency has principal
part -2/v^2. Both functions and every fixed number of derivatives decay
exponentially. One may use |c_j(v)|<=C exp(-v/2).
Moreover

                  integral_0^infinity c_j(v)dv=0.         (12)

For c_1, use
integral_0^infinity sin(beta)/(cosh x-cos beta)dx=pi-beta
for 0<beta<2pi and differentiate in beta. Its two H integrals are equal.
For c_0, integrate first over [epsilon,infinity). The integral of H_nu(2pi,v) from zero to infinity is -1/nu;
with lower limit epsilon it is -1/nu+O(epsilon). Meanwhile

    integral_epsilon^infinity 1/(cosh(nu v)-1)dv
                       =[coth(nu epsilon/2)-1]/nu.

Each squared-frequency bracket integrates to -2/epsilon+O(epsilon).
Their difference tends to zero. These computations also establish (12)
without separating two divergent integrals at zero.

The exact boundary kernels are

    Q_0(s,w)=sqrt(w)/(2pi sqrt(s)(s+w)) exp(i(s+w))
                 +(1/s) integral_0^infinity
                            c_0(v)Phi(rho_+(s,w,v))dv,     (13)

    Q_Omega(s,w)=-2w sin(alpha)Phi'(rho_-)/rho_-
                 +(1/s) integral_0^infinity
                            c_1(v)Phi(rho_+(s,w,v))dv,
    rho_-=sqrt(s^2+w^2-2sw cos(alpha)).                    (14)

In (13) the first term is the exact one-face slit kernel, not its
large-distance asymptotic. It retains the geometric transition at the
common face. In (14) the first term is the complete direct-plus-reflected
geometric normal derivative. Dropping it would not give the transfer.

Here is a derivation, including the grazing normalization. The heat kernel
of the cone of circumference 2Omega has angular series

    exp[-(s^2+w^2)/(4t)]/(4Omega t)
       [I_0(sw/(2t))+2 sum_(m>=1)I_(nu m)(sw/(2t))cos(nu m delta)].

Insert the integral representation [DLMF 10.32.4, real z>0]

    I_l(z)=(1/pi) integral_0^pi exp(z cos a)cos(l a)da
        -(sin(pi l)/pi) integral_0^infinity exp(-z cosh v-lv)dv.

Summing the second term by the geometric series gives the cone correction

    -(nu/(2pi)) integral_0^infinity B_nu(delta,v)Phi(rho_+)dv,
    B_nu(delta,v)=sin(nu(pi+delta))/(C_nu(v)-cos(nu(pi+delta)))
                +sin(nu(pi-delta))/(C_nu(v)-cos(nu(pi-delta))).

The first integral gives the free geometric images whose angular
separation is less than pi. This identity can first be integrated against
exp(-kappa^2 t), kappa>0, so all heat integrals converge; continuation from
k=i kappa to k=1+i0 selects the outgoing kernel. The last v integrals
converge also at the limiting real frequency.

Odd reflection in a face gives the Dirichlet wedge kernel as the cone
kernel at vartheta-beta minus that at vartheta+beta. Its inward derivative
at zero is (nu/(pi s)) integral B_nu'(beta,v)Phi(rho_+)dv, plus geometric
terms. Since B_nu'=nu[H_nu(pi+beta)-H_nu(pi-beta)], this proves (14).

At beta=pi subtract the same formula for Omega=2pi before taking the
limit. The grazing image terms are identical and cancel. In variables
beta=pi+epsilon and v near zero the singular part of the angular
derivative nu B_nu' is -2(v^2-epsilon^2)/(v^2+epsilon^2)^2,
independent of nu. The unsigned H term alone has the positive sign.
The difference has a smooth limit. This yields c_0 in (13), with no
unpaid grazing pole or residue.

For completeness, the remaining slit kernel follows directly from (8).
At Omega=2pi and beta=pi only m=2l+1 survive in its boundary derivative.
For w<s, put lambda=l+1/2 and

    F_l=J_(lambda-1)(w)H_lambda^(1)(s)
                              +J_lambda(w)H_(lambda-1)^(1)(s).

The Bessel recurrence C_(lambda-1)(x)+C_(lambda+1)(x)
=2lambda C_lambda(x)/x for C=J,H^(1) [DLMF 10.6.1] gives

    [2lambda(s+w)/(sw)]J_lambda(w)H_lambda^(1)(s)=F_l+F_(l+1).

The alternating sum telescopes. Its limiting upper term vanishes when
w<s. The half-order sine/cosine formulas [DLMF 10.16.1] give
F_0=-2i exp(i(s+w))/(pi sqrt(sw)). Substitution into the derivative
of (8) gives sqrt(w)exp(i(s+w))/(2pi sqrt(s)(s+w)). The case w>s
uses the same identity with the smaller argument in J. Continuity at
w=s follows by the Abel limit of (8), or by taking either adjacent
limit; source and target are distinct there. This proves the first term
of (13) entirely in the two-dimensional normalization.

3b. Bounds on the full transfer, with every preselected derivative.

Put A_b=D^(-3/2)B_(N+3)(b). Then
|b^(j)(D+w)|<=A_b(D+w)^(-j) for j<=N+3. Constants below multiply A_b.

First take s>=1. The slit part of e^(-is)q_0 is

    (1/(2pi sqrt(s))) integral_0^infinity
                 exp(2iw)sqrt(w)b(D+w)/(s+w)dw.            (15)

Integrate directly on w<=1. On w>=1 use a smooth split and integrate
twice in exp(2iw). Each differentiated amplitude is bounded by
C A_b s^(-1-j)w^(1/2-l), where j is the number of s derivatives on
1/(s+w) and l is the number of w derivatives. With l=2 this is integrable.
The smooth split supplies bounded terms on [1,2]. Differentiating
s^(-1/2) as well proves the claimed s^(-3/2-N) symbol bounds.

The two remaining kernels have an exact phase substitution. For any
A>0 write

    rho=sqrt(s^2+w^2+2sw(A-1)), z=w+rho-s,
    w=W(s,z,A)=z(2s+z)/[2(As+z)], rho=s+z-W.              (16)

For the diffuse integral A=1+cosh v>=2. Here
0<W_z<=1/2 and (s+z)/2<=rho<=s+z. For the geometric term in (14),
A=1-cos(alpha) is in a fixed positive compact interval; then W_z is
bounded above and below by positive constants, W is comparable to z,
and rho is comparable to s+z. All these comparisons are uniform in
the applicable parameter set.

The rational formula (16) gives, for j>=0 and l>=0,

    |partial_s^j W|<=C_j W s^(-j)             (j>=1),
    |partial_s^j partial_z^l W_z|
                           <=C_(j,l) W_z s^(-j)(s+z)^(-l),
    |partial_s^j partial_z^l rho|
                           <=C_(j,l) rho s^(-j)(s+z)^(-l)
                                  (j+l>=1),              (17)

with the last inequality interpreted only for derivatives of positive
order. Also |partial_z^l W|<=C_l W z^(-l) for l>=1,z>0.
For example W_s=-(A-2)z^2/[2(As+z)^2], and
|W_s|/W=|A-2|z/[(As+z)(2s+z)]<=C/s. For a direct all-order check put
P=z^2+2Asz+2As^2. Then W_z=P/[2(As+z)^2] and
rho=P/[2(As+z)]. Every s derivative of a monomial of P costs
at most C/s. Every l-th z derivative of P has size at most
C_l P/(s+z)^l: for l=1 multiply 2z+2As by s+z and compare
termwise with P, for l=2 compare 2(s+z)^2 with P, and for l>2
the derivative is zero. Derivatives of the denominator cost
A/(As+z)<=1/s or 1/(As+z)<=1/(s+z).
Leibniz's rule therefore proves the W_z and rho bounds, including
mixed derivatives, with constants independent of A>=2.
For W itself use its numerator z(2s+z), so a z derivative costs
1/z and an s derivative costs 1/s. On a positive compact interval
of A the identical comparisons hold with constants depending on that
interval. These relations show explicitly
why a large cosh v does not cost an uncontrolled angular factor.

Write H(rho)=exp(-i rho)Phi(rho). For rho>=c_*>0 its fixed-order symbol
bounds are |H^(l)(rho)|<=C_l rho^(-1/2-l), and the same holds for
exp(-i rho)Phi'(rho). These follow from the differentiated fixed-order
Hankel expansion [DLMF 10.17.5 and Section 10.17(ii)]; on a fixed compact
positive radial interval they follow by smoothness. For the diffuse
kernel rho>=s>=1. For the geometric kernel choose c_*>0 using its
fixed compact alpha interval; rho>=c_*s for all w>=0. Thus this
symbol use does not assume rho>=1/2 at a small but fixed geometric angle.
The diffuse part of the
inner w integral, with its exp(is) removed, becomes

    integral_0^infinity exp(iz)
           b(D+W) H(s+z-W) W_z dz.                        (18)

On 0<=z<=2 the j-th s derivative of its amplitude is bounded by
C A_b s^(-1/2-j). On z>=1 its additional l-th z derivative is
bounded by C A_b s^(-1/2-j)z^(-l), using (17) and the symbol bounds
on b. Twice integrating in exp(iz) therefore bounds (18), together
with j s derivatives, by C A_b s^(-1/2-j). The factor 1/s in
(13)--(14) gives the desired current bounds. Integrate c_j(v) afterwards;
its L1 norm is uniform. This controls the entire v integral, including
arbitrarily large v, and not only a saddle neighborhood.

For the geometric term replace H by exp(-i rho)Phi'(rho), another
symbol of order -1/2, and insert -2sin(alpha)W/rho. Its amplitude in
(18) is bounded, after j s derivatives and l z derivatives, by

    C A_b s^(-3/2-j) z^(1-l), z>=1,

and by C A_b s^(-3/2-j) on z<=2. Three integrations by parts in
exp(iz) give the required s^(-3/2-j) bound. This is the source of the
three-derivative loss in (10); no derivative of an unknown inverse is used.
All boundary terms at infinity vanish by the decaying Hankel amplitude
and b. The estimates use at most j+3 derivatives of b for j<=N;
constants may depend on N, never on D or on an unbounded diffuse A. A smooth split at z=1 keeps the integrations free of endpoint
regularity assertions about sqrt(w).

For the near-vertex estimate set N=0, so A_b=D^(-3/2)B_3(b).
For 0<s<=1, (15) has modulus at most C A_b s^(-1/2): integrate
w<=1 absolutely and w>=1 once by parts. The geometric term in (14)
is bounded by C A_b(1+|log s|), since rho_- is comparable to s+w,
|Phi'(rho_-)|<=C/rho_- near zero, and its large-w part is treated by
the same nonstationary phase substitution.

For the diffuse terms define

    E(s,A)=integral_0^infinity exp(iw)b(D+w)Phi(rho)dw,
    E(0,A)=integral_0^infinity exp(iw)b(D+w)Phi(w)dw=E_0.

For w<=1, rho>=w bounds |Phi(rho)| by C(1+|log w|), uniformly
even when A is large; this has a finite integral. On w>=1 use (16).
There z>=2w>=2, rho is comparable to s+z, and W_z/W<=C/z.
A smooth cutoff at w=1 becomes a cutoff in W; its z derivatives
are bounded by corresponding powers of 1/z on its support.
The amplitude and its first two z derivatives are bounded by
C A_b z^(-1/2-l), l=0,1,2, using (17) with j=0.
Two integrations in exp(iz) therefore give
|E(s,A)|+|E_0|<=C A_b uniformly for s<=1,A>=2.
If delta=sA<=1, split at w=sqrt(delta).
On the lower interval the integrated logarithmic kernels contribute at
most C A_b sqrt(delta)(1+|log delta|). Between sqrt(delta) and 1,
|rho-w|<=C delta and |Phi'|<=C/w give C A_b delta |log delta|.
For w>=1, write Phi(rho)-Phi(w) as exp(iw) times a symbol of size
C delta w^(-1/2); its first two derivatives have the corresponding
symbol bounds. An integration in exp(2iw) gives C A_b delta.
Consequently

    |E(s,A)-E_0|<=C A_b min(1,(sA)^(1/3)).                (19)

Use (12) to subtract E_0 in the v integral. Since
A=1+cosh v<=2exp(v) and |c_j(v)|<=C exp(-v/2), (19) gives

    (1/s)|integral c_j(v)E(s,1+cosh v)dv|
                                  <=C A_b s^(-2/3).

This is integrable at zero and proves all of (10). It also keeps the
current in the local dual trace class: s^(-2/3) belongs to L^p(0,1)
for some p>1, and one-dimensional H^(1/2) embeds in every finite L^q.
Thus the estimates apply to the common finite-energy trace problem,
not an independently prescribed value on each wedge face.

4. Whole-ray cancellation, then the actual finite restriction.

The estimates in part 3 imply ||q_j||_L1(0,infinity)<=C D^(-3/2)B_3.
They also put the local current in L^p for each 1<p<3/2. Apply this
operator to b_A at B and b_B at A, with the precise orientations and
multipliers in the statement. Their B_m norms are uniformly bounded
by (P4), so all four currents have these estimates. The source rays
are at local angle pi, strictly inside their receiving fluid sectors.
At B the panel is the upper global angular face; choosing the local
angle into the fluid reverses global orientation. At A it preserves
orientation. The inward normals and both Q_j formulas are unchanged
by this orthogonal change of coordinates.

Let V_B be the Dirichlet Green field in the exposed B wedge with source
density p(A)exp(iD)f_D(w) on B+w t, and let V_B=0 in the other sector.
There is an exact identity

 V_B-E_A=-S_(B-[0,infinity)t)q_B,0
                     -S_(B+[0,infinity)e_plus)q_B,+.     (P7)

Here is a limit justification that keeps the whole source. Take a smooth
cutoff chi equal to one on [0,1] and zero on [2,infinity), and first
replace f_D(w) by chi(w/L)f_D(w), L>=D. This is a compact source in
the wedge, locally an H^(-1) line source. Green's formula for its
Friedrichs solution, extended by zero, gives its free source plus the
positive boundary-current source. Subtract the corresponding free
potential: the compact line sources cancel, leaving just those boundary
currents. Applying the outgoing free fundamental solution yields (P7)
for the compact source with its complete, still infinite, boundary
currents. To justify the formula at infinity one may first use frequency
1+i epsilon. The global energy solution and exponential kernel then
give the identity without a term at infinity; outgoing continuation
gives the real-frequency identity. Equivalently the outgoing Green
flux at a large circle tends to zero. The fixed-compact-source estimates
of part 3 hold uniformly under this limiting continuation, since the
combined oscillatory speeds remain bounded below and the imaginary
part adds decay.

The cutoff can now be removed without assuming a truncated physical
screen. For b_tail(v)=(1-chi((v-D)/L))b(v), the proof in part 3 uses
only the bounds

 |b_tail^(j)(D+w)|<=C_j B_(N+3)(D+L)^(-3/2)(D+w)^(-j),

for w in its support, and zero below it. They hold because L>=D and
cutoff derivatives occur only on L<=w<=2L. Repeating the very same
estimates therefore makes its transferred currents O((D+L)^(-3/2))
in J_N and in the vertex bound. The compact-source currents converge
in L^1 and in the local trace-dual topology to the full currents.
The free source integrals converge locally, including their integrable
logarithms; their remote tails have size controlled by an integral
of w^(-2). The wedge Green integrals converge locally by the same
separated outgoing kernel estimate or its exact angular representation.
Thus (P7) passes to the full f_D. The cutoff is only a proof of the
limit; no part of the final source or receiving rays is discarded.

The zero extension is locally H^1 because its face trace is zero and
the source is locally an H^(-1) line source. A vertex point mass is
impossible: the distributional equation of an H^1 function is H^(-1),
the displayed line and current terms are H^(-1), and no nonzero
point-supported distribution in dimension two belongs to H^(-1).
In particular a logarithmic point pole has infinite gradient energy.
This verifies the no-point-source assertion in (P7). The identical
argument at A gives its complete two-ray formula with E_B.

Part 2 proved that the opposite actual leg lies in each wedge's zero
sector. Therefore V_A=V_B=0 on ALL three actual edges, with common
node limits, not merely on their respective two faces. From (P7) and
its A counterpart the sum of the two infinite negative layers has
trace -e_cl on the entire T. Restricting the B currents to lengths
D,M_plus and the A currents to D,M_minus produces exactly F_R.
A finite negative layer equals the full negative layer plus the positive
discarded tail. These discarded integrals are precisely the four new
tails defining e_cl^(1). Hence

 e_cl+Tr_T F_R=e_cl^(1).                                (P8)

Every restricted current defines V_R' by the local L^p observation in
part 3, so F_R is an outgoing homogeneous Helmholtz solution on the
actual screen complement. Uniqueness from part 1 and (P8) yield
D_T[-e_cl]=F_R+D_T[-e_cl^(1)]. Adding D_T[-H] and using (P1) proves
the general bilinear inverse identity for every H in V_R. Taking
H=h_minus+h_plus+e_far and using (P6) gives the asserted identity
for M_R=s_T[p]-v_*. It has exactly the same entire finite-screen inverse
on its right. It does not replace that inverse by one more reflection.

5. All new tails, the common lift, and the central correction.

We prove a tail estimate in a form that applies to both the old leg
tails and the four new ones. Suppose a continuation density is
exp(is)c(s), s>=S>=1, with
|c^(j)(s)|<=C_j A0 s^(-3/2-j). Write w=s-S and its position as
Q+w z, where z is its outgoing unit ray direction. The phase is
w+|Q+w z-x|. Its w derivative is nondecreasing. For the four NEW
tails, lower bounds on the three actual target edges in the order
panel,lower,upper are

 (Q,z)=(A,-t):                  (2,1-a,1),
 (Q,z)=(B,t):                   (2,1,1-b0),
 (Q,z)=(E_plus,e_plus):         (1,1,2),
 (Q,z)=(E_minus,e_minus):       (1,2,1),                  (P9)

where a=(eta+h)/sqrt(2)<1 and b0=(eta-h)/sqrt(2)<1.
The four OLD leg tails use the last two rows and

 (Q,z)=(A,-e_minus):            (1-a,2,1-a),
 (Q,z)=(B,-e_plus):             (1-b0,1-b0,2).            (P10)

These inequalities include every nonadjacent pair. To verify them, at
w=0 use 1+z.(Q-x)/|Q-x| and the scalar products
t.e_minus=-a, t.e_plus=b0, e_minus.e_plus=0. For example at Q=A,
z=-e_minus, x=B+s e_plus, the numerator z.(Q-x)=-aD
and |Q-x|=|Dt+s e_plus|>=D, proving the bound 1-a.
At Q=A,z=-t,x=A+s e_minus it is -as and the bound is again 1-a.
On the panel opposite its continuation it is exactly 2; for cross
legs with an endpoint beyond the finite leg all remaining signed
components are nonnegative, giving 1. The upper-node cases use b0.
Convexity of distance along w extends every initial bound to all w>=0.
At a touching endpoint the row is interpreted by its edge limit.
The common positive lower bound is uniform in I_theta.

Let v measure distance along a target edge from a neighboring endpoint
or the nearest vertex to Q. For nonadjacent pairs, the Euclidean
distance |Q-x| is bounded below by a fixed positive multiple of
that distance plus the initial separation. These comparisons follow
from the fixed nonzero angles and the positive scalar-product formulas
just used. For |Q-x|>=1, write
Phi(rho)=exp(i rho)H(rho), |H^(j)(rho)|<=C_j rho^(-1/2-j).
One integration by parts in the full phase gives

 |tail(x)|+|partial_edge tail(x)|
                 <=C A0 S^(-3/2)(1+v)^(-1/2).           (P11)

For completeness the boundary amplitude is bounded by
A0 S^(-3/2)|Q-x|^(-1/2). In the integrated derivative, c' is bounded
by A0(S+w)^(-5/2), H' gains (|Q-x|+w)^(-1), and differentiating the
inverse phase speed gains the same factor because the distance Hessian
is bounded by C/(|Q-x|+w). Each integral is bounded by the boundary
order. A target tangential derivative first introduces a bounded
phase factor and an H' term; their w derivatives have these same
bounds. This proves (P11) with the tangential derivative included.
The distance comparisons hold because no source ray points into an
actual target edge; (P9)--(P10) give a positive angular margin.

When 0<v<1 at a touching start, split w at 1. On the local interval
rho is comparable to w+v. The logarithmic bound
|Phi(rho)|<=C(1+|log rho|) and |Phi'(rho)|<=C/rho give

 |tail(x)|<=C A0 S^(-3/2),
 |partial_edge tail(x)|<=C A0 S^(-3/2)(1+|log v|).        (P12)

The part w>=1 has the preceding phase estimate. The square of
1+|log v| is integrable at zero. Integrating (P11) over the actual
edge lengths, all at most CR, contributes at most log(2+R).
Consequently each tail has H^1(T) norm at most
C A0 S^(-3/2)sqrt(log(2+R)). The potential is continuous at a node:
the same integrable logarithmic kernel gives its value from each
incident edge. Thus this is the common H^1 space, not a direct sum
with independent node values.

For the new tails A0=C D^(-3/2) and S=D,M_plus,D,M_minus, by part 3.
Since M_e is comparable to R, summing their bounds gives exactly

 ||e_cl^(1)||_H1(T)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)).

For the old leg tails A0=C and S=M_e, giving the claimed bound for
e_far. The same argument for the two old panel tails gives
||e_cl||_H1(T)<=C D^(-3/2)sqrt(log(2+R)); it also verifies the trace
regularity used before (P8).

Here is the uniform common lift. Extend the graph f past its endpoints
with the terminal slopes. Reflect each trace across an endpoint for
unit arclength and multiply by a fixed smooth cutoff there. The endpoint
trace inequality on a unit interval bounds this extension in H^1
uniformly. Reparametrize by x2; the arclength Jacobian is between 1
and sqrt(2). The shear (x1,x2)->(x1-f(x2),x2) and its inverse have
uniform Lipschitz constants. For the extended flat trace g, the Fourier
multiplier exp(-|x1|sqrt(1+xi^2)) supplies an H^1(R^2) lift with
squared norm C integral sqrt(1+xi^2)|g_hat(xi)|^2 dxi. This is bounded
by C||g||_H1(R)^2. Undoing the shear proves
||f||_V_R<=C||f||_H1(T). This construction treats the common node
values as part of the single trace and adds no boundary controls.

The total L^1 size of the four finite currents in F_R is O(D^(-3/2)).
Each of their finite source points is at distance comparable to R
from any fixed central ball. The separated Hankel kernel and every
preselected finite number of physical target derivatives are O(R^(-1/2)).
Therefore

 ||F_R||_C^N(B_b)<=C_(b,N)R^(-1/2)D^(-3/2)=O(R^(-5/4)). (P13)

This uses only the actual finite sources. Some infinite supporting
lines may approach the central region; no R-distance bound was imposed
on their full continuations.

6. Primary coefficient, translations and all modes.

Each primary defect has bounded L^1 norm by part 2, so their finite
central potentials, with any fixed target derivatives, are O(R^(-1/2)).
For the panel line current use y=P+tau n+s t, |s|<=ell. Uniformly
on a fixed target ball and with every prescribed finite target derivative,

 y1+|y-x|=R+2eta tau-u.x+eta^2 s^2/(2r)+O(R^(-1/2)).

This follows by Taylor expanding the distance around r u; the linear
s terms cancel since u.t=h and e1.t=-h, and u.n=e1.n=eta.
The quadratic transverse term has coefficient eta^2. In
-S j0=2i eta integral Phi(x,y)p(y)ds insert
H_0^(1)(rho)=sqrt(2/(pi rho))exp(i[rho-pi/4])(1+O(rho^(-1))).
The change v=eta s/sqrt(r) has endpoints -1/4,1/4 and yields
precisely -m exp(i[R+2eta tau])exp(-iu.x). The remainders integrate
to O(R^(-1/2)). On either leg the phase derivative is
e1.e_e+(y-x).e_e/|y-x|. At its initial point the lower value is
(1+cos(theta)-sin(theta))/sqrt(2)+O(R^(-1/2))>c>0;
the upper value is positive as well. It increases along the leg.
One integration by parts bounds each whole finite leg integral and
its fixed target derivatives by O(R^(-1/2)). Thus

 ||v_*-g_R||_C^N(B_b)=O(R^(-1/2)).                       (P14)

The coefficient m is unchanged by (P13); the different two-arm
coefficient (1+m)/2 has no role in this geometry.

Translation by tau n preserves all lengths and kernels. The incoming
unit plane multiplies by exp(i eta tau). Uniqueness of the actual
Dirichlet problem, and directly the canonical source formulas, give
for every constructed or actual error field f in use here

 f_tau(x)=exp(i eta tau)f_0(x-tau n),
 partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (P15)

This applies to F_R, v_*, g_R, M_R and the full equality defining
s_T[p]-g_R. The material pullback of each trace or density is merely
multiplied by exp(i eta tau), so its derivative is i eta times itself.
After pullback the entire finite inverse is fixed. No arbitrary shape
derivative or omitted inverse variation is needed for this rigid motion.

To pass to all signed modes, let f solve Helmholtz in a fixed real ball
B_b and put q=|j|. The defining Bessel power series gives

 psi_j(r,theta)=r^q exp(ij theta)(1+epsilon_q(r)),
 |epsilon_q(r)|<=exp(b^2/[4(q+1)])-1<=1/2

for all sufficiently large q. Angular orthogonality and integration on
b/2<r<b then give

 |c_j|<=C_b sqrt(q+1)b^(-q-1)||f||_L2(B_b).              (P16)

Each remaining finite order has strictly positive radial L^2 integral
and satisfies its own fixed coefficient bound. Summing (P16) shows
||f||_X_a<=C_(a,b)||f||_L2(B_b) for every a<b, with both signs and
all modes included. In independent complex coordinates the same power
series has leading factor (z1+i z2)^q or (z1-i z2)^q and radial factor
z1^2+z2^2. Consequently

 |psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^q for |z|<=K.

Taking b>sqrt(2)K makes the full series absolutely and uniformly
convergent on that complex ball, so it is the required holomorphic
extension and has the analogous norm bound. For one real derivative,
multiply (Delta+1)f=0 by chi^2 conjugate(f), integrate and absorb the
cross term by Cauchy--Schwarz. This gives
||grad f||_L2(B_b)<=C||f||_L2(B_(b+1)). Apply (P16) to its derivatives.
Choose a fixed larger b>max(a,sqrt(2)K)+T0+2 in (P13)--(P15).
This proves both claimed C^1(X_a) and C^1(Z_K) bounds for F_R and
v_*-g_R, without a finite-order Fourier truncation.

Under y=kO^T x, Delta_x+k^2=k^2(Delta_y+1), and arclength in y
is k times physical arclength. Thus the physical density is k times
the normalized density; the layer potential itself has no extra
factor. The input becomes exactly exp(ikd.x). Spatial derivatives
introduce fixed factors of k and rotation entries. A physical shift
sigma On is tau=k sigma, yielding the physical derivative in the
statement. Physical modes (2/k)^q q!J_q(k|x|)exp(ij arg x) correspond
to normalized modes with weights ka and unit-modulus rotation factors.
Fixed physical complex balls become fixed normalized complex balls.
All quantitative conclusions therefore retain their stated R powers.

7. Scope checks at the first unpaid consumers.

The theorem estimates the new residual trace, not its whole inverse
response. If one later proves a supported-common-trace-to-central
bound O(R) for THIS three-edge family, the already proved lift would
make the response to e_far+e_cl^(1) O(R^(-1/2)sqrt(log(2+R))).
No such hypothesis is used in this proof. In particular a bound for
a different fixed-shape two-arm family is not a predecessor here.

The actual tip trace is a distinct consumer. Its nonvanishing unweighted
mass can be seen directly, without extending a cylindrical approximation
across a transition. On the upper leg x=B+s e_plus, in the lower-tip
coordinates of the statement,

 X=M_minus+aD, Y=-(s+b0D),
 rho=sqrt(X^2+Y^2), gamma=arctan((s+b0D)/(M_minus+aD)),
 omega=2pi-gamma.

For s=Rv, L_plus/4<=v<=L_plus/2, both Fresnel arguments are negative
and bounded away from zero by c sqrt(R). In this sector U_Lminus=0.
The two exact Fresnel tails give uniformly

 h_minus(B+s e_plus)=p(E_minus)exp(i rho)rho^(-1/2)D_H(gamma)
                         +O(R^(-3/2)),
 D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)].

The bracket is positive for 0<gamma<pi/2. Hence its squared L^2 mass
on that actual O(R) window tends to

 integral_(L_plus/4)^(L_plus/2)
 |D_H(arctan(v/L_minus))|^2/sqrt(L_minus^2+v^2)dv>0.

The own-tip h_plus is zero there. This calculation does not preclude
smallness of an oscillatory full inverse pairing, but prevents replacing
that issue by a claim of vanishing full unweighted tip trace. The tip
field has other geometric sectors; part 3 was not applied to a fictitious
global outgoing-symbol replacement of that field.

The outgoing phase restriction is essential even in the exact slit
kernel. Replacing exp(iw)b(D+w) by exp(-iw)(D+w)^(-3/2) in the slit
part removes its w oscillation and gives

 exp(is)/(2pi sqrt(s)) integral_0^infinity
               sqrt(w)(D+w)^(-3/2)/(s+w)dw.

On D<=s<=2D, restricting the positive integral to D<=w<=2D gives
modulus at least cD^(-3/2), hence L^1 mass at least cD^(-1/2).
This is incompatible with a phase-independent D^(-3/2) estimate.
It is not a counterexample to the actual outgoing transfer proved here.
Finally the Nth transfer bound loses three derivatives of its source
symbol. It supplies one finite correction, with every new tail retained;
it supplies no Neumann contraction on one arbitrary trace space.

The complete unit is therefore the finite correction and the exact
remaining whole inverse identity in the statement. The full inverse,
the actual two-tip paired response, and the later physical smooth-obstacle
construction remain unpaid.

## intuition
The exact opposite-face transfer preserves the outgoing symbol class with an extra D^(-3/2) factor; retain both full receiving rays until their zero extensions cancel the actual source, then expose all four tails of the finite correction in the complete inverse identity.
