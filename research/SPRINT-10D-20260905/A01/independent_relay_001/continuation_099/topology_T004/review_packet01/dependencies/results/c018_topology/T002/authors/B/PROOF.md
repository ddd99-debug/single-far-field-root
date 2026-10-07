# Complete author proof of B-CN

Author candidate, not independently accepted. The statement frozen for this file is STATEMENT.md. The original whole CB/SC target is not claimed. All incidence coefficients below are algebraically determined by the ONE fixed coefficient-one plane; none is a new control.

## Definitions and hypotheses

Use exactly the geometry and fields in STATEMENT.md. Put Gamma_j=boundary D_j, nu_j=material outward normal, Omega=D2\cl(D1), and qj=partial_nu_j Uj on Gamma_j. The shell outward normal n_Omega is -nu1 on Gamma1 and +nu2 on Gamma2. Strict closure nesting makes Omega a nonempty bounded smooth open set with precisely those walls and positive separation. Connectedness of Omega is not needed below. There is no hidden common fluid: G1 intersect G2=G2, which is connected by assumption.

Write Qx=c+A(x-c), where A is the linear rotation by alpha=2pi/N around e. On a Q-invariant set, define T v(x)=v(Qx), zeta=exp(2pi i/N), and

    P_r=(1/N) sum_{j=0}^{N-1} zeta^(-rj) T^j,  0<=r<N,
    mu_r=min_{ell in Z}|r+ell N|.

T is unitary on L² with T^N=I. The P_r are mutually orthogonal self-adjoint projections, sum to I, and satisfy TP_r=zeta^r P_r. Rotation also acts on boundary scalar functions by the same pullback. No individual azimuthal order is discarded.

# Lemma 1: the complete physical shell Cauchy data

## statement

If f1=f2, u=U1|Omega belongs to H_0^1(Omega), solves (Delta+k²)u=0 there, and has complete shell Cauchy data

    u|Gamma1=u|Gamma2=0,
    partial_nOmega u|Gamma1=-q1,
    partial_nOmega u|Gamma2=+q2.                         (1)

## proof

Outside a ball containing both materials, w=s1-s2 is outgoing with zero entire far field. For every spherical harmonic Y_lm, its radial coefficient satisfies

    a''+(2/t)a'+[k²-l(l+1)/t²]a=0.

Outgoingness gives a_lm(t)=c_lm h_l^(1)(kt). The far-field coefficient in the prescribed normalization is 4pi(-i)^(l+1)c_lm/k. Thus every c_lm vanishes. Completeness of ALL spherical harmonics gives w=0 outside the ball. A Helmholtz solution is real analytic in its open fluid domain: exp(ky)v(x) is harmonic in one added real variable, so harmonic analyticity gives this assertion. Analytic continuation along connected G2 gives U1=U2 throughout G2.

U1 vanishes on Gamma1 by its own boundary condition. Gamma2 is contained in the actual fluid G1, so U1 is smooth across it. Equality with U2 outside D2 and continuity to Gamma2 show U1=0 on Gamma2 and partial_nu2 U1=q2 there. Both normal identities follow. No evaluation of U2 inside D2 was used. Smooth boundary regularity of the actual zero-Dirichlet field gives u in H¹(Omega) with zero entire trace, hence H_0¹(Omega). The trace-kernel fact follows in smooth boundary charts by zero extension and approximation; it is the same energy-space fact explicitly proved in C096 Component 2, P1. This completes (1).

# Lemma 2: full shell eigenstructure and both projected datasets

## statement

Let A_D=-Delta on the full zero-Dirichlet shell and let K_r=ker(A_D-k²) intersect ran(P_r). If f1=f2, then u_r=P_r u belongs to K_r and

    (-P_r q1, P_r q2)
       =(partial_nOmega u_r|Gamma1, partial_nOmega u_r|Gamma2).   (2)

Every eigenfunction at k² is retained in the spaces K_r, including all multiplicities. The same coefficient vector determines both entries of (2).

## proof

The full Dirichlet form is integral_Omega grad(v)·grad(conj w) on H_0¹(Omega). Its positive self-adjoint realization has compact resolvent, because H_0¹ embeds compactly in L² on this bounded smooth set. The spectral theorem therefore supplies a complete eigenbasis and finite-dimensional eigenspaces. This can equally be obtained by applying the compact self-adjoint spectral theorem to the coercive inverse of A_D+I. No simplicity or spectral gap is assumed.

Common Q symmetry preserves Omega, its entire walls, H_0¹ and the Dirichlet form, so T commutes with the full realization. Diagonalizing the finite-order unitary T within each full eigenspace produces a complete character-adapted basis phi_{r,a}. If lambda_{r,a} are the associated eigenvalues, then

    u_r=sum_{a:lambda_{r,a}=k²} c_{r,a} phi_{r,a},
    -P_r q1=sum c_{r,a} partial_nOmega phi_{r,a}|Gamma1,
    +P_r q2=sum c_{r,a} partial_nOmega phi_{r,a}|Gamma2.     (3)

These are full eigenspace sums, not an assumed truncation. For smooth walls the eigenfunctions and u are smooth up to the boundary. Normal differentiation commutes with T: A nu_j(x)=nu_j(Qx), so the chain rule gives partial_nu_j(Tv)(x)=(partial_nu_j v)(Qx). Applying this to (1) proves (2)–(3). The qj remain the actual responses of Dj to p; they are not freely selected spectral loads.

# Lemma 3: centrifugal estimate with the whole angular tail

## statement

For v in H_0¹(Omega) satisfying Tv=zeta^r v,

    integral_Omega |grad v|² >= (mu_r²/R_L²) integral_Omega |v|². (4)

Consequently K_r={0} if mu_r>kR_L.

## proof

Extend v by zero from Omega to all of R³, writing V. The complete zero trace on BOTH shell walls gives V in H¹(R³), with grad V equal almost everywhere to the zero extension of grad v. One direct justification is to approximate v in H¹ by compactly supported smooth functions in Omega and extend these by zero. The extension is an energy device, not a Helmholtz solution through material.

Common symmetry gives TV=zeta^r V on R³. In cylindrical coordinates (rho,theta,z) about L, expand in the complete Fourier series

    V(rho,theta,z)=sum_{m in Z} V_m(rho,z) exp(im theta).

The character condition forces V_m=0 unless m=r+ell N for some integer ell. For almost every rho,z, angular Parseval and the cylindrical energy identity therefore give

    integral_R³ |grad V|²
      = integral (|partial_rho V|²+rho^-2|partial_theta V|²+|partial_z V|²) dx
     >= integral rho^-2|partial_theta V|² dx
     >= mu_r² integral rho^-2 |V|² dx
     >= (mu_r²/R_L²) integral |V|² dx.

The support lies in rho<=R_L. These identities hold first away from the axis and then by monotone integration; H¹ approximation gives the same inequality for all v. The axis is a null set and no value there is divided by rho. The series includes every m=r+ell N, both signs and its complete infinite tail.

A merely cyclic shell can intersect an angular circle in disconnected arcs. The zero extension is precisely what allows Parseval on whole circles without assuming continuous axial symmetry or erasing a wall. For v in K_r, testing its weak equation against v gives integral |grad v|²=k² integral |v|². If mu_r>kR_L, (4) forces v=0.

# Lemma 4: the projected original plane is nonzero and nonoutgoing

## statement

If d is not parallel to e, each P_r p is a nonzero finite sum of distinct plane-wave directions and cannot equal an O(|x|^-1) field throughout the exterior of a ball. Hence each P_r Uj is nonzero on every nonempty open subset of its own connected fluid Gj.

## proof

Let d_j=A^(-j)d, 0<=j<N. Obliqueness makes these N directions distinct. Direct calculation gives

    P_r p(x)=sum_{j=0}^{N-1} a_j exp(ik d_j·x),
    a_j=(1/N) zeta^(-rj) exp(ik(d-d_j)·c),   |a_j|=1/N.   (5)

Choose a unit vector v outside the finitely many great circles

    {v:(d_j-d_l)·v=0}, j!=l.

Their union cannot cover S², so this choice exists. Then omega_j=k d_j·v are pairwise distinct. On the single ray x=t v,

    (1/T) integral_T^(2T) |P_r p(t v)|² dt
        =sum_j |a_j|²+O(T^-1)=1/N+O(T^-1),             (6)

because each off-diagonal integral is bounded by 2/(T|omega_j-omega_l|). This is a safe unbounded-ray argument: all materials are bounded, so this ray and every image Q^j(t v) lie in their own exteriors once t is large enough. An O(1/t) function on that ray would instead give an average O(T^-2), contradicting (6). In particular P_r p is not zero.

Common symmetry makes P_r Uj a well-defined Helmholtz solution throughout Gj. If it vanished on one open subset, interior analytic continuation on connected Gj would make it vanish throughout Gj. Thus P_r p=-P_r sj there. Each sj(Q^j x) is O(1/|x|) uniformly at infinity, as follows directly from its actual far-field expansion and bounded translation of the rotation center. Therefore P_r sj=O(1/|x|), contradicting (6). This proves the statement without changing the actual incident wave or using an independently selectable second phase.

# Lemma 5: neither projected actual Cauchy density can disappear

## statement

Under the hypotheses of Lemma 4, P_r qj is not identically zero on Gamma_j, for either j and any r.

## proof

P_r Uj has zero Dirichlet trace on the whole actual wall. If its normal trace also vanished there, choose any smooth boundary patch and extend it by zero to the material side locally. Green's identity, with both Cauchy traces zero, shows this local extension solves Helmholtz weakly without a surface source. Interior elliptic regularity and the harmonic-lift analyticity argument then force it to vanish near the patch, because it is zero on the material-side open set. Continuation through connected Gj makes it zero throughout Gj, contradicting Lemma 4. This is a local zero-Cauchy continuation argument, not an assumption that the physical field extends through solid.

# Lemma 6: exact obstruction to removing common symmetry

## statement

For an arbitrary strictly nested same-data pair with the same smoothness hypotheses, common symmetry is not needed for the following identity. Let w be the zero extension of u=U1|Omega. In distributions on R³,

    (Delta+k²)w=q1 delta_Gamma1-q2 delta_Gamma2=:S.       (7)

Define P_r on all of R³ for any finite rotation group around L, and set W=P_r w. Then

    integral(|grad W|²-k²|W|²)
       =Re[ integral_Gamma2 q2 conj(W) - integral_Gamma1 q1 conj(W) ].  (8)

Writing R_L=max_{cl D2}dist(x,L), the left side is at least

    (mu_r²/R_L²-k²)||W||².                              (9)

The right side of (8) is the exact two-wall source work that is uncontrolled outside common symmetry.

## proof

For a smooth compactly supported test function psi, Green's second identity and u=0 on every wall give

    <(Delta+k²)w,psi>=-integral_boundaryOmega (partial_nOmega u) psi,

which is exactly (7) using (1). The densities are smooth and the surface distributions belong locally to H^-1, so the identity can be tested against compactly supported H¹ functions by trace continuity. Rotations commute with Delta, hence (Delta+k²)W=P_r S. Test against conj(W). Self-adjointness of P_r and P_r W=W convert the source pairing to that with S; take real parts and integrate by parts to obtain (8). Every projected support remains within rho<=R_L because rotations preserve rho. The complete angular Fourier estimate used in Lemma 3 applies to W directly on R³ and gives (9).

With common geometry symmetry, W is the zero extension of P_r u and its trace is zero on BOTH original walls, so the right side of (8) is zero. Without that symmetry, W need not vanish on either wall. Moreover P_r S includes rotated true-wall surface sources inside the original fluid. The implication that P_r u is a homogeneous Dirichlet eigenfunction on the original nonsymmetric shell is false. No nonpositive sign for (8), or estimate that forces it to vanish, has been established for arbitrary actual q1,q2. This identifies the first open arrow for extending this mechanism; it is not a proof that an actual nonsymmetric same-data pair exists.

# Main scoped theorem B-CN

## statement

Fix k>0 and d in S², p(x)=exp(ik d·x) with coefficient one. Let D1,D2 be nonempty bounded smooth one-sided C∞ materials with connected own exteriors, cl(D1) compactly contained in D2, and actual sound-soft fields Uj=p+sj satisfying Helmholtz in their whole own exteriors, zero on every actual wall, and outgoing sj with full far-field normalization sj(t theta)=exp(ikt)fj(theta)/(4pi t)+O(t^-2). Suppose both materials are invariant under rotation by 2pi/N about the same line L=c+R e, N>=2, and d is not parallel to e. Put R_L=max_{cl D2}dist(x,L). If floor(N/2)>kR_L, then f1!=f2.

## proof

Assume f1=f2. Lemmas 1 and 2 give the full physical shell eigenfunction u and both actual Cauchy datasets, sector by sector. Choose r=floor(N/2); then mu_r=floor(N/2)>kR_L. Lemma 3 gives K_r={0}, hence u_r=0 and (2) gives P_r q1=P_r q2=0. Both contradict Lemma 5. Equivalently u_r is the restriction of P_r U1 to the nonempty fluid open set Omega, contradicting Lemma 4. Therefore the full complex far fields differ. No simple eigenvalue, missing angular tail, free incident phase, continuation through material or shared wall has been used. This proves the scoped author candidate; CB and SC outside the declared finite-symmetry subclass remain unresolved.
