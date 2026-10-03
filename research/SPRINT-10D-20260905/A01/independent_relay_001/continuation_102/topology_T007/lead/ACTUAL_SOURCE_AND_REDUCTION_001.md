# Lead reconstruction: actual source and reduced tail/core obligations

Status: AUTHOR_RESEARCH / preparation, not a new carrying theorem. C102 T007;
same native/Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Baseline
d24fb6b1fbf98b1dd0aaa837fd24e159042a67d6. No original-plane pair is assumed.

## 1. Actual state origin and normalization

Use y=k O^T x, O e3=d; restore x=O y/k. Let A be strictly contained in B,
with both true analytic ball-like materials, all their walls zero, and their
complete connected exteriors. P_A is the actual outgoing Dirichlet operator.
Put E=Tr_B P_A, M f=f|B-E(f|A). The same inner total field is
U=g-P_A(g|A). Only its scattered part is outgoing.

Write H=q_z(lambda)+c1 Q1,z(lambda)+c2 Q2,z(lambda), epsilon=1-t,
g=epsilon H+t p. The parameters z,c1,c2,u,chi are real. At a FULL zero state
epsilon MH+t Mp=0. The explicit known state is the auxiliary round seed
t=z=c=0. The old SECTION supplies a local exact augmented solution set and
small positive-t zero-control states under its complete analytic and interval
premises. It supplies neither a selected simple lambda root nor an off-chart
state. This note creates no other state.

For t>0 dividing the entire field by t leaves its zero walls and outgoing
scattered part unchanged. The equivalent incident is p+eta H, eta=(1-t)/t.
Thus the desired endpoint is eta=0, while the old small-t neighborhood has
large eta. This projective rewriting is exact but supplies no extension of
the old geometry neighborhood. In particular bounded g does not bound a
normalized real-wall inverse or the geometry. It is not a new control.

## 2. All physical source columns and signs

Let a=partial_nuA U, b=partial_nuB U with the material-outward normals.
At full zero the true normal equation is

    -E(a hA)+b hB+M delta_g=0.

At a nonzero residual the corresponding evaluation, tangential transport and
area terms must also be retained. No division by a or b is used here.

The complete actual source derivative is

    delta_g=(p-H) delta_t
       +epsilon[(partial_z H) delta_z
          +(partial_u H) delta_u+i H delta_chi
          +Q1,z delta_c1+Q2,z delta_c2].

The derivatives of H include the z and u derivatives of BOTH controlled
fields. At a full zero,

    M(p-H)=Mp/epsilon=-MH/t

where the displayed fractions require respectively epsilon>0 and t>0.
These are identities on existing states, not estimates asserting their
existence. The radial source direction MH and its phase direction i MH
are distinct real columns; real linearity does not identify them.

For the centered coordinate ell(hA)=0, ell is the actual barycenter
derivative |A|^-1 integral_boundaryA (y3-centroid3(A)) hA dS.
Every source-column estimate must distinguish s=epsilon delta_z from
delta_z=s/epsilon, and must control the accumulated real coordinate. Pure
coordinate singularity is not a geometric impossibility.

## 3. Exact shifted reduction and the additional centering feedback

Where the actual phase projection and analytic normalizer have been proved,
write the positive-inner reduced linear equation A h=e, allowing its real
incident columns as further inputs. The seed spaces are the real
A_sigma^(1/4) inner space and the nonconstant real
A_(sigma+log(1/Q))^(1/4) output, with all high modes. Output row n+3
matches input n. Rows 1 and 2 are not tail rows; row 0 is removed only by
the valid physical flux recovery, not by a deformed seed identity.

For an inner head n<N, the high output tail begins at physical row N+3;
the finite residual retains rows 1,...,N+2. Use distinct input/output
projections. Conditional on an actual full-tail solver T=A_TT^-1 in the
required real spaces, the exact source equation is

    hT=T(eT-A_TH hH),
    (A_HH-A_HT T A_TH)hH=eH-A_HT T eT.

The centering row is then ALSO changed:

    (ell_H-ell_T T A_TH)hH=-ell_T T eT.

With additional columns C_H d,C_T d in A h+C d=e, replace eT by
eT-C_T d. Consequently the reduced finite column is
C_H-A_HT T C_T and the centering column is -ell_T T C_T.
Dropping either feedback solves a different physical/gauge equation.
This algebra assumes the full tail inverse rather than proving it.

An exact Psi tail, when available, may have infinitely many nonzero inner
harmonics even with finitely many head/source parameters. C101's V_N
exclusion cannot be applied to that manifold. Conversely the existence
of a formal Psi symbol gives no actual state or estimate.

## 4. Duplication check against the complete old proof

The lead read the complete central.tex, infinite_inverse.tex and
analytic_foundations.tex, including the final iteration and flux remarks,
and ERRATUM_1364.md. The old proof already has: shifted all-mode rows;
two low compatibility controls; the Hilbert completion; variable-modulus
row factors (Q/Qbar)^(n+1); physical outgoing transfer with all Jacobians;
reflected real projection; real common-meridian realization; the true
constant-row flux recovery; and a summable analytic scale iteration.

Its fixed local constants require twelve controlled map derivatives,
positive complex angular margins, Q in a compact interval, bounded
complex reciprocal of b_R, and a nonzero true weighted flux coefficient.
The repaired r=0,4 Leibniz estimate retains differentiated inputs. It
does not assert the rejected strong operator bound of original line 1364.

The iteration e_next<=C delta^-40 e^2 and increment<=C delta^-15 e
starts with e0 small enough that the sum stays INSIDE the same previously
controlled geometry neighborhood. It proves no uniform restart constant
after arbitrary graph motion. Its source-dependent entire seed tail
70^n/(2n-1)!! is not a changed-geometry bound.

## 5. Current first open arrow

No actual state set extending beyond that local neighborhood has been
proved on which the full real tail solve, its widths, and the true source
feedback above admit a controlling estimate. Without such an input,
the reduced finite system is a correctly specified conditional system,
not a continuation theorem. The two independent tail/core authors are
testing this issue; the physical-current author remains a separate
competitor. CB/SC are unchanged and unresolved.
