# Joint weight and angular limit of the actual illuminated pressure

Status: complete author candidate; NOT submitted or verified. TASK.md grants
no native submission turn. This is a limitation of a proposed uniform
geometric-optics transfer, not a proof or refutation of S_W.

## Statement

Fix k>0, d in the unit circle S^1 in R^2, and a bounded strictly convex open
set B whose complete boundary is C-infinity and has positive curvature.
For each L>0 let U_L=exp(ik d.x)+s_L be the actual total field in
G_L=R^2\closure(L B): (Delta+k^2)U_L=0 in G_L, U_L=0 on the complete
boundary of L B, and s_L satisfies the two-dimensional Sommerfeld outgoing
radiation condition. Thus every obstacle has incident coefficient one.
Let nu_L point from L B into its exterior, q_L=partial_nu_L U_L, and
Q_L=(Re q_L, Im q_L)^T. For tau>=0 and a in S^1 put

P_L(tau,a)=integral_boundary(L B) exp(2 tau a.x)(a.nu_L)Q_L Q_L^T ds.

For a real symmetric 2 by 2 matrix M write
tr M=M_11+M_22 and chi(M)=M_11-M_22+2i M_12. Let e be the rotation of d
through +pi/2. Put K=kL. For a real parameter zeta define

a_L(zeta)=(-d+zeta K^(-1/2)e)/sqrt(1+zeta^2/K).

Let x_L(zeta) be the unique point on boundary(B) with outward normal
a_L(zeta), h_L(zeta)=a_L(zeta).x_L(zeta), and
p_L(zeta)=d.x_L(zeta). Let rho_f>0 be the radius of curvature of boundary(B)
at the point with outward normal -d.

For t>0 define tau=tk, so that the rescaled weight sigma=L tau equals tK.
Set T_L=tr P_L(tk,a_L(zeta)) and C_L=chi(P_L(tk,a_L(zeta))). Then, as L tends
to infinity,

T_L = 4 k^2 L exp(2tK h_L) sqrt(pi rho_f/(tK)) (1+o(1)),                 (1)

C_L/T_L = -exp(2iK p_L) sqrt(t/(t-i))
                    exp(-rho_f zeta^2/(t-i)) + o(1).                   (2)

The square root is the branch with positive real part. Both errors are
uniform when t ranges in an arbitrary compact subinterval of (0,infinity)
and zeta in an arbitrary compact real interval. In particular T_L>0 for
large L, and, with

R(t,zeta)=(t^2/(t^2+1))^(1/4)
                     exp(-rho_f zeta^2 t/(t^2+1)),

lambda_min(P_L)/T_L -> (1-R(t,zeta))/2,
lambda_max(P_L)/T_L -> (1+R(t,zeta))/2.                                 (3)

At zeta=0 the limiting anisotropy |C_L|/T_L is strictly positive for every
t>0 and tends to one as t tends to infinity. The assertion in the last
clause is a sequential limit after (1)-(3); no estimate uniform for
unbounded t is asserted. Consequently the compact-rescaled-weight scalar
phase average cannot be extended to a relative scalar approximation
uniformly over all positive weights and spatial directions, even for one
fixed reference obstacle and its actual sources.

## Physical source input and source identification

On the fixed body B let q_B(K,d,X) be the actual total-field outward normal
derivative for incident exp(iK d.X). Define

V(K,X)=K^(-1) exp(-iK d.X) q_B(K,d,X).

The only high-frequency input needed here is:

(i) V is uniformly bounded on the complete fixed boundary for K>=1;
(ii) on any compact illuminated subarc d.nu<0,
     V(K,X)=2i d.nu(X)+O(K^(-1)) uniformly in X.

These are statements about the physical normal derivative, not an arbitrarily
chosen integral-equation density. They are the same source estimates audited
in the accepted proof of fact 0535d8ff0f63926f, but that fact's statement is
not being silently enlarged to include this new joint limit. An eventual
native submission must explicitly cite the external sources for (i)-(ii).

Source [DGS07]: V. Dominguez, I. G. Graham, V. P. Smyshlyaev, "A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering", Numerische Mathematik 106 (2007), 471-510,
doi:10.1007/s00211-007-0071-4. Definition (1.1), p.472, is
q_B=K V exp(iK d.X), with the outward material normal and coefficient-one
plane incidence. Theorem 5.4, p.498, gives (i) at derivative order zero.
The complete portion of (5.13)-(5.14), p.497, used for (ii) is: on any fixed
illuminated compact, V=sum_(j=0)^N K^(-j)d_j+r_N, with d_0=2i d.nu and
|partial_s^n r_N|<=c_(N,n)(1+K)^(-N-1) for each fixed N,n. Taking N=n=0
gives (ii). The proof of Corollary 5.3, pp.496-498, and the source definition
have been read from the saved full text.

Source [ER09]: F. Ecevit, F. Reitich, "Analysis of multiple scattering
iterations for high-frequency scattering problems. I: The two-dimensional
case", Numerische Mathematik 114 (2009), 271-354,
doi:10.1007/s00211-009-0249-z. Theorem 2.1 and Corollary 2.1, pp.280-282,
provide the corresponding full-current expansion. The physical PDE source
and combined-field equation on pp.277-278 show that the expansion is not
conditioned on invertibility of a resonant single-layer equation. Thus no
interior nonresonance restriction is introduced here. These passages were
read in the prior source audit and the theorem/corollary were re-read in
this round. No claim about a lower shadow estimate is imported from them.

## Proof

Scaling the actual exterior problem and using uniqueness gives the exact
identity

q_L(LX)=k exp(iK d.X)V(K,X),       ds_(boundary(LB))=L ds_(boundary B).

The algebraic identities tr(QQ^T)=|q|^2 and chi(QQ^T)=q^2 yield

T_L/(k^2 L)=integral_boundary B exp(2tK a_L.X)(a_L.nu)|V|^2 ds,

C_L/(k^2 L)=integral_boundary B exp(2tK a_L.X+2iK d.X)
                                      (a_L.nu)V^2 ds.                  (4)

In particular the square moment retains the actual incident phase.

Parametrize boundary(B) by signed arclength s about x_L, with unit tangent
T_L^geom chosen to be the rotation of a_L by +pi/2. Write this curve as
X_L(s), so X_L(0)=x_L. Smoothness and positive curvature give the uniform
Taylor expansions

a_L.X_L(s)=h_L-s^2/(2rho_L)+O(s^3),
d.X_L(s)=p_L+(d.T_L^geom)s-(d.a_L)s^2/(2rho_L)+O(s^3),                  (5)

where rho_L is the radius at x_L and rho_L->rho_f uniformly for bounded
zeta. From the displayed definition of a_L and the tangent orientation,

d.a_L=-1/sqrt(1+zeta^2/K),
d.T_L^geom=-zeta/(sqrt(K)sqrt(1+zeta^2/K)).                             (6)

All support points under consideration lie in one fixed illuminated compact
for large K. Thus (ii) applies in a common neighborhood. For every fixed
real r, after setting s=r/sqrt(K),

(a_L.nu(X_L(s)))|V(K,X_L(s))|^2 -> 4,
(a_L.nu(X_L(s)))V(K,X_L(s))^2 -> -4.                                  (7)

Positive curvature also gives constants c,s_0>0 such that
h_L-a_L.X_L(s)>=c s^2 for |s|<=s_0, uniformly in bounded zeta.
Outside this arclength neighborhood the support deficit has a uniform
positive minimum. The global source bound (i) therefore makes the part of
either integral (4) outside that neighborhood, after division by
exp(2tK h_L)/sqrt(K), tend to zero exponentially. On the neighborhood,
the same normalized integrands are bounded by C exp(-c' r^2), uniformly
for t in a compact positive interval. This is an integrable majorant.

Substituting (5)-(7) in (4), dominated convergence gives

T_L/(k^2 L exp(2tK h_L)/sqrt(K))
                 ->4 integral_R exp(-t r^2/rho_f)dr
                  =4 sqrt(pi rho_f/t),                               (8)

C_L/(k^2 L exp(2tK h_L+2iK p_L)/sqrt(K))
                 ->-4 integral_R exp(-(t-i)r^2/rho_f-2i zeta r)dr
                  =-4 sqrt(pi rho_f/(t-i))
                              exp(-rho_f zeta^2/(t-i)).                (9)

For completeness, the Gaussian identity used in (9) follows by defining
I_A(B)=integral_R exp(-A r^2+B r)dr for Re A>0. Integration by parts yields
I_A'(B)=B I_A(B)/(2A). The value at B=0 is sqrt(pi/A), first by the real
Gaussian integral and then holomorphic continuation within Re A>0.
Solving the scalar differential identity gives
I_A(B)=sqrt(pi/A)exp(B^2/(4A)); put A=(t-i)/rho_f and B=-2i zeta.

The bounds above are uniform on the stated compact parameter sets. Taylor
remainders tend to zero there uniformly on every bounded r interval, while
the common Gaussian majorant makes the remaining r tails uniformly small.
Thus (8)-(9), including their uniformity, prove (1)-(2).

Every real symmetric 2 by 2 matrix has eigenvalues
(tr M +/- |chi(M)|)/2, as follows by expanding its characteristic polynomial.
Taking the modulus of (2) proves (3). Finally R(t,0)>0 for every t>0 and
R(t,0)->1 as t->infinity. A scalar matrix with the same trace has zero chi,
and its distance from P_L in operator norm is |C_L|/2. Hence that relative
distance does not tend to zero in this joint regime. This proves the stated
limitation without making any comparison between two obstacles.

## Scope relevant to S_W

The limiting smaller eigenvalue in (3) is positive for every fixed t>0 and
finite zeta. Thus this calculation does not itself produce a separator.
For nested bodies an exponential support advantage can dominate this
nonzero phase anisotropy. The result identifies a failed transfer step,
not a sign obstruction for all actual nested pairs.

The angular scale is material: at sigma=tK the non-scalar pressure survives
in a cone of width K^(-1/2) about -d. A check at spatial directions fixed
away from that cone would miss it. All directions in (1)-(3), and the phase
of the square moment in (2), have therefore been retained explicitly.
