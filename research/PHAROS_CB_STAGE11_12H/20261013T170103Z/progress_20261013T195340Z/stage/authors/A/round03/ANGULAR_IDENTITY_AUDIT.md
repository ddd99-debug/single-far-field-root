# A precise algebraic test of the claimed extra angular input

Stage11 A03. AUTHOR_UNVERIFIED. Execution backend: PHAROS.
This is a minimal logical test of an operator inference. It constructs
no obstacle, no scattering counterpair, no new measured data and no
geometry. It is separate from the physical source proposition.

## Claim tested and scope

The proposed inference being tested is: unitarity, reciprocity, the
physical antilinear reversal J(I+i c Fcal_j), smooth far-field kernels,
and one matching plane column must produce a third common input or a
nonzero smooth common input. The following abstract pair satisfies
all those angular assumptions with exactly the linked two-generator
distribution kernel. Therefore those assumptions alone do not prove
that inference. A complete-wall physical restriction could still do so.

Here c>0 is arbitrary (take k/(8pi^2) for FF4), d is any fixed unit
vector, and J T is conjugate antipodal reflection on D'(S^2), as in
STATEMENT.md: <JT,phi>=conjugate(<T,conjugate(phi(-.))>), with
complex-linear distribution pairing. All operators below are defined on distributions; their
Hilbert adjoints use ordinary sphere area. Every identity involving
unitarity is first an L^2 identity and has its stated smooth extension.

## 1. An injective smoothing operator with exactly two singular zeros

Choose unit vectors e_1,e_2 so (e_1,e_2,d) is an orthonormal frame,
and put g_l(omega)=omega.e_l, l=1,2. Define the smoothing operator E_0
by the smooth real symmetric kernel exp(omega.eta), and let

    B_0=M_(g_1) E_0 M_(g_1)+M_(g_2) E_0 M_(g_2).

M_g means multiplication by the indicated smooth function g.

It is self-adjoint, positive and J-real (J B_0 J=B_0). The last
assertion follows because both g_l are odd and the exponential kernel
is invariant when both sphere variables are negated.

For every distribution T its smooth quadratic pairing is

    <bar T,B_0 T>
       =sum_(l=1)^2 sum_(alpha in N^3)
           |<T,g_l(omega)omega^alpha>|^2/alpha! >=0.    (1.1)

Indeed exp(omega.eta)=sum omega^alpha eta^alpha/alpha!; this expansion
converges with every derivative on the compact product sphere. A
distribution has finite order, so its monomial pairings grow at most
polynomially in |alpha|, and the factorial series in (1.1) converges.
If B_0 T=0, (1.1) annihilates all moments of each g_l T. Here is the
needed distributional completeness argument within this logical test.
The kernels (m+1)/(4pi)((1+omega.eta)/2)^m have unit omega integral,
are nonnegative and concentrate uniformly in every neighborhood of
eta as m tends to infinity. Thus their averages of a continuous
function converge uniformly to that function. They commute with
every rotation vector field because the kernels depend only on the
dot product. Their averages of a smooth function consequently
converge with every derivative (finite products of rotation fields
span all local differential operators on the compact sphere). Each
average is a polynomial in eta. A distribution annihilating every
polynomial therefore annihilates all smooth tests and is zero.
This makes g_l T=0 for l=1,2.

These two equations imply that T is supported on {d,-d}: away from
that set one of the g_l has a smooth local inverse. Near either point
g_1,g_2 form local coordinates. Hadamard's formula writes every smooth
test function vanishing at that point as g_1 h_1+g_2 h_2 in a smaller
chart. The equations g_l T=0 therefore make T depend only on that
point's value, not on derivatives. A partition of unity yields

    ker_D' B_0=span_C{delta_d,delta_-d}.                (1.2)

Conversely both deltas are plainly annihilated. In particular B_0
has no nonzero L^2 kernel. No spectral truncation is involved.

## 2. A prescribed nonzero common column

Set psi=(4pi)^(-1/2), the real normalized constant function, and
t=psi(d)=(4pi)^(-1/2). Fix any real epsilon!=0 and define the
self-adjoint J-real rank-one operator

    A_0 T=epsilon psi <T,psi>.

Its distributional resolvent gives

    h=(I-i A_0)^(-1)delta_d=delta_d+u psi,
    u=i epsilon t/(1-i epsilon),
    Jh=delta_-d+bar u psi.                             (2.1)

Define the smooth function

    ell(omega)=Re u+i(Im u)(d.omega),
    R T=T+psi <T,ell>.

Then R delta_d=h, R delta_-d=Jh, and RJ=JR. The latter follows
from ell(-omega)=bar ell(omega) and Jpsi=psi. Moreover

    <psi,ell>=4pi t Re u=-epsilon^2/(1+epsilon^2),
    1+<psi,ell>=1/(1+epsilon^2)>0.

Here the bracket in these two scalar integrals is the bilinear
distribution/function pairing, not the Hermitian inner product.
Thus the explicit rank-one inverse

    R^(-1)=I-psi<.,ell>/(1+<psi,ell>)

is defined on every distribution and on L^2. Both R and its inverse
are identity plus a smoothing operator and commute with J.

Let

    B=R^(-*) B_0 R^(-1),          A_1=A_0+B.

Here R^(-*)=(R^*)^(-1), the inverse Hilbert adjoint with its smooth
extension to distributions.

B and A_1 are self-adjoint and J-real on L^2 and have smooth kernels.
Their distribution extensions are well defined. Invertibility of
R^(-*) and (1.2) give

    ker_D' B=span_C{h,Jh}.                             (2.2)

## 3. Two reciprocal unitary operators and their exact common kernel

For a self-adjoint smoothing operator A define its Cayley transform

    S(A)=(I+iA)(I-iA)^(-1)=2(I-iA)^(-1)-I.

The inverse I-iA exists on L^2: self-adjointness gives
||(I-iA)u||^2=||u||^2+||Au||^2, hence closed range and a lower
bound, while the same estimate for its adjoint I+iA makes the
orthogonal complement of its range zero. It extends
to distributions by solving the smooth correction: for a distribution
T, write the solution as T+v, with
(I-iA)v=iAT smooth. Its L^2 solution is smooth because v=iAT+iAv.
The identity S(A)-I=2iA-2A(I-iA)^(-1)A also proves a smooth joint
kernel: the last factor supplies smooth dependence on its source
variable, the bounded inverse preserves each such derivative in L^2,
and the first smooth factor supplies every observation derivative.
Self-adjointness and JAJ=A give

    S(A)^*S(A)=S(A)S(A)^*=I,
    J S(A) J=S(A)^*.

Put

    S_1=S(A_1), S_2=S(A_0),
    Fcal_j=(S_j-I)/(i c),       K=Fcal_1-Fcal_2.

These Fcal_j have smooth kernels, satisfy reciprocity
Fcal_j^*=J Fcal_j J, and obey the complete angular Green identity
Fcal_j-Fcal_j^*=i c Fcal_j^*Fcal_j. Their physical angular reversals
J S_j are involutions. The resolvent identity, with the order of
its factors retained, is

    S_1-S_2=2i(I-i A_1)^(-1) B (I-i A_0)^(-1).

Using (2.2) therefore gives exactly

    ker_D' K=(I-i A_0)span{h,Jh}
             =span{delta_d,J S_2 delta_d}.             (3.1)

For the second equality, (2.1) gives the first column, and
J(I+i A_0)h=(I-i A_0)Jh gives the second. The common fixed column is

    F=Fcal_1 delta_d=Fcal_2 delta_d
      =[2 epsilon t/(c(1-i epsilon))]psi !=0.

Consequently (3.1) has the exact form

    ker_D' K=span_C{delta_d,delta_-d-i c (JF)domega}.    (3.2)

A distribution in (3.2) with an L^2 density has zero point masses
at d and -d, forcing both scalar coefficients to vanish. A unit
plane at another direction would have a point mass outside that
two-point set. The bare opposite plane would force the displayed
nonzero smooth correction to vanish. Thus (3.2) has zero intersection
with L^2 and contains no second unit plane.
Thus the entire angular algebra, including its identities for every
smooth test density and every distribution, is consistent with the
linked span and without any further common input. The two operators
need not commute, and no normality of their difference was assumed.

## 4. What this test does not claim

These abstract kernels have not been realized as sound-soft obstacle
far fields. In particular their complete own-wall sources, the
cross-wall Hermitian form, and the actual common-jet injection are
not supplied by this construction. It cannot disprove physical CB
uniqueness and is not a new physical construction route.

It refutes only the inference from the stated angular identities to
an additional common input. The physical proof must use information
outside those identities, such as a source-sensitive restriction on
the exact cross-wall form (8.5) in PROOF.md. Native status of this
logical test remains AUTHOR_UNVERIFIED, with zero submissions.
