# Scope

RH_MODE = RETHLAS_ONLY; newly derived mathematical stress identities for the exact coefficient-one plane-wave problem. The normalized far field is s(rω)=exp(ikr)F(ω)/r+O(r^{-2}). All normals on obstacle boundaries point into the exterior. The main limitation is stated at the end: the zero-shell identities transfer these moments and give no contradiction at a fixed coincidence.

# lemma lem:two-exterior-Green-pairings

## statement

Let D be any admissible smooth obstacle, U=p_d+s its physical field, q=∂νU, and F the scattered far field. Let V be any outgoing Helmholtz solution in the same exterior, smooth up to its boundary, with far field A. Then

    ∫∂D V conjugate(q) dS
       =4π A(d)−2ik∫S² A conjugate(F) dω,                 (1)
    ∫∂D V q dS=4π A(−d).                               (2)

## proof

Apply Green's identity on the truncated exterior with the form
V∂νconjugate(U)−conjugate(U)∂νV. Since U vanishes on ∂D, it gives the first boundary integral equal to that form integrated over a large sphere. Split conjugate(U)=conjugate(p_d)+conjugate(s).

For an arbitrary outgoing V, its compact-boundary representation gives exactly

    4π A(ω)=∫S_R [V∂r exp(−ikω·x)−exp(−ikω·x)∂rV] dS.

Here the sphere contains all excluded material. This formula follows by applying Green's identity to V and the outgoing fundamental solution exp(ik|x−y|)/(4π|x−y|), then letting the observation point tend to infinity. Its far-field expansion is uniform because the integration sphere is fixed and compact. In particular the plane term in (1) is exactly 4πA(d), at every sufficiently large integration radius.

The two outgoing expansions, with their radial derivatives, give

    ∫S_R [V∂r conjugate(s)−conjugate(s)∂rV]dS
          →−2ik∫S² A conjugate(F)dω.

The uniform O(R^{-2}) remainders contribute O(R^{-1}). The first identity follows. Repeating the calculation with U instead of conjugate(U), the plane term evaluates A at −d, and the outgoing/outgoing Wronskian tends to zero because its two leading ik terms cancel. This proves (2). No connectivity of D itself or its boundary is used. QED.

# lemma lem:plane-specific-normal-moments

## statement

For every original-class physical field,

    ∫∂D |q|²ν dS=2k²∫S²(ω−d)|F(ω)|²dω,                (3)
    ∫∂D q²ν dS=−8πik d F(−d).                          (4)

If D is nonempty, the scalar product of the vector in (3) with d is strictly negative.

## proof

For any constant real vector a define

    V_a=(∂a−ik(a·d))U.

The incident plane is annihilated exactly. Thus V_a is outgoing and has far field

    A_a(ω)=ik a·(ω−d)F(ω).

On the zero boundary, ∇U=qν, so V_a=(a·ν)q. Insert V_a into (1). Its forward value A_a(d) is zero and the remaining integral is
2k²∫a·(ω−d)|F|². This proves (3) by arbitrary a. Insert the same V_a into (2): A_a(−d)=−2ik(a·d)F(−d), proving (4).

For a nonempty obstacle F cannot vanish identically. Indeed zero far field makes the outgoing s vanish outside a ball by spherical-harmonic expansion: every radial mode is a multiple of its outgoing Hankel solution, whose leading far-field coefficient is nonzero. All coefficients therefore vanish. Analytic continuation in the connected exterior then gives s=0, contrary to the nonzero trace p_d on ∂D. Since F is continuous and nonzero somewhere, (1−ω·d)|F(ω)|² has strictly positive integral. Dotting (3) with d proves strict negativity. QED.

# lemma lem:stress-and-shell-transfer

## statement

For any smooth complex Helmholtz solution define

    Tij=Re(∂iU conjugate(∂jU))−δij(|∇U|²−k²|U|²)/2.

Then div T=0, T is symmetric, and on a smooth complete zero surface Tν=|∂νU|²ν/2. If A is a smooth bounded domain, U solves Helmholtz in A, and U=0 on all of ∂A, then

    ∫∂A |∂νU|²ν=0,
    ∫∂A x×ν |∂νU|²=0,
    ∫∂A (x·ν)|∂νU|²=2k²∫A |U|².                    (5)

The same translation identity without conjugation gives ∫∂A(∂νU)²ν=0.

In particular, if closure(D)⊂H is a strictly separated original-class nested same-data pair, the forces and the complex moments (3)–(4) on the two boundaries are identical. Their dilation moments instead differ by

    ∫∂H (x·νH)|qH|²−∫∂D(x·νD)|qD|²
          =2k²∫_{H\closure(D)}|U_D|²>0.              (6)

## proof

Product differentiation and ΔU=−k²U give div T=0. Symmetry is immediate. Tangential differentiation of the zero trace gives the traction formula. Integrating divergence zero gives the first identity; the angular-momentum identity follows from symmetry after taking the divergence of x×T. The divergence of Tx is tr T=−|∇U|²/2+3k²|U|²/2. Integration by parts with zero Dirichlet trace gives ∫A|∇U|²=k²∫A|U|², hence the third identity. The complex tensor ∂iU∂jU−δij[(∇U)·(∇U)−k²U²]/2 has the same divergence-zero calculation and supplies the unconjugated translation identity.

For a nested same-data pair, the outgoing difference has zero far field and therefore vanishes throughout the connected exterior of H by the preceding spherical-mode/continuation argument. The common trace on ∂H gives U_D=0 there. U_D is also zero on ∂D. Apply the identities to A=H\closure(D), component by component if needed. The shell's normal on ∂D is −νD, which proves transfer and (6). Its energy is strictly positive because H\closure(D) is a nonempty open subset of the connected exterior of D, on which the analytic physical field cannot vanish identically. QED.

# theorem thm:stress-screening-boundary

## statement

The exact original plane-wave problem satisfies (3)–(4) for arbitrary admissible nonempty obstacles, including disconnected obstacles and disconnected boundaries. For strictly separated smooth nested same-data pairs these moments are transferred identically across the bounded zero shell, while their dilation moment difference is the strictly positive energy in (6). Thus equality of the translation stress resultants and of the phase-sensitive translation moments gives no contradiction for such a hypothetical pair. The identities proved here do not express the dilation moment using only F. The parent's separate common-dilation derivative route seeks to express that additional moment through a first variation; no claim is made that F globally fails to determine it.

## proof

The first two lemmas prove the plane-specific identities without any nesting or component restriction. The third proves their shell transfer and positive dilation moment. The transfer equalities are consistent with identical far fields: the right sides of (3)–(4) are the same. The dilation identity contains an additional boundary moment which (3)–(4) do not specify. This establishes precisely the asserted screening outcome, not original uniqueness. QED.

# First open arrow, sources, and reproducibility

The single first open arrow remains whether the exact plane-wave incoming condition prevents a bounded circulating zero component. The auxiliary construction in `CURVED_CIRCULATING_FORCE_COUNTERTEST_v1.md` refutes a proposed local replacement using curvature, circulation and a nonzero force of the physical sign.

The general source consulted is P. A. Martin (2019), DOI 10.1016/j.wavemoti.2018.12.009, §§2.2, 3.2 and 5.1–5.2; no unproved source theorem carries this candidate. Definitions, sign conventions, both Green pairings, the phase-sensitive moment, and shell implications are proved in full above. This is exact analysis without numerical evidence. No verifier was called. The strictly separated shell clause is deliberately scoped: the parent is independently treating touching and nonsmooth nested shells in its dilation-transversality route.
