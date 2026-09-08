# Independent first-order dependency audit

Run: `20260908T201443Z_caa4a6c42e23`.
RH_MODE: `AUDIT_RH`.
Visibility: current submitted proof and installed runtime only; no prior verdicts.
Model policy: inherited `gpt-6-astra` / `ultra`; no model-backed helper used.
Scope: `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md` Sections 1–11 and
`FAR_FIELD_TOPOLOGY_ADDENDUM.md`, plus the carrying first-order certificate.
The parent independently handles the primary-source retrieval and final report.

## Sequential statement checks

### 1. Exact statement and normalization

The root certificate establishes unique simple roots in the two rational
brackets. They are indeed the first two positive roots: the derivative of
sin(r)-r cos(r) is r sin(r); monotonicity on consecutive half periods shows
one zero between pi and 2pi, one between 2pi and 3pi, and none between 0
and pi. The displayed brackets lie in the first two indicated intervals.
At either root, j_1'(R) is nonzero and real. The Herglotz normalization is
correct since the spherical integral of omega exp(i x dot omega) is
4 pi i j_1(r) theta. The entire field vanishes on both complete spheres.
No assertion at epsilon=1 or exact nonzero-epsilon equality is used.

### 2. Physical boundary equation

The degree-one material boundary coefficient is W+f partial_r U_0;
partial_r U_0= kappa_R Psi, giving equation (2.1). The linear incident
coefficient is exp(ix_z)-U_0. As U_0 vanishes at both radii, W_p-U_0
has the same traces as W_p. Its outgoing part is V. The fixed-domain
argument in the main submission independently supplies the shape
differentiability assumed here. Outgoing exterior Dirichlet uniqueness
is applied with zero incident difference, with no interior eigenvalue
restriction.

### 3. Azimuthal ansatz and B matrix

The associated Legendre amplitude Q_l=(1-t^2)P_l'' belongs to order 2.
The triangular formula is correct at all degrees. Inserting the Legendre
equation and telescoped derivative recurrence gives its diagonal
-l(l-1) and each lower same-parity coefficient 2(2j+1).

On a punctured sphere, W_0=conjugate(W_2) implies W_p/Psi is real.
Actual smoothness at the zeros of Psi is separately established below.
At a, X=conjugate(BY)-p(a). Substitution at b gives
(diag(tau) B-B diag(conjugate(tau)))conjugate(Y)
=diag(tau)p(a)-p(b). Conjugating and multiplying by -1 yields exactly
equation (3.6), including its right-hand side and all signs.

### 4. Tail-sum reduction and both original low rows

In L_(j-2)-L_j, the coefficient of Y_j is e_j+d_j^* delta_j,
the common upper tail has coefficient conjugate(tau_j)-conjugate(tau_(j-2)),
and the lower term is -d_(j-2)^* delta_(j-2)Y_(j-2).
Putting Y_j=S_j-S_(j+2) gives the three entries in (4.3):
diagonal e_j+d_j^*delta_j+d_(j-2)^*delta_(j-2),
lower -d_(j-2)^*delta_(j-2), upper -(1+d_j^*)delta_j,
all divided by e_j. The residual forcing is -(R_(j-2)-R_j).
The lower entry vanishes for j=2,3. Once L_j tends to zero, constant
same-parity residuals imply L_0=L_1=0 as well as every higher row.
Neither lowest original boundary equation is omitted.

### 5. All-order estimates

The exact Hankel-square formula has positive coefficients, its last term
is D_l^2 z^(-2l-2), and the stated successive normalized-term ratio is
bounded by 2 z^2/(p(l+1)). Summing and taking square roots gives (5.1).
The integral representation of j_l has the correct coefficient and
leading small-z term; its absolute-value bound is (5.3).

For j>=128, the quotient of Hankel transfer bounds is at most
(a/b)^2 exp(64/(j+1)+25/(j-1)). The certified endpoint is less than 3/4.
The lower bound for |tau_(j-2)| exceeds (4/5)(a/b)^(j-1).
The reverse triangle inequality consequently gives (5.5).
Writing h=j+iy and bounding the two numerator terms in Im(h(b)/h(a))
gives (5.6). Dividing by (5.5) yields 40(a/b)^2 H_j^*<15 H_j^*
and 40 H_(j-2)^*. Since d_j^*<=j/4, the absolute row sum is bounded
as in (5.8). The ratio H_(l+1)^*/H_l^* is exactly (5.9).

### 6. Finite certificate and every omitted entry

The supplied source was transcribed verbatim into this audit directory
and replayed with the authorized installed Python. The run exited 0,
printed PASS, and emitted a fresh complete JSON. Both matrices have
dimension 64: even indices 2..128 and odd indices 3..129. Every scale
e_j for 2<=j<=129 excludes zero. The inverse enclosures have every
absolute row sum below 1000 over the complete isolated root boxes.

The finite blocks use d_j^*=j(j-1)/(2(2j+1)); these are the first-order
blocks, not the new second-order m=-1/3 blocks. The latter are audited
separately by the parent team.

For every tail row j>=130, H-H_0 is H-I and its entire row, including any
connection to a finite index, is bounded by 30jH_(j-2)^*.
This decreases from j=130: its consecutive ratio is
((j+1)/j)64/((2j-3)(2j-1))<1. The only finite-to-tail entries are the
upper entries in rows 128 and 129. Their bounds are
15(1+j/4)H_j^*, below 30*130 H_128^* at both indices.
The exact rational certificate checks 30*130 H_128^*<10^-200.
Thus the norm estimate covers every tail and interface entry, and the
Neumann series yields a bounded inverse on l-infinity with norm <2000.

### 7. Decay, reconstruction, and outgoing property

The forcing identity for R_j cancels 2j+1 correctly. Combining
|j_l(b)|<=8^l/(2l+1)!!, a/b>1/2 and the lower bound for e_j bounds
|q_j| by C 16^j/(2j-3)!! for all sufficiently large j.
The finitely many remaining denominators are certified nonzero.
Both this sequence and jH_(j-2)^* are supergeometrically decreasing.
Each tail equation implies (7.2), so S and Y inherit this property;
parity sums telescope absolutely. The triangular B map and its tails
preserve supergeometric decrease, hence X also has it.

The finite Legendre polynomial formula bounds every fixed derivative on
each complex compact set by geometric times polynomial growth in l.
Thus K_a and K_b are entire. Hankel quotients and fixed radial derivatives
have at most geometric times polynomial growth on any fixed r-compact
subset of [a,infinity). The harmonic series and all spatial derivatives
therefore converge to the boundary. Matching the coefficients of the
outgoing spherical Poisson solution proves outgoing radiation without a
nonuniform exchange of the large-r limit and the angular sum. Decay also
forces L_j to zero, finishing the original low-row recovery.

### 8. Entire sphere and both polar points

Writing W_2=(1-t^2)K_R and W_0=(1-t^2)conjugate(K_R), the full trace is
|Psi|^2 conjugate(K_R)+Psi^2 K_R
=2 Psi Re(Psi K_R). Thus f_R=-2 Re(Psi K_R)/kappa_R is a real analytic,
real-valued function in Cartesian angular coordinates, vanishes at both
poles, and satisfies the full complex boundary equation there. No
division by Psi is used to infer polar regularity.

### 9–11. Physical return, higher-order use, and evidence scope

The fixed positive radii and gap, with bounded smooth velocities, ensure
positive, smooth, nested radial graphs for both signs of small epsilon;
their exteriors are connected. W=W_p-U_0 has the required incident
derivative and the complete boundary traces on both spheres. Exterior
uniqueness identifies its outgoing part with both physical derivatives.
This uses every required part of the canonical first-order construction.

The radial derivative factorization needed by M36 is explicit:

P_R(t)= i t exp(i R t)
       +sum_l X_l h_l'(R)/h_l(a) P_l(t),
L_R(t)= sum_(l>=2) Y_l h_l'(R)/h_l(a) P_l''(t).

These are entire by the same coefficient estimates, and
partial_r W_p=P_R+Psi^2 L_R. Also
f_R=-(Psi K_R+conjugate(Psi)K_R#)/kappa_R.
All functions and conjugations match those used in M36's exact Q_R
factorization. Replacing W_p by W_p-U_0 changes the radial derivative
by -kappa_R Psi; it cannot be silently dropped at second order.

### Far-field topology addendum

The deformation is zero on a fixed collar of the comparison sphere, so
material and Eulerian first derivatives coincide there. The H1 remainder
for the variable incident field follows by the same bounded inverse with
a linearly varying right-hand side; alternatively, linearity adds the
shape-continuous response to the incident derivative. Trace continuity
then gives an H^(1/2) remainder on the fixed sphere.

For a genuine outgoing Helmholtz solution, the fixed exterior DtN map
gives its H^(-1/2) Neumann trace from its H^(1/2) Dirichlet trace with no
interior eigenvalue exception. The outward-from-ball Green formula has
the displayed sign. All observation-direction derivatives of its
kernels are smooth on the compact product, so Sobolev duality yields
the stated bounded maps to every C^m(S^2). Subtracting the two physical
expansions gives the exact claimed o(|epsilon|) conclusion in every
fixed C^m norm. Uniformity over all m at once is neither needed nor used.

## Findings and dependency boundary

No critical mathematical error or logical gap was found in these assigned
local derivations. Source-reference validation is assigned to the parent;
no author or prior verifier status is treated as evidence. The independent
replay verifies the carrying finite computation; the explicit analytic
estimates above verify its bridge to all angular degrees.

This audit does not assert actual decay of the central C_l, existence of a
nonlinear equal-data family, exact equality at nonzero epsilon, continuation
to the coefficient-one plane endpoint, or the original inverse problem.
No open mathematical arrow remains inside the assigned first-order proof
after its cited standard methods are supplied by the main proof; full
submission adjudication remains with the parent.

## Reproduction

Use only the installed interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

Run this directory's `certify_complex_dipole.py` with `--output` pointing
to a new JSON inside the current verification workspace. The already saved
fresh output is `complex_dipole_certificate.replay.json`; the raw console
log is `replay.log`. No package, environment, other workspace, branch,
control file, Goal, or frozen source was modified.

Source SHA-256:
`43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`.
Fresh JSON SHA-256:
`ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.
Raw log SHA-256:
`69866a48715f2e4089bdd714beda3b9308a40c95589b847aa473b4d602a3cdbb`.
