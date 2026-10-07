# Finite multi-window Poisson fields: exact tests beyond two kernels

Status: AUTHOR_CANDIDATE_UNVERIFIED. This document contains exact auxiliary-model theorems and an interval-certified coefficient, not an original equal-far-field counterexample. No native verifier has been launched by this helper. Earlier frozen files are unchanged.

## 1. Fixed model and independence of its source coefficients

Fix k>0 and a nonresonant ball radius R, meaning j_l(kR)!=0 for every integer l>=0. For distinct boundary points q_j=R omega_j, define the real interior Helmholtz Poisson kernels

    K_j(x)=1/(4 pi R^2) sum_(l>=0)(2l+1)
             [j_l(k|x|)/j_l(kR)]P_l(xhat dot omega_j),
    F(x)=sum_(j=1)^N c_j K_j(x),

where c_j are complex numbers, at least one of them nonzero. Active points are those with c_j!=0. All statements below concern these exact infinite series. Their convergence with every derivative on compact subsets of B_R follows from the fixed-argument large-order ratio j_l(kr)/j_l(kR)=(r/R)^l[1+O(1/l)].

The radial boundary trace in distributions on S_R is

    F|_(S_R)=mu:=sum_j c_j delta_(q_j).                       (1.1)

For completeness, pair the spherical expansion with a smooth test function on S_R. Its harmonic coefficients decrease faster than every power. The ratio j_l(kr)/j_l(kR) tends to one as r increases to R and is uniformly bounded over l and over r in a fixed inner collar: the large-l ratios are bounded by C(r/R)^l, and the finitely many remaining denominators are nonzero. The addition formula and dominated summation therefore give the test function's value at q_j, proving (1.1).

The kernels are linearly independent. A zero combination would have zero distributional trace; isolated atoms at distinct points have independent coefficients. Thus coefficients not all lying in one real line in C give linearly independent real and imaginary fields. This confirms that the multi-point question is about two genuine eigenfields, not a disguised constant-phase field.

## 2. Exact four-point failure of the no-surface-patch premise

Choose a,b>0 with a^2+b^2=R^2 and take

    q_1=(a,0,b),   q_2=(a,0,-b),
    q_3=(-a,0,b),  q_4=(-a,0,-b),
    (c_1,c_2,c_3,c_4)=(1,-1,i,-i).

All four points are distinct, and the coefficients are not co-phase. Reflection S(x,y,z)=(x,y,-z) preserves the ball and its Helmholtz kernel, so

    K_R(Sx,Sq)=K_R(x,q).

Since S swaps q_1,q_2 and swaps q_3,q_4, the exact field

    F=(K_1-K_2)+i(K_3-K_4)

is odd under S. It vanishes identically on the entire disk B_R intersect {z=0}.

This is a nontrivial field by section 1 and is an exact counterexample to extending the two-kernel assertion "no smooth two-dimensional zero patch" to arbitrary finite N. Its zero set has positive two-dimensional measure, and its complement in the ball is disconnected. It does not supply a compact closed zero surface or a bounded domain compactly contained in B_R with zero on its entire boundary. Nor are these arbitrary complex coefficients asserted to equal the physically constrained small-window coefficients of one prescribed incident plane wave.

## 3. All finite point combinations exclude every interior spherical zero surface

For any finite collection of active points and any nonzero coefficients, F cannot vanish on the whole boundary of a ball B_b(p) whose closure lies in B_R. This conclusion does not require the coefficients to be non-co-phase.

Suppose it did. Expand the regular Helmholtz solution in spherical harmonics about p inside that ball. A zero boundary trace leaves only degrees l with j_l(kb)=0. There are finitely many such degrees: the centrifugal contribution to the radial Rayleigh quotient excludes l(l+1)>(kb)^2. Consequently F in B_b(p) is a finite sum of regular spherical waves j_l(k|x-p|)Y_lm((x-p)/|x-p|).

Each of these waves extends to an entire real-analytic Helmholtz solution on R^3. Indeed its regular power series is the homogeneous harmonic polynomial |x-p|^l Y_lm times an everywhere-convergent power series in |x-p|^2. Let E be the resulting entire finite sum. Unique continuation on B_R makes F=E there. Taking their radial traces on S_R equates the finite atomic distribution (1.1) with the smooth function E|S_R. Test near one active atom with smooth bumps shrinking to that atom: the smooth integral tends to zero while the atom's coefficient does not. This is impossible.

This familiar entire-extension mechanism is retained as a precise baseline. It excludes spheres of arbitrary center; it does not exclude nonspherical closed surfaces.

## 4. Three or more active points exclude centered-axis rotational zero domains

Let Omega be a nonempty bounded open set with closure compactly contained in B_R, invariant under all rotations about a line through the origin. Suppose F=0 pointwise on the whole topological boundary of Omega. Then every active source point q_j must lie on that axis. In particular, at most two active points are possible. Thus N>=3 active separated points exclude every such rotationally invariant whole-zero-boundary domain, regardless of their coefficient phases.

No smooth boundary is needed here. The pointwise zero condition and bounded gradient of F near closure(Omega) give |F(x)|<=L dist(x,Omega^c). Multiplying by a distance cutoff zero at distance <=h and one at distance >=2h approximates F|Omega in H1 by functions compactly supported in Omega: its extra derivative is bounded by 2L in an inner strip whose volume tends to zero. Hence F|Omega belongs to H1_0(Omega). Its zero extension is nonzero, by analytic continuation, and its Dirichlet energy equals k^2 times its L2 norm.

Rotate coordinates so the axis is the z-axis, and write L=x partial_y-y partial_x. Rotational Fourier projections F_m on Omega remain in H1_0(Omega) and solve the same Dirichlet eigenvalue equation. If F_m is nonzero, its angular derivative is i m F_m. The cylindrical-coordinate angular energy gives

    k^2 ||F_m||_2^2 = ||grad F_m||_2^2
                       >= (m^2/R^2)||F_m||_2^2.

Thus F_m=0 for |m|>kR. Fourier reconstruction in L2, followed by smooth interior regularity, gives a finite azimuthal expansion on Omega. With M=floor(kR), the polynomial differential operator

    P(L)=product_(m=-M)^M (L-i m)

annihilates F there. The operator L commutes with the Helmholtz operator, so P(L)F is another Helmholtz solution on B_R. Unique continuation makes it zero on all B_R.

Because this axis passes through the ball center, L is tangential to S_R and commutes with the radial distributional trace. Therefore

    P(L)mu=0 on S_R.                                         (4.1)

At an off-axis active atom q, choose a small boundary chart containing no other source, with an orbit coordinate s so that L=partial_s. The highest term of P(L)delta_q is a nonzero derivative of the delta distribution of order deg(P). It cannot be canceled by its lower-order derivatives: test with a cutoff times s^(deg(P)) whose derivatives of lower order vanish at q. Equation (4.1) therefore forces that atom's coefficient to be zero. All active atoms must be on the axis, whose intersection with S_R consists of only two points.

The restriction to axes through the outer ball center is explicit. For an offset axis, L is not tangential to S_R, so the trace step above is not justified. No offset-axis or arbitrary-shape conclusion is inferred.

## 5. A rigorous three-point resonant test without symmetry assumptions on the zero surface

We now examine a specific non-co-phase three-point family. Scaling y=kx reduces the derivation to k=1: the physical kernel transforms by K_R^k(x,R omega)=k^2 K_(kR)^1(kx,kR omega). This nonzero factor does not change zero sets.

Set phi_j=2 pi j/3 for j=0,1,2, omega_j=(cos phi_j,sin phi_j,0), and c_j=exp(i phi_j). Define the exact field F_R=sum_j c_j K_R(.,R omega_j). Its active points form an equatorial regular triangle. The field is zero on the z-axis since sum_j c_j=0, and is even in z.

Let a be the first positive zero of j_1 and R_* its second positive zero:

    a in (pi,3pi/2),           R_* in (2pi,5pi/2).

For every fixed 0<s<R_* there is a punctured neighborhood of R_* consisting of nonresonant radii such that F_R has no embedded C2 zero-surface patch through any point (0,0,z) with |z|<=s. Consequently there is no bounded smooth whole-zero-boundary domain compactly contained in B_s that intersects the z-axis. Choosing a<s<R_*, in particular there is no smooth radial-graph zero surface sufficiently close to S_a. No symmetry of the hypothetical surface or domain is assumed.

### 5.1 Exact transverse coefficients

Write w=x+i y. For real z>0 and small w, direct Taylor expansion of the spherical kernel gives

    F_R(x,y,z)=A_R(z)w+B_R(z)conjugate(w)^2+O(|w|^3),

where A_R,B_R are real and

    A_R(z)=3/(8 pi R^2 z) sum_(l>=0)(2l+1)
                       [j_l(z)/j_l(R)]P_l'(0),
    B_R(z)=3/(32 pi R^2 z^2) sum_(l>=0)(2l+1)
                       [j_l(z)/j_l(R)]P_l''(0).              (5.1)

The formulas extend evenly and analytically to z=0. To check the coefficients, use

    sum_j exp(i phi_j) cos(phi-phi_j)=(3/2)exp(i phi),
    sum_j exp(i phi_j) cos(phi-phi_j)^2=(3/4)exp(-2i phi).

The common constant term and its radial variation cancel because sum_j c_j=0. All series and expansions here converge with the required derivatives on compact interior sets.

Only odd l contribute to A_R and only even l contribute to B_R. The l=1 pole gives, uniformly with its derivatives on every |z|<=s<R_*,

    j_1(R) A_R(z) -> [9/(8 pi R_*^2)] j_1(z)/z.              (5.2)

The right side has nonzero value at zero and simple zeros only at z=+a and z=-a inside (-R_*,R_*). The pole-free remainder is uniformly bounded by the same finite-degree separation and geometric large-degree convergence used for the Poisson series. No other degree is resonant at R_*; this is certified below for l<=7 and follows from l(l+1)>=72>R_*^2 for l>=8. Thus B_R extends continuously with its derivatives through R=R_* near z=+a and z=-a.

### 5.2 The exact nonvanishing input

The companion `triangle_axis_certificate.py` uses Arb interval arithmetic at 768-bit precision, brackets a and R_* by exact rational endpoints, evaluates the finite sum through l=100, and adds an explicit bound for the full infinite tail. Its saved result is

    S_2 := sum_(l>=0)(2l+1)[j_l(a)/j_l(R_*)]P_l''(0)
          in [-204.1374041079744528 +/- 1.61e-17],
    B_(R_*)(a) in [-0.005055530203761867638 +/- 4.43e-22].     (5.3)

In particular B_(R_*)(a)!=0; evenness gives the same value at -a. Section 6 supplies the analytic certificate bounds and the exact software boundary. This is not a small-residual claim.

By (5.2), every zero of A_R in the fixed interval |z|<=s, for sufficiently close R, lies in a small neighborhood of +a or -a and is simple. Where these neighborhoods intersect that interval, A_R' is nonzero by C1 convergence after multiplication by the nonzero scalar j_1(R). Continuity and (5.3) make B_R nonzero at all those zeros.

### 5.3 Why every smooth surface is excluded at the axis intersection

At an axis point with A_R(z_0)!=0, the real derivative of F_R has rank two, so its kernel is one-dimensional. A two-dimensional zero surface cannot have its tangent plane in that kernel.

At an axis point where A_R(z_0)=0, put t=z-z_0, A'=A_R'(z_0), B=B_R(z_0). These are nonzero real numbers. The two real quadratic leading terms of the exact field are

    P(x,y,t)=A' t x+B(x^2-y^2),
    Q(x,y,t)=A' t y-2Bxy=y(A't-2Bx).                        (5.4)

They have no common real linear factor. P is not divisible by y, since P(x,0,t)=x(A't+Bx). Nor is it divisible by A't-2Bx: substituting t=2Bx/A' gives B(3x^2-y^2), which is not the zero polynomial.

If a C2 zero surface passed through this point, its two-dimensional tangent plane would make both homogeneous quadratics vanish identically, by evaluating the Taylor expansion on curves with each tangent vector. A polynomial vanishing on a real linear plane is divisible by that plane's defining linear form. This contradicts (5.4). Therefore no such zero-surface patch exists. This tangent-plane argument does not presume C3 symmetry, a horizontal tangent plane, or rotational symmetry of the surface.

Every smooth bounded domain inside B_s that intersects the z-axis has a boundary point on that axis: take an endpoint of any bounded connected interval in its intersection with the axis. Its smooth boundary would provide the excluded local patch. This completes the claimed three-point exclusion.

Off-axis domains, including toroidal candidates avoiding the axis, are not excluded by this argument. Neither are arbitrary finite-N coefficient choices or simultaneous limits outside the stated neighborhoods.

## 6. Mathematical and computational certificate details

The script brackets roots of f(z)=sin z-z cos z. On the initial rational intervals [4.4,4.6] and [7.7,7.8], the derivative f'(z)=z sin z has a strictly fixed sign; the endpoint signs are opposite. It performs 180 exact-rational bisection steps, checking all signs in Arb. The bracketed roots lie in the two indicated tan z=z intervals. The intervals and all rational endpoints are saved in the JSON result.

For l=0,2,3,4,5,6,7, Arb proves j_l(R_*)!=0. For all l>=8, the centrifugal Rayleigh bound excludes a zero at this radius since l(l+1)>=72>R_*^2. The simple j_1 zero is the only pole. The script evaluates j_l(z)=sqrt(pi/(2z)) J_(l+1/2)(z) with Arb's Bessel function enclosures; all even denominators in the finite sum are checked not to contain zero.

For even l,

    P_l(0)=(-1)^(l/2) binomial(l,l/2)/2^l,
    P_l''(0)=-l(l+1)P_l(0),

and odd terms vanish. These coefficients are exact rationals. For l>=M=101, the alternating spherical-Bessel power series is

    j_l(z)=z^l/(2l+1)!! * S_l(z),
    1-z^2/[2(2l+3)] <= S_l(z) <=1,

because its first ratio is less than one for all relevant z and subsequent ratios decrease. Let a_+ be the rational upper endpoint for a and R_-,R_+ the endpoints for R_*. Set

    q=a_+/R_- <1,
    C=1/[1-R_+^2/(2(2M+3))].

Then 0<j_l(a)/j_l(R_*)<=C q^l for every l>=M. Also |P_l''(0)|<=l(l+1). Therefore the absolute tail is at most

    C sum_(l=M)^infinity (2l+1)l(l+1)q^l.

The program evaluates this positive series exactly as a rational expression in q using the geometric moments of t^0,t^1,t^2,t^3 for l=M+t. Its outward-rounded upper bound is less than 1.039e-17. Adding this symmetric interval to the finite Arb sum proves (5.3).

The actual installed runtime is Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0; the program records these values. The [FLINT real hypergeometric documentation](https://flintlib.org/doc/arb_hypgeom.html) and [python-flint real-ball documentation](https://python-flint.readthedocs.io/en/latest/arb.html) were opened to check the real-ball Bessel interface and enclosure conventions. These online pages describe newer documentation versions; no installation update or claim of a latest local version is made.

The program certifies only the indicated auxiliary coefficient and root/nonresonance data. It does not certify a physical scattering solution, a full closed-surface exclusion without this proof, a Lean theorem, or an equal-data counterexample. Its JSON explicitly states `native_verifier_run=false` and `original_counterexample=false`.

## 7. Physical and original-goal boundary

The actual small-window coefficient for one prescribed incident plane wave is proportional to g_R(q_j) times a positive aperture-size factor. The coefficient choices in sections 2 and 5 were deliberately free auxiliary-model choices. They are not asserted to be realizable by adjusting the physical windows under the fixed incidence. The centered-axis exclusion of section 4, however, applies to every choice of active complex coefficients and hence also to any physically obtained ones when that limited geometric hypothesis on the proposed zero domain holds.

The following general question remains open in this subtask: can a finite combination of N>=3 real interior ball Poisson kernels, with non-co-phase coefficients, have a compact nonspherical closed smooth zero surface that avoids the tested symmetry and axis-intersection conditions? No proof or exact construction is supplied for that unrestricted question. The four-point plane shows that the two-kernel no-patch premise genuinely fails; the interval-certified triangle test and finite-source rotational obstruction show why particular natural constructions still fail.

## 8. Source and verification scope

The spherical definitions, recurrences and fixed-argument asymptotics use the primary [NIST DLMF 10.47](https://dlmf.nist.gov/10.47), [10.51](https://dlmf.nist.gov/10.51), and [10.19](https://dlmf.nist.gov/10.19). Analytic continuation can be reduced to the harmonic lift exp(kt)F(x); [Hunter's PDE notes, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) give harmonic analyticity and continuation. The finite-energy Fourier argument and every model-specific algebraic/certificate step are written out above.

A targeted public search for finite-point Helmholtz Poisson/common-nodal-surface results returned no directly applicable complete theorem. No uninspected secondary result or genericity assertion is imported. The prior two-kernel and physical-vortex statements were read for their precise limits, not as an instruction that the N>=3 question was already settled. This complete candidate awaits a separate fresh native check by the root controller.
