# F1 derivation 003 — exact full-mode logical operator countertest

## Tested implication

The ONLY implication tested is:

    smooth analytic full farfield kernels, reciprocity, flux unitarity,
    normality, and equality of the whole column at the original fixed d
       -> equality of the full scattering operators.

This implication is false. The example below is an operator countertest,
not a physical obstacle pair, not a proposed nonunique CB configuration,
and not a construction/root search. It supplies no physical counterexample
to N, X, CB or SC.

## Construction, on the actual full angular Hilbert space

Fix the same arbitrary k>0 and d in S2; let c=k/(8 pi^2).
Choose real orthonormal spherical harmonics Y_{lm} with polar axis d,
l>=0, -l<=m<=l. Their parity is Y_{lm}(-alpha)=(-1)^l Y_{lm}(alpha).
Choose a real degree-one harmonic g proportional to a.alpha where a.d=0,
normalized to L2 norm one; thus g(d)=g(-d)=0.

For each l let theta_l=-exp(-(l+1)^2), and define S_1 by

    S_1 Y_{lm}=exp(i theta_l)Y_{lm}.

Define S_2 to agree on every basis vector except g, on which

    S_2 g=exp(2 i theta_1)g.

Set A_j=(S_j-I)/(i c). The construction includes EVERY angular basis mode.
All the phases are nonzero and lie strictly between -pi and zero,
including the modified one. There is no finite-mode replacement of the
Hilbert space.

## Complete verification

1. Unitarity. Each S_j is diagonal in a complete orthonormal basis with
unit-modulus eigenvalues. Thus both S_j^*S_j and S_j S_j^* are I.

2. Compactness, analyticity and infinite rank. The eigenvalues
a_{lm}=(exp(i theta_{lm})-1)/(i c) tend to zero faster than exponentially
in l, and are nonzero for every l,m. The kernels

    F_j(alpha,beta)=sum_{l,m} a_{lm}^{(j)}
                         Y_{lm}(alpha)Y_{lm}(beta)

converge with all derivatives. They are real analytic jointly in alpha,
beta: each harmonic is the restriction of a homogeneous polynomial, whose
growth on any fixed complex compact set is at most exponential in l up to
polynomial factors, while the coefficients decay like exp(-l^2).
The exceptional term is a single polynomial product.
Each A_j is compact, infinite rank, injective, and has dense range.
Hence a lack of injectivity of an individual A_j is not the mechanism.

3. Reciprocity. Each kernel term obeys

    Y_{lm}(-beta)Y_{lm}(-alpha)
      =Y_{lm}(alpha)Y_{lm}(beta).

Therefore F_j(alpha,beta)=F_j(-beta,-alpha). Equivalently
T A_j T=A_j^* and T S_j T=S_j^*. Normality is immediate from diagonality.

4. Full optical identity, including all tails. A scalar eigenvalue
a=(exp(i theta)-1)/(i c) satisfies

    a-conjugate(a)=i c |a|^2.

Applying this to every basis coefficient proves exactly
A_j-A_j^*=i c A_j^*A_j, with convergent full kernel sums.
No floating-point agreement or truncated residual is used.

5. Equal nonzero original column. The only kernel difference is

    (A_2-A_1)(alpha,beta)
       =[(exp(2 i theta_1)-exp(i theta_1))/(i c)]g(alpha)g(beta).

At beta=d this is identically zero on the whole observation sphere because
g(d)=0. The common column v is not zero, since its constant-harmonic
coefficient a_00 Y_00(d) is nonzero. At least one zonal harmonic contributes
at every l, so this is not a finite angular incident response.

6. Unequal operators. The coefficient of g(alpha)g(beta) is nonzero,
so A_1 is not A_2. Even the opposite plane column agrees, since g(-d)=0.
All the exact closure identities in DERIVATION_002_FULL_SCATTERING.md hold.

These six checks constitute an exact proof of the logical countertest.

## What this rules out, and what it does not

It rules out a proof that obtains full-operator equality solely from the
listed operator laws and the one measured column. Adding analyticity,
injectivity, dense range or retaining the full angular tail does not repair
that particular implication.

The construction has no material set D, no physical complete wall source
q and no assertion of realizability as scattering by a connected smooth
obstacle. The missing physical boundary-realization condition is precisely
where a uniqueness argument would have to add information. In particular,
this test cannot refute uniqueness for actual sound-soft obstacles.

## First open arrow and next executable deduction

Open arrow:
    actual CB wall/source realization of the common-column laws
       -> an additional constraint excluding every nontrivial completion.

Next: put the nonlocal optical form directly back onto the TWO actual
whole-wall sources, retaining the mixed pairing and all hidden-fluid
geometry. Determine whether the resulting positive radiation form contains
a strict positive term not already annihilated by equality of the column.

Dependency: DERIVATION_002_FULL_SCATTERING.md for normalization only.
The construction and its checks are self-contained exact mathematics.
Reproduction requires no numerical computation and no external source.
Status: FRESH_NOT_SUBMITTED; NOT_FORMALIZED; N/X/CB/SC OPEN.

