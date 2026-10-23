# Actual finite shape jets at depth, with a sharp modal summability criterion

execution_backend: PHAROS. Worker closuredeep, bounded continuation R4.
Status: AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.
This is a partial answer to TASK.md, not a common moving-field theorem.
All new steps below and in P.md belong to one author proposition.

## Fixed actual objects

Fix k>0 and a unit vector d before geometry, and choose an orthonormal
frame with e3=d. The incident field is p(x)=exp(ik x3), with coefficient
one. Write

 C_b={x:(sqrt(x1^2+x2^2)-32/k)^2+x3^2<b^2},
 B=C_(8/k),  G_b=R^3\closure(C_b),  b_*=237/(50k),
 b_h=19/(4k),  r_h=1/(400k).

The actual sound-soft total field is U_B=p+s_B. The normal points from
material into fluid, q_B=partial_nu U_B, and FF4 means
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2).
Native b0d83d237e1e7fff gives its actual continuation W_0 on G_(b_*).

Fix the ACTUAL real finite trigonometric polynomial f selected in
ac6edaca56e3ddfa, S5/proof section 4, without replacing or reselecting it.
Use the complete reference parametrization

 Y(r,theta,phi)=((32/k+r cos(theta))cos(phi),
                (32/k+r cos(theta))sin(phi),r sin(theta)).

For sufficiently small real a let B_a be the actual complete normal
graph with boundary Y(8/k+a f(theta,phi),theta,phi). Its complete exterior
G_(B_a)=R^3\closure(B_a) and its field U_(B_a) use the same original p.
All statements concern this
actual graph family. Let M be the largest absolute azimuthal index m
with a nonzero coefficient in f=sum f_m(theta)exp(im phi). It is finite
and at least one, since this actual nonzero f is odd under phi->phi+pi.
The poloidal Fourier coefficients of f are also finite.

Define normalized Eulerian shape coefficients on the original exterior by

 u_n(x)=(1/n!)partial_a^n U_(B_a)(x)|_(a=0), n>=0.

For each fixed exterior point the derivative is taken where that point
remains exterior for sufficiently small a; u_0=U_B. Coefficients n>=1
are outgoing. Put g_n=u_n|_(partial B), and g_0=0. Smooth traces and all
finite derivatives are meant; their construction is part of P.

Set

 L=log(7/4), T=log(400/237), sigma=(T+L)/2,
 d_0=2 sqrt(L^2+1/16),
 M_m=49[1+(1+4m^2)/1296], Lambda=28 d_0/9.

For a 2pi-periodic function h(theta) holomorphic on |Im theta|<L,
write ||h||_sigma=sup_(|Im theta|<=sigma, Re theta mod 2pi)|h(theta)|.
Decompose g_n=sum_(|m|<=nM) g_(n,m)(theta)exp(im phi), and define

 H_n(sigma)=sum_(|m|<=nM)||g_(n,m)||_sigma, n>=1.       (D1)

Finally K_h is the complete closed shell with dimensionless minor radius
between 1899/400 and 3201/400. It contains every point at distance <=r_h
from the complete housing boundary partial C_(b_h).

## Author proposition: coefficientwise continuation and its exact limit

1. Every finite normalized coefficient u_n exists and has exactly the
   actual boundary recurrence

 g_n(theta,phi)=-sum_(j=1)^n f(theta,phi)^j/j!
                 [partial_r^j u_(n-j)(Y(r,theta,phi))]_(r=8/k).  (S1)

   Here partial_r is the physical radial derivative along the fixed
   reference normal. In particular g_1=-f q_B, and
   g_2=-f partial_nu u_1-(f^2/2)partial_nu^2 U_B.
   The full nonzero boundary data are retained.

2. For every n, u_n has only azimuthal modes |m|<=nM. It has a unique
   single-valued real-analytic continuation W_n to all G_(b_*), equal
   to that actual coefficient on the entire original exterior.
   For every m the scalar-gauged meridional function has a holomorphic
   extension on every product

 D_c x (-D_c), D_c={alpha:|Re alpha|<L,
                              |Im alpha-theta_c|<1/4}.

   These extensions agree on overlaps and under the simultaneous
   poloidal deck translation. In particular each g_(n,m) is holomorphic
   on the SAME full strip |Im theta|<L; every H_n(sigma) is finite.
   The compact housing shell has one positive Cartesian complex
   neighborhood on which each finite W_n is holomorphic. The domain
   can be chosen independently of n, but no uniform-in-n norm is asserted.

3. There are constants C_j<infinity and nonnegative integers p_j, depending
   on k, the fixed torus and the displayed strict strip margins, but not
   on n or m, such that, for n>=1,

 ||W_n||_(C^j(K_h))
       <= C_j (1+nM)^(p_j) exp(Lambda nM) H_n(sigma).  (S2)

   The same assertion holds on the larger fixed real shell from minor
   radius b_* through a small exterior neighborhood of partial B.
   An individual outgoing mode with Dirichlet trace
   g_m(theta)exp(im phi), analytic on the sigma strip, obeys the bound
   C_j(1+|m|)^(p_j)exp(Lambda|m|)||g_m||_sigma.
   This estimates the genuine exterior Poisson solution and its deep
   continuation. It is not an estimate for a freely selected physical load.

   The mechanism is sharper than the earlier reflected-kernel global
   product bound. Along the actual radial reflection path, after a
   collinear change of variables, every nested integral has
   0<=u<=x<=v<=y. Both variables are ordered. The n-th iterate is
   bounded by M_m^n x^n y^n/(n!)^2. The resulting kernel bound is
   exponential in sqrt(M_m), hence in |m|. This statement is made on
   the aligned path and its jointly parametrized neighborhood, not as
   a new sharp bound on four arbitrarily independent complex variables.

4. Define the still-unknown actual trace growth

 R_trace=limsup_(n->infinity) H_n(sigma)^(1/n).          (S3)

   If R_trace<infinity, then there is a common a_*>0 for which

 W_a=sum_(n=0)^infinity a^n W_n                         (S4)

   converges on the whole fixed deep layer and on exterior compact sets,
   defines one Helmholtz continuation on all G_(b_*), equals U_(B_a)
   on its ENTIRE actual original exterior, and has uniformly finite
   every fixed mixed spatial/parameter derivative on a complete fixed
   neighborhood of partial C_(b_h), for |a|<=a_*.

   More explicitly, choose A>R_trace, then H_n<=C_A A^n after increasing
   C_A. One may take any positive

 a_* < min(a_geom, a_ext, exp(-Lambda M)/A)/2,          (S5)

   where a_geom is a graph-diffeomorphism and C_(b_*) containment radius,
   and a_ext is a complex-parameter inverse radius of the actual fixed
   outgoing problem, both constructed in P. For each fixed j and l,
   the remaining bound is a finite geometric-series moment
   sum n^(p_j+l) (a_* A exp(Lambda M))^n, with the finite low terms
   treated separately. The two radii in (S5) are independent of n.

## What this does and does not settle

The unconditioned conclusion is continuation of EVERY FINITE ACTUAL
SHAPE JET, with a sharp one-time modal continuation bound and a nonzero
Dirichlet lifting. It includes a genuine first-variation continuation
-E_B(f q_B), on the full deep domain. It is stronger than a shallow
collar statement but is not the requested common nonlinear family.
In particular H_1(sigma)<=Q_sigma F_sigma, where
Q_sigma=||q_B||_sigma and F_sigma=sum_m||f_m||_sigma are finite
constants of the actual fixed field and actual fixed polynomial.

R_trace<infinity on the fixed sigma>T strip has NOT been proved for
the actual f. Neither finiteness of each H_n, a common shallow CDN
collar, nor the modal support |m|<=nM supplies it. Section 10 of P gives
an exact Helmholtz countertest to that invalid general implication.
No singularity of the actual U_(B_a), no divergence of its actual
Taylor series, and no no-continuation theorem is claimed.

This result supplies no physical source renewal, phase/Gram/passive law,
route or cavity accessibility, price, repeated H, or exact CB pair.
The original fixed k,d, coefficient-one plane and complete FF4 remain
unchanged. It does not address R47's fixed-B continuation through K0/G_D.

Accepted predecessors: b0d83d237e1e7fff (fixed actual W_0 and geometry),
ac6edaca56e3ddfa (the actual f and graph family),
9c6765dbbdd8695f (the complete fixed inverse and physical shape calculus).
Essential external inputs, stated and checked in P: CAR72, Carleton's
scalar Lemma 2.2; SAV10, Savina's LOCAL Theorem 3.1. Their sources remain
literature, not new accepted facts. No N56 or helper advice is a predecessor.
