# M / R003 / logarithmic mean defect and actual-sheet tails

RH_MODE=RETHLAS_ONLY. New author theorem on the SAME actual normalized N2 component. The original full uniqueness problem remains UNRESOLVED. This is a conditional necessary restriction, not an exclusion of N2.

## Statement and hypotheses

Assume the original strictly nested equal-data configuration with its preselected k,d, coefficient-one plane, actual q and both phases. Use M004's actual connected S and canonical R, and specifically M_ANGULAR_ARRIVALS_001's disk-cover angular probability mu based at a physical outer-wall point s0. Set
  Z=z-a0, W=w-conj(a0), c=2 log rho, A=R-c,
  a=A(s0)>0, x=Re A_b, y=Im A_b,
where 0<rho<dist(a0,Gamma). Thus x>=delta>0, a is real, and the subscript b denotes the finite actual angular arrival. Define the actual integer
  N=(R_b-Log(Z_b W_b))/(2 pi i),
with Arg in (-pi,pi]. Let
  D=a-integral x dmu.
Then x is integrable, D>=0, and
  D=lim_{t->infinity} integral t y^2/(t^2+y^2) dmu
   =2 pi lim_{L->infinity} integral L N^2/(L^2+N^2) dmu.       (D1)
In particular
  limsup_{s->infinity} s mu{|N|>s} >= D/pi^2.                (D2)
No first absolute moment of N is assumed.

Let h be the bounded exterior harmonic extension of log|z-a0| from Gamma, including its finite value at infinity, and put
  g(z)=log|z-a0|-h(z).
Then g is positive in G, zero on Gamma, and
  D=2g(z0)-integral [g(z_b)+g(conj(w_b))] dmu.               (D3)
Thus if mu is carried entirely by source corners,
  D=2g(z0)>0.                                             (D4)

Under that additional corner-only condition, let
  B=max_{Gamma x Gamma*} max(|V_e|,|V#_e|), C_H=1+4B.
The ACTUAL source equations imply
  limsup_{epsilon down to 0}
    mu{max(|H|,|H#|)<epsilon}/epsilon
       >= 2g(z0)/(pi^2 C_H)>0.                            (D5)
Moreover, using M_CORNER_ORIENTATION_005's exact scoped proposition, the compact set
  Sigma={(b,c) in Gamma x Gamma*:
          H=H#=0 and F_z F_w=0}
is nonempty. For every neighborhood O of Sigma in the source torus, the base of mu-almost every corner arrival with sufficiently large |N| belongs to O. Here F is the one fixed multiplicity-reducing derivative from M_MIXED_COLLAR_004. This is a concentration statement about the actual sheet tails, not a claim of positive mu-mass on Sigma.

Consequently the same actual angular measure obeys the following exhaustive alternative:
(i) it has positive mass on mixed faces, whose almost-everywhere actual collars carry the complete mixed source equations; or
(ii) all its mass is on corners, and the actual sheet/source degeneracy restrictions (D2), (D4), (D5) and Sigma concentration hold.
Neither alternative is currently excluded.

## Dependencies and measure boundary

The angular theorem supplies the disk cover, finite almost-everywhere limits and the actual source equations. Bounded harmonic means are taken directly on that cover. A's exhaustion measure is NOT identified with this measure. The only planar potential input is the bounded continuous Dirichlet extension in the inverted smooth Jordan exterior, proved by the Perron/barrier argument in A/BOUNDARY_MEASURE_001. M_MIXED_COLLAR_004 and M_CORNER_ORIENTATION_005 are used only for the final geometric concentration statement. The rest of (D1)--(D5) does not depend on corner regularity.

The one-sided source traces V_e,V#_e are the complete R002 source integrals, including the original plane and both regular remainders. H,H# are the entire actual source transforms. No source term is removed, q is never varied, and no independent illumination is introduced.

## 1. Bounded resolvents pay the exact limit

Pull A back to the disk. It has Re A>=delta. For t>0 the function A/(t+A) is bounded by one, since |t+A|^2-|A|^2=t^2+2t Re A>0. Its real and imaginary parts have the disk mean at zero. Dominated convergence at the established finite angular limits gives
  integral t A_b/(t+A_b) dmu = t a/(t+a).                (1.1)
This uses a bounded function for each fixed t, not an unproved source uniform-integrability limit.

The positive harmonic function Re A has circle means a. Fatou gives integral x dmu<=a. In particular x is integrable. Taking real parts in (1.1),
  t a/(t+a)
   = integral t x(t+x)/((t+x)^2+y^2) dmu
     +integral t y^2/((t+x)^2+y^2) dmu.                 (1.2)
The first integrand is between zero and x and tends to x. Dominated convergence therefore proves that the second integral tends to D.

To replace t+x by t in the second denominator, observe pointwise that
  0 <= t y^2/(t^2+y^2)-t y^2/((t+x)^2+y^2)
     <= t x/(2t+x) <= x/2.                             (1.3)
Indeed max_{v>=0} v/[(t^2+v)((t+x)^2+v)]=1/(2t+x)^2; insert v=y^2. The difference tends to zero for every finite x,y. The integrable majorant x/2 pays dominated convergence. This proves the first equality in (D1).

For f_t(v)=t v^2/(t^2+v^2), its derivative
  f_t'(v)=2t^3 v/(t^2+v^2)^2
has an absolute bound independent of t,v (the bound 1 suffices). Since y=2pi N+Arg P and |Arg P|<=pi, the difference f_t(y)-f_t(2pi N) is bounded by pi and tends pointwise to zero as t grows. Dominated convergence and t=2pi L prove the second equality of (D1).

## 2. The quantitative tail implication

Write X=|N|. For every L>0, the bounded nonnegative function f_L(X)=L X^2/(L^2+X^2) satisfies the layer-cake identity
  integral f_L(X) dmu
   = integral_0^infinity [2L^3 s/(L^2+s^2)^2] mu{X>s} ds. (2.1)
This follows by integrating f_L'(s) from 0 to X and Tonelli.

Let b=limsup_{s->infinity} s mu{X>s}. If b is infinite, (D2) is immediate. If finite, for every epsilon>0 there is s1 with mu{X>s}<=(b+epsilon)/s for s>s1. The contribution from [0,s1] in (2.1) is at most s1^2/L and tends to zero. The remaining contribution is bounded by
  (b+epsilon) integral_0^infinity 2L^3/(L^2+s^2)^2 ds
   =(b+epsilon) pi/2.
Together with (D1), D/(2pi)<=pi b/2, proving (D2). Thus D>0 is incompatible with an o(1/s) sheet tail, and in particular with an integrable |N|. No converse or exact pointwise tail asymptotic is claimed.

## 3. Positive geometric defect when all arrivals are corners

Invert at a0. The boundary function log|z-a0| is continuous and bounded on Gamma. Its continuous Dirichlet extension on the bounded inverted Jordan domain supplies a bounded harmonic h on the compactified exterior, with the prescribed boundary values. This construction uses no conformal boundary analyticity. The difference g=log|Z|-h is harmonic on G, continuous with value zero on Gamma, and tends to infinity at infinity. On a sufficiently large truncated exterior its outer-circle values are positive. The minimum principle gives g>=0; the strong principle and its unbounded behavior give g>0 throughout G.

The bounded harmonic functions h(z) and h(conj(w)) pulled back to the disk have exact angular means h(z0) each. Also
  x=log|Z_b|+log|W_b|-c.
Therefore their subtraction gives (D3), using the integrability of x and boundedness of h. The integrand in (D3) is nonnegative. If both coordinates are on their source walls, it is zero. Under corner-only mass, (D4) follows. This does not assume that corner-only mass actually occurs; it analyzes that surviving case.

## 4. Full two-phase source equations force small transforms in the tail

On the compact source torus, V_e and V#_e are continuous, so B is finite. At every actual finite-sheet arrival,
  H R_b=4pi V_e, H# R_b=4pi V#_e.                       (4.1)
For |N|>=1,
  |R_b|>=|Im R_b|>=2pi|N|-pi>=pi|N|.
Thus
  max(|H|,|H#|)<=4B/|N|<C_H/|N|.                      (4.2)
For s>=1, {|N|>s} is contained in {max(|H|,|H#|)<C_H/s}. Put epsilon=C_H/s and combine (D2) with (D4) to obtain (D5). This is a restriction on two transforms of the SAME actual density, not a freedom to choose their common zero. It also shows why a uniform nonzero bound for either transform on the source torus would exclude the corner-only case. Such a bound has not been proved.

## 5. Where unbounded actual corner sheets can accumulate

Discard the angular null set from M_MIXED_COLLAR_004 and M_CORNER_ORIENTATION_005. At every remaining corner the F derivatives are nonzero and
  lambda=-F_z tau(t)/(F_w conjugate(tau(u)))<0.
Suppose a sequence of these good corners has |N_j| tending to infinity. Its base points have a convergent subsequence in the compact source torus. Equation (4.2) gives H=H#=0 at the limit.

If F_z F_w were nonzero at that limit, continuity of their source traces and of the source tangents would give a finite nonzero limiting lambda. As each lambda_j is negative real, the limit is negative real. The real implicit graph and compatible-side calculation in M005 apply at this limiting base, without requiring an already known finite R there: the two exterior inequalities define a connected local epigraph. For a sufficiently late j, the actual tail arriving at the j-th corner enters this graph. Its open analytic patch identifies the full connected epigraph with the actual C branch. That regular branch has a unique normalization lift.

Choose a local logarithm L0 of P on the full base chart. On this connected actual graph, exp(R-L0)=1; hence R-L0 is one fixed 2pi i integer. The local L0 is bounded and differs from the principal logarithm by at most finitely many integers on the small chart. It follows that every actual arrival in a still smaller graph chart has bounded N. The j-th tails lie there eventually, a contradiction. Thus F_z F_w=0 at the limit.

This proves that every accumulation point of unbounded good-corner sheets belongs to Sigma. Compactness then proves the asserted neighborhood concentration: otherwise one could take |N_j| tending to infinity outside a fixed neighborhood and obtain an accumulation point outside it. By (D2),(D4), the essential sheet range is unbounded, so Sigma cannot be empty. This does not give positive mass to any degenerate point, nor a finite list of such points, and does not extend the PDE through either source wall.

## 6. Failed closure and exact remaining scope

The tempting contradiction would set D=0 because all angular limits are finite. Equation (D1) identifies the missing term exactly: finite values almost everywhere can carry a nonzero renormalized sheet-tail limit. Fractional moments below one do not remove this term. The disk half-plane function delta+(1+zeta)/(1-zeta) gives finite boundary values almost everywhere but a positive real-part mean defect; this is a function-theoretic diagnostic only, not an obstacle or scattering example.

The second tempting closure would infer from H,H#!=0 almost everywhere that (D5) is impossible. That also fails: a null common-zero set can have neighborhoods whose probability decays only linearly, or more slowly. No quantitative source sublevel estimate has yet been proved for the actual off-diagonal torus. Smooth walls cannot be replaced by analytic walls to obtain one.

The new information is the exact relation between a global harmonic defect, the ACTUAL integer tail, and joint source-transform degeneracy, together with an exhaustive mixed/corner alternative. It is not merely the previous balanced flux rewritten. It uses bounded resolvents to determine a boundary loss that had previously remained qualitative. It still does not prove that the actual q violates either alternative.

Exactly one first open arrow remains:
  the complete original-source equations and common action, together with this coupled actual-arrival alternative, imply that the general N2 component cannot exist.

Reproduction: check the bounded resolvent mean, (1.2), the elementary maximum in (1.3), the bounded derivative of f_t, the tail integral pi/2, the exterior Dirichlet construction, (4.1) on both phases, and the connected epigraph argument with the actual local logarithm. No numerical or service-verifier claim is made. New author proof pending independent review.

