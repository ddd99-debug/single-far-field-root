# C012 root research: current derivation and source limits

Recorded during the actual 2026-09-09 research turn. Original Goal remains
ACTIVE / UNRESOLVED. This is an author research record, not a fresh verdict.

## Ellipsoid continuation calculation

After the initial judgment was saved, I independently checked the proposed
commuting-operator mechanism while the bounded author developed its proof.
Let A be a real positive definite diagonal 3 by 3 matrix, L=Delta+k^2,
E=x dot grad and Q=x^T A^-1 x. Define

    K=A:Hess + sum_(i<j)(x_i partial_j-x_j partial_i)^2
      =div((A+|x|^2 I-xx^T)grad),
    P=K-|x|^2 L.

Rotations and constant coefficient derivatives commute with L. On Q=1,
put m=|A^-1 x|, n=A^-1 x/m, M=A-xx^T. Then M n=0 and
x dot n=1/m. If u=0 on the boundary and q=partial_n u, its tangential
Hessian is q II with II=A^-1|T/m. Thus

    Ku|boundary = q [tr_T(M II)-2x dot n]
                =q [(3-Q)/m-2/m]=0.

This does not divide by q. K preserves the entire finite dimensional
Dirichlet eigenspace. Its divergence form and zero traces make its
restriction self-adjoint, so an orthonormal eigenbasis for K is available
without assuming simple spectrum or distinct semiaxes.

For Ku=mu u, write x=A^(1/2) rho omega, |omega|=1. The equation
(P-mu)u=0 becomes, for rho>1,

    u_rhorho+2u_rho/rho
      -Delta_S u/[rho^2(rho^2-1)]
      +[k^2 rho^2 (omega^T A omega)+mu]u/(rho^2-1)=0.

This is a strictly hyperbolic equation with radial time on every finite
strip contained in rho>1. An analytic collar must first be justified by
analytic elliptic boundary regularity; rho=1 is not a regular Cauchy
surface for this equation. From a slice rho_0>1 inside that collar,
Galerkin approximation and all Sobolev energy estimates can extend u to
every finite outer radius. Constants need not be uniform at infinity.

The continued u must also retain Lu=0. The exact commutator is

    [L,P]=-(4E+6)L.

Consequently v=Lu obeys (P-mu-4E-6)v=0, with zero Cauchy data on the
collar slice. Its principal hyperbolic part is unchanged, and uniqueness
then gives v=0. This is the essential compatibility step, not merely an
assumption that a P solution remains a Helmholtz solution.

At 05:14 UTC I read the author's complete eight-section PROOF.md. Its
proof contains the boundary calculation, finite dimensionality,
analytic-collar dependency, all finite-strip existence and residual
uniqueness. A separate author reviewer and native fresh verifier must
check the frozen full statement and proof before acceptance.

## Exact physical consequence and the remaining geometric gap

If the WHOLE CLOSED SOLID ellipsoid lies inside a connected physical
exterior G_D and U_D vanishes on its whole boundary, U_D restricts to an
interior Dirichlet eigenfunction. A globally regular Helmholtz extension
agrees with U_D on all of G_D by unique continuation. Subtracting the
same coefficient-one plane wave gives a globally regular outgoing
Helmholtz solution, which is zero. The plane wave has no real zeros,
giving a contradiction.

The argument does not apply when only the ellipsoid surface is in G_D
and its solid contains any of D. It does not exclude every analytic
closed zero surface, arbitrary nested pairs or crossing competitors.
Analyticity of a zero surface alone does not provide entire extension
of its interior eigenfunctions. None of these missing steps is accepted
as a hidden premise.

## Actual comparison and primary-source reading

I read the complete retained C006 CLOSED_ZERO_SURFACE_CATALOG.md, with
the initially truncated output completed by a separate tail read. M32
already contains the smooth-to-analytic zero-surface argument, including
critical points, and its physical finite catalog. The bounded geometry
helper then checked its complete submitted counterpart and the original
Malgrange proof. This is reuse, not a new theorem or new fresh verdict.

Khavinson's Seattle 2019 lecture was downloaded from the public primary
host, extracted using the already installed pdftotext, and its PDF page
17 (handwritten page 15) rendered and viewed. It announces the stronger
entire-of-exponential-type result for all ellipsoidal Dirichlet
eigenfunctions, with K-HSS and H. Render credited as unpublished.
It supplies no complete proof on that page. No priority claim is made,
and the announcement is not a premise of the new complete author proof.

Source: https://www.math.ksu.edu/~pietro/Seattle19-Slides/Dima-Khavinson.pdf
Retrieved 2026-09-09T05:06:23.281518Z; 11657498 bytes;
SHA256 aad11d429d45e55ce0aa3558442f60dadfbaa79d8fa1f0eb71150087814fae4d.
The full-slide text read was truncated; only actual covered material,
including the complete viewed relevant page, is claimed here. The PDF
and page images stay in the private literature directory.

The AMS book page for Khavinson-Lundberg, Mathematical Surveys and
Monographs 232 (2018), was read only as a catalog/table of contents;
no whole-book proof read is claimed. DLMF 30.13/30.14 provide spheroidal
separation leads, not a proof for all triaxial eigenspaces. Search leads
about harmonic Dirichlet data and the Laplace-Beltrami operator on an
ellipsoid concern different equations and were not imported here.

## Original-target work still running

The independent native Rethlas lead has chosen its own original-target
operator/surface-source approach. Its current structured memory records
that strict radiation positivity for arbitrary densities fails at
Dirichlet resonance, and it is testing the stronger distributional
scattering-operator argument. This research is separate from the
bounded ellipsoid calculation. Its actual session remains the one
recorded in runtime/NATIVE_START.json; no duplicate session is launched.
