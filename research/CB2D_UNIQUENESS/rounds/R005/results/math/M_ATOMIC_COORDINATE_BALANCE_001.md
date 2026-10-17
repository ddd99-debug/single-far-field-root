# R005/M001 — Actual-source balance of atomic coordinate losses

Status: AUTHOR_RESEARCH, an exact conditional restriction under reconstruction. Not a proof of M, C, N2, X2 or CB2D. This statement concerns the SAME actual normalized component and its disk cover. It does not replace the angular measure by an exhaustion measure, assume a regular end, or discard the actual logarithmic lift. The old R004 modal offset is not recomputed.

## Statement and hypotheses

Retain the original legal smooth Jordan material D, original preselected k>0 and unit plane p=exp(lambda z+eta w), lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha). Its actual q is fixed; U=p-Sq and its reflected phase are the original ones.

Conditionally take the actual common-zero normalization S and canonical logarithm R from R002 M004, and the R003 disk cover pi:Delta -> S. Choose a0 in D and 0<rho<dist(a0,Gamma). Pull the coordinates and R back to Delta, suppressing pi. There are holomorphic logarithms
 L_z=log((z-a0)/rho), L_w=log((w-conj(a0))/rho)
on the simply connected disk. Their real parts are strictly positive. Let sigma_z,sigma_w be their finite positive Herglotz measures, with normalized-circle convention
 L_j(zeta)=i b_j+integral (xi+zeta)/(xi-zeta) d sigma_j(xi).
Thus sigma_j(T)=Re L_j(0).

Then, at EVERY boundary point xi,
 **sigma_z({xi})=sigma_w({xi}).**                       (M1)

This is not merely reflection symmetry of the two measures: it compares their masses at the SAME disk point. It does not assert equality of their diffuse parts, or that their common atomic masses vanish.

Under the additional corner-only hypothesis, the already established defect D is the sum of the singular masses of these two measures. Consequently its atomic contribution is twice their common total atomic mass. The positive defect may still be carried by matched atoms or continuous singular mass. No zero-tail estimate follows from (M1) alone.

## Bearing dependencies and what is new

Fully read bodies used here: R002 M_GLOBAL_LOG_LIFT_004; I/GLOBAL_PRODUCT_SOURCE_GROWTH_002; R003 M_ANGULAR_ARRIVALS_001 and the exact frozen M_HARMONIC_DEFECT_006. The source representation and disk-cover construction are reused, not new results. The proof below gives the required global source bound including the ACTUAL R, derives the atom asymptotic directly, and compares the original incident exponential with the source along a full Stolz family.

The compact actual density, both phases, original coefficient one, and the source-separated domain are essential. No arbitrary Herglotz replacement density is introduced. The positive harmonic measure representation used below is proved directly, not imported from an unread theorem. Native search M_SEARCH_002 returned unrelated results; none is used.

## 1. A uniform bound for the complete actual source

Write a for the physical complex source variable, t_a=(z-a)(w-conj(a)), and
 J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2.
The exact R002 source formula on the ACTUAL lift is
 s=-integral E(t_a)q(a)ds
       +(1/(4pi))integral J(t_a)[R+l_a(z)+l_a^*(w)]q(a)ds.       (1.1)
The companion has E^c and conj(q), with the SAME arriving R. In particular the R term is retained even on unbounded sheets.

Choose A0>=1 larger than every |a| on Gamma and |a0|. Put
 T=(|z|+A0)(|w|+A0).
The elementary positive-series bound is
 |J(t)|<=exp(k sqrt(|t|)).
For the entire regular part E, the exact harmonic-number series in the read R002 source gives
 |E(t)|+|E^c(t)| <= C(1+|t|)exp(k sqrt(|t|)).            (1.2)
For example H_j<=j+1 and the differentiated positive J majorant bound the harmonic-number correction by a polynomial factor times the same exponential. More explicitly, if x=k sqrt(|t|), sum (j+1)(x/2)^(2j)/(j!)^2 is at most (1+x^2/4)exp(x), by shifting j in the j term and using (j+1)!>=j!. This pays (1.2), including small t.

There is a fixed-geometry bound
 sup_{z in G} integral_Gamma |l_a(z)| |q(a)|ds < infinity,       (1.3)
and likewise for the conjugate coordinate and density. Here l_a is the actual normalized logarithm of (z-a)/(z-a0), not a freely chosen principal log.

For completeness, outside a sufficiently large circle l_a=O(1/|z|) uniformly in a. On a fixed bounded region, its real part is log|z-a|-log|z-a0|. The second term is bounded since a0 has positive distance from G. A compact embedded smooth curve admits a uniform finite graph cover and hence
 length(Gamma intersect B(z,r))<=C r
for sufficiently small r, uniformly in z. Layer cake then bounds integral log^-(|z-a|)ds by integral_0^infinity C exp(-t)dt plus a finite bounded-range term. The positive log part is bounded on that region.

The imaginary part of the normalized logarithm is uniformly bounded as well. Away from the compact boundary diagonal z=a the family extends continuously to the exterior closure and varies continuously with a: its zero-winding normalization at infinity fixes the branch. Near a diagonal point use a smooth tubular graph chart; exterior vectors z-a lie in a sector of aperture less than 2pi on a sufficiently small chart, while z-a0 stays uniformly away from zero. A local branch therefore has bounded imaginary part. Its difference from the normalized branch is a locally constant multiple of 2pi; finitely many compact overlap charts fix a uniform bound. The source parameter has no additional winding obstruction because a traverses Gamma while any fixed z in G lies outside its Jordan interior. Multiplication by bounded q proves (1.3).

Equations (1.1)-(1.3) prove, throughout the full product domain on the actual lift,
 |s|+|s#| <= C(1+T)(1+|R|)exp(k sqrt(T)).                (1.4)
Constants depend on this original fixed source and geometry, never uniformly over all materials.

Since BOTH U and U# vanish on S, s=-p and s#=-p^(-1). Thus
 |Re(lambda z+eta w)|
 <= k sqrt(T)+log C+log(1+T)+log(1+|R|).                (1.5)
Take C>=1. This is an inequality for the complete source with all remainders and the actual sheet. It extends the old fixed-sheet separate-order estimate for use in the present calculation; (1.5) alone is not a new uniqueness conclusion.

## 2. Positive harmonic measures and a uniform atomic asymptotic

If L is holomorphic on Delta with Re L>0, the measures
 Re L(r exp(it)) dt/(2pi)
have fixed total mass Re L(0). A weakly convergent subsequence as r increases to one exists by compactness of finite measures on the circle. The Poisson formula on every smaller disk and uniform convergence of the fixed interior Poisson kernel imply
 Re L(zeta)=integral P_zeta(xi)d sigma(xi).
Uniqueness follows from its Fourier coefficients. The corresponding analytic kernel then gives
 L(zeta)=i Im L(0)+integral (xi+zeta)/(xi-zeta)d sigma(xi).
This establishes precisely the representation used here.

Rotate a selected boundary point to xi=1. For t>0 small and real v in [-v0,v0], where 0<v0<1 is fixed, put
 zeta_t(v)=1-t+i v t.
It belongs to Delta for sufficiently small t, and 1-|zeta_t(v)| is comparable to t uniformly in v. If a=sigma({1}), then
 t L(zeta_t(v)) -> 2a/(1-i v)                           (2.1)
uniformly in that interval.

Indeed the atom's kernel has that limit directly. For the remaining measure, t times the kernel is bounded uniformly by a constant because |xi-zeta|>=1-|zeta|>=c t. Away from any fixed neighborhood of 1 it tends uniformly to zero. The remaining neighborhood has arbitrarily small non-atomic residual mass, so its contribution is uniformly small. This proves the uniform limit without assuming a punctured end, a smooth angular boundary arc, or any projection properness.

Also |L(zeta_t(v))|<=C/t follows directly from the representation. Since
 R=L_z+L_w+2 log rho+i c0
for a constant c0 fixed by the original lift, we have
 |R(zeta_t(v))|<=C/t.                                  (2.2)
This bounds the actual sheet growth on these particular paths; it is not a global sheet bound.

## 3. Unequal atoms contradict the actual source

Suppose a=sigma_z({1})>b=sigma_w({1}). In particular a>0. From (2.1), uniformly for |v|<=v0,
 Re L_z=2a/[t(1+v^2)]+o(1/t),
 Re L_w=2b/[t(1+v^2)]+o(1/t).
Thus |z| tends to infinity uniformly and
 (|w|+A0)/|z| <= C exp(-c/t) ->0                        (3.1)
for some c>0. The fixed shifts a0,conj(a0) do not affect these estimates.

Divide (1.5) by |z|. The sqrt(T) term tends uniformly to zero by (3.1). Both logarithmic polynomial terms also tend uniformly to zero: their numerators are O(1/t)+O(log(1/t)), by (2.1)-(2.2), while |z|>=exp(c'/t) for some c'>0. The eta w term is negligible. Therefore
 Re(lambda z)/|z| ->0                                  (3.2)
uniformly on the whole v interval.

But a>0 also gives
 Im L_z(zeta_t(v0))-Im L_z(zeta_t(-v0))
       =4a v0/[t(1+v0^2)]+o(1/t) ->+infinity.          (3.3)
For every small t, v -> Im L_z(zeta_t(v))+arg(lambda)
is continuous. By the intermediate value theorem its range contains an integer multiple of 2pi. At some v=v_t,
 Re(lambda(z-a0))=|lambda| |z-a0|.
Since |z| tends to infinity, this implies
 Re(lambda z)/|z| -> |lambda|=k/2>0
along that sequence, contradicting the uniform (3.2). Hence a>b is impossible.

If b>a, interchange z and w and use eta!=0; the same argument applies. Thus a=b at every boundary point, proving (M1).

The key original-plane input is that its two reciprocal phases yield the TWO-SIDED inequality (1.5) with nonzero linear exponents lambda,eta. An arbitrary Herglotz incident density need not have this single-exponential lower bound. The compact-source contribution is only square-root exponential in a dominating characteristic coordinate; its full actual log grows only O(1/t) on the chosen family. No auxiliary physical incidence is used.

## 4. Relation to C and exact remaining debt

The boundary values of Re L_z and Re L_w are log(|z_b-a0|/rho) and log(|w_b-conj(a0)|/rho), finite almost everywhere by the actual angular construction. Their absolutely continuous Herglotz parts have these densities by the Poisson approximate identity (the singular part has zero Lebesgue-a.e. density). For clarity this last density statement is the standard differentiation-of-finite-measures conclusion; it may be omitted if only (M1) is used.

Their total masses minus these boundary means sum to the existing D of R003 M006. Under corner-only, D=2g_G(z0)>0. Equation (M1) constrains only its atoms. It leaves matched nonzero atoms and all continuous singular mass, and proves no o(1/s) actual N tail. It does not establish M or any branch exclusion. In particular “the defect is atomic” is not an available assumption.

First unpaid step of this route: extract an additional full-source restriction on matched-coordinate escape or on continuous singular coordinate losses that is strong enough to force D=0. The source bound by itself has not paid that step. A separate analysis of M remains active.

## Reproduction

Check the complete source bound with R retained; derive Herglotz representation from circle measures; compute the uniform scaled kernel; divide by the exponentially dominant coordinate; then use phase variation across a fixed Stolz family. All constants and path domains are specified. No numerical or formal proof certificate is claimed. A new nonauthor review would be required before promotion of this scoped claim.
