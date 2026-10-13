# H-P2: reciprocal, positive unitary flow with singular fixed profiles

AUTHOR_UNVERIFIED. Minimal logical countertest only, not a physical obstacle
or a candidate counterexample to CB. This strengthens section 4 of PROOF_001.md
by retaining reciprocity and a two-dimensional distributional kernel. The
earlier one-point version remains unchanged as an append-only artifact.

## Statement and hypotheses

There exists a smooth path S(t), 0<=t<=1, of unitary operators on L^2(S^2)
such that: S(0)=I; S(t)-I has a smooth kernel; its kernel obeys acoustic
reciprocity K_t(omega,theta)=K_t(-theta,-omega); the generator
-i S(t)^*S'(t) is compact and strictly positive on every nonzero L^2 vector;
all phases stay in [0,1/2]; and, for each t>0,

    ker_{D'(S2)}(S(t)-I)=span_C{delta_d,delta_{-d}}.

In particular this distributional fixed space is finite-dimensional and
contains singular single-plane profiles, while the L^2 fixed space is zero.

## Proof

Let T=exp(Delta_S2), and h_+=T delta_d, h_-=T delta_{-d}. Injectivity of T
on distributions follows from its nonzero spherical harmonic multipliers
exp(-l(l+1)). Therefore h_+,h_- are linearly independent. They are real and
smooth. Let P be the orthogonal projection onto their two-dimensional span
in L^2. Define A=(1/2)T(I-P)T and S(t)=exp(i t A).

T is self-adjoint, real, smoothing, norm one, and commutes with the antipodal
unitary J f(omega)=f(-omega). The span of h_+,h_- is invariant under both
conjugation and J, so P and A are real and commute with J. A is positive
self-adjoint and ||A||<=1/2.

For any distribution f, Af=0 iff (I-P)Tf=0 iff
Tf=c_+h_+ + c_-h_- iff f=c_+delta_d+c_-delta_{-d}.
All implications use injectivity of T on distributions, never a bounded
inverse of T. No nonzero distribution in this span is L^2. Thus for
nonzero f in L^2,

    <Af,f>=(1/2)||(I-P)Tf||_2^2>0.

S(t) is unitary by the self-adjoint functional calculus, and its generator
is A. Its phases t lambda, lambda in spectrum(A), lie in [0,1/2]; no phase
wrap is used. The power-series estimate in PROOF_001 section 4 shows S(t)-I
is smoothing. Factoring exp(i t A)-I=A B_t(A) with
B_t(z)=(exp(i t z)-1)/z and B_t(0)=it proves, for t>0, that
ker_{D'}(S(t)-I)=ker_{D'} A: B_t(A) is invertible on L^2, and its form
it I plus smoothing makes it injective on distributions. This proves the
displayed kernel identity.

A has a real symmetric kernel and commutes with J. Every power A^n has a
symmetric kernel in the bilinear transpose sense, and commutes with J.
The same is true of S(t)-I by convergence of the series in smooth kernel
norms. Consequently

    K_t(omega,theta)=K_t(theta,omega)=K_t(-theta,-omega),

which is acoustic reciprocity. For any fixed real c!=0, the abstract
far-field operator F(t)=(S(t)-I)/(ic) is compact and normal, has this
reciprocity, and satisfies the unitary optical identity

    F(t)-F(t)^*=ic F(t)^*F(t).

It still annihilates both delta profiles. These are necessary abstract
operator properties only; this construction establishes no sound-soft
boundary realization.

## Applicability boundary and first unsupported implication

This exactly rejects the attempted implication from smoothing, finite
dimension, unitarity, reciprocity, the optical identity, positive compact
phase generation, and a no-winding bound to regularity of fixed incoming
profiles. It does not reject an implication using additional actual PDE
boundary realization; that extra input has not been derived.

The single nonautomatic arrow for J-U001 remains: use the actual two walls,
their complete Cauchy data and original plane source to rule out such a
singular fixed profile. Neither this model nor the two audited papers
answers whether an actual smooth strict shell can realize it.

## Dependencies, reproducibility and review

Spherical harmonics form a complete distributional basis; heat multipliers
are nonzero and rapidly decaying; self-adjoint spectral calculus and the
displayed elementary finite-rank projection identities. Check all harmonic
degrees, not a truncation. No numerical calculation is claimed.
No external result from either paper is used in this construction.
No descendants, verifier request or independent cold review was created.

## Addendum: compatibility with H-P3's infinite positive spectrum

Take c>0 and t>0. The same abstract F(t) has

    Re F(t)=sin(tA)/c.

Because every nonzero eigenvalue lambda of A lies in (0,1/2],
sin(t lambda)>0. A is injective on the infinite-dimensional L^2 space and
compact, so it has infinitely many positive eigenvalues. Thus Re F(t)
also has infinitely many positive eigenvalues (indeed a strictly positive
quadratic form on every nonzero L^2 vector), while F(t)delta_d=0.
This directly demonstrates that the spectral conclusion of
ACTUAL_SPECTRAL_RESTRICTION_003 does not by itself exclude a singular
incoming profile. Identifying F(t) with any actual obstacle difference would
require a further boundary-realization proof, which is neither supplied nor
claimed. No physical example is being proposed.
