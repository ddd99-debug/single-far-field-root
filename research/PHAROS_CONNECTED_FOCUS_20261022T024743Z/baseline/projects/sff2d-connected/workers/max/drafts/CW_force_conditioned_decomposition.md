# Exact reduction of the force-conditioned finite-weight pressure problem

Status: ACCEPTED as native fact `f6548348a72fbee7` on 2026-10-21. This is an exact decomposition for C_W, not a proof or a counterexample to C_W and not a uniqueness theorem. Verifier run: `20261021T105645Z_77601155bf1f`; no errors or gaps.

## Statement

Fix a real number k>0 and a unit vector d in R^2. Let D and Omega be nonempty bounded connected open subsets of R^2 with C-infinity one-sided embedded boundaries, connected complete boundaries and connected complete exteriors. Assume closure(D) is contained in Omega. Set Gamma=boundary(D), Sigma=boundary(Omega), and A=Omega\closure(D). For j in {D,Omega}, let U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: (Delta+k^2)U_j=0 in G_j=R^2\closure(j), U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld condition. The two problems use the same coefficient-one incident plane wave. Let nu_j point from j into G_j, let q_j=partial_nu_j U_j, and let Q_j=(Re q_j,Im q_j)^T. Let

    F_j(theta)=lim_(r->infinity) sqrt(r) exp(-ikr) s_j(r theta),
    c_k=exp(i*pi/4)/sqrt(8*pi*k),
    M_j=int_(S^1) (d-theta)|F_j(theta)|^2 dtheta.

The measure dtheta is ordinary angular arclength. For each real tau and a in S^1 define the real symmetric matrix

    P_j(tau,a)=int_(boundary j) exp(2tau a.x)(a.nu_j)Q_j Q_j^T ds,
    DeltaP(tau,a)=P_Omega(tau,a)-P_D(tau,a).

Allowing negative tau here only extends the mathematical weight; it changes no physical field. For a real symmetric 2 by 2 matrix B define

    tr(B)=B_11+B_22,
    chi(B)=B_11-B_22+2i B_12.

Let H=(Re U_D,Im U_D)^T on closure(A). On Sigma choose either smooth unit tangent ell and the corresponding arclength derivative partial_s, and put

    T=H|Sigma, N=partial_nu_Omega H|Sigma,
    Q=Q_Omega, S=partial_s T,
    xi=a.x, alpha=a.nu_Omega, beta=a.ell.

For this a set

    S_a=2(partial_a H)(partial_a H)^T
          -sum_(m=1)^2 (partial_(x_m)H)(partial_(x_m)H)^T+k^2 HH^T  on A,
    E_a=alpha(NN^T-QQ^T-SS^T+k^2 TT^T)+beta(NS^T+SN^T)  on Sigma.

Reversing ell changes both beta and S, so E_a does not depend on that choice. Matrix integrals below are entrywise. Write B positive definite (respectively semidefinite) if b^T B b>0 (respectively >=0) for every nonzero real b.

Then the following exact reduction holds.

1. The complete zero-weight matrix has the two encodings

       tr P_j(0,a)=-2k^2 a.M_j,
       chi P_j(0,a)=-2ik(a.d) F_j(-d)/c_k.                 (1)

   Consequently the condition

       DeltaP(0,a)=0 for every a in S^1                 (Z)

   is equivalent to the following four real scalar equalities:

       F_Omega(-d)=F_D(-d),    M_Omega=M_D.              (2)

   It is also equivalent to DeltaP(0,e_1)=DeltaP(0,e_2)=0 for the two standard coordinate unit vectors. No assertion of compatibility or incompatibility of (2) with strict nesting is included.

2. For every real tau, with no condition (Z),

       DeltaP(tau,a)=2tau int_A exp(2tau xi) S_a dx
                       -int_Sigma exp(2tau xi) E_a ds. (3)

   In particular, DeltaP(0,a)=-int_Sigma E_a ds. Under (Z), for every nonzero real tau,

       DeltaP(tau,a)/(2tau)
          =int_A exp(2tau xi) S_a dx
             -int_Sigma rho_tau(xi) E_a ds,             (4)
       rho_tau(t)=(exp(2tau t)-1)/(2tau).

   Thus under (Z), positive definiteness at a specified tau>0 is exactly positive definiteness of the right-hand side of (4), with the actual traces T,N,Q,S retained.

3. Define the first pressure-moment matrix

       K(a)=int_Sigma (a.x)(a.nu_Omega)Q_Omega Q_Omega^T ds
                 -int_Gamma (a.x)(a.nu_D)Q_D Q_D^T ds. (5)

   Its exact bulk and boundary expression, even without (Z), is

       K(a)=int_A S_a dx-int_Sigma xi E_a ds.           (6)

   Under (Z),

       DeltaP(tau,a)=2tau K(a)+O(tau^2)                 (7)

   in matrix operator norm as tau tends to zero. For each fixed a put m(a)=tr K(a) and z(a)=chi K(a). The eigenvalues of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. Therefore:

   - if DeltaP(tau,a) is positive definite for every tau>0, then m(a)>=|z(a)|;
   - if m(a)>|z(a)|, then DeltaP(tau,a) is positive definite for all sufficiently small tau>0;
   - if m(a)<|z(a)|, there is one nonzero real phase vector b for which b^T DeltaP(tau,a)b<0 for all sufficiently small tau>0.

   The first case gives only a necessary condition. Under (Z) adding any real constant to xi in (5) does not change K(a).

4. The stronger condition T=0 on the entire Sigma gives

       DeltaP(tau,a)=4tau int_A
          partial_a(exp(tau a.x)H)
          partial_a(exp(tau a.x)H)^T dx,
          tau>0, a in S^1,                              (8)

   and this matrix is positive definite. Condition (Z) alone is used only to cancel int_Sigma E_a in (4); no conclusion T=0 or sign for the remaining spatial moment is asserted.

These statements retain all physical source modes and require no spectral multiplicity, nonresonance, convexity, source nonvanishing at points, or equality of the full far fields.

## Proof

### A. Complete outgoing Green pairings and the four zero-weight observables

We first compute in the stated far-field convention, for one of the two actual obstacles, denoted j. Its material normal is nu and its source is q. The outgoing fundamental solution is

    Phi_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Delta_x+k^2)Phi_k(x,y)=-delta_y(x).

Its large-distance expansion for y in a fixed compact set is

    Phi_k(r theta,y)=c_k r^(-1/2)exp(ikr)exp(-ik theta.y)+O(r^(-3/2)),

with differentiated expansions uniform in theta and y on the compact source wall. The exterior Green representation for a smooth outgoing solution z with boundary value f=z|boundary(j) and material-normal derivative g=partial_nu z is

    z(x)=int_(boundary j)[f(y)partial_(nu_y)Phi_k(x,y)-Phi_k(x,y)g(y)]ds_y.

This follows by Green's second identity between the material wall and a large circle, with the small circle around x retained to use the sign (Delta+k^2)Phi=-delta. The outer-circle terms cancel for two outgoing functions as its radius tends to infinity. Hence if H_z is the far field of z,

    H_z(theta)/c_k=int_(boundary j)
            [-ik(theta.nu)f-g]exp(-ik theta.y)ds_y.      (9)

For the actual field, the same representation and the interior Green identity for the entire plane p give U_j=p-int Phi_k q, and consequently

    F_j(theta)/c_k=-int_(boundary j)exp(-ik theta.y)q(y)ds_y.

The compact-wall representations justify the outgoing field expansions and their first derivatives used below. They involve the complete density, without an angular truncation.

At the material wall the scattered field s_j has value -p. Apply Green's identity to z and s_j, both outgoing. The boundary pairing equals the pairing on a large circle with outward radial normal. On that circle the leading terms in z partial_r s_j-s_j partial_r z cancel. The remainders are O(r^(-2)) before arclength integration, and their integrals tend to zero. Thus

    int_(boundary j)(f partial_nu s_j-s_j g)ds=0.

Using s_j=-p and q=partial_nu p+partial_nu s_j, we obtain

    int f q=int(f partial_nu p-p g)=H_z(-d)/c_k.        (10)

The last equality is (9) at theta=-d.

For the pairing with conjugate(s_j), the large-circle integral instead has limit

    lim_(R->infinity) int_(|x|=R)
           [z partial_r conjugate(s_j)-conjugate(s_j)partial_r z]ds
        =-2ik int_(S^1) H_z(theta)conjugate(F_j(theta))dtheta.

Indeed the two differentiated leading factors are -ik and +ik, the product of the two r^(-1/2) amplitudes cancels the arclength factor R, and the integrated remainders tend to zero. Green's identity on the exterior truncation has inner normal -nu, so the material-normal pairing equals this circle limit. Since conjugate(s_j)=-conjugate(p) at the material wall, (9) at theta=d then gives

    int f conjugate(q)=H_z(d)/c_k
                 -2ik int_(S^1)H_z conjugate(F_j).      (11)

Every integral without an indicated boundary in (10)-(11) is over boundary(j). This calculation fixes the normalization and both signs directly.

For a real unit a, use the outgoing field

    z=(partial_a-ik(a.d))s_j
      =(partial_a-ik(a.d))U_j.

The second equality holds because this differential operator annihilates the original p. On the material wall U_j=0 and its tangential derivative is zero, so f=(a.nu)q. Differentiating the complete compact-source representation at infinity shows

    H_z(theta)=ik(a.(theta-d))F_j(theta).

Substituting this expression in (11) gives

    int_(boundary j)(a.nu)|q|^2 ds
        =2k^2 int_(S^1)(a.(theta-d))|F_j(theta)|^2dtheta
        =-2k^2 a.M_j.

Substituting it in (10) gives

    int_(boundary j)(a.nu)q^2 ds=-2ik(a.d)F_j(-d)/c_k.

The trace of Q_j Q_j^T is |q|^2, and its chi-encoding is q^2. This proves (1).

For any real symmetric B, direct solution for its three entries gives

    B=(1/2)[[tr(B)+Re chi(B), Im chi(B)],
             [Im chi(B), tr(B)-Re chi(B)]].             (12)

Consequently B=0 if and only if both encodings vanish. From equality of the traces for all a we get M_Omega=M_D. Taking a=d in equality of chi gives F_Omega(-d)=F_D(-d), because k and c_k are nonzero. Conversely (2) makes both encodings of DeltaP(0,a) zero for every a. Finally P_j(0,a) is linear in the two components of a, so the two coordinate directions are equivalent to all directions. This proves part 1.

### B. The actual mismatch stress and its centered exponential moment

Fix a real column vector b=(b_1,b_2)^T and put h=b^T H on A. It solves (Delta+k^2)h=0. Write t=b^T T, n=b^T N, q=b^T Q, and s=b^T S on Sigma. These are real scalar functions. This use of real phases makes no outgoing assertion about h by itself.

Define a two by two tensor in the spatial coordinate indices i,j by

    sigma_ij(h)=2(partial_i h)(partial_j h)
                   -delta_ij(|grad h|^2-k^2 h^2).

Here delta_ij is the Kronecker symbol. Differentiating and summing over i yields

    sum_i partial_i sigma_ij(h)
       =2(Delta h)(partial_j h)
           +2 sum_i(partial_i h)(partial_i partial_j h)
           -2 sum_i(partial_i h)(partial_j partial_i h)
           +2k^2 h(partial_j h)=0.                     (13)

For a constant unit a and an outward domain normal n_A, its traction contracted with a is

    a.sigma(h)n_A
       =2(partial_a h)(partial_(n_A)h)
              -(a.n_A)(|grad h|^2-k^2 h^2).             (14)

The boundary of A has n_A=-nu_D on Gamma and n_A=nu_Omega on Sigma. At Gamma the Dirichlet value h is zero and its tangential derivative is zero, so (14) is

    -(a.nu_D)(b^T Q_D)^2.

At Sigma, grad h=nu_Omega n+ell s and partial_a h=alpha n+beta s. Substitution in (14) gives

    alpha(n^2-s^2+k^2t^2)+2beta n s
       =alpha q^2+b^T E_a b.                           (15)

This explains all terms in E_a, including the actual normal difference, the tangential derivative, and their cross products. In particular n-q is the real phase of the actual normal difference, rather than a freely prescribed density.

Apply the divergence theorem to the vector with components

    exp(2tau a.x) sum_j sigma_ij(h)a_j.

Using (13), its divergence is

    2tau exp(2tau a.x) sum_(i,j) a_i sigma_ij(h)a_j
       =2tau exp(2tau a.x)[2(partial_a h)^2-|grad h|^2+k^2h^2]
       =2tau exp(2tau a.x)b^T S_a b.

The two boundary expressions were computed in (15) and at Gamma. The resulting equality is

    b^T DeltaP(tau,a)b+int_Sigma exp(2tau xi)b^T E_a b ds
       =2tau int_A exp(2tau xi)b^T S_a b dx.

It holds for every real b. Every matrix in this identity is symmetric, and a symmetric matrix with zero quadratic form for every b has zero entries (test the two coordinate vectors and their sum). Therefore (3) holds as a matrix identity for every real tau, including zero. Under (Z), its zero value says int_Sigma E_a=0. Subtract that integral in (3), divide by 2tau, and obtain (4). No exterior limit or weighted outgoing cap occurs in this bounded-domain argument.

For specificity about the physical mismatch, let T_c=U_D|Sigma and let z=U_D-U_Omega on G_Omega. Its incident parts cancel, so z is outgoing; z|Sigma=T_c and partial_nu_Omega z=partial_nu_Omega U_D-q_Omega. If Lambda_out denotes the exterior Dirichlet-to-Neumann map for this actual outer obstacle and the same k, then the latter complex normal difference is Lambda_out T_c. Thus the vectors N-Q in E_a retain precisely the physical response to T_c. No interior inverse or nonresonance is used.

### C. The first moment and the small-weight criterion

Use the same divergence-free stress (13) with the weight xi=a.x, whose gradient is a, instead of the exponential weight. Its volume integral is int_A b^T S_a b. Its two boundary terms are b^T K(a)b+int_Sigma xi b^T E_a b. Polarization gives (6).

All walls and closure(A) are compact and all integrands are smooth. The exponential series therefore converges absolutely and uniformly for tau in any bounded complex disk, after multiplication by each matrix entry. Termwise integration in the defining wall formula is justified. In particular

    DeltaP(tau,a)=DeltaP(0,a)+2tau K(a)+O(tau^2).

For example, let L bound |a.x| on the two walls. The scalar remainder bound

    |exp(2tau a.x)-1-2tau(a.x)|
        <=2tau^2 L^2 exp(2|tau|L)

and the finite integrals of |q_D|^2 and |q_Omega|^2 bound the matrix operator norm of the integrated remainder. This proves (7) under (Z). Formula (6) also follows as the limit of (4), since rho_tau(xi) tends uniformly to xi.

Equation (12) shows that the characteristic roots of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. If DeltaP(tau,a) is positive definite for every positive tau, the norm limit DeltaP(tau,a)/(2tau)->K(a) has nonnegative quadratic form on every real b. Thus the smaller eigenvalue is nonnegative, which is m(a)>=|z(a)|. If the smaller eigenvalue is strictly positive, the norm estimate in (7) shows that DeltaP(tau,a)/(2tau) retains a strictly positive smaller eigenvalue for sufficiently small positive tau. If the smaller eigenvalue is negative, choose a real unit eigenvector b of K(a) for that eigenvalue. Equation (7), divided by 2tau, makes b^T DeltaP(tau,a)b negative for all sufficiently small positive tau. These prove the three alternatives. Replacing xi by xi+c in (5) adds c DeltaP(0,a), proving the final assertion of part 3.

### D. Exactly where the stronger matched-trace identity enters

Suppose T=0 on all of Sigma. The outgoing difference z=U_D-U_Omega in G_Omega has zero Dirichlet data. It is zero there: Green's identity on the exterior truncation gives zero imaginary flux at its outer circle; the outgoing expansion makes its limiting imaginary flux k times the squared L2 norm of its far field. Its far field therefore vanishes. Expanding z outside an enclosing circle in the complete outgoing Fourier-Hankel series, each far-field Fourier coefficient is a nonzero scalar times its corresponding outgoing expansion coefficient, so all coefficients vanish. Continuation of the homogeneous Helmholtz solution in the connected exterior gives z=0. In particular N=Q. Also S=0, and hence E_a=0.

For any real b, h=b^T H now has zero trace on both complete walls. Put xi=a.x and v=exp(tau xi)h. Multiplication of its Helmholtz equation by exp(2tau xi)h followed by integration by parts gives

    int_A exp(2tau xi)(|grad h|^2-k^2h^2)
        =-2tau int_A exp(2tau xi)h partial_a h.          (16)

The divergence theorem applied to a exp(2tau xi)h^2 has zero boundary term, and gives

    int_A exp(2tau xi)h partial_a h
        =-tau int_A exp(2tau xi)h^2.                   (17)

Inserting (16)-(17) in the scalar contraction of int_A exp(2tau xi)S_a shows

    int_A exp(2tau xi)[2(partial_a h)^2-|grad h|^2+k^2h^2]
        =2 int_A |partial_a(exp(tau xi)h)|^2.

Combine this equality with (3) and E_a=0. It proves (8) after polarization.

For strictness, first h is nonzero for each nonzero b. If it vanished on A, real analyticity and connectedness of G_D would make it zero throughout G_D. Real analyticity here follows, for example, by the harmonic lift exp(kt)h(x) in one extra real variable. Choose e perpendicular to d and a real number zeta such that b_1 cos(k zeta)+b_2 sin(k zeta) is nonzero. Along x=zeta d+R e as R tends to infinity, the incident real phase equals that nonzero constant, whereas the scattered real phase tends to zero. This contradicts h=0 in G_D.

If the quadratic form on the right of (8) vanished for a nonzero b, the directional derivative partial_a v would be zero in A. The zero extension of v from A belongs to H1(R^2), has compact support and has no boundary contribution in its first weak derivative, since v has zero value trace on both walls. Its derivative in direction a would therefore be zero on all R^2. On almost every line parallel to a, this H1 function is a one-dimensional Sobolev function with derivative zero, hence constant; compact support makes that constant zero. Thus v=0 and h=0, a contradiction. This proves strict positivity and completes the theorem.

## Provenance and scope

The old pressure identity at a matched trace and the retained unmatched trace terms were motivated by the supplied R017 P002/PERSONAL_DERIVATION.md sections 3-4 and MAIN003/PERSONAL_ADJUDICATION.md section 3. The present proof reconstructs every identity used, including the current far-field constants; no historical author/review status is a native predecessor. The source normalization was checked against R017/input/references/R001_FULL_SOURCE.md. The new object relevant to the conditioned question is (4), with its first unresolved source functional (5)-(6), after the exact four-observable antecedent (2).

This theorem does not prove that a strictly nested pair satisfying (2) exists, does not prove that it is impossible, and does not prove that its K(a) has either sign. It specifies the exact additional estimate or actual-source witness required next. The bulk form S_a need not be pointwise positive, and zero resultant int E_a=0 is used only as a zero moment; it is not substituted for E_a=0 or T=0.
