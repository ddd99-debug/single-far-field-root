# R004 A: why constant-phase reduction retains an interior kernel

RH_MODE=RETHLAS_ONLY. Preserved attempted implication and exact kernel.
The original source q, fixed unit plane p, and all original resonances
are retained. No physical example or alternate illumination is solved.

## Statement

Suppose, as a diagnostic subcase for an attempted common-component
classification, that the ACTUAL entire transforms obey H#=kappa H
globally. Then |kappa|=1 and there is a nonzero entire Helmholtz field

    v=p#-kappa p-(i kappa/2)H                           (R1)

whose restriction to D is a Dirichlet eigenfunction at k^2 and

    partial_nu v=conjugate(q)-kappa q on Gamma.         (R2)

Thus this subcase forces actual interior resonance. It is not ruled
out by the original problem, which explicitly permits that resonance.

## Proof from the full original interior relation

Since H is nonzero, reflecting twice gives |kappa|=1. Put
r=conjugate(q)-kappa q. From H=-integral Jq and H#=-integral Jconjugate(q)
one has integral Jr=0 identically. The angular representation or its
power series therefore gives zero full far field for the outgoing
single layer S r. Exterior Rellich and connectedness of G give S r=0
in G, and smooth single-layer continuity gives its zero boundary value.

The original interior identity is S q=p on D, and its physical conjugate
is S# conjugate(q)=p# there. The exact fundamental-solution difference

    Phi-Phi#=(i/2)J

uses Phi=(i/4)H0^(1), J=J0, and real physical distance. Consequently

    S conjugate(q)=p#+(i/2)integral Jconjugate(q)
                   =p#-(i/2)H#.

Subtract kappa S q. On D the layer S r is exactly (R1). It therefore
has zero trace and solves Helmholtz. If v were zero on D, its entire
formula would give p#-kappa p=(i kappa/2)H everywhere. Along a real
ray with d dot theta nonzero, the left side has two distinct undamped
plane frequencies and the right side is O(r^(-1/2)), by the actual
compact-source J0 asymptotic. Frequency averaging over [R,2R] is a
contradiction. Thus v is nonzero.

For the sign in (R2), the zero exterior extension of a zero-trace
interior field v satisfies (Delta+k^2)(1_D v)=-partial_nu v delta_Gamma.
On the other hand (Delta+k^2)S r=-r delta_Gamma. Their equality proves
(R2). The standard derivative jump gives the same sign. All spaces
are classical here because the original wall and densities are smooth;
the identity also has its natural H^(-1/2) interpretation.

## Exact failed inference

The tempting claim H#=kappa H implies conjugate(q)=kappa q deletes
the kernel r in (R2). The only conclusion is that r is an interior
Dirichlet eigenfunction normal derivative. No nonresonance hypothesis
is available. The field v retains two fixed plane atoms and the actual
smooth Herglotz correction; omitting its H term also changes (R1).

Even proving that a zero-K common component forced global proportionality
would leave this kernel obligation. No such global proportionality has
been established, and no claim is made that (R1)-(R2) can actually occur
for the original source. This is missing evidence, not a physical
counterexample or an impossibility result.

The first unpaid line is an original-source argument excluding the
nonzero eigenfunction (R1) while preserving the regular source terms.
Reproduce the Phi-Phi# sign and the original interior identities before
forming r; do not replace far-field injectivity on angular densities
by injectivity on boundary densities at an eigenvalue.
