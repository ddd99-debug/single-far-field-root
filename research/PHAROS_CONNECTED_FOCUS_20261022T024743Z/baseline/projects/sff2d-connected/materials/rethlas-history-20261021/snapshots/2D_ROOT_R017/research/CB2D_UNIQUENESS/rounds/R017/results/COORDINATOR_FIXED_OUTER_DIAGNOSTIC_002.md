# R017 coordinator diagnostic: prescribing the entire first scattering operator

2026-10-21, current activation CB2D-R017-20261021T073820Z-74452e8e.
AUTHOR_RESEARCH, NOT INDEPENDENTLY REVIEWED. This is a nonphysical operator diagnostic,
not an original counterpair, a kernel-realization theorem, or a main-line success.

## Why this calculation is being made

R017 R001 constructs an abstract unitary reciprocal pair whose distributional
matching space has exactly dimension two and contains the original plane atom.
R013 MAIN001 already constructed a nonzero common column, and R013 C001 used
the heat-kernel/multiplication sandwich. Those ingredients are not new here.
The more specific question is whether demanding that the **first operator and
its entire common column are those of a prescribed actual material** repairs
that abstract argument. The following construction shows that it does not.
The second operator is NOT shown to come from any material. In particular no
annulus, actual second normal source or complete annular eigenspace is supplied.

Only the frozen R017 R001 body and the explicit model portions of R013 MAIN001
and C001 were used for this diagnostic. There is no global novelty claim.

## 1. Operator assumptions and a reciprocal square root

Let H=L2(S1,dtheta), Jf(theta)=f(theta+pi), and T=J conjugation, an antiunitary
involution. Let S be unitary, reciprocal, and I plus an operator with a jointly
real-analytic angular kernel. Reciprocity is T S T=S*. This includes the usual
scattering operator S=I+i F/(4 pi) of a fixed actual smooth material in the
project's normalization. It does not give any additional measured incidence.

There is a unitary B with B^2=S, T B T=B*, and B-I jointly analytically smoothing.
Here are the details needed for this claim. The compact normal K=S-I has a
spectral decomposition. On an eigenspace with S-eigenvalue exp(i t), choose
B-eigenvalue exp(i t/2), using the continuous branch near t=0, and choose B=I on
ker K. The choices away from 1 affect only finitely many eigenspaces. Each
S-eigenspace is T-invariant: S*v=conjugate(lambda)v and T S T=S* show that
T maps the lambda eigenspace of S to itself. Thus T B T=B*.
The scalar expansion at zero, together with boundedness on the remaining
compact spectral set, gives a bounded spectral operator Q such that

    B-I = K/2 + K Q K.

The two analytic kernel factors at the ends of K Q K, viewed as locally
holomorphic L2-valued functions, show its joint analyticity; the bounded middle
Q does not remove it. This also proves all extensions to distributions used
below. No unbounded inverse of the compact K is asserted.

## 2. Straightening two prescribed singular vectors by a finite-rank map

Rotate angular coordinates so d is theta=0. Put x0=delta_0, x1=delta_pi,

    f0=B x0=x0+h0,
    f1=T f0=B* x1=x1+h1,       h1=T h0.

The h_j are real-analytic complex functions. There exist bilinear distribution
functionals ell_0, ell_1, represented by trigonometric polynomials, with

    ell_i(x_j)=delta_ij,        ell_i(h_j)=0  (i,j=0,1),
    ell_1(u)=conjugate(ell_0(Tu)).

To justify existence, x0 and x1 are linearly independent modulo the finite
dimensional span of h0,h1: a sum of point masses cannot be a nonzero smooth
function. Trigonometric polynomials separate the finite dimensional space
spanned by those distributions, by Fourier uniqueness. Hence their evaluation
map has the required finite rank. Choose ell_0 with values 1,0,0,0 (discard
dependent h-constraints if necessary), and then define ell_1 by the displayed
T-equivariance formula. It has values 0,1,0,0 as required.

Set N=h0 ell_0+h1 ell_1 and G=I-N. Then N^2=0, G^-1=I+N, and T G=G T.
In particular G f_j=x_j. These maps and their adjoints are I plus finite-rank
analytic smoothing maps; they and their inverses act on distributions.

## 3. A positive all-mode generator with precisely that distribution kernel

Let M multiply by sin(theta), and let H0 have Fourier multipliers exp(-n^2)
for ALL integers n. Define

    A=G* M H0 M G.

A is positive, selfadjoint and analytically smoothing on H. It commutes with
T: T M T=-M, T H0 T=H0, and T G T=G. Moreover

    ker_D'(A)=span_C{f0,f1}.

Indeed G* is distributionally invertible. For a distribution u, M H0 M u=0
implies the analytic function H0 M u vanishes away from the two zeros of M,
and hence everywhere. Fourier injectivity of H0 gives M u=0. The simple zeros
of sin(theta) then give u in span{delta_0,delta_pi}, with no delta derivatives.
Conjugating by G proves the claim. No truncation of Fourier modes occurs.

Choose epsilon>0 with epsilon ||A||<2pi. The factor

    exp(i epsilon A)-I = A Q_epsilon(A)

has Q_epsilon boundedly invertible on L2, since its scalar function is nonzero
on [0,||A||], including its limit i epsilon at zero. On distributions,
Q_epsilon(A)=i epsilon I plus a smoothing operator. If Q_epsilon(A)u=0 then u
is smooth and the L2 inverse applies. Consequently the distribution kernel of
the exponential difference is exactly ker_D' A; zero spectral accumulation
does not add distributional kernel elements.

## 4. Keeping the full actual first operator and common original column

Define the purely abstract second operator

    S_tilde = B exp(i epsilon A) B.

It is unitary. The T relations give T S_tilde T=S_tilde*, i.e. reciprocity.
It is I plus an analytic smoothing operator; the exponential series has an
analytic kernel by bounding its middle factors between its two analytic end
kernels. Since S=B^2,

    ker_D'(S_tilde-S)
       = B^-1 span{B delta_d, B* delta_-d}
       = span{delta_d, S* delta_-d}.

The kernel has exactly two complex dimensions and contains no nonzero smooth
function, because the two independent point atoms cannot cancel. In particular

    S_tilde delta_d = S delta_d.

If S was the actual operator of Omega, this is its **actual entire** original
far-field column F_Omega(theta,d), not the constant column from the earlier
abstract example. Reciprocity and S-I=i F/(4pi) also give

    S* delta_-d = delta_-d - i/(4pi) J conjugate(F_Omega(.,d)),

the exact time-reversed atom plus smooth correction already derived in R001.
The original input delta_d remains a distribution; it has not become L2.
For a nonempty sound-soft material the actual column is nonzero, by Rellich and
the unit modulus of the original plane on its wall. Its full optical identity
and all angular tails are retained without separately prescribing them.

## 5. Scope and actual next consequence

This rules out only the inference from one fully physical scattering operator,
unitarity, reciprocity, analytic smoothing, an exactly two-dimensional
distribution matching space and the original incoming atom to absence of a
second matching operator. It does NOT rule out using a second material's full
boundary Cauchy data, support, angular growth, annular PDE or geometry. In
particular S_tilde has no established obstacle realization and does not certify
dim_R K_A=2 for any annulus. It cannot be used as B, N2[2] or near-root evidence.

No additional certification or operator variations are proposed. The practical
consequence for confluence is limited: an angular-operator mechanism needs a
genuinely two-material physical input. Merely requiring the common column to
be one actual source is still insufficient. This diagnostic is secondary to
the authors' actual wall and physical-response work.
