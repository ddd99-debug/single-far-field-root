# R002 A: complete physical geometry does not regularize the entire incoming kernel

RH_MODE=RETHLAS_ONLY. Round R002, role A, author research. This is an exact test of an intermediate claim, not a counterexample to the single-plane target and not a physical matching optimization.

## Tested claim and exact scope

The initial independent report proposed, only as a possible stronger sufficient route, the statement

    For every strictly nested pair of physical smooth Jordan obstacles,
    ker_{D'(S1)}(S_- - S_+) is contained in L2(S1).                 (REG)

This statement quantifies over all angular distributions in the relative kernel. It does not restrict them to the original delta_d. The theorem below disproves (REG) while preserving all of its physical-geometry hypotheses. It also proves that the constructed pair excludes EVERY individual incoming atom, so it cannot be mistaken for a counterexample to the original target.

No source in the original task is changed. The following composite incident field is used only to test (REG), which itself quantifies over composite distributions. The original unit source, both original real phases and original output remain mandatory for any eventual N2 proof.

## Statement

For every preselected k>0 and any reference direction d, there exist strictly nested nonempty bounded simply connected materials D_- and D_+ with real-analytic embedded Jordan boundaries and connected own exteriors, and an even integer M>=4, with the following properties. Write omega_j for the M equally spaced directions starting from d and set

    g_M=(1/M)sum_{j=0}^{M-1}delta_{omega_j},
    u_M(x)=P_{g_M}(x)=(1/M)sum_j exp(ik omega_j dot x).

1. u_M is real-valued, entire and solves (Delta+k^2)u_M=0.
2. u_M is zero on both complete walls, its radial derivative is nonzero on both, and u_M has one strict sign in A=D_+ minus cl(D_-).
3. For the physical scattering operators of these two obstacles, both actual scattered fields for g_M are identically zero.
4. The COMPLETE annulus Dirichlet eigenspace at k^2 has complex dimension one, and

       ker_{D'}(S_- - S_+)=span_C{g_M}.                          (KER)

   Consequently this physical relative kernel contains a non-L2 distribution and contains no nonzero L2 function.
5. No individual atom delta_e, for any direction e, belongs to this relative kernel. Thus the two obstacles have different complete far fields for every unit single plane wave at this k.

All construction steps are analytic estimates. No shape root search or numerical optimization is used.

## Dependencies

The proof uses the defining angular integral and radial ODE for J0, elementary uniform Riemann-sum bounds, the analytic implicit function theorem, outgoing exterior uniqueness, unique continuation, and the elementary first Dirichlet eigenvalue variational argument expanded below. The injection from the physical relative kernel into the complete annulus eigenspace is reconstructed in the proof, not merely cited from the initial report. Native theorem-search results are preserved in `raw/search_004.json`; no returned theorem is imported.

## 1. Two consecutive simple radial zero circles

Let

    v(r)=(1/(2 pi))integral_0^{2 pi}exp(ik r cos t)dt=J0(kr).

It is real and satisfies v''+r^{-1}v'+k^2v=0, v(0)=1. Every positive zero is simple: simultaneous value and derivative zero would give the identically zero ODE solution, contradicting v(0)=1.

There are at least two positive zeros. One direct oscillation check is to put z=kr and w(z)=sqrt(z)J0(z) for z>0. Then

    w''+(1+1/(4z^2))w=0.

Write w=rho sin phi and w'=rho cos phi, locally choosing a continuous angle. The pair never vanishes simultaneously, and

    phi'=[w'^2+(1+1/(4z^2))w^2]/(w^2+w'^2)>=1.

The angle therefore crosses successive multiples of pi as z increases. Let 0<r_1<r_2 be the first two positive zeros of v. Since they are simple and v starts positive, v is negative between r_1 and r_2.

Choose eta>0 so small that r_1-eta>0, r_1+eta<r_2-eta, and v' has constant nonzero sign on each interval

    I_i=[r_i-eta,r_i+eta], i=1,2.

Let c>0 be a lower bound for |v'| on I_1 union I_2, let sigma>0 be the minimum of |v| at their four endpoints, and let mu>0 be the minimum of -v on [r_1+eta,r_2-eta]. These are positive by compactness and the strict sign. Set L=r_2+eta.

## 2. Uniform C1 approximation by a finite atomic source

Let M be even. Opposite direction terms are complex conjugates, so u_M is real. Every term is an entire Helmholtz solution, so their sum is also.

For a 2 pi-periodic C1 function f, partitioning the circle into M equal intervals gives the explicit estimate

    |(1/M)sum_j f(2 pi j/M)-(1/(2 pi))integral f|
       <= (pi/M) sup|f'|.

Indeed, on each interval beginning at its quadrature node the pointwise error is at most sup|f'| times the distance to that node; integration gives half the interval length as the average distance. The same estimate applies after an arbitrary angular shift.

For f(t)=exp(ik r cos(t-theta)), r<=L, its angular derivative is bounded by kL. For its radial derivative ik cos(t-theta)exp(ik r cos(t-theta)), the angular derivative is bounded by k+k^2L. Hence uniformly for all theta and 0<=r<=L,

    |u_M(r,theta)-v(r)| <= pi k L/M,
    |partial_r u_M(r,theta)-v'(r)| <= pi(k+k^2 L)/M.             (APP)

Choose any even M>=4 so large that

    pi k L/M < min(sigma,mu)/2,
    pi(k+k^2 L)/M < c/2.                                      (M)

This is an explicit exact selection rule in terms of the preceding positive constants; no numerical approximation to the roots is required.

## 3. Actual analytic Jordan walls and their complete shell

For each theta and each i, (APP) and (M) show that u_M has opposite signs at the endpoints of I_i and that its radial derivative has the fixed sign of v' throughout I_i. The intermediate value theorem and strict monotonicity give a unique root

    r=r_{i,M}(theta) in I_i.

Because u_M is real analytic and partial_r u_M is nonzero there, the analytic implicit function theorem gives a real-analytic periodic function r_{i,M}(theta). Local analytic branches agree globally by uniqueness. Each positive radial graph is an embedded real-analytic Jordan curve, with nonvanishing tangent and no self intersection. Put

    D_i={r exp(i theta):0<=r<r_{i,M}(theta)}.

The notation includes the origin. These are nonempty bounded connected star-shaped open materials; their full boundaries are exactly the radial graphs, and each own exterior is connected. The strict separation of I_1 and I_2 gives cl(D_1) contained in D_2. Set D_-=D_1, D_+=D_2.

The sign of u_M on the complete shell is negative. On the middle radial interval this follows from the C0 bound and -v>=mu. Between the inner root and r_1+eta it follows from the negative radial derivative. Between r_2-eta and the outer root it follows from the positive radial derivative and the zero outer endpoint. These three regions cover the shell for every theta.

The actual normal derivative is nonzero on each wall. Along a graph r=r_i(theta), differentiating u_M(r_i(theta),theta)=0 gives partial_theta u_M=-r_i' partial_r u_M. Thus

    partial_nu u_M
       =partial_r u_M sqrt(1+(r_i'/r_i)^2),

with the normal directed from the material to its exterior. No free source density has been chosen.

## 4. Genuine physical scattering and a simple complete shell eigenvalue

For the incident field P_{g_M}=u_M, take the actual total field to be u_M restricted to either own exterior and take s=0. The Helmholtz equation, complete zero wall, and outgoing condition for s all hold exactly. Exterior uniqueness identifies this with the physical solution. Therefore both far fields are zero and both scattering matrices satisfy

    S_- g_M=S_+ g_M=g_M.

In the shell, w=-u_M is strictly positive, lies in H1_0(A), and solves -Delta w=k^2 w. Let e_1>=0 be a first Dirichlet Rayleigh minimizer. Compactness of the embedding H1_0(A)->L2(A) gives a minimizer; replacing it by its absolute value preserves the Rayleigh quotient. Interior elliptic regularity and the strong maximum principle give e_1>0 in connected A. Testing the two eigenvalue equations against each other gives

    (lambda_1(A)-k^2)integral_A w e_1=0.

The integral is positive, so lambda_1(A)=k^2.

For completeness, this eigenvalue is simple. If a real eigenfunction z at lambda_1 changes sign or has an interior zero, |z| is also a Rayleigh minimizer and hence a nonnegative weak solution, which is strictly positive by the same maximum principle unless zero. This contradicts an interior zero. Given two independent real eigenfunctions, subtract a scalar multiple so that the result vanishes at a chosen interior point; it is nonzero by independence, a contradiction. Thus the real eigenspace, and hence the complex eigenspace after complexification, has dimension one. No other resonant mode has been discarded.

## 5. Exact distributional common-data kernel

Let g be any distribution in ker(S_- - S_+). The scattered-field difference has zero far field and is outgoing outside both obstacles, so exterior uniqueness gives U_{-,g}=U_{+,g} on G_+. Their common trace at Gamma_+ is zero. Together with the own inner wall, this places U_{-,g}|A in the COMPLETE shell eigenspace, now known to have dimension one.

This restriction map is injective. If the restriction is zero, unique continuation in the connected G_- gives U_{-,g}=0 there. Thus P_g=-s_{-,g} is outgoing in the exterior while being entire in the plane. The whole-plane flux identity and outgoing uniqueness force P_g=0. For all signed integers m, its angular expansion has coefficient 2 pi i^m J_m(kr)g_m; hence g_m=0 and g=0.

The relative kernel therefore has dimension at most one, and it contains the nonzero g_M. This proves (KER). A nonzero scalar multiple of g_M has M distinct atoms with nonzero weights. It is not L2, and it is not an individual atom. Thus (REG) is false for complete physical geometry, while delta_e is excluded for every e in this example.

## What this adds beyond the initial abstract stress test

The second scattering operator here comes from an actual smooth Jordan obstacle, the nesting is actual, the wall densities are actual, and the entire shell eigenspace has been determined. The input is a finite atomic standing wave rather than the original one atom. This difference is the exact scope boundary: a theorem excluding the sole atom can remain true even though every nonzero vector in the common-data space is singular.

In particular, an attempted physical proof of N subset L2 for all nested pairs would be false. A successful proof must exploit the special singular support and full correlated source of delta_d, together with its independent conjugate phase. The current construction has Tg_M=g_M and a one-dimensional real phase space, so it does not satisfy the original two-phase consequence. No claim has been made that it does.

## First open arrow and reproducibility

One first open arrow: prove that complete physical nested geometry excludes the SPECIFIC unit atom delta_d, while allowing singular composite incoming vectors such as g_M. Neither blanket angular regularity nor a no-return theorem for every distribution can supply this arrow.

To reproduce, choose the first two positive zeros of the defining J0 integral, choose eta and positive constants as above, choose any even M satisfying (M), and follow the uniform estimates and analytic implicit function theorem. No root fitting, numerical residual or optimized pair is involved. The actual fields, normal derivatives, complete shell spectrum and exact relative kernel are all justified by the displayed formulas.

Terminal verdict for the original assigned exclusion: CHECKPOINT.
