# C087 exact local-gauge hostile test

Status: AUTHOR_RESEARCH; no independent verifier invoked. Terminal effect: a method filter, not a solution of the original problem. The original full target is UNRESOLVED.

## Claim and exact hypotheses

Let k>0, |d|=1, p(x)=exp(ik d dot x). On any bounded open set Omega, multiplication by p is a unitary map on L2(Omega) and maps H1_0(Omega) bijectively to itself. With U=pV,

    p^{-1}(Delta+k^2)(pV) = Delta V + 2ik d dot grad V.

Consequently, the local Dirichlet equation for V has exactly the same solution-space dimension as the Dirichlet Helmholtz equation for U. This assertion requires neither smoothness of the boundary nor an exterior field; it is an auxiliary local statement.

## Proof and complete energy identity

The product rule gives grad p=ikdp and Delta p=-k^2p, proving the identity on smooth functions and distributions. Since p and its first derivatives are bounded on every bounded set, multiplication by p and p^{-1} preserves H1 and H1_0 by approximation from C_c^infinity. Since |p|=1, it preserves L2 norms. This proves bijectivity and dimension preservation.

For a weak Dirichlet solution V, integration against its conjugate gives

    integral |grad V|^2 = 2ik integral conjugate(V) d dot grad V.       (1)

The last integral is purely imaginary because its real part is half the integral of d dot grad |V|^2, which vanishes by zero extension and approximation. Thus (1) is real, but its right side is not zero. The manifestly equivalent covariant identity is

    integral |grad V+ikd V|^2 - k^2 integral |V|^2 = 0.                (2)

This is simply integral |grad U|^2-k^2 integral |U|^2=0. No positive term has been gained by the gauge.

## Exact hostile mode with two phases and complete smooth walls

Normalize d=e_z by an orthogonal coordinate choice for this local calculation only. Set

    f(r) = [sin(kr)-kr cos(kr)]/r^3,
    Phi(x,y,z) = (x+iy) f(r).

The Taylor expansion of f is k^3/3+O(r^2), so Phi extends smoothly through r=0. For r>0,

    f'' + (4/r) f' + k^2 f = 0,

and therefore (Delta+k^2)Phi=0. Both Re Phi and Im Phi are nonzero and linearly independent on any ball. At every positive root alpha of sin(alpha)-alpha cos(alpha), Phi vanishes on the whole sphere r=alpha/k. There is such a root in (pi,3pi/2), by the opposite endpoint signs. There is another in (2pi,5pi/2), again by opposite endpoint signs. Hence the same smooth two-phase Helmholtz field has two complete spherical zero walls.

For V=exp(-ikz)Phi, the gauged equation and both complete zero walls remain true. On the ball of radius alpha/k, let M=integral |Phi|^2>0. Because conjugate(Phi) partial_z Phi is real and integrates to zero,

    integral conjugate(V) partial_z V = -ik M,
    integral |grad V|^2 = 2k^2 M.

This supplies an exact nonzero solution to (1), including a two-dimensional real phase space. It refutes only the claim that the gauged local PDE, zero walls and two phases force V=0 or add a positive coercive term. It is NOT a physical counterpair: Phi-p has not the outgoing radiation condition, and these interior/entire modes have not been realized as actual plane-wave exterior fields.

## Why positive-amplitude repair fails at its first line

Where any complex Helmholtz solution U is nonzero, write U=rho exp(i theta), with rho>0 and a local real phase theta. Separating the real part gives

    Delta rho + k^2 rho = rho |grad theta|^2 >= 0.                    (3)

Thus |U| supplies the opposite inequality to a positive Helmholtz supersolution. For the original incident p alone, rho=1 and the left side is k^2>0. Moreover, |U| need not remain positive across zero walls. A claim that the unit modulus incident plane wave automatically supplies a positive supersolution is false already at this explicit calculation.

## Relevant primary-source boundary

Ikehata, paper_id=Ikehata-2012, arXiv=1912.05139, Theorem 1.2: in dimensions 2 or 3 for the paper's bounded C2 sound-soft domains with connected exterior, suppose their closures lie in a known connected open Omega. If some real v in C2(Omega) is positive and satisfies Delta v+k0^2 v<=0, then one plane-wave far field at fixed d and 0<k<=k0 determines the obstacle in that class. Its proof divides a zero-boundary defect field by v and applies the maximum principle; positivity on a neighborhood of the entire closed defect is essential. Proposition 1.1 identifies existence on bounded Omega with k0^2<=lambda1(Omega). The full seven-page paper and proofs were downloaded and read; the closure assumption was checked visually on page 3. We do not import this theorem as a result on disconnected original obstacles. Its technique exposes the missing positivity premise, while (3) independently disproves the suggested automatic amplitude repair.

Source: https://arxiv.org/abs/1912.05139 . Local PDF, extracted text, and page-3 image are retained in this directory.

## First open physical arrow

Derive from the unchanged actual same-data pair and its exact outgoing unit-plane-wave normalization a restriction not implied by the local gauged PDE and complete zero-wall condition alone. Neither (1), (2), nor (3) supplies that restriction.

## Reproducibility

The first attempted gauge_test.py required SymPy, which is absent in the permitted installed interpreter. That failed source and its actual traceback are preserved as gauge_test.py and gauge_test_failed.log; it did not produce a symbolic certificate. No package was installed. The repaired gauge_test_stdlib.py uses integer Laurent/trigonometric algebra only and checks the radial ODE and gauge-conjugacy coefficients exactly. Run it with the permitted installed Python interpreter. Its actual output is gauge_test_output.json. The spherical root existence and integration identities above are exact analytic arguments; no floating-point root or scattering residual is used.

All physical fields in a future application must be evaluated only on their actual fluid domains. No extrapolation through an original solid is justified by this local diagnostic.
