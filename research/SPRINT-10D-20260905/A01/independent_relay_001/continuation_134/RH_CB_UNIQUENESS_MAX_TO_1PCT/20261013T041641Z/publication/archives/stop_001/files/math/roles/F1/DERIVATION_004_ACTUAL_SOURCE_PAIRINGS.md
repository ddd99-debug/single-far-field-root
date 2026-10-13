# F1 derivation 004 — return the nonlocal form to the actual sources

## Statement

For the SAME two actual whole-wall source measures
mu_j=q_j dS_Gamma_j, set tau=mu_1-mu_2 and
V=tilde U_1-tilde U_2, as in J-U001.
Let

    K_k(x,y)=sin(k|x-y|)/(4 pi |x-y|), K_k(x,x)=k/(4 pi),
    Q(mu,eta)=integral integral conjugate(dmu(x)) K_k(x,y) deta(y).

Then, with v the common actual FF4 farfield,

    Q(mu_i,mu_j)=Q_0=k/(16 pi^2)||v||_2^2=Im v(d)>0,        (9)
    Q(tau,tau)=0,    K_k*tau=0 everywhere.                  (10)

The actual cross single-layer pairings give, on putting
a_j=integral_Gamma_j conjugate(q_j) V,

    a_1+conjugate(a_2)=0,
    a_1-a_2=-E_V,
    E_V=integral_R3 (|grad V|^2-k^2|V|^2).                 (11)

Thus a_1=-E_V/2+i t and a_2=E_V/2+i t for some real t.
The unconjugated reciprocal pairing gives additionally

    integral_Gamma1 q_1 V + integral_Gamma2 q_2 V=0.        (12)

These exact actual-source constraints do not give a sign of E_V and are
already consequences of the same complete farfield and actual layer data.

## Hypotheses and precise source bookkeeping

The source orientation, fixed p, all modes, walls and domains are exactly
J-U001. No new source is selected. The extension tilde U_j is zero in its
own material and the actual U_j in its own fluid. It is a mathematical H1
extension, not an asserted field continuation.

The compact support of V follows from equality in the unbounded common
fluid component E. Hidden common-fluid components are retained. Smooth
compact individual walls give finite surface integrals even at contacts
or coincident patches; the single-layer trace is continuous.
All pairings use the full walls, without repartition assumptions.

## Proof of (9)-(10)

The exact sphere integral yields

    K_k(x,y)=k/(16 pi^2)
                integral_S2 exp(i k alpha.(x-y))dS(alpha).

For Rmu(alpha)=integral exp(-i k alpha.y)dmu(y), F_j=-Rmu_j.
Fubini therefore gives

    Q(mu,eta)=k/(16 pi^2)
                    integral conjugate(Rmu(alpha)) Reta(alpha)dS(alpha).

Since Rmu_1=Rmu_2=-v, the entire two-source Gram matrix is

    Q_0 [ 1  1
          1  1 ].

This proves (9)-(10), except the optical identification and strict
positivity, which follow next.

For each j, H_j=Phi^+*mu_j equals p on its whole wall, so

    <mu_j,H_j> = integral conjugate(q_j)p
               = -conjugate(v(d)).

Here brackets are conjugate-linear in the first source. The imaginary
part of the self-pairing is precisely Q(mu_j,mu_j), because the real part
of Phi^+ is real symmetric and its self-pairing is real.
Thus Q_0=Im v(d), agreeing with the full flux calculation.

If v were zero, outgoing Rellich plus connectedness of the own exterior
would give s_j=0 there; continuity on the wall would then give p=0 on the
wall. But |p|=1. Since the material is nonempty and bounded its wall is
nonempty, a contradiction. Hence Q_0>0.

Finally K_k*tau(x) is the exact entire sphere synthesis of Rtau=0, so it
vanishes everywhere. This last assertion concerns a mathematical entire
kernel, not the physical fields inside material.

## Proof of the actual cross identities (11)

The global mathematical layer identity is

    H_j=p-tilde U_j,       H_1-H_2=-V.

Let C_12=<mu_1,H_2> and C_21=<mu_2,H_1>.
Using each source's own wall value and the displayed difference gives

    C_12=-conjugate(v(d))+a_1,
    C_21=-conjugate(v(d))-a_2.

The Hermitian imaginary part of the outgoing kernel gives

    C_12-conjugate(C_21)=2 i Q(mu_1,mu_2)=2 i Q_0.

Substitution and Q_0=Im v(d) imply a_1+conjugate(a_2)=0.
In distributions (Delta+k^2)V=tau. Since V is compactly supported H1,
testing the equation against conjugate(V), justified by H1 approximation,
gives

    integral conjugate(V) dtau
      =-integral |grad V|^2+k^2 integral |V|^2=-E_V.

Conjugating yields a_1-a_2=-E_V, which is real. This proves (11).

## Proof of the unconjugated identity (12)

Symmetry of Phi^+(x-y), without conjugation, gives

    integral_Gamma1 q_1 H_2=integral_Gamma2 q_2 H_1.

Insert H_2=H_1+V and H_1=H_2-V and use H_j=p on its own
wall. The remaining incident pairing is

    integral p d(mu_1-mu_2)=-[F_1(-d,d)-F_2(-d,d)]=0.

This gives (12), with no need to compare fields in inaccessible fluid.

## Geometric and spectral checks

In strict nesting cl(D_1) subset D_2, V=U_1 in the complete shell and
zero outside it. Its trace on BOTH whole walls is zero. Hence a_1=a_2=0
and E_V=0: the full shell Dirichlet resonance relation, with no simple
eigenvalue or selected mode assumption. The nonlocal form has not removed
that resonance.

For general geometry, V's trace vanishes on any wall portion adjacent to
E and on portions covered by the opponent's material. Possible nonzero
traces occur at walls adjoining hidden common fluid. Formula (11) keeps
these traces, rather than setting them to zero by an invalid continuation.
No finite-component or transverse-intersection assumption is used.

Even when all these traces vanish, E_V=0 is an indefinite Helmholtz energy
identity. It does not imply V=0 without an additional bound; none is
assumed or proved here.

## Exact gap and scope

The hoped-for strictly positive radiation term disappears in the
DIFFERENCE direction: (9) is positive on the sum, while (10) annihilates
the difference. Calling the two positive diagonal entries independent
positive contributions would drop their equal mixed pairing.

First open arrow:
    the actual CB source and wall constraints
       -> a strictly signed constraint on nonzero V despite (9)-(12).

This is missing evidence, not a false physical uniqueness statement.
No operator countertest here is claimed to realize physical sources.

A precise possible next deduction is to retain the two-source block
operator with its real and imaginary parts, rather than only Q, and
identify a geometrically controlled sign for the real compact-field
energy or its cross term. Equations (11) explicitly state the quantity
that needs such control; unitarity does not provide it.

## Dependencies and reproduction

Uses only J-U001, the exact sphere integral, own-wall values of the
actual mathematical layers, Fubini, and compact H1 Green pairing.
The optical constant can be checked either from the self-pairing here or
DERIVATION_002_FULL_SCATTERING.md; both give k/(16 pi^2).

All steps are exact, all tails and original real source normals retained.
No numerical certificates, exterior publication, verifier requests or
formalization were used. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
N/X/CB/SC remain OPEN.

