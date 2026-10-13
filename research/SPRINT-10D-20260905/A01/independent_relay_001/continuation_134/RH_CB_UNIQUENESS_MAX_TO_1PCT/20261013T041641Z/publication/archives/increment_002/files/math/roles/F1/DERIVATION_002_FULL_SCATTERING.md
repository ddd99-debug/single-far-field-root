# F1 derivation 002 — full flux, reciprocity and closure

## Statement and scope

For the actual J-U001 pair and normalization in FIRST_DERIVATION_001.md,
the full scattering operators S_j=I+i c A_j, c=k/(8 pi^2), are unitary and
satisfy T S_j T=S_j^*, where Tg(alpha)=conjugate(g(-alpha)).
Let B=A_1-A_2, e=Delta_d and v=A_j e. The following exact consequences hold:

    B e=0,
    B^*(e+i c v)=0,
    B(Delta_{-d}-i c Tv)=0,                                 (5)
    B(Delta_{-d})=i c B(Tv).                                (6)

The second common illumination has total field conjugate(U_j).
The antiunitary map K_j=T S_j is an involution. Its orbit on e is exactly
contained in {e,h}, h=Delta_{-d}-i c Tv; in particular repeated time reversal
adds no further common incident state.

Equations (5)-(6) do NOT separately imply B Delta_{-d}=0 or B(Tv)=0.
No equality on unmeasured incident columns is asserted.

## Hypotheses and dependency boundary

Same physical hypotheses as J-U001, including all real boundary points,
complete complex farfields, k>0 and real sound-soft boundary condition.
Forward auxiliary fields exist for smooth Herglotz incident waves and for
each plane incidence. The exterior outgoing Dirichlet problem is unique.
Neither small obstacle size nor absence of interior eigenvalues is needed.
The single-layer source representation, including its sign, is exactly the
one in J-U001 and is used for each auxiliary forward solution. We never
invert the single-layer boundary operator.

All formulas below are proved directly. No imported manuscript fact,
accepted verdict, external paper theorem or hidden geometric hypothesis
is used.

## Proof of reciprocity, with full source densities

For a single obstacle write q_beta for the actual normal derivative of
the total field for exp(i k beta.x). On its entire wall, S^+ q_beta=p_beta.
The weakly singular scalar kernel is symmetric in its two arguments.
Consequently Fubini's theorem gives the bilinear identity

    integral p_{-alpha} q_beta
      = integral (S^+ q_{-alpha}) q_beta
      = integral q_{-alpha} (S^+ q_beta)
      = integral q_{-alpha} p_beta.

Multiplying by -1 and applying the FF4 source formula proves
F(alpha,beta)=F(-beta,-alpha).
Every source here is an actual source for the same obstacle. The argument
does not require selecting a preferred density among an interior-resonant
kernel, because it uses the physical q's themselves.
Taking complex conjugates in the kernel formula gives

    T A T=A^*.

Since T is anti-linear, it follows that T(I+i c A)T=I-i c A^*=S^*.

## Proof of unitarity and the constant

Initially let g be smooth on the full unit sphere. Stationary phase, or
the exact spherical-harmonic expansion with termwise radial asymptotics,
gives

    p_g(r omega)
      = (2 pi/(i k r))[
           exp(i k r)g(omega)-exp(-i k r)g(-omega)]
        +O(r^-2).

For a smooth g the differentiated remainder has the required O(r^-2)
bound as well. Adding the FF4 scattered wave gives incoming coefficient

    b(omega)=-(2 pi/(i k))g(-omega)

and outgoing coefficient

    a(omega)=(2 pi/(i k))[g(omega)+i k A g(omega)/(8 pi^2)]
            =(2 pi/(i k))Sg(omega).

Apply the imaginary part of Green's identity to the total field in
G intersect B_R, with material-outward wall normal. The wall term is zero
since the complete Dirichlet trace vanishes; the volume terms are real.
Thus Im integral_{S_R} conjugate(U_g) partial_r U_g=0.
The leading mixed incoming/outgoing terms have zero imaginary part, so
letting R tend to infinity gives

    0=k(||a||_2^2-||b||_2^2),
    ||Sg||_2=||g||_2.

The farfield kernel is smooth by the outgoing representation and smooth
dependence of the unique exterior solution on incidence, so A is compact
on L2. S=I+i c A is Fredholm of index zero. An isometry has trivial kernel,
hence index zero makes its range all of L2. It is unitary. Density extends
this conclusion from smooth g to L2; the plane delta is NOT treated as L2.

Expanding S^*S=I gives the generalized optical identity

    A-A^*=i c A^* A.                                      (7)

Also SS^*=I gives A-A^*=i c A A^*, hence A is normal.
The diagonal kernel identity in (7) is, precisely in FF4,

    Im F(d,d)=k/(16 pi^2) integral |F(alpha,d)|^2 dS(alpha).

This checks the 4 pi normalization rather than importing an FF1 constant.

## Proof of the common-column identities

S_1 e=S_2 e=w=e+i c v is a distribution plus a smooth function.
The smoothing kernels make compositions with these distributions well
defined. Applying S_j^* gives S_j^*w=e and subtracting yields
B^*w=0. Applying T and using T B^*T=B gives Bh=0 with

    h=Tw=Delta_{-d}-i c Tv.

Equivalently, subtract (7) for the two obstacles and apply to e:

    -B^*e=i c B^*v.

This is a distributional kernel identity, not an L2 norm argument for e.
For every ordinary test density g it states that the difference farfield
Bg has a fixed nonlocal pairing with v. In pointwise kernel form it is

    B(d,beta)-i c integral B(alpha,beta)conjugate(v(alpha))dS(alpha)=0. (8)

Reciprocity turns (8) into (6). It does not annihilate either term in (6).

## Closure under the legal time-reversal operation

K_j=T S_j is anti-linear and K_j^2=T S_j T S_j=S_j^* S_j=I.
For the two obstacles,

    K_1 e=K_2 e=h,
    K_1 h=K_2 h=e,
    S_j h=T e=Delta_{-d}.

Thus known common inputs span only span_C{e,h} under linear combinations
and this anti-linear operation. For any a,b in C the corresponding
own-fluid total field is exactly a U_j+b conjugate(U_j), and

    K_j(a e+b h)=conjugate(a)h+conjugate(b)e.

All these fields vanish wherever U_j vanishes on its own domain. The
common zero set of the family equals the zero set of U_j, since U_j is
itself a family member. Recombination alone supplies no independent nodal
restriction.

The common pair {e,h} should not be mislabeled two arbitrary plane waves.
Its second member contains a full-sphere Herglotz correction determined by
the first scattered field. No additional measurement is supplied.
Acting on an unobserved input with S_j again is not a legal common-input
deduction merely because S_1 and S_2 agree on e and h.

## First open arrow and reproducibility

First unsupported uniqueness arrow:
    these identities and actual CB geometry
       -> every remaining incident column is fixed (or a contradiction).

The identities prove necessary conditions but supply no such arrow.
The next test is the exact infinite-dimensional operator construction in
DERIVATION_003_OPERATOR_COUNTERTEST.md. Reproduce this derivation by
checking source reciprocity, the flux coefficients, expansion of S^*S,
and K^2=I in that order. No source layer is crossed and no angular mode,
tail, or interior-resonance subspace is discarded.

N/X/CB/SC OPEN; author status FRESH_NOT_SUBMITTED, NOT_FORMALIZED.

