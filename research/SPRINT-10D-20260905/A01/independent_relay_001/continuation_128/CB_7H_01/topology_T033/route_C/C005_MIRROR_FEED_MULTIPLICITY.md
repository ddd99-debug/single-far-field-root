# C005 — actual mirror feed needs two real modes in EACH parity sector

AUTHOR_RESEARCH / CHECKPOINT. A necessary condition for the explicit C004
geometry and any nested pair with the stated reflection symmetry. It is not
an assumption that the spectrum is simple, nor a full-CB uniqueness result.

## Exact claim

Let D_1 strictly inside D_2 be smooth bounded materials with connected own
exteriors and connected whole boundaries; suppose BOTH are invariant under
R:x->x-2(d.x)d (reflection through a plane normal to the original d; the
origin is on that plane). Suppose their actual coefficient-one incident p
fields have equal complete far fields. In the bounded shell D_2 minus
closure(D_1), the real Dirichlet eigenspace at k^2 must have dimension at
least two in the even parity and at least two in the odd parity. In
particular its total real dimension is at least four.

The C004 materials meet the geometry hypotheses. The criterion does not
assert that their actual eigenvalue multiplicities have any particular value.

## Derivation from the original field

Let U be the ACTUAL field for D_1 and p. Equal data gives zero U on the
whole outer wall as well. Reflection gives U^R(x)=U(Rx), the actual D_1
field for the deduced opposite incidence p^-=exp(-ik d.x); it also vanishes
on the outer wall, because BOTH geometries are reflection invariant. These
are consequences of the one originally assumed pair, not extra independently
available incident controls.

Set C=(U+U^R)/2 and S=(U-U^R)/(2i). They solve Helmholtz in the whole G_1,
are zero on both shell walls, have even and odd parity respectively, and

    C=cos(k d.x)+s_C,  S=sin(k d.x)+s_S,

with s_C,s_S outgoing. Their shell restrictions and their complex conjugates
all lie in the corresponding complexified REAL shell eigenspaces.

Suppose, for example, the even real eigenspace had dimension at most one.
It cannot be zero, since C vanishing on an open shell would give C=0 in G_1,
contradicting its O(1) standing incidence at infinity. Thus C=c psi in the
shell with real nonzero psi. The imaginary part after multiplication by a
constant phase is zero on an open set, so unique continuation makes C
constant-phase throughout G_1. Its real cos incidence and outgoing O(r^-1)
remainder force that phase to be real: along a sequence x=t d with
cos(kt)=1, the imaginary part cannot decay otherwise. Consequently C is
real throughout G_1 and s_C=C-cos(k d.x) is both real and outgoing.

A real outgoing Helmholtz field is zero. Indeed outside a sphere its real
conjugate is incoming; the simultaneous outgoing/incoming spherical Hankel
expansions and their nonzero Wronskians force every coefficient to vanish.
Continuation gives s_C=0 throughout G_1. Thus cos(k d.x)=0 on all partial D_1.
Since partial D_1 is connected, its d.x values, lying in a discrete set,
must be constant. A smooth compact surface bounding a nonempty 3D open
material cannot be contained in a plane. This is a contradiction.

The odd case is identical with the sequence sin(kt)=1 and the zero planes
of sin. Hence each parity eigenspace has real dimension at least two.
Even/odd spaces are independent, proving the four-dimensional minimum.

## Physical consequence for the construction mechanism

Choosing a single standing mode or merely tuning one accidental double
eigenvalue cannot supply the actual plane feed of this mirror-symmetric
whole geometry. The full two-parity multiplicities AND the infinite interior
identity C004(8) must be satisfied. This is a new calculation in this route;
its corpus-wide novelty is UNRESOLVED and it has not been independently reviewed.

Removing mirror symmetry removes THIS four-mode deduction; it does not supply
(8). The geometric way to do that is a genuinely nonplanar or twisted closed
collar, for which the fixed-p phases and the two curvature components must
remain tied to the actual embedding. They are not free illumination phases.
