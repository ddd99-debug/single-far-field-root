# Exact strict-positive-path stress test

R002 N2 author derivation. RH_MODE=RETHLAS_ONLY. This is an abstract operator test, not a physical obstacle construction and not an N2 proof.

## Statement and hypotheses

Fix alpha and k>0. Starting from the explicit operator K=B*TB in M_ANGULAR_OPERATOR_STRESS_002.md, there exists a smooth path S_t, 0<=t<=1, of reciprocal unitary operators I plus entire periodic smoothing kernels such that:

1. The generator Q_t=i S_t* dot S_t has a strictly positive quadratic form on every nonzero periodic distribution, interpreted by smoothing and duality.
2. The endpoint difference has the same four-dimensional distributional kernel as the original K and contains delta_alpha.
3. The endpoint far-field columns for the unit delta_alpha coincide, are nonzero, satisfy the optical constant beta=1/(4pi), and have the stated strict translation-rotation Gram for every center.
4. The path has finite trace integral and only finitely much total phase winding; its smoothing generators are trace class. Nevertheless the prescribed atom returns.

No obstacle realization is asserted. The physical boundary factor N_t* h_t N_t contains more information than positivity and distributional injectivity alone.

## Dependencies reconstructed

Let h=sin²(theta-alpha), f=2+cos(2(theta-alpha)), B u=h(fu'-f'u), and let T multiply Fourier mode n by exp(-n²). Then K=B*TB is nonnegative entire smoothing. For u=f w, Bu=h f² w'. If Ku=0, the smooth vector TBu is killed by B*. As B*v=-f^(-1)(h f²v)', B* is injective on smooth functions: h f²v is constant and vanishes at alpha. T is injective on distributions, so Ku=0 iff Bu=0. Solving h w'=0 yields

    E=ker_D' K=span{f, f chi_(alpha,alpha+pi), delta_alpha, delta_(alpha+pi)}.

This finite-dimensional space is the only kernel input used below. Multiplying K by any positive scalar retains it. Choose the scalar so that ||K||<2pi. K is real symmetric and commutes with the antipodal shift.

For every distribution u, its quadratic form is well-defined and equals

    <Ku,u> = ||T^(1/2) B u||_L2² >=0.

The equality follows from Fourier duality; Gaussian decay absorbs polynomial growth. It is zero exactly for u in E. This avoids applying an L2 spectral theorem directly to distributions.

## A finite Fourier projection detecting the full kernel

Let P_N be the orthogonal projection onto modes |n|<=N. The subspaces E intersect ker P_N decrease with N and their intersection is zero, since all zero Fourier coefficients imply a distribution is zero. A decreasing sequence of subspaces of a finite-dimensional space eventually stabilizes. Its final subspace must be zero. Hence choose a finite N with

    E intersect ker P_N = {0}.

Write P=P_N and R=I-2P. P is real, symmetric, finite rank, and commutes with antipodal shift. R is a self-adjoint unitary on L2 and a continuous involution on distributions. Put K'=R K R. Its quadratic form is nonnegative and its distribution kernel is R E.

An explicit choice is N=2. After rotating alpha to0, write u=a f+b f chi_(0,pi)+c delta_0+d delta_pi. With average Fourier coefficients, (f chi)_1=-5i/(3pi) and (f chi)_(-1)=5i/(3pi). Therefore the coefficients m=1,-1 of P_2u=0 force b=0 and c-d=0. The remaining m=0 and m=2 equations are 2a+(c+d)/(2pi)=0 and a/2+(c+d)/(2pi)=0, forcing a=c+d=0. Thus u=0. Since P_2 commutes with rotations, this detects E at every alpha. One may therefore take rank(P)=5 throughout.

## Reciprocal positive path and endpoint

Put A_t=exp(-i pi t P), C_t=exp(-i t K'), and

    V_t=A_t C_t A_t.

Every factor is unitary; V_t is symmetric under transpose because the two equal A_t factors surround symmetric C_t. Each factor commutes with antipodal shift. Thus V_t has the usual reciprocal kernel identity. Entire smoothing follows from finite rank for A_t-I and Gaussian row/column estimates for powers of K'; the same estimates as in the root stress test apply after finite Fourier conjugation.

At t=0, V_0=I. At t=1, A_1=R, and therefore

    V_1=R exp(-i R K R)R=exp(-iK).

In particular V_1 delta_alpha=delta_alpha. Since ||K||<2pi, exp(-iK)-I=K q(K), q(lambda)=(exp(-i lambda)-1)/lambda, q(0)=-i, and q has no zero on [0,||K||]. If u is a distribution and the endpoint difference kills u, Ku is smooth and q(K)Ku=0 gives Ku=0. Thus the endpoint kernel is exactly E, including the atom.

## Generator positivity on distributions

Differentiating gives exactly

    i V_t* dot V_t
      = pi P + A_t* K' A_t
        + pi A_t* C_t* P C_t A_t.

All three quadratic forms are nonnegative on distributions. If their sum is zero for u, the first term gives Pu=0 and hence A_tu=u. The second term gives K'u=0. Because Pu=0 also gives Ru=u, K'u=RKu=0 implies Ku=0. Then u belongs to E intersect ker P={0}. The generator is therefore strictly positive for EVERY nonzero distribution, not just every nonzero L2 vector.

This proves that positive instantaneous generators can have a singular endpoint return even when no generator has a distributional nullspace. The finite Fourier factor contributes a complete phase loop; trace norms are uniformly bounded on the compact t interval, so the integrated trace is finite. Finiteness does not mean zero winding.

More explicitly, trace(i V_t* dot V_t)=2pi rank(P)+trace(K) for every t. With P=P_2 the integrated trace is 10pi+trace(K). The endpoint determinant is exp(-i trace(K)), while the path has accumulated five additional complete turns. No unbounded or infinite phase winding is needed for the singular return.

## Retaining a nonzero physical-normalized common column

Let P_f be the projection onto f and choose 0<eta<pi. Set A=exp(i eta P_f/2), S_t=A V_t A. Then S_t is still unitary, reciprocal, and I plus entire smoothing. Its generator is A* (i V_t* dot V_t) A, strictly positive on all nonzero distributions because A is an invertible continuous map there.

Since K f=0, A commutes with K. Consequently

    S_0=exp(i eta P_f),
    S_1=exp(i eta P_f) exp(-iK),
    (S_1-S_0)delta_alpha=0.

With F_j=(S_j-I)/(i beta), beta=1/(4pi), the common column is

    F_j(.,alpha)=((exp(i eta)-1)/(i beta)) f(alpha)f(.)/||f||².

It is nonzero and is exactly the response to the unit atom. The original root stress calculation of reciprocity, optical identity and strict Gram therefore applies without change. The endpoint difference kernel remains E because the left unitary factor is invertible.

## First unsupported physical implication

The formula for the physical generator i S_t* dot S_t=beta N_t* h_t N_t, even together with strict positivity on distributions and finite total phase winding, does not by itself imply that the endpoint comparison kernel excludes delta_alpha. A proof must use additional compatibility of the maps N_t with ONE actual family of nested Euclidean boundaries. No such compatibility is supplied by this abstract construction.

## Reproducibility

Check E by solving h w'=0, choose any finite Fourier cutoff whose restriction to E is injective, differentiate A_t C_t A_t, and compute A_1=R. All claims are exact operator and distribution identities. No floating point certificate, shape optimization, hidden kernel deletion or additional physical incidence is used.
