# R005 main — weighted actual-sheet moments and finite-cluster obstruction

Status: AUTHOR_RESEARCH, independently reconstructed by main from the unreviewed supervisor candidate SUPERVISOR_MATH_003. No nonauthor acceptance, no service verification. This is a complete conditional analytic module, not by itself obligation C. The geometric finite-cluster premise is investigated separately. Original problem and actual source are unchanged.

## Statement

Use the SAME disk-cover angular probability mu and canonical logarithm R of the actual nested component S. Let a0 lie inside the original material, 0<rho<dist(a0,Gamma), A=R-2log rho, and a=A(s0)>0 real. Suppose corner-only arrival mass. Write its actual finite angular trace A_b=x+iy. Thus for fixed constants 0<delta<=M<infinity,

    delta <= x <= M,   xi=exp(-A_b)=rho^2/[(z_b-a0)(w_b-conjugate(a0))].

The function xi is the continuous nonzero function of the corner base displayed here, not an arbitrarily chosen sheet phase. Put f_t(y)=t y^2/(t^2+y^2). Then for every integer m>=1,

    lim_(t->infinity) integral f_t(y) xi^m dmu = 0.             (W1)

The unchanged R003 defect identity gives

    lim_(t->infinity) integral f_t(y) dmu = D=2g(z0)>0.         (W0)

Consequently the actual high-sheet corner bases cannot have a finite accumulation set. More generally, if a compact set E contains every cluster of good corner bases with unbounded actual |N|, there is no polynomial P satisfying P(0)=1 and P(xi)=0 on E. A stronger useful version holds whenever such polynomials can uniformly approximate zero on xi(E), with P(0)=1; the finite-set conclusion below uses only one explicit polynomial and needs no approximation theorem.

## Hypotheses and exact dependencies

1. R002 M_GLOBAL_LOG_LIFT_004: actual connected normalized S, global holomorphic R, exp R=(z-a0)(w-conjugate(a0)).
2. R003 M_ANGULAR_ARRIVALS_001: the actual disk cover, its normalized Lebesgue angular probability mu, finite almost-everywhere limits of z,w,R; no exhaustion measure replacement.
3. Exact frozen R003 M_HARMONIC_DEFECT_006: Re A>=delta in the disk, bounded holomorphic means, finite actual traces, D=lim integral f_t(y), and corner-only D=2g(z0)>0. The scalar defect proof is reconstructed below.
4. For the final conditional conclusion ONLY: a compact set E capturing all unbounded-sheet cluster bases, modulo one fixed mu-null exceptional set. No premise of finite E is claimed proved in this module.

The original complete source equations are not simplified. This analytic module uses their established actual component and measure. It does not vary q, add illumination, impose E|N|<infinity, or drop any source remainder.

## Proof of W1

For t>2M+a+1 define, on Re z>=delta,

    Q_t(z)=t z^2/(z^2-t^2),
    G_(t,m)(z)=Q_t(z)(exp(-m z)-exp(-m t)).

At +t the numerator difference has a simple zero. Since
z^2-t^2=(z-t)(z+t), the value extends holomorphically there and equals
-(m t^2/2)exp(-mt). The pole -t is outside Re z>=delta. For each fixed t,m, G is bounded on this half-plane: outside a large disk Q_t is bounded and |exp(-mz)|<=exp(-m delta); on the remaining closed bounded half-plane portion the removed function is continuous. No bound uniform in t is required for the disk mean.

G_(t,m)(A) is therefore bounded and holomorphic on the actual disk cover. Its mean at zero, followed by dominated convergence in the disk radius for this fixed t,m, yields

    integral G_(t,m)(A_b) dmu = G_(t,m)(a).                  (W2)

The right side tends to zero as t tends to infinity, since Q_t(a)=O(1/t) and the exponential difference is bounded.

The exact identity Q_t(iy)=f_t(y) holds. Also

    Q_t'(z)=-2 t^3 z/(z^2-t^2)^2.

For z=s+iy with 0<=s<=M<t/2,

    |(z-t)(z+t)| >= t^2/4+y^2,

so, setting v=y/t,

    |Q_t'(z)| <= 2 sqrt(1/4+v^2)/(1/4+v^2)^2 <= 16.

This coarse constant is sufficient. Integration on the horizontal segment gives

    |Q_t(x+iy)-f_t(y)| <= 16 M.                            (W3)

For every finite x,y the difference tends to zero, since both terms tend to zero. Because |xi|<=exp(-delta), dominated convergence proves

    integral [Q_t(A_b)-f_t(y)] xi^m dmu -> 0.               (W4)

Moreover |Q_t(A_b)|<=t+16M, so

    exp(-mt) |integral Q_t(A_b) dmu|
        <= exp(-mt)(t+16M) -> 0.                           (W5)

Expanding W2, and using W4-W5 and G_(t,m)(a)->0, proves W1. Notice that the DCT majorant is 16M exp(-m delta), not t; the potentially large positive f_t remains in the genuine defect measure.

## Reconstruction of W0 and positivity

For each t>0, t A/(t+A) is bounded holomorphic because Re A>0. Its angular mean is t a/(t+a). Positive-harmonic Fatou implies integral x<=a. Taking real parts gives

    t a/(t+a)
      = integral t x(t+x)/[(t+x)^2+y^2] dmu
        + integral t y^2/[(t+x)^2+y^2] dmu.

The first term tends to integral x by domination by x. The difference between the second integrand and f_t(y) is nonnegative, tends pointwise to zero, and is bounded by x/2, because

    sup_(v>=0) v/[(t^2+v)((t+x)^2+v)] = 1/(2t+x)^2.

Thus integral f_t->a-integral x=D.

Let h be the bounded exterior harmonic extension of log|z-a0| from the original smooth Jordan wall, including its finite value at infinity, and let g=log|z-a0|-h. The maximum principle on truncated exteriors gives g>0 in G and g=0 on Gamma. Pullbacks of h(z),h(conjugate(w)) are bounded harmonic functions on the actual cover, so their angular means are their common physical-base value h(z0). Subtracting gives

    D=2g(z0)-integral [g(z_b)+g(conjugate(w_b))] dmu.

Under corner-only both boundary terms vanish. Therefore D=2g(z0)>0. This is reuse of the exact frozen R003 proof, not a new R005 defect claim.

## Finite high-sheet cluster contradiction

Let K=Gamma x Gamma* be the compact source torus. Discard only the one fixed null exceptional set needed for actual good arrivals. Suppose all subsequential limits in K of good arrivals with |N|->infinity lie in a compact E. Then outside any open neighborhood O of E the good actual |N| is bounded. Otherwise choose a sequence with |N|->infinity outside O and use compactness to obtain a forbidden cluster outside O.

Since y=2pi N+Arg[(z_b-a0)(w_b-conjugate(a0))] with |Arg|<=pi, y is bounded there. Hence f_t(y)->0 uniformly off O. The positive measures f_t(y)dmu have total masses tending to D and are thus uniformly bounded for all sufficiently large t. It follows that for every continuous function B on K with B|E=0,

    integral f_t(y) B(z_b,w_b) dmu ->0.                    (W6)

Indeed choose O so |B|<epsilon there, bound its contribution by epsilon times the bounded total mass, and bound the complement by its uniform f_t decay times ||B||_infinity.

If E is empty, bounded N on all good arrivals already contradicts W0. If E is finite and nonempty, enumerate the finitely many distinct nonzero values of xi on E as xi_1,...,xi_r. Set

    P(X)=product_(j=1)^r (1-X/xi_j).

Then P(0)=1 and B=P(xi) is continuous and zero on E, so W6 says integral f_t P(xi)->0. Expanding the polynomial and using W1 and W0 gives the same limit D>0, a contradiction.

All actual arrival integers remain unchanged. Finite N almost everywhere is never used as an integrability statement. Smooth Gamma is never treated as analytic. This module establishes no estimate for mixed arrivals, whose unbounded second coordinate would invalidate the bounded x premise and compact K argument.

## New information and first unpaid step

The new information beyond R003 is W1: every positive analytic moment of the actual renormalized sheet-defect measures vanishes. R003 previously supplied only their positive total mass and coarse source sublevel lower bounds. The calculation comes from a bounded holomorphic exponential-resolvent, retaining the original actual logarithm.

To apply it to C, the first unpaid line in this module is: the complete source equations force all high-sheet good-corner clusters into a finite set E. This is the separate geometric/analytic-source candidate now being reconstructed. Neither this module alone nor consensus on it proves C, M, N2, X2, or the original problem.

Reproduction: check the removable value -m t^2 exp(-mt)/2; the half-plane bound for fixed t; the derivative bound 16; W3-W5 with their actual majorants; the inherited scalar defect; compactness outside O; and the explicit polynomial. No numerical claim or external theorem import occurs.
