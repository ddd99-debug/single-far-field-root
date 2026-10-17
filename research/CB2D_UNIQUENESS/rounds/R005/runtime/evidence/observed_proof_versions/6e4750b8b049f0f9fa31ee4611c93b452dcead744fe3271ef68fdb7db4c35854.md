# R005 B M010: inverse of the complex plane annihilator and the retained wall constants

Status: AUTHOR_RESEARCH. This is an additional actual PDE/operator calculation after M007-M009. It is not an angular regularity theorem. Main M_PLANE_ANNIHILATED_CURRENT_007, C/PHYSICAL_CAUCHY_AND_GAUGE_001 and C/ANNIHILATOR_CURRENT_AND_PERIOD_011 were read in full before comparing this calculation with their exact source-current failures. The weighted flux and forward-period cancellation in those files are reused, not counted as new uniqueness progress.

## 1. Objects and theorem to be reconstructed

Let G be the connected exterior of one bounded smooth Jordan material, with its material-to-fluid unit normal represented by the complex number n=nu_x+i nu_y. Let O(G) be the vector space of smooth Helmholtz solutions on cl(G) that are outgoing at infinity. Fix the ORIGINAL k>0 and d=(cos alpha,sin alpha). Put

    z=x+iy, w=x-iy, lambda=(ik/2)e^(-i alpha),
    eta=(ik/2)e^(i alpha), lambda eta=-k^2/4,
    p=exp(lambda z+eta w), D_z=partial_z-lambda.

Claim: D_z is a bijection from O(G) onto

    O_0(G)={v in O(G): F_v(d)=0}.                         (1.1)

The fixed far-field convention is exp(i pi/4) exp(ikr)F/sqrt(8pi kr). On incident distributions D_z has multiplier (ik/2)(e^(-i theta)-e^(-i alpha)), which has one simple zero on the circle. Its distributional kernel is therefore exactly span{delta_d}: near that zero reduce to tT=0, and away from it divide by the nonzero multiplier. Thus this complex annihilator isolates the original direction without the delta-prime ambiguity of M008's real annihilator. The coefficient one is still a separate normalization. The exact outgoing inverse is a closed-form primitive with an outgoing normalization. All integer Hankel modes, including zero and negative ones, are retained below. No interior or annular inverse at a resonant k is used.

## 2. Necessity, uniqueness and the global period

The outgoing far field of D_z s is

    F_(D_z s)(theta)=(ik/2)(e^(-i theta)-e^(-i alpha))F_s(theta).

Thus its value at d vanishes. If D_z s=0, the Helmholtz equation gives s_w=eta s as well, since lambda is nonzero. Hence d(s/p)=0 and s=Cp on connected G. Outgoing decay forces C=0. This proves injectivity without a spectral simplification.

For v in O(G) define the smooth complex one-form on the physical exterior

    beta_v=p^(-1)[v dz-lambda^(-1)v_w dw].                (2.1)

Direct differentiation gives d beta_v=0 because v_zw=lambda eta v. For the characteristic current alpha(v,p^(-1)) used in main/C,

    alpha(v,p^(-1))-d(p^(-1)v)=2 lambda beta_v.            (2.2)

On a counterclockwise physical curve, alpha(f,g)=i(g partial_nu f-f partial_nu g)ds. The full outgoing Green representation on a large circle therefore gives

    integral alpha(v,p^(-1))=-i F_v(d),
    integral beta_v=-i F_v(d)/(2 lambda).                 (2.3)

For a Jordan exterior this circle generates the first homology. Hence beta_v has a global single-valued primitive exactly when F_v(d)=0. If chi is such a primitive, s=p chi satisfies

    s_z=lambda s+v,  s_w=eta s-lambda^(-1)v_w,
    s_zw=lambda eta s.                                   (2.4)

Thus s is a Helmholtz solution and D_z s=v. Different primitives add Cp. It remains to prove that precisely one choice is outgoing; a local primitive alone would not pay this requirement.

## 3. Outgoing normalization with every Hankel index

Outside a physical circle write v=sum_(m in Z) b_m H_m^(1)(kr)e^(im theta). The recurrence identity

    partial_z[H_m^(1)(kr)e^(im theta)]
       =(k/2)H_(m-1)^(1)(kr)e^(i(m-1)theta)

holds for all signed m. Therefore an outgoing s with coefficients c_m must satisfy

    c_(m+1)-tau c_m=(2/k)b_m,
    tau=2lambda/k=i e^(-i alpha), |tau|=1.               (3.1)

The original far-field normalization gives F_v(d)=-4i sum_m tau^(-m)b_m. The sum converges absolutely. If it is zero, set

    c_m=-(2/k)tau^m sum_(j=m)^infinity tau^(-(j+1))b_j
       =(2/k)tau^m sum_(j=-infinity)^(m-1)tau^(-(j+1))b_j. (3.2)

These are the same sequence by the complete zero-sum condition. The upper tail controls positive m and the lower tail controls negative m. No average or transition index is discarded.

The resulting outgoing series converges with derivatives on every sufficiently large circle. Here is the necessary high-mode justification. Fix a source-enclosing radius R1. Smoothness of v on that circle gives |b_m H_m(kR1)|<=C_N(1+|m|)^(-N) for each N. The fixed-argument Hankel asymptotic stated in the fully read I/ATOMIC_SOURCE_EXTENSION_001, H_n(x) asymptotic to -(i/pi)(n-1)!(2/x)^n, with H_-n=(-1)^n H_n, bounds these tails by factorially decreasing sequences. For all sufficiently large positive indices the ratio of successive bounds is at most a constant divided by the index; thus each tail in (3.2) is bounded by a fixed multiple of its first such bound. At negative indices use the second expression. Multiplying c_m by H_m(kR), for any R>R1, leaves a geometric factor (R1/R)^|m| times at most a polynomial; the same is true after finitely many radial or angular derivatives. The resulting s_out is outgoing and satisfies (3.1).

By (2.4), s_out/p and any global primitive chi have the same differential beta_v on the outer annulus, so their difference is a constant. Select that constant in the global primitive. It then extends s_out to the whole physical G and is outgoing. Injectivity proves uniqueness. This completes (1.1), including its global topology and infinity condition.

The Hankel asymptotic is used only for this outgoing inverse convergence statement; neither an incoming Hankel norm nor a finite-mode truncation is introduced. The exact recurrence and scalar zero-sum condition precede the estimate.

## 4. The physical boundary operator and the scalar information it loses

Define the complex boundary operator

    B_Gamma v=v_w+lambda n^2 v.                          (4.1)

If U=p+s is the actual zero-wall field and v=D_z U=D_z s, then on that wall

    v=(bar(n)/2)q,  v_w=-lambda(n/2)q,

so B_Gamma v=0. The multiplier bar(n)/2 has modulus one half everywhere; this avoids the vanishing normal factors of the real annihilator ik-d dot grad used in M008.

For a general outgoing v, the counterclockwise tangent is tau_vec=i n and its conjugate is -i bar(n). Restricting (2.1) to the wall gives

    beta_v(tau_vec)=i lambda^(-1)p^(-1)bar(n) B_Gamma v.  (4.2)

If B_Gamma v=0 on the complete inner wall, its period is zero, so (2.3) supplies F_v(d)=0 automatically. The inverse s from (1.1) then exists, and (4.2) says exactly

    s/p=c_Gamma on that wall,                            (4.3)

where c_Gamma is one complex constant. Conversely (4.3) implies B_Gamma v=0. Thus the differential boundary condition retains constancy, but it does NOT retain the value -1 required by the original coefficient-one incidence.

For one fixed obstacle the outgoing kernel of B_Gamma is exactly one dimensional. Indeed (4.3) and exterior Dirichlet uniqueness give s=-c_Gamma s_original, and hence v=-c_Gamma D_z s_original. If c_Gamma=0, then s=0 and v=0. Conversely the actual nonzero D_z s_original lies in the kernel. It is nonzero because otherwise s_original=Cp would be outgoing, hence zero, contradicting p nonzero on the wall. This dimension statement is derived from the actual PDE and includes every resonance; it does not imply angular regularity.

## 5. Two walls and the exact remaining scalar transfer

Now use the original strictly nested pair and work on G_-. A nonzero outgoing v satisfying B_(Gamma-)v=0 is a scalar multiple of the differentiated ORIGINAL inner-obstacle source. If it also satisfies B_(Gamma+)v=0, its unique outgoing inverse has two wall constants c_- and c_+. Along any physical path joining the walls,

    c_+-c_-=integral_path beta_v.                        (5.1)

The path is in the same actual fluid and beta_v is globally exact. There is no separate free constant on the second wall. The original unit source is recovered by the scalar normalization c_-=-1, and the SAME unit source vanishes on the outer wall exactly when

    c_+=c_-=-1.                                         (5.2)

Consequently this operator route reduces the sole-atom exclusion to showing that the original one-dimensional outgoing kernel cannot have both the second boundary condition and zero transfer (5.1). No such inequality or nonzero transfer has been proved here. Replacing (5.2) by two homogeneous boundary equations would silently remove the original amplitude information.

The correspondence is exact in both directions. Given (4.1) on both walls and (5.2), the inverse yields the same p+s, zero on both walls and with s outgoing. Its wall density is the actual q=2n v, not an optimized density. Conversely an original common-data pair supplies all these equations. The first open arrow is therefore the same physical single-atom range disjointness as M007, now displayed as an explicit scalar transfer after the source-specific inverse.

## 6. The transfer is a real scalar after the original forward normalization

There is a further exact simplification, using only this same outgoing s and its complete far field F. Normalize c_-=-1, and suppose the outer differential condition holds so s/p=c_+ there. On any complete wall where s/p=c is constant, the outgoing Green representation gives

    F(d)=-integral_Gamma p^(-1)partial_nu s ds,

because the additional term -ik c integral d dot nu vanishes on a closed curve. The outgoing unweighted flux is therefore

    gamma ||F||_2^2=Im integral_Gamma overline(s)partial_nu s ds
                   =-Im[overline(c) F(d)], gamma=1/(8pi).

Compare c=c_+ with c_-=-1. Since Im F(d)=gamma||F||_2^2>0, F(d) is nonzero, and

    c_+-c_-=t F(d) for a real t.                         (6.1)

This uses the original scattered field only; no extra physical illumination is needed. Set h=U/[p F(d)]. Then h is zero on the inner wall and equals the REAL constant t on the outer wall. Direct differentiation and the preceding Green formula give

    Delta h+2ik d dot grad h=0,
    integral_(Gamma-) partial_nu- h ds
      =integral_(Gamma+) partial_nu+ h ds=-1.             (6.2)

Taking the real part of its complete annular energy identity yields

    integral_A [|grad h|^2+2k d dot Im(overline(h)grad h)]
       =Re integral_(boundary A) overline(h)partial_nA h ds=-t.

Equivalently,

    t=-integral_A [|grad(p h)|^2-k^2|p h|^2].             (6.3)

The source-specific exclusion in this characterization is precisely t!=0. At t=0, p h has zero trace on both walls and belongs to the full resonant eigenspace, for which the displayed quadratic form is exactly zero. Thus deleting the current term or declaring the form positive would remove the permitted annular resonance. This is the already known indefinite gauge energy, now tied to the exact scalar transfer and original forward normalization; it is not claimed as a new coercive estimate.

## 7. Why the earlier current identities do not supply the missing transfer sign

Main M007 and C011 give the exact weighted current and the cancellation of the forward original-plane period for v=D_z U. Equations (2.2)-(2.3) show the inverse meaning of that cancellation: it is precisely the condition for a single-valued inverse, not a contradiction. The surviving original source is carried by the wall constants (5.2).

The positive unweighted radiation flux and zero weighted wall flux remain compatible because their weighted exterior divergence has a nonzero volume-current term. No positivity of that term or of the path integral (5.1) is obtained by the inverse construction. The path integral is complex and cannot be replaced by a positive norm without additional actual-source information.

Native search_005 returned no applicable theorem; none was imported. The proof above uses the full fixed signed-mode identities, ordinary exterior uniqueness, the Jordan-exterior period, and explicit derivatives. The new inverse/boundary-constant characterization is an author result; C, M, N2, X2 and the original uniqueness target receive no status promotion.

Terminal verdict: CHECKPOINT.
