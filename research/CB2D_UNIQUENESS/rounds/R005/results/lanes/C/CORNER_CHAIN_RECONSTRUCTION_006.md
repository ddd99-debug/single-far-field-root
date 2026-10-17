# C / R005 / full author reconstruction of the corner-only chain

Status: AUTHOR_RESEARCH. This is an author challenge and reconstruction of supervisor MATH_002 and MATH_003, read in full from runtime/SUPERVISOR_NOTICES.md. It is not a new nonauthor acceptance, not a whole-problem proof, and not an exclusion of mixed mass. No service verifier or Horizon call is made.

## Statement and exact inherited hypotheses

Use the same hypothetical strict nested equal-data pair, original fixed k>0 and unit plane p, actual q, connected normalization nu:S->C, canonical R, and disk-cover angular probability mu of R002 M004 and R003 M001. Write

    Omega=G x G*, P=(z-a0)(w-conj(a0)), exp R=P,
    V=HR/(4pi), V#=H#R/(4pi) on S,
    H_zw=-(k^2/4)H, H#(z,w)=conj(H(conj(w),conj(z))).

The actual entire H is nonzero. The determinant D=VH#-V#H is a nonzero holomorphic function on Omega; C is the irreducible curve component containing the original physical common-zero germ. Its normalization is proper over compact subsets of Omega, and H is not identically zero on C. Both coordinate projections need not be proper or have finite degree.

The complete V,V# and their reference phase functions have C2 one-sided traces on finite product source charts. These are the full source integrals, including p and the regular remainders. The C2 extensions below are real extensions used only for the implicit-function construction, never as continued physical equations.

The angular theorem supplies finite actual limits (z_b,w_b,R_b) almost everywhere, and a radial path on the same cover realizing each such limit. R003 M005_v2 supplies one fixed full-measure good-corner set: on it the actual curve has a C2 graph up to the corner, a nonzero finite graph derivative, and

    lambda = phi'(z_b) tau_z / conj(tau_w) < 0.

The fixed-F construction of that theorem is retained. It is not silently replaced by genericity for H. R003 M006 supplies the positive defect under corner-only arrivals; the relevant bounded-resolvent derivation is repeated below.

Claim reconstructed here: these exact inherited properties exclude mu(corners)=1. This is obligation C only. Obligation M, all entrance/reduction issues and X2 remain outside the claim.

## 1. Uniform regular-source escape barrier

Assume b_j=(z_j,w_j) are good corner arrivals, |N_j|->infinity, and b_j->b in the compact source torus T=Gamma x Gamma*. Here N_j is the actual integer relative to the principal logarithm of P. The full identities HR_b=4pi V and H#R_b=4pi V# at the arrivals, and bounded source traces on T, imply

    H(b)=H#(b)=0.

Suppose H_z(b)H_w(b) is nonzero. Choose one sufficiently small product neighborhood of b on which a holomorphic logarithm L0 of P exists. Put

    u0=V-HL0/(4pi), v0=V#-H#L0/(4pi).

Along the late connected radial tail of the j-th arrival,

    R=L0+2pi i n_j,
    u0-i n_j H/2=0, v0-i n_j H#/2=0.                  (1)

The integer n_j differs from N_j by a bounded integer because L0 is bounded on this fixed neighborhood and the principal argument is bounded. Thus |n_j|->infinity. Both signs of n_j are allowed.

Choose a single real C2 extension u_tilde of u0 to a full product neighborhood. It agrees with the one-sided C2 jet on the genuine product closure. Let

    F_j(z,w)=H(z,w)+2i u_tilde(z,w)/n_j.

In real C2 norm F_j converges to H on a smaller fixed neighborhood. Since the real w-Jacobian of H at b is multiplication by H_w(b), it is invertible. The parameter form of the real implicit-function theorem gives, on one fixed z-neighborhood, unique real C2 graphs

    w=phi_j(z,conj(z)), F_j(z,phi_j)=0,

converging in C1 to the holomorphic graph w=phi0(z) of H=0. All relevant graphs remain in a fixed w tubular neighborhood. The arriving endpoint b_j lies on this graph, by (1) and boundary continuity.

On the genuine fluid set, F_j is the original holomorphic H+2iu0/n_j. Its w derivative stays nonzero after shrinking. The ordinary complex implicit-function theorem and uniqueness of the real graph show that phi_j is holomorphic wherever z is fluid and phi_j(z) is fluid. No holomorphy of phi_j on the rest of its real extension is asserted.

### Matching the actual corner tangent

The actual arriving C patch satisfies (1), so the unique F_j graph agrees there with the good-corner graph supplied by M005. Their interior holomorphic derivatives agree; taking limits through this patch gives at b_j

    phi_j'(z_j)=-(H_z+2i(u0)_z/n_j)/(H_w+2i(u0)_w/n_j).

The equality concerns one-sided jets, where the Cauchy-Riemann identities hold. Hence the actual M005 orientation gives

    lambda_j=phi_j'(z_j) tau_z(z_j)/conj(tau_w(w_j)) < 0.

Uniform derivative convergence and H_z(b)H_w(b)!=0 yield

    lambda_j -> lambda0=-H_z(b)tau_z(b)/(H_w(b)conj(tau_w(b))) < 0.   (2)

The last strict inequality follows because the limit is finite and nonzero. We do not apply the good-corner theorem to the limiting point b, which might not itself have a finite arriving sheet.

### One genuine-fluid rectangle for every large j

Use the fixed z tubular coordinates z=z(s,t)=gamma(s)+t nu(s), with t>0 fluid and nu=-i tau. Let delta_*(w) be signed distance to the conjugate wall, positive in G*. Define

    a_j(s,t)=delta_*(phi_j(z(s,t))).

At the limiting corner, the limiting graph is complex differentiable and

    Dphi0(nu_z)=-i lambda0 conj(tau_w)
               =-lambda0 conj(nu_w).

Consequently (a0)_t(0,0)=-lambda0>0. Shrink one fixed rectangle |s|<s1, |t|<t1 so that (a0)_t>=2c>0. C1 convergence gives (a_j)_t>=c>0 there for all large j. First choose t1 sufficiently small and then s1 sufficiently small. The values a0(s,-t1/2) and a0(s,t1/2) have opposite strict signs throughout the closed s interval. The same is true for a_j for all large j.

The real implicit theorem, or strict monotonicity in t, now gives unique C1 functions h_j(s) with

    |h_j(s)|<t1/2, a_j(s,h_j(s))=0,
    a_j(s,t)>0 iff t>h_j(s).

The genuine fluid portion of the graph in the upper fixed rectangle is exactly

    E_j={|s|<s1, max(0,h_j(s))<t<t1}.                 (3)

It is connected: each vertical interval meets the common horizontal strip 3t1/4<t<t1, and that strip is connected. It contains a fixed smaller open strip, for example |s|<s1/2 and 3t1/4<t<7t1/8. This is stronger than separate local epigraph statements for each arrival. No finite number of zeros of h_j, no wall analyticity, and no positive lower bound on the width at the arriving contact are required.

For all large j the j-th endpoint and its sufficiently late tail lie in the central part of the fixed chart. Its open actual curve patch therefore lies on the graph over E_j. On E_j, phi_j is holomorphic, the first original phase vanishes by construction, and the second function

    z -> v0(z,phi_j(z))-i n_j H#(z,phi_j(z))/2

is holomorphic. It vanishes on the nonempty arriving open patch, so the identity theorem makes it vanish on all E_j. Thus the whole graph lies in {D=0}.

More precisely it lies in the SAME irreducible component C. The inverse image of the closed analytic subset C under the connected graph parametrization is an analytic subset of E_j containing a nonempty open subset; it is all of E_j. Locally the graph is a smooth irreducible branch of C. The finite local branch disks defining the normalization give its unique lift to S; on overlaps these lifts agree because they select the same graph germ. This rules out switching components or selecting a fresh determinant branch.

On the lifted graph R-L0 is a holomorphic function with values in 2pi i Z. It is constant on E_j and equals 2pi i n_j on the original arriving patch. Hence it equals that SAME value everywhere on this graph.

Take one fixed z_* with s=0 and t=3t1/4. Since h_j(0)<t1/2 and (a_j)_t>=c,

    delta_*(phi_j(z_*))>=c t1/4.

The points (z_*,phi_j(z_*)) therefore lie in one compact K contained in Omega; z_* is a fixed positive distance from its wall, and the w coordinates lie in a fixed compact tubular chart with the displayed positive fluid distance. Their canonical lifts s_j in S satisfy

    R(s_j)=L0(z_*,phi_j(z_*))+2pi i n_j.

The right side is unbounded. Properness of the normalization over K makes nu^{-1}(K) compact; holomorphic R is bounded there. Contradiction.

We have proved: every accumulation point of unbounded actual good-corner sheets lies in

    E={H=H#=0, H_z H_w=0} intersect T.                 (4)

This argument retains the full source terms in u0,v0 and the actual integer. A fixed reference logarithm, a single real extension, and the common interior strip are essential. There is no PDE continuation through either wall.

## 2. The critical common-source set is discrete

Let Z={H=H#=0,H_zH_w=0} in C2. It is a closed entire analytic set. H is nonzero, so its local dimensions are at most one.

Suppose Z has a one-dimensional local irreducible component B. At a generic smooth point of B, avoiding the discrete intersections with other H-divisor branches, choose a reduced local equation chi for B and factor

    H=chi^m h, m>=1, h nonzero.

This is the usual local divisor factorization at a smooth curve point, not a global finite factorization. If m=1, restriction to B gives

    H_z H_w=chi_z chi_w h^2=0.

If m>=2, expand H_zw and divide its PDE by chi^(m-2). Restriction to B leaves only

    m(m-1)chi_z chi_w h=0.

Thus in either case chi_z chi_w vanishes identically on the connected smooth local B. Holomorphicity on that curve implies one factor vanishes identically. Since dchi is nonzero, B is locally a characteristic line: chi_z=0 gives w constant; chi_w=0 gives z constant.

Both entire H and H# vanish on this local line segment. Restricting each to the full corresponding affine line and using the one-variable identity theorem shows that both vanish on the whole line. If it is w=b, the # relation also makes H vanish on z=conj(b). At their intersection expand

    H=sum c_jl (z-conj(b))^j(w-b)^l.

The two axis traces imply c_j0=c_0l=0. The PDE gives

    (j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl.

Repeated descent to one of the axes annihilates every coefficient. H vanishes near the intersection and therefore everywhere, contradicting H!=0. The other characteristic line case is identical.

There is no one-dimensional component of Z. The local analytic-set structure therefore makes Z zero dimensional and locally finite. A closed locally finite subset of C2 has finite intersection with compact T. Thus E in (4) is finite. Singular points of putative curves cause no exception: any one-dimensional analytic component has the generic smooth points used above. No classification of curved common components and no assumption K!=0 is involved.

## 3. Exact positive logarithmic defect

Assume now mu(corners)=1. Fix 0<rho<dist(a0,Gamma), set

    A=R-2log(rho), a=A(s0)>0 real,
    A_b=x+iy, f_t(y)=t y^2/(t^2+y^2).

Throughout S, Re A>=delta>0. On the corner torus, delta<=x<=M for finite M. The actual boundary y is finite almost everywhere; no absolute first moment is assumed.

For each t>0, A/(t+A) is bounded on the right half-plane. Its exact disk mean gives

    t a/(t+a)=integral t A_b/(t+A_b) dmu.

Taking real parts and using dominated convergence for the first term,

    t a/(t+a)
      =integral t x(t+x)/((t+x)^2+y^2)dmu
       +integral t y^2/((t+x)^2+y^2)dmu.

The first integrand lies between 0 and x and tends to x. Re A has mean a, so x is integrable by Fatou. The difference between f_t(y) and the second integrand is nonnegative, at most x/2, and tends pointwise to zero. Consequently

    integral f_t(y)dmu -> D=a-integral x dmu.           (5)

Let h be the bounded harmonic exterior extension of log|z-a0| from Gamma, including its finite value at infinity, and g=log|z-a0|-h. The elementary maximum principle gives g>0 in G, g=0 on Gamma. Bounded harmonic disk means for h(z) and h(conj(w)) give, under corner-only arrivals,

    D=2g(z0)>0.                                       (6)

This recovers the exact M006 defect, not merely a lower tail bound. The actual relation y=2pi N+Arg P is retained below.

## 4. Weighted defect moments: all estimates on the actual cover

On the torus define the continuous nonzero function

    xi=e^{-A_b}=rho^2/P(z_b,w_b).

It is independent of the actual integer because that integer is integral, and it satisfies 0<c0<=|xi|<=e^{-delta}<1 on the compact torus.

For t>2M+a+1 and any positive integer m, let

    Q_t(v)=t v^2/(v^2-t^2),
    G_(t,m)(v)=Q_t(v)(e^{-mv}-e^{-mt}).

The pole at +t is removable, and -t lies outside Re v>=delta. For fixed t,m this is a bounded holomorphic function on that half-plane: away from a fixed compact neighborhood, Q_t tends to t and the exponential is bounded by e^{-m delta}; near +t the removable extension is holomorphic and bounded on compact sets. Hence G_(t,m)(A) is a bounded holomorphic function on the SAME disk cover, with its finite angular boundary values. Its exact mean is

    integral G_(t,m)(A_b)dmu=G_(t,m)(a)->0.             (7)

The limit on the right follows from Q_t(a)=O(1/t). No mean of the unbounded A or of an unbounded source kernel is used.

For v=s+iy with 0<=s<=M<t/2,

    Q_t(iy)=f_t(y),
    Q_t'(v)=-2t^3v/(v^2-t^2)^2,
    |v-t||v+t| >= (t/2)^2+y^2.

Since |v|<=sqrt((t/2)^2+y^2), it follows that |Q_t'(v)|<=16. Therefore

    |Q_t(x+iy)-f_t(y)|<=16M.                          (8)

For each fixed finite x,y the difference tends to zero. Its product with e^{-mA_b} is dominated by 16M e^{-m delta}, so dominated convergence applies. Also

    |Q_t(A_b)|<=t+16M,
    e^{-mt}|integral Q_t(A_b)dmu|<=e^{-mt}(t+16M)->0.

Expanding (7), using these bounds and (8), gives the exact weighted limits

    integral f_t(y) xi^m dmu -> 0, m=1,2,3,... .       (9)

Each m is fixed before t tends to infinity. There is no interchange of an infinite power series with the tail limit, no uniform integrability of N, and no omission of the imaginary logarithmic lift.

## 5. Finite critical values contradict the positive mass

Remove once the null bad-arrival set from M001/M005. It remains null for each finite positive weight f_t. For every neighborhood O of the finite E in T, there is a finite B_O such that all good corner arrivals outside O satisfy |N|<=B_O. Otherwise a sequence with |N_j|->infinity outside O has a convergent subsequence in compact T; (4) puts its limit in E, impossible.

Because y=2pi N+Arg P with |Arg P|<=pi, y is uniformly bounded outside O. Thus

    integral_{T\O} f_t(y)dmu -> 0.                    (10)

The pushforward positive measures f_t(y)dmu on T have total mass tending to D by (5) and concentrate near E by (10). If E is empty, compactness gives globally bounded N and already contradicts D>0.

Otherwise list the finitely many distinct nonzero values of xi on E as xi_1,...,xi_r and set

    P0(X)=product_{j=1}^r(1-X/xi_j).

This polynomial is well-defined, P0(0)=1, and P0(xi)=0 on E. By continuity, for every epsilon>0 some neighborhood O of E has |P0(xi)|<epsilon. Bounded total mass, (10), and the boundedness of P0(xi) on T imply

    integral f_t(y)P0(xi)dmu -> 0.                     (11)

But expanding this finite polynomial, (5) and (9) give the same limit as P0(0)D=D>0. Contradiction.

Thus the corner-only case is incompatible with the exact inherited actual-source data.

## Challenge findings, scope and first open arrow

No false or unproved line was found in this reconstructed C chain conditional on the precisely scoped inherited M004, angular-arrival, source-C2 and good-corner facts stated above. The supervisor's informal common-patch sentence needs the fixed-rectangle construction in section 1; that construction supplies the missing uniform constants and continuation route. The product derivative bound in section 4 can be taken explicitly as 16, so the DCT claim does not rely on an unstated tail bound.

This is still an AUTHOR_RESEARCH candidate, not one of the required nonauthor whole-chain first reports and not an acceptance decision. The original whole problem remains unresolved. The first remaining mathematical arrow for the requested N2 package is M: prove mu(Mixed)=0 for the same actual S and source. Reconstructing the complete N2 entrance and resolving X2 remain separate obligations after M/C. This document makes no inference about hidden-fluid equality.

## Reading, grounding and reproducibility

Full bearing bodies reread for this challenge: runtime/SUPERVISOR_NOTICES.md (MATH_002 and MATH_003); R002/results/math/M_GLOBAL_LOG_LIFT_004.md; R003/results/math/M_ANGULAR_ARRIVALS_001.md, M_CORNER_ORIENTATION_005_v2.md and M_HARMONIC_DEFECT_006.md; R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md; R004/results/reviews/source_affine/frozen/M002_v2.md. Their actual workspace-relative paths, SHA256, byte lengths and full-file ranges are in C/runtime/READING_LEDGER.jsonl. Earlier read source and fixed-F bodies remain in that same ledger. The M004 first batched return was truncated and was reread separately in full before use.

Native theorem query SEARCH_004 was saved before invocation and its complete actual return is in runtime/SEARCH_004_RETURN.json. It supplied no applicable theorem; none is imported. The new calculations above are explicit. Reproduce the actual tangent matching, strict normal derivative and common strip, normalization compactness, local divisor PDE coefficient, Taylor recurrence, bounded removable-pole mean, derivative bound 16 and finite polynomial expansion. No computational or numerical certificate is claimed.
