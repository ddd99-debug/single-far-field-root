# Conditional application: arbitrary separated nonrotational common obstacles

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author application analysis. Configured Astra/ultra; backend UNVERIFIED. The proposed R4 rigidity statement below is an assumption for this packet, not an independently verified theorem. No verifier called. Original UNRESOLVED.

## 1. Proposed new dependency, stated exactly for this application

Let ell=o+R a, |a|=1, and let R_t denote rotation by t around ell. Set

    L=[a cross (x-o)] dot grad,
    P_M(z)=z product_(m=1)^M (z^2+m^2), M an integer >=0.

**FR (proposed R4 finite-angular physical rigidity).** Fix the original k>0 and coefficient-one p(x)=exp(ik x dot d), with d parallel to a. Let D be an original-admissible bounded open one-sided C-infinity obstacle with connected exterior G_D, with every permitted component and topology allowed. Let U_D=p+s_D be its ACTUAL sound-soft total field, zero on the whole boundary, with only s_D outgoing. If for some finite M one has the exact local differential identity

    P_M(L)U_D=0 on the whole connected G_D,

then R_t D=D for every t.

This formulation does not presume G_D rotational, does not evaluate U_D at rotated points inside material, and does not infer the identity from a numerical cutoff. The application below assumes precisely this implication. The R4 author must supply its complete outgoing/resultant proof and the lead must bind any later verification to that exact proof. This packet neither proves nor certifies FR.

## 2. Exact subclass and conditional conclusion

Keep the original fixed k,d and unit incident coefficient. Let ell have a parallel to d. Let A and B be nonempty bounded open one-sided C-infinity obstacles invariant under every rotation about ell. Assume

    closure(A) is compactly contained in B,
    Omega=B minus closure(A) is a nonempty connected smooth domain.

Let C be empty or a bounded open one-sided C-infinity obstacle with

    closure(C) intersect closure(B) = empty.

There is no symmetry, ball shape, number-of-components, meridian separability, safe-angle, star-shapedness, spectral-multiplicity, or size hypothesis on C. Retain all required connected-exterior hypotheses: A, B, D1=A union C, and D2=B union C are original-admissible. No component of C is removed.

**Conditional conclusion, assuming FR.** If the full complex far fields of D1,D2 agree for the original plane, then C is invariant under every R_t. In fact every connected component of C is individually invariant. Equivalently, if C is not rotational about ell, then the actual U_(A union C) has NONZERO whole complex trace on boundary(B), its L2 trace norm is strictly positive, and D1,D2 have different full complex far fields.

No uniform lower bound is asserted. If C is rotational, this argument alone does not decide whether a second wall is possible. This is a conditional restricted physical exclusion, not full-class uniqueness or an actual counterpair.

## 3. Old full-shell dependency and complete proof of the application

### Step 1: same data forces the entire second zero wall

Since D1 is contained in D2, G_D2 is contained in G_D1. The outgoing difference of their scattered fields has zero far field under the same-data assumption. The standard outgoing spherical-harmonic argument gives zero outside a ball, and interior Helmholtz continuation in the connected ACTUAL G_D2 gives U_D1=U_D2 on all of G_D2. By strict nesting and separation from C, U_D1 is smooth in a full neighborhood of every point of boundary(B). Taking the exterior trace gives

    U_D1=0 on ALL boundary(B).                              (3.1)

Conversely, if (3.1) holds, restriction of U_D1 to G_D2 is a genuine total field for D2: it vanishes on boundary(B) and every boundary component of C, has the original p and the same outgoing scattered part. Direct exterior uniqueness identifies it with U_D2. Thus in this exact nested setup the full outer-wall trace condition and same full far field are equivalent. No inaccessible fluid component is assigned equality.

### Step 2: obtain the actual nonzero whole-shell eigenfield

Put U=U_D1. Separation gives Omega subset G_D1. Its whole boundary is the disjoint union boundary(A) union boundary(B). The original material condition supplies zero trace on the whole inner wall, and (3.1) supplies the whole outer wall. Therefore

    U|Omega is in H_0^1(Omega;C),
    -Delta U=k^2 U weakly on Omega.                         (3.2)

It is not zero identically: otherwise interior continuation on connected G_D1 makes U zero everywhere, contradicting U=p+O(1/r). Smoothness up to both complete walls and the cutoff-in-a-boundary-strip argument justify H_0^1; all these details occur in the complete phase059 proof copied into this packet.

### Step 3: exact finite angular annihilator -- OLD phase059

For clarity the complete mathematical core is repeated here. Let E_k(Omega) be the full complex Dirichlet k^2 eigenspace in H_0^1(Omega), not a chosen finite set of modes. Energy gives ||grad v||_2^2=k^2||v||_2^2. Compactness of H_0^1 into L2 implies E_k is finite dimensional: an infinite L2-orthonormal eigen-sequence would have bounded H1 norm and an L2-convergent subsequence, impossible.

Rotations preserve the entire smooth Omega and its Dirichlet condition. They act unitarily on E_k, with skew-Hermitian generator L. The finite-dimensional spectral theorem diagonalizes L; 2pi periodicity makes its eigenvalues im with m integer. For v in the m eigenspace,

    m^2 ||v||_2^2=||Lv||_2^2
      <= R_perp^2 ||grad v||_2^2
      = k^2 R_perp^2 ||v||_2^2,
    R_perp=sup_(x in Omega)|a cross (x-o)|.

Thus every occurring |m| is at most M=floor(k R_perp), and the exact polynomial P_M annihilates every v in E_k. In particular P_M(L)U=0 on the open Omega. The Euclidean rotation generator commutes with Delta, so P_M(L)U is a homogeneous Helmholtz solution everywhere on the true G_D1. Interior continuation therefore yields

    P_M(L)U=0 throughout G_D1.                              (3.3)

No rotation of a field value through C was used. L is a local Cartesian differential operator; its use on a nonsymmetric physical exterior is legitimate. Smoothness and the full Dirichlet eigenspace justify all powers on Omega. No finite-mode approximate equality is substituted for (3.3).

This entire Step 3 is the phase059 result, not a new C084 contribution. Complete old statement and proof including the fixed-obstacle foundation are copied verbatim as OLD_PHASE059_STATEMENT.md and OLD_PHASE059_COMPLETE_PROOF.md.

### Step 4: the only new theorem input -- proposed FR

Apply FR to the ACTUAL obstacle D1=A union C and its ACTUAL field U. Its hypotheses are precisely original admissibility, the aligned original unit plane, outgoing scattered part, whole Dirichlet wall condition, and the exact global identity (3.3). Conditional on FR, this proves

    R_t(A union C)=A union C for every t.                   (3.4)

The theorem is applied with the full C present. Neither U nor its sources are replaced by those of A alone.

### Step 5: recover the geometry of every common component

Separation implies A intersect C=empty. Consequently C=(A union C) minus A. Since A and (conditionally) A union C are invariant,

    R_t C=R_t[(A union C) minus A]
          =(A union C) minus A=C.

For a connected component C_alpha and x in C_alpha, the continuous orbit t->R_t x stays in C. Its image over any time interval is connected and contains x, so it remains in C_alpha. Thus R_t C_alpha is contained in C_alpha; applying R_-t gives equality. No permutation of separate components can evade continuous rotational invariance.

If C is nonrotational, (3.1) is therefore impossible, proving the full residual nonvanishing. Continuity on the compact smooth boundary(B) makes a nonzero trace nonzero on a positive-area patch, giving a strictly positive L2 norm. Step 1 then gives different full far fields. QED, conditional on FR.

## 4. Complete Cauchy/source accounting

For actual zero extensions Wj into Dj, with material-to-fluid normals,

    (Delta+k^2)W1=q_A delta_boundary(A)+q_C1 delta_boundary(C),
    (Delta+k^2)W2=q_B delta_boundary(B)+q_C2 delta_boundary(C).

Each expression includes every connected component of C. The q_Cj terms are generally nonzero. Under actual equal data, equality on G_D2 gives equality of their full exterior Cauchy traces near every C component, so q_C1=q_C2. Only in the DIFFERENCE can these equal sources cancel. Explicitly

    W1-W2=1_Omega U,
    (Delta+k^2)(W1-W2)=q_A delta_boundary(A)-q_B delta_boundary(B).

The inner plus and outer minus signs agree with -partial_nOmega U for the chamber zero extension. This nonradiating compact shell source is not set to zero. The finite-annihilator continuation in Step 3 is an interior equation on G_D1, not a source-free assertion for an extension through A or C. In particular derivatives P_M(L)U are not asserted to satisfy zero trace on the nonsymmetric C wall, and no value/double-layer terms of their zero extensions are suppressed.

There are no artificial caps: the shell uses both complete original walls and is disjoint from C. Its smooth boundaries may have multiple connected components, all retained. On a large sphere the exact outer relation remains

    (partial_r-Lambda_out)U=(partial_r-Lambda_out)p.

The incident term cancels only in the difference of the two actual total fields. No homogeneous outgoing condition is imposed on a total field.

## 5. Hypothesis tests, degenerate cases, and limits

### Is shell connectivity needed?

It is sufficient but not essential for this application. Suppose instead that Omega is a nonempty bounded smooth rotational open set, possibly disconnected. Every connected component Omega_alpha is invariant under every R_t: the continuous orbit of any point stays in the same connected component, and inverse rotations give equality. Each component has smooth complete boundary drawn from boundary(A) and boundary(B), and U is not identically zero on any nonempty one by continuation in G_D1. Apply Step 3 on any one such component and then continue the resulting exact polynomial identity globally. This removes shell connectivity without a finite-intersection assumption. The frozen main subclass in Section 2 retains connectivity; this paragraph explicitly records the justified enlargement.

### Is closure(C) disjoint from closure(B) needed?

It is a clean sufficient geometric condition for all uses: (i) Omega is actual fluid of U, (ii) U is smooth near the whole outer wall, and (iii) C is disjoint from A and can be recovered from A union C. It is not claimed to be logically necessary for every broader formulation. However it cannot simply be deleted from this application.

If C enters Omega, the physical field is not defined on the full rotational shell. The correct punctured region Omega minus closure(C) is generally nonrotational, so the finite-dimensional rotation action used in Step 3 is unavailable. Its added boundary components cannot be ignored.

If C is allowed inside A, rotationality of A union C no longer implies rotationality of C. Exact geometric hostile control: take coaxial A=B_2(0), B=B_3(0), and the nonrotational ball C=B_(1/4)((1/2,0,0)), with axis the z-axis. Then C subset A and A union C=A is rotational, although C is not. This refutes only the geometric recovery implication without separation; it is not an original same-data counterpair. Redundant hidden common material cannot be recovered from a union.

If B and C have disjoint interiors and their union is itself a one-sided smooth admissible open set, distinct components cannot touch: a common boundary point would have a connected local material half-chart meeting the two relatively disjoint open-and-closed parts B,C. Thus in that nonoverlapping setting admissibility already prevents touching closures. Overlap cases require separate geometry and are not included here.

### Zero eigenspace and empty-common-object cases

If the full shell eigenspace E_k(Omega) is {0}, Step 2 already contradicts the nonzero U|Omega. This is an old direct spectral exclusion and does not use FR. If the real invariant eigenspace E_0(Omega,k) is {0}, or more generally has dimension at most one, the stronger old phase059 aligned-plane conclusion already excludes the wall. The current conditional gain concerns arbitrary multiplicity, including dimension at least two.

If C is empty, it is rotational and the new C-based exclusion is vacuous. The argument does not exclude all aligned nested rotational pairs. The same limitation holds for nonempty C when every component is rotational. For M=0, P_0(L)=L; the phase059 identity is still exact and FR applies with this value, but no new eigenvalue or geometry assertion follows merely from M=0.

If empty A is explicitly admitted, Omega=B and the proof of the conditional conclusion is unchanged; E_k(B) must still contain the actual nonzero restriction. The original main subclass follows phase059's nonempty A convention. No result about empty A is needed to enlarge phase060's common-C scope.

### Old versus new scope

Phase059 already proved exact finite angular annihilation, alignment, invariant-sector multiplicity, and the nonzero outer trace when the axis is oblique or dim_R E_0<=1, for arbitrary separated common C. None of these is new here.

Phase060 already excluded a single off-axis ball C=B_r(c) under h=dist(c,ell)>r, using its particular filling argument. Its exact statement is copied as OLD_PHASE060_SCOPE.md; its proof is not imported into this application.

Conditional on FR, the application would exclude EVERY nonrotational separated C, including multiple common components, arbitrary shapes and topology, a ball with merely h>0 even when h<=r, and finite arrangements having only discrete rotational symmetry. These examples remain subject to the explicit separation and original-admissibility conditions. A finite collection cannot conceal a nonrotational component under a continuous rotation action, by Step 5.

No claim is made about a common component intersecting B, nonsymmetric A or B, general transverse original-pair configurations, or original whole-class uniqueness. FR is the sole new theorem dependency and remains proposed in this packet.

## 6. Dependency paths and reproducibility

Frozen old source paths, relative to the generation workspace:

- results/c018_original/C018_NATIVE_LEAD_001/phase_059/SUBMITTED_STATEMENT.md
- results/c018_original/C018_NATIVE_LEAD_001/phase_059/SUBMITTED_PROOF.md
- results/c018_original/C018_NATIVE_LEAD_001/phase_060/SUBMITTED_STATEMENT.md

Their complete bytes are copied in this application folder, and hashes are recorded. The phase059 proof includes its complete fixed-obstacle foundation; no historical verdict is a premise. R4's final exact statement/proof and independent verification are deliberately not fabricated or presumed.

Reproduce the application by checking: nested common exterior and full trace; the nonzero whole-shell Dirichlet restriction; the complete rotation eigenspace estimate and local commutator continuation; exact matching of FR assumptions; and the set difference plus connected-orbit geometry for C. No numerical computation, finite mode truncation, new software or source deletion is used.

First open arrow for using this as an unconditional restricted result: establish and independently verify the exact proposed FR implication for arbitrary actual smooth physical obstacles.
