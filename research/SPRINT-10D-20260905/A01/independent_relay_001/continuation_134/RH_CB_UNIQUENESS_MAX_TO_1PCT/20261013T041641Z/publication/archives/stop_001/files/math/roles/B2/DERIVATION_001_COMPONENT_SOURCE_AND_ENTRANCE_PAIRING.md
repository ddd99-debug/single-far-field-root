# B2.001 — one actual component, its complete entrance source, and the hidden overlap pairing

AUTHOR / hostile reconstruction; RH_MODE=RETHLAS_ONLY; UNIQUENESS_ONLY.
Same lead 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; run 20261013T041641Z.
Requested gpt-6-astra / ultra, fork=false, priority inheritance expected;
effective backend, model attestation and tier UNKNOWN. No descendants.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED. This is not a final cold review.

## 1. Statement, exact hypotheses and dependencies

Keep the entire J-U001 object: fixed k>0, d in S² and p=exp(ik d·x)
with coefficient exactly one; two bounded nonempty connected materials D_j,
smooth embedded one-sided entire connected walls Γ_j, connected own exteriors
G_j. Their actual fields U_j=p+s_j have zero trace on ALL their own walls,
outgoing s_j and identical complete FF4 far fields. Set L=Δ+k²,
ν_j from D_j into G_j, q_j=∂_{ν_j}U_j, H_j=S_jq_j with
Φ(x,y)=exp(ik|x-y|)/(4π|x-y|). Thus LH_j=-q_j δ_{Γ_j},
H_j=p in D_j and H_j=p-U_j in G_j. These are mathematical layers.

E is the unbounded common-fluid component; equality of U_1,U_2 is used
only in E. O_j=G_j\cl(E). Fix ONE nonempty component C of O_1.
Write w=U_1 on C, zero elsewhere, and T_2=zeroext(U_2)=p-H_2.
In particular T_2 is zero in the second material, not its physical field
there. For compactly supported H¹ fields define

    a(v,z)=∫ [∇v·∇conj(z)-k²v conj(z)].

The conclusion below gives the exact component source and

    -a(w,T_2)
      = ∫_{Γ_2∩C} U_1 conj(q_2)
      = ∫_{B_C∩G_2} q_1 conj(U_2)
      = ∫_{P_C} q_2 conj(p)-∫_{B_C} q_1 conj(H_2).       (1.1)

B_C and P_C are defined in section 3. No sign or nonzero value of these
complex pairings is claimed. The actual q_2 on its COMPLETE wall occurs in
H_2. The full resonant kernel of C, and every partner component, is retained.

Dependencies read FULL: B1.003, I.003, E1 component attack 002 and E1 first
derivation 001. I.002 and B1.005 were also read FULL for source/sign checks.
The H01 and direct-entrance arguments are reconstructed below. This note
does NOT use E1's additional C044-dependent same-j closure separation;
its primary C044 proof was not read by B2. No foreign acceptance label is
a premise. Basic tools are smooth own-wall regularity, weak Green identity,
unique continuation and the supplied actual single-layer representation.

## 2. The actual field on C and its entrance

The own-wall zero extension of U_1 is locally Lipschitz. The boundary of C
is contained in ∂O_1⊂Γ_1∪Γ_2. On its own-wall part U_1=0; a boundary
point in G_1 is in ∂E, where the common-E limit on the other zero wall
is zero. On an enclosing ball |U_1(x)|≤A dist(x,∂C) for x∈C.
Distance cutoffs followed by interior mollification give U_1|C∈H01(C).
The cutoff-gradient error is uniformly bounded on a shrinking interior
strip, whose volume tends to zero. Hence

    L U_1=0 in C,       a(w,w)=0.                       (2.1)

The restriction is nonzero: otherwise continuation in connected G_1
would kill the actual plane-plus-outgoing field. Its entire eigenspace
at k² is kept; (2.1) is not coercivity.

For completeness choose a path inside G_1 from C to E and take its first
exit z from C. Then z∈G_1∩∂E∩Γ_2. A sufficiently small ball stays in
G_1, and the smooth Γ_2 splits it into two connected sides. Its G_2 side
is in E; its D_2 side is in this same C. Thus there is an open entrance
P⊂Γ_2∩G_1, with U_1 solving across it and

    U_1|P=0,       ∂_{ν_2}U_1|P=q_2.                  (2.2)

q_2 is not identically zero on P: zero Dirichlet and conormal data on an
open own-wall patch would kill U_2 in connected G_2. An integral of
q_2 against p may nevertheless vanish. No pointwise nonvanishing is used.

## 3. The component source, including contacts without smooth cell assumptions

C has finite perimeter. One direct bound is to mollify its indicator:
the gradient is supported in an ε-neighborhood of ∂C⊂Γ_1∪Γ_2,
is O(ε^-1), and that neighborhood has volume O(ε) on a fixed ball.
The resulting uniform BV bound proves the assertion. Let ∂*C carry
its perimeter measure, which is H² on the reduced boundary. Put

    B_C=∂*C∩Γ_1,
    P_C=∂*C\Γ_1.                                     (3.1)

These disjoint pieces count each boundary point once. Almost everywhere
on B_C, n_C=-ν_1: C lies on the own-fluid side. Almost everywhere on
P_C, the point lies in Γ_2∩G_1, the adjacent common-fluid side is E,
and n_C=ν_2. Consequently (2.2) holds there. Shared buried wall points
belong to B_C and keep q_1; no cancellation with q_2 is presumed.
Transverse crossings have zero H² measure. Reduced-boundary measures,+rather than a finite list of smooth cells, carry any remaining contacts.

The zero value trace gives ∇w=1_C∇U_1. Extend ∇U_1 smoothly through its
own wall solely to use the BV product formula. The volume term vanishes
by LU_1=0 in C, and the resulting exact distribution is

    μ_C:=Lw=q_1 H²|B_C - q_2 H²|P_C.                  (3.2)

This smooth extension is not a physical or Helmholtz extension. Formula
(3.2) uses only the true one-sided derivatives. There is no new edge charge.

For every entire Helmholtz solution f, using a cutoff equal to one around
cl(C),

    ⟨μ_C,f⟩=∫_C U_1 Lf=0.                             (3.3)

In particular

    ∫_{B_C}q_1 conj(p)=∫_{P_C}q_2 conj(p).             (3.4)

Both complete entrance and own-wall pieces are required here: a selected
small entrance patch alone is not the entire component source.

Since Φ has LΦ=-δ, convolution and whole-space outgoing uniqueness give

    w=S_{P_C}q_2-S_{B_C}q_1.                          (3.5)

Indeed the right side has distributional L equal to μ_C; its difference
from w is an entire outgoing Helmholtz solution, hence zero. Thus the two
actual partial sources have exactly equal fields off cl(C), in all modes.
This does not allow either partial source to be independently changed.

## 4. Exact original-plane/overlap pairing

T_2 is locally H¹, LT_2=q_2 δ_{Γ_2}, and is zero on its ENTIRE own wall.
All weak pairings below are well-defined with a fixed compact cutoff equal
to one around cl(C). Its weak equation tested by w gives

    a(w,T_2)=-∫_{Γ_2}w conj(q_2)
             =-∫_{Γ_2∩C}U_1 conj(q_2).               (4.1)

Conversely test (3.2) by conj(T_2). This can be justified by smooth H¹
approximation and the smooth-wall trace bound; the component source has
bounded smooth-wall density. The entrance trace of T_2 is zero. On B_C
it vanishes in cl(D_2), and equals U_2 in G_2. Hence

    a(w,T_2)=-∫_{B_C∩G_2}q_1 conj(U_2).               (4.2)

The supports meet in K_C=C∩G_2=C∩O_2, namely ALL hidden common fluid
inside C, with no equality of its two fields asserted. Thus

    a(w,T_2)=∫_{K_C}[∇U_1·∇conj(U_2)-k²U_1conj(U_2)]. (4.3)

This is an absolutely integrable volume pairing; no hidden-cell summation
or boundary regularity is imposed.

Now use the complete actual source condition H_2=p in D_2 and
H_2=p-U_2 in G_2, and subtract (3.4). It gives precisely

    ∫_{B_C∩G_2}q_1 conj(U_2)
       =∫_{B_C}q_1[conj(p)-conj(H_2)]
       =∫_{P_C}q_2 conj(p)-∫_{B_C}q_1 conj(H_2).      (4.4)

Equations (4.1)–(4.4) prove (1.1), with the sign fixed by LΦ=-δ.
Writing the retained partner layer explicitly, the last integral is

    ∫_{x∈B_C}∫_{y∈Γ_2}
       q_1(x) conj(Φ(x,y)) conj(q_2(y)) dS_y dS_x.     (4.5)

Its weak 1/|x-y| singularity is integrable even for overlapping smooth
wall patches. The full conjugated kernel and full actual q_2 are essential.
On P_C, H_1=p because U_1=0 there, so the entrance term can equivalently
be written ∫_{P_C}q_2 conj(H_1), using the full original q_1.
No incoming physical illumination has been added by conjugate testing.

## 5. What the attempted nonautomatic implication actually gives

The proposed shortcut is: both materials reproduce the same nonzero p,
so subtract their reproductions and remove a component or force zero
hidden cross energy. The exact calculation identifies its first false
substitution:

    H_2=p on all B_C.                                 (FALSE premise)

The source condition gives this on B_C∩cl(D_2), but on B_C∩G_2 the
correct value is p-U_2. That very trace survives in (4.2). It is not a
free load and is not zero by any common-E identity. The entrance q_2 is
nonzero as a function, but its complex p-pairing has no prescribed sign
or nonzero value. Replacing (4.5) by a radiation norm also changes the
pairing: (4.5) is a mixed full-kernel expression.

Thus (1.1) connects the original source conditions to the exact hidden
energy on ONE component. It does not yet supply an incompatibility;
unlike a bare DtN relation, it identifies the precise actual source term
which obstructs the attempted removal. Further leaf and resonant-kernel
tests are the next input, not assumed conclusions of this record.

## 6. Scope and reproduction

All original angular modes, resonances, fixed p, contacts and hidden fluid
remain. No material is regrouped. Neither simple spectrum, smallness,
analytic wall, transverse global intersection, finite hidden-cell count
nor shared-wall connector is assumed. Whole-wall connectedness has not
provided an extra constraint here; accordingly no full-CB gain is claimed.

Reproduce: perform the distance cutoff; use the BV product formula to
obtain (3.2); test by conj(p), conj(T_2), and w in the two orders; insert
the complete actual layer identities. Check the signs also when C is
a nested shell: its inner source is +q_1 and outer source is -q_2.
There is no numerical experiment, truncated spectrum or verifier result.

FIRST OPEN ARROW: show that the retained buried trace/source pairing in
(4.4), for these actual coefficient-one-p solutions, is incompatible with
a nonzero C and its actual partner components. All N/X/CB/SC remain OPEN.

Verdict: CHECKPOINT.
