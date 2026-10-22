# Operator derivation: conjugation defect on the complete nested-shell incidence space

STATUS: UNVERIFIED_DERIVATION / NOT_A_NATIVE_FACT / NO_GENERAL_UNIQUENESS_CLAIM.
Author: the present operator conversation, during the native main authentication interruption. This is actual algebra for the project, not work attributed to a model request that failed. Candidate novelty has NOT been established; compare C020, MATH003/004, C087 and C086 before any submission.

## Fixed physical geometry and full operators
Let the original smooth CB pair satisfy closure(D_minus) compactly contained in D_plus. Fix the original k>0. Put Omega=D_plus minus closure(D_minus), with all components retained. E_C is the COMPLETE complex Dirichlet k^2 eigenspace in H01(Omega); E_R is its real form. No nonresonance, simple multiplicity, symmetry or radial assumption is used in the following Green calculation.

Use material-outward normals nu_minus,nu_plus and T_plus v=partial_nu_plus v on Gamma_plus, T_minus v=partial_nu_minus v on Gamma_minus. Write Phi_plus=exp(ik|x-y|)/(4pi|x-y|) and Phi_minus=conjugate(Phi_plus) on real arguments. Define
P v = S_plus_wall^+ T_plus v on D_plus,
K sigma(x) = integral_Gamma_plus sin(k|x-y|)/(4pi|x-y|) sigma(y)dS_y.
The subscript plus_wall is the OUTER WALL, whereas superscript + is outgoing. Thus
v = P v - S_minus_wall^+ T_minus v in Omega,
0 = S_plus_wall^+ T_plus v - S_minus_wall^+ T_minus v outside closure(D_plus).
Both complete walls and all cross interference remain.

K sigma is an entire Helmholtz field. For compact smooth sigma this follows from the normally convergent sin(k sqrt(z.z))/sqrt(z.z) series, and also from
K sigma(x)=k/(16pi^2) integral_S2 exp(ik omega.x) [integral_Gamma_plus exp(-ik omega.y) sigma(y)dS_y]dS_omega.
Here no estimate on the real cos-kernel or arbitrary inverse is being asserted.

## Exact conjugation defect
All equalities in this paragraph first hold for the actual germs on D_plus:
P(conjugate(v)) = conjugate(Pv) + 2i K(T_plus conjugate(v)).       (N-C1)
Indeed material normals and traces commute with conjugation, and Phi_plus-Phi_minus=2i Im Phi_plus. If Pv has an entire extension, its conjugate and the K term are entire; hence P(conjugate(v)) also extends. Denote this entire-admissible subspace E_ent subset E_C and I=P(E_ent).

There is no loss in P on E_ent: if Pv=0, Green produces U=-S_minus_wall^+ T_minus v on the whole true connected G_minus, an outgoing solution with zero inner Dirichlet trace and restriction v to Omega. Outgoing exterior uniqueness gives U=0 and v=0. The use of exterior uniqueness and smooth traces here must be supplied by accepted foundations if this note becomes a candidate.

Therefore the map
J_I(Pv)=P(conjugate(v))
is a well-defined anti-linear involution on I, and (N-C1) is its exact relation to pointwise conjugation. I is finite dimensional, but it is NOT thereby pointwise-conjugation invariant.

Under actual plane matching Pv=p_d, (N-C1) reads
J_I p_d = p_minus_d + 2i K(T_plus conjugate(v)).                 (N-C2)
The remainder retains the full actual outer eigentrace, coupled to the original inner wall by Green. It is a smooth-density Herglotz field; it need not vanish or belong to I separately.

## Quotient calculation and its limitation
Let H_sm be the complex vector space of entire Herglotz waves with smooth angular density. It is invariant under pointwise conjugation because
conjugate(Hg)=H(g^c), g^c(omega)=conjugate(g(-omega)).
Equation(N-C1) implies J_I preserves I intersect H_sm and induces ordinary conjugation on I/(I intersect H_sm), viewed in the quotient of entire fields by H_sm.

If the unit plane p_d belongs to I, its quotient class and the class of J_I p_d are the classes of p_d and p_minus_d. These classes are linearly independent: a nonzero finite combination of the two plane atoms cannot equal a smooth-density Herglotz wave, by injectivity of the Fourier transform of compact distributions supported on k S2. Since d in S2, d and -d are distinct. This recovers a two-direction requirement, overlapping C020/C086 in strength. It is NOT a new obstruction to arbitrary multiplicity.

In particular one cannot subtract the smooth correction in(N-C2) unless it is separately known to belong to I. Even such subtraction would at most establish the opposite plane in I; it would not yield a continuum of directions or uniqueness without another relation. Finiteness of I and this anti-linear involution alone are consistent with a two-dimensional quotient carrying both plane classes.

## First unpaid arrow and concrete comparison
A useful next object is the actual map v -> K(T_plus v) on E_ent together with its membership defect modulo I, retaining both-wall Green identities. Determine whether compatibility supplies ANY extra range/commutator restriction beyond(N-C1) and the known real radiation Gramian/radical. A bound on K by itself or mere finite dimensionality pays nothing. Any candidate must identify exactly which cross-wall term it controls and compare to C087's whole-E radical.

This note does not assume or prove that map vanishes, that H_sm is contained in I, or that pointwise conjugation preserves I. It does not reopen physical counterpair construction. General N/X/CB/SC are OPEN.

## Exact source relation
- C020 native_phase_005/P2.md Lemmas1,2,4: Green reconstruction, entire imaginary kernel, real complexification and two independent real directions. Its submitted S2 scope is smooth radial balls. The displayed general-smooth Green calculation above is written explicitly so that an extension of scope is not inherited merely from a heading.
- MATH003 MASTER_DERIVATION.md §§3–7: plane-annihilator/Ward/closed-graph separator is not a producer of the missing two-wall restriction.
- MATH004 MASTER_DERIVATION.md §§1–5: q_plus belongs to the outer obstacle's actual response; q_tilde is the inner response restricted to outer wall and differs by Lambda_out f. This note uses T_plus of a shell eigenfield and asserts physical matching only when Pv=p_d.
- All new text remains unverified; native six-fact baseline is unchanged.
