# Independent carrying-algebra audit

RH_MODE = AUDIT_RH. Allowed history: the user-supplied statement and complete proof packet only. The required inherited model policy is gpt-6-astra / ultra. No previous verifier verdict was used.

The audited algebra contains no detected critical error or gap. The exact supplied certificate program was transcribed and replayed successfully with the prescribed installed interpreter at 768-bit Arb/Acb precision. Assertions were enabled (`sys.flags.optimize=0`), with installed python-flint 0.7.1. This certifies the two finite matrices and finite bounds; the separately checked analytic tail argument supplies the infinite inverse.

The root independently confirmed the normalized J/U series and all three U remainder contributions, resolving that dependency. The root retains responsibility for the final five-item verdict, the distribution/local-field arguments, reference matching, and physical uniform estimates.

## Statement and hypotheses

For k=1 and the first consecutive positive j1 roots a<b, use the canonical m0/m2 first-order field W_p=p+V_p, with V_p one common outgoing field, and real analytic velocities f_R satisfying W_p(Rθ)=-κ_RΨf_R. The audited construction seeks an entire quadratic incident coefficient and one outgoing second coefficient, with real graph corrections. No temperedness or distribution-Herglotz claim about this particular v2 is used.

## Sequential deductions

### M47 proof.md §1, exact statement

- The two distinct radii are consecutive positive zeros of j1, with nonzero real derivatives κ_R.
- The imported first-order field requires one common outgoing correction and real analytic f_R; its full construction is audited below.
- The quadratic coefficient has no temperedness or Herglotz premise, so geometric regular coefficients are sufficient.

### M47 proof.md §2, (2.1)

- Using f_R=-(ΨK_R+barΨ K_R#)/κ_R and ∂rW_p=A_R+Ψ²L_R gives precisely orders -1,1,3.
- The factors barΨ, Ψ and Ψ³ extend smoothly through both poles; no division by Ψ occurs.

### M47 proof.md §2, (2.2)

- From |S_l|≤|q_l|+30lH*_{l-2}||S||∞ and |q_l|≤C16^l/(2l-3)!!, both summands admit C A^l/l! bounds.
- The double-factorial denominator in H* is stronger than required; finite exceptional degrees only enlarge C.
- Shifts S_l-S_{l+2}, polynomial factors and the triangular B tail preserve a factorial bound after enlarging its geometric constant.
- Adding p_l(a) to form X_l preserves the same class.

### M47 proof.md §2, (2.3)

- Fixed-radius Hankel ratios and derivatives cost geometric factors and fixed powers of l.
- Finite Legendre coefficients and derivatives cost geometric factors and fixed powers, hence K_R,A_R,L_R have bounds C exp(A|t|), with enlarged A.
- Products in the three components have the same finite exponential type.
- Cauchy estimates give C B^n/n! Taylor coefficients after enlarging B.
- Ψ^m t^n or barΨ t^n is a restricted polynomial of degree n+|m|, so truncation below l-|m| leaves no degree-l harmonic.
- The uniform factorial Taylor remainder bounds every normalized degree-l coefficient and preserves the exact finite azimuthal support.

### M47 proof.md §3, (3.1)-(3.4)

- No m=0 term occurs in Q_R, so its degree-one part contains only Ψ and barΨ.
- N=∫|Ψ|²=8π/3, and the displayed projection formulas use the correct complex dual harmonics.
- div Im(barW_p grad W_p)=0 follows from ΔW_p=-W_p with real wavenumber.
- The boundary trace -κ_RΨ f_R makes the radial flux -κ_R Im∫barΨ Q_R; the two minus signs cancel in the flux equality.
- At a zero of j1, the Wronskian yields y1(R)=-1/(R²κ_R), giving τ=a²κ_a/(b²κ_b).
- Consequently Im δ_+=0 with the exact normalization used.

### M47 proof.md §3, (3.5)-(3.8)

- τκ_a is real and nonzero; δ_+ is real; δ_-barΨ²+barδ_-Ψ² is real, so h_a is a real polynomial.
- ∫|Ψ|⁴=32π/15 gives P1(ΨbarΨ²)=(4/5)barΨ; Ψ³ has order 3 and no degree-one projection.
- The factor 5/4 exactly corrects the barΨ coefficient, while the constant corrects the Ψ coefficient.
- F_b-τF_a=-(Q_b-τQ_a)+τκ_aΨh_a has zero degree-one projection.
- No pole division or restriction of complex degree-one equations is used.

### M47 proof.md §4, (4.1)-(4.3)

- The Cramer formulas invert the real j_l/y_l trace matrix with determinant Δ_l=j_l(a)y_l(b)-j_l(b)y_l(a).
- Δ_l=|h_l(a)|² Im(h_l(b)/h_l(a)) for all degrees.
- For l≥2 the all-degree phase proof below gives Δ_l>0; for l=0 the root spacing excludes sin(b-a)=0.
- At l=1 the compatibility P1(F_b)=τP1(F_a) allows A_1m=0 and B_1m=F_a,1m/y1(a).

### M47 proof.md §4, (4.4)

- The normalized J_l(R),U_l(R) limits were independently checked by the root from the full ACTUAL_BESSEL_SYMBOLS_v3.md §3 proof; all three U remainder contributions and the fixed-radius eventual bounds are confirmed.
- Only fixed positive radii a,b and eventual bounds 1/2≤J_l,U_l≤2 are used downstream; no complex-order extrapolation is used.

### M47 proof.md §4, (4.5)-(4.6)

- The small/large product ratio is at most 16(a/b)^(2l+1), and hence eventually at most 1/2.
- Then Δ_l≥(1/2)j_l(b)|y_l(a)|≥(b/a)^l/[8a(2l+1)].
- Substitution in Cramer's formulas yields the displayed A and B bounds.
- D_l/l!=binom(2l,l)/2^l≤2^l and E_l≥(l+1)! imply |A_lm|≤C H^l and |B_lm|≤C H^l/(l!)².
- Finite nonresonant exceptions are absorbed in C; the degree-one choices are finite exceptions.

### M47 proof.md §4, (4.7)-(4.8)

- (A+iB)j-iB h=A j+B y, so the outgoing split has the correct sign.
- H_lm(x) times the power series in x·x is the regular spherical wave, including its origin extension.
- For fixed m=-1,1,3 the solid harmonic finite formula has at most geometric and polynomial coefficient growth.
- The E_l denominator makes the regular sum normally convergent on every complex ball with |A+iB| geometric.
- Holomorphic normal convergence and Cauchy estimates justify all derivatives and the termwise Helmholtz equation.

### M47 proof.md §4, (4.9)-(4.10)

- The all-order Hankel bound and derivative recurrence control the outgoing series on every [a,M] in every spatial derivative.
- At r=a, B_lm h_l(a) has A1 decay, since D_l/(l!)²≤2^l/l!.
- The smooth spherical inner trace has a unique outgoing Poisson solution with the same modal coefficients.
- That identification proves radiation and smooth far field without interchanging a nonuniform large-radius asymptotic with the infinite sum.
- The two boundary values and equation (4.10) follow by convergent traces.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§1-2

- The explicit roots are simple and locally isolated by the certificate; their position as first and second roots is independently proved in SECOND_ORDER_RANGE_AUDIT §3.
- The base density Ψ(ω)/(4πi) produces j1(r)Ψ(θ), and both base scattered fields vanish.
- W_p-U0 has the required incident derivative p-U0 and the same sphere traces as W_p.
- The physical differentiability/reference component is delegated to the physical reviewer; it is not inferred from the algebra.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §3

- Q_l=(1-t²)P_l'' has the order-two smooth spherical extension e^(2iφ)Q_l.
- The exact triangular identity Q_l=-l(l-1)P_l+2Σ_(j<l,same parity)(2j+1)P_j follows from the displayed Legendre identities.
- At a, X=bar(BY)-p(a) is exactly the trace condition W0=barW2.
- Conjugating the condition at b gives [Bdiagτ-diag(barτ)B]Y=d(b)-diag(barτ)d(a) with the stated phases.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §4

- Writing Y_j=S_j-S_{j+2} gives the exact tail inverse when the sequences decay.
- Direct residual subtraction gives coefficient e_j+d_jδ_j+d_{j-2}δ_{j-2} at S_j, -d_{j-2}δ_{j-2} at S_{j-2}, and -(1+d_j)δ_j at S_{j+2}.
- Thus L_{j-2}-L_j=e_j(HS)_j-(R_{j-2}-R_j).
- The absent S0,S1 coefficients vanish because d0=d1=0; low rows are recovered once L_j→0.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §5, (5.1)-(5.3)

- The positive Hankel-square coefficient formula has leading coefficient D_l².
- The displayed successive relative-term ratio is bounded by 2z²/[p(l+1)], giving the all-order exponential upper bound and leading-term lower bound.
- The plane-wave beta integral has factor z^l/(2^(l+1)l!) and gives |j_l(z)|≤z^l/E_l.
- Primary DLMF formula checking is delegated to the reference reviewer.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §5, (5.4)-(5.9)

- The transfer-ratio estimate gives |τ_j|/|τ_{j-2}|<3/4 for j≥128 and |τ_{j-2}|>(4/5)q^(j-1).
- Their reverse-triangle difference gives |e_j|>q^(j-1)/5.
- Expansion of Im(h_b/h_a) using real j,y gives the stated δ_l estimate.
- Since 40q²<15, |δ_j/e_j|<15H*_j; the lower-shift bound is <40H*_{j-2}.
- Using 0≤d_j≤j/4 gives the H-I row estimate and its ≤30jH*_{j-2} simplification.
- H*_{l+1}/H*_l=64/[(2l+1)(2l+3)] proves the required decreasing tail.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §6 and supplied certify_complex_dipole.py

- The exact supplied program was transcribed in this subdirectory and run with the prescribed installed interpreter.
- All assertions executed with sys.flags.optimize=0 and python-flint 0.7.1; 768-bit Arb/Acb replay returned PASS.
- The recurrence enclosures cover whole root boxes; all e_j for 2≤j≤129 exclude zero.
- Both parity blocks have certified inverse infinity norm <1000.
- Tail rows j≥130 are bounded by 30·130H*_128; omitted finite-to-tail entries in rows128,129 are smaller than this same bound.
- The full operator perturbation is <10^-200 and ||H0^-1(H-H0)||<10^-197<1/2; hence the infinite inverse follows by the actual Neumann argument.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §7

- The forcing estimate cancels 2j+1 before dividing by e_j and uses b²/a<16, so |q_j|≤C16^j/(2j-3)!! is valid.
- Every remaining q_j is finite; the inverse produces S∈l∞.
- The exact tail row bound gives supergeometric, indeed A1, decay for S and hence Y and X.
- The reconstructed tail sums telescope, and L_j→0 follows from decay, so every original row including 0,1 is recovered.
- Legendre growth and Hankel ratio bounds give all spatial derivatives on fixed exterior radial intervals.
- Spherical Poisson uniqueness supplies radiation and smooth far field.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§8-11

- The trace (1-t²)barK+Ψ²K equals 2ΨRe(ΨK).
- Thus f_R=-2Re(ΨK_R)/κ_R is real analytic, vanishes at the poles, and gives the full boundary trace identity.
- Small supnorm perturbations preserve positive radii and the strict gap b-a; smooth radial graph domains have connected exteriors.
- The incident normalization difference between W_p and W_p-U0 is explicitly retained for second order.
- Scope and reproduction statements do not promote finite-order agreement to exact equal-data obstacles.

### HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md §1

- The Wronskian gives α_l'=1/[r²|h_l|²]>0.
- Every nonconstant positive Hankel-square coefficient increases with l, so |h_l|²>|h1|² for l≥2.
- The consecutive j1 root identity b-a=π+atan b-atan a makes α1(b)-α1(a)=π.
- Therefore each l≥2 increment is strictly between 0 and π, while the l0 increment b-a lies in (π,3π/2).
- This proves the required signs of Im τ_l at every degree.

### HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md §§2-3

- The homogeneous m0/m2 commutator injectivity is precisely the finite/infinite H inverse already checked, with no alteration of sequence class.
- Reality of h_R in W=Ψh_R pairs azimuthal sectors m and 2-m.
- The m0/m2 pair vanishes by that injectivity.
- For the remaining field, Im∫barW(a)W(b)=Σ Imτ_l|c_lm|²=0; no l0 term remains and every l≥2 weight is positive.
- Thus only l1 remains. Reality pairs m=-1 with absent m3, so only a real multiple of Ψ is possible at a.
- Dividing by h1(a)=iy1(a) gives exactly the stated real span of ih1(r)Ψ.

### SECOND_ORDER_RANGE_AUDIT.md §§1-2

- The epsilon² radial Taylor term is (f²/2)U0''=-κ_RΨ f²/R; no angular derivatives enter a fixed-angle radial graph.
- The p versus p-U0 derivative shift changes Q by the real multiple -κ_RΨ f.
- The all-degree associated-Legendre identity has the correct Condon-Shortley signs and follows from the displayed derivative recurrences.

### SECOND_ORDER_RANGE_AUDIT.md §3

- The positive ground state -rj1 on (a,b) gives the nonnegative l1 quadratic form.
- Adding [l(l+1)-2]/r² excludes all l≥2 zero-Dirichlet radial solutions.
- At l1 ODE uniqueness leaves a one-dimensional radial kernel.
- At l0 a zero-Dirichlet solution would require b-a an integer multiple of π, which the root spacing and tanR=R rule out.
- The exact shell kernel is the three-dimensional complex l1 space.

### SECOND_ORDER_RANGE_AUDIT.md §4

- Green's formula has weights b²κ_b and -a²κ_a from the outer/inner normal orientations.
- Self-adjoint Dirichlet Fredholm solvability gives sufficiency for the bounded shell, with no outgoing claim.
- The real quadratic moment Gram matrix has rank3 and image Im(v_x)=Re(v_y).
- The sole remaining real compatibility equals the flux identity for actual Q=f∂rW.

### SECOND_ORDER_RANGE_AUDIT.md §§5-6

- The T_l=sP_l' normalization has N_l=4πl(l+1)/(2l+1).
- The two phase equations give C_l=[Reτ_l q_a,l-q_b,l]/Imτ_l with the stated sign.
- Only l1 has zero denominator; its compatibility is the same weighted flux condition.
- Rapid coefficient decay is necessary and sufficient for smooth spherical trace in this polynomially normalized basis.
- Rapid decay gives smooth quotient Σc_l τ_l P_l' through the poles and hence real smooth h_R.
- The isolated m1 criterion remains necessary even in the presence of additional azimuthal sectors.

### SECOND_ORDER_RANGE_AUDIT.md §9

- The all-order j/h estimates match those already checked.
- Using real j,y gives |Imτ_l|≤C(ab)^l/(D_lE_l).
- The hostile data have qa=0, qb=1/l!, and no l1 projection, satisfying shell compatibility.
- The forced |C_l|≥(l+1)!/[C(ab)^l] diverges and excludes a smooth outgoing solution for those different data.
- No conclusion about actual plane-generated forcing is inferred.

### Unrelated appended sections

- HOMOGENEOUS_KERNEL §4 robustness is not required for M47 existence.
- SECOND_ORDER_RANGE_AUDIT §§7-8,10-12 do not carry M47's curved-incident construction.
- ACTUAL_BESSEL_SYMBOLS_v3 sections other than §3, and the paired-block sufficiency in PHYSICAL_TWO_JET_EQUIVALENCE, are expressly excluded by the user's fresh boundary.
- No missing unrelated dependency was treated as a gap in the five-item claim.

## Reproduction

Run the following from the isolated verification workspace using the already installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T235125Z_4fa7530484c6/algebra/certify_complex_dipole.py' --output 'results/20260908T235125Z_4fa7530484c6/algebra/certificate_replay_fresh.json'
```

Use a fresh destination to preserve this replay. The source, raw log, and complete certificate JSON are preserved here. No package installation or frozen-source edit was performed.

## First open arrow and limitations

No unsupported algebraic implication was found in the assigned carrying claims. The first open verification arrow for this helper is: **checked carrying algebra and normalized Bessel bounds → root synthesis with the physical and distribution/local-field audits**. This is a review boundary, not a mathematical counterexample.

Local lane terminal verdict: CHECKPOINT.


## Full replay comparison

The complete replay JSON equals both the user-supplied original certificate and supplied replay JSON. All 128 inverse row strings and all four rational endpoints match exactly. The executable source equals the supplied source after trailing-newline normalization. See `full_replay_comparison.json` and its source/log. An initial verifier hand-transcription of one representative row omitted digits; its input, comparison and log are preserved as `transcription_v1`, and the corrected representative comparison also matches. This was not a proof or certificate error.
