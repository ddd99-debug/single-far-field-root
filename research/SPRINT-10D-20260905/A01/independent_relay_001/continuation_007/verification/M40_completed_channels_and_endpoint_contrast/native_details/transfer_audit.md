# Independent transfer and load-model audit

Run: `20260908T202123Z_446129579039`.

`RH_MODE = AUDIT_RH`. History visibility: the submitted proof packet and this isolated verification workspace. This audit uses no previous verdict. The required `verify-sequential-statements` skill was read. Checks were recorded in the run's `statement_checks` memory channel. Root owns numerical replay, primary-source checking, and the combined verdict.

Source binding: `prompt.md`, SHA-256 `8b8b8cdaf22c5396d66f6a78ad50a957b767415e3892d83792486503d0e82b4d`. Assigned material is main Theorem 6.1 and its finite-evidence specialization, the appended proof headed “Exact output transfer, two carrier corrections, and a radiation test,” and `SPECIAL_CARRIER_PRODUCT_IDENTITY.md`.

## Scope and assumptions

For transfer statements A–D, the parameters are fixed `0<a<b`, `xi=a/b`, fixed `z>0`, real multipliers equal to `y_l(b)/y_l(a)` at sufficiently large indices, and arbitrary fixed finite real initial values. The radiation class has the exact displayed triple-double-factorial coefficients with `gamma>0` and complex `epsilon_l=O(1/l)`. No assumed reflected-ray decay, endpoint germ, actual-N noncancellation, or factorization of V on a product is used.

For main Theorem 6.1, `T` is the actual real transfer, `beta=b^2/a`, and the actual radii are the first two positive j_1 roots. The imported nonzero-denominator and smooth spherical outgoing range facts are assigned to the separate dependency audit. Their applications here are checked with the stated divisibility and normalization. The finite-data specialization uses exact coefficients, rather than interval centers.

No critical mathematical error or substantive gap was found in these assigned statements. The findings below retain the dependency boundary; they are not a verdict on unassigned first-order certificates or on the original physical goal.

## Sequential checks of the M37 proof

1. **Statements A–D and the output definition.** The basis `C_n^(3/2)=P_(n+1)'` has degree n. Consequently every displayed multiplier is indexed by n+1, and the asymptotic geometric factor is `xi^(n+2)`. The finite initial values need not have a sign. Every later argument discards them only against a growing exponential or keeps their polynomial exactly.

2. **Section 2: weighted projection normalization.** The leading coefficient is `L_n=2^n(3/2)_n/n!`; the norm `2(n+1)(n+2)/(2n+3)` is the correct derivative-Legendre weighted norm. Rodrigues integration eliminates lower degree and opposite parity. For degree `n+2r`, the beta-integral ratio produces

   `L_n^(-1)(n+2r)!/[n!4^r r!(n+5/2)_r]`.

   The r=0 term is the inverse leading coefficient. The resulting full Taylor projection formula is correct, including all alternating terms after substituting a negative imaginary carrier.

3. **Section 2: entire kernel and Borel action.** The factor `(3/2)_n` supplies factorial decay, the C_n coefficient norm costs only a geometric and polynomial factor, and the 0F1 factor on a compact w-set is bounded by `exp(|w|^2/[4(n+5/2)])`. This gives joint local uniform convergence. Exponential type guarantees a convergent Borel Laurent series on a sufficiently large circle. Uniform coefficient extraction, projection, and the locally uniformly convergent kernel justify the exact integral action. The function being transformed is the completed product; no multiplicative property of V is asserted.

4. **Section 3: exact negative-half-integer radial series.** The formula

   `-R^(l+1)y_l(R)/(2l-1)!! = 0F1(1/2-l;-R^2/4)`

   has the correct initial value already at l=0. With l=n+1, the first floor(n/2) rising-factorial factors have modulus at least n/2, and all remaining factors have modulus at least 1/2. For the far tail, the reciprocal bound is `2^m/n^floor(n/2)`. Summing with the m! denominator gives the claimed superalgebraic bound. The m>=3 near tail is O(n^-3), so no infinite tail has been omitted from the radial expansion.

5. **Section 3: radial and hypergeometric coefficients.** The m=1 term gives `R^2/(4n)-R^2/(8n^2)`; m=2 gives `R^4/(32n^2)`. Division yields `D/(4n)+(D^2/32-D/8)/n^2`. The positive-parameter 0F1 expansion at `-z^2/4` gives the displayed `-z^2/(4n)+(5z^2/8+z^4/32)/n^2`. Multiplying gives exactly `A=(D-z^2)/4` and `B=(D-z^2)^2/32+(5z^2-D)/8`.

6. **Section 4: all-index angular estimate.** At iT the finite Gegenbauer terms have common phase i^n. Their consecutive ratio is correctly

   `(n-2r+2)(n-2r+1)/[4r(n-r+3/2)T^2]`.

   The bound by `n/(4rT^2)` holds throughout the finite range. Therefore `1<=E_n(T)<=exp(n/(4T^2))` holds at all indices, not only near a saddle. The first two lower terms and exponential majorant for the remainder are correct.

7. **Section 4: full Poisson complement.** Multiplying the exact kernel coefficient by `C_n(iT)` cancels the phase and L_n to give the Poisson weights with mean `mu=z xi T`, times `xi^2`. The exact normalized radial coefficient is bounded at all indices after incorporating the finite set. The Poisson moment-generating identity, with angular weight `exp(X/(4T^2))`, gives exponentially small contribution outside `[mu/2,2mu]`. Low indices are likewise negligible. Thus the central asymptotic is used only where its inverse powers are uniform.

8. **Section 4: transport corrections.** In the central interval the angular expansion is `1+X/(4T^2)-3/(8T^2)+X^2/(32T^4)+O(T^-3)`. The inverse-Poisson moments follow from the centered expansions with their explicitly bounded fourth-moment remainder. The resulting raw coefficients are the displayed expressions in (4.7). Algebra gives

   `c1=(1-xi^2)(b^2-z^2)/(4z xi)`

   and `c2=c1^2/2+[D+3z^2(1-xi^2)]/(8z^2 xi^2)`.

   At z=b, `c1=0` and `c2=(1-xi^2)/(2xi^2)>0`.

9. **Section 5: alternating projection lemma.** Iterating `(n+1)c_(n+1)<=Kc_n` gives `c_(n+2r)/c_n<=K^(2r)n!/(n+2r)!`. The full r>=1 projection contribution is bounded absolutely by `C0(exp(K^2/[4(n+5/2)])-1)`, hence O(1/n). This validates the spectral asymptotic even when d_n are complex. Evaluating the leading spectral term at iT produces the common phase -i.

10. **Section 5: positive-sum transfer.** The angular factors sandwich the positive sum between `C(xi T)` and `C(xi T exp(1/(4T^2)))`. The coefficient ratio yields `C'<=KC` on the positive axis, so the ratio of these sums is `1+O(1/T)`. Uniformly small relative coefficient errors in the remaining tail give o(C); a fixed finite part is polynomial and negligible. The proof needs no assumed sign for actual d_n.

11. **Section 6: exact radiation Taylor coefficients.** Differentiating the finite Legendre formula twice gives the displayed factorial coefficient with `l=n+2+2r`. The Legendre sign `(-1)^r` cancels the phase shift `(-i)^(2r)`, so the ideal a_n are positive. The same-r summand ratio is exactly

   `b^3(2n+5+2r)/[(n+1)(2l-1)(2l+1)(2l+3)]`.

   Its claimed bound by `b^3/[4(n+1)^3]` follows from `2n+5+2r<=2l+1` and `(2l-1)(2l+3)>=4(n+1)^2`. The complex coefficient perturbation is a positive weighted average of epsilon values at indices at least n+2, so eta_n=O(1/n).

12. **Section 6: carrier convolution.** Multiplication by the exponential gives exactly the c_n,d_n convolutions displayed. Coefficientwise differentiation gives `(n+1)c_(n+1)<=(z+b^3/4)c_n`. After factoring `z^n/n!`, each fixed finite set of indices m<=M contributes O(n^M), while the single positive term m=M+1 grows as a positive constant times n^(M+1). Its proportion therefore tends to zero, proving d_n/c_n->1. Positivity and z>0 give domination of every polynomial. The transfer lemma applies to the completed carrier product.

13. **Section 6: radiation logarithmic constant.** The exact coefficient identity is

   `l(l-1)c_l/[D_(l-1)D_lD_(l+1)] = 4^(-l) r_l/(l!)^3`,

   with r_l exactly as displayed. Elementary central-binomial bounds give the stated polynomial upper and lower factors. A term at l=floor(x^(1/3)) gives the lower logarithmic bound, while the exponential-series majorant gives the upper bound. The all-index angular factor only changes x to `x exp(1/(2T^2))`. A finite discarded set is polynomial, and complex O(1/l) errors are uniformly small in the positive tail. Thus eventual nonvanishing and `3b/4^(1/3)` follow.

14. **Section 7: reflected-ray countertest.** The identity for `Re(tau_l)-nu_l` is exact and strictly positive at every sufficiently large index: j_l(a),j_l(b)>0 and `nu_l j_l(a)/j_l(b)=xi^(2l+1)(1+O(1/l))<1`. Two permissible cutoffs differing at such an index produce a nonzero finite polynomial difference. The plane coefficient is nonzero there because its 0F1 factor tends to one. Both transforms cannot share the asserted relative decaying-ray law. This establishes the universal-law countertest; it makes no unsupported assertion about the full asymptotic of either individual cutoff.

15. **Section 8: actual radiation identification.** Multiplying the displayed carrying asymptotics gives `(ab)^l (b^2/a)^l=b^(3l)`, gamma=aC, and the stated triple denominator and phase. Thus the application uses precisely the explicit class proved in Section 6. The correctness of the actual Y asymptotic is a separate carrying-dependency check, rather than inferred from any earlier verdict.

## Supporting z=b identity

16. Differentiating the complete plane Legendre expansion gives the coefficient `(2l+1)(-i)^(l-1)j_l(z)/z`. Multiplying by `nu_l` gives the displayed identity with `xi^2 M_l` exactly. It is applied only at large indices where the denominators are nonzero; the l=1 resonant zero is never divided out.

17. The first j_l and y_l corrections sum to `2R^2/[(2l-1)(2l+3)]`, and their order-l^-2 R^4 terms cancel as `1/32+1/32-1/16=0`. The earlier whole-tail estimates control the remaining terms. Therefore `R j_l(R)y_l(R)=-(2l+1)^(-1)[1+R^2/(2l^2)+O(l^-3)]`, hence `M_l=1+D/(2l^2)+O(l^-3)`. The same positive Poisson summation makes l^-2 contribute `1/(a^2T^2)+O(T^-3)`, agreeing with the already verified c2. The finite undivided polynomial is negligible on this growing ray.

## Main Theorem 6.1 and its Re_# completion

18. **Exact interpolation and defect.** Reality of T and of derivative-Legendre coefficients of `Re_#F` gives real entire loads. At each l<=J, the definitions give `q_a,l*=A_l` and `q_b,l*=B_l`. Direct substitution gives `Pi(Tq_a*-q_b*)=Pi P`. No angular product is treated coefficientwise.

19. **Inner carrier.** At iT, `F=e^(beta T)R(iT)` and `F#=e^(-beta T)R#(iT)`. E3 bounds on the reflected radiation and the proven forward logarithmic growth make F# exponentially smaller. Thus `q_*=(F+F#)/2` has the asserted logarithm. The arbitrary finite polynomial cannot change it.

20. **Spectral Re_# calculation.** Write the complex spectral relative error as `u_n=o(1)`. Since `-i(-i)^n` is real for odd n, the odd coefficient of `Re_#F` is its real leading value times `1+Re u_n`. For even n, the leading coefficient is purely imaginary, and the real coefficient is only `o(L_n^(-1)c_n)`. At iT all retained odd leading terms have phase -i; even errors are bounded by the same positive majorant. This is an operation on the spectral coefficients, not the numerical real part of a nonreal evaluation.

21. **Odd positive half-sum and transfer.** With `C(s)=e^(beta s)A(s)` and A in E3,

   `sum_(n odd)c_n s^n=[C(s)-C(-s)]/2 ~ C(s)/2`

   because `|C(-s)|<=exp(-beta s+O(s^(1/3)))`. The all-index E_n bound and `C'<=KC` make the angular correction o(C); the o(1) spectral errors are treated by a finite/tail split and are likewise o(C). Therefore `(Vq_*)(iT) ~ -i xi^2 C(xi T)/2`. Since `T-V` has A4 multipliers and q_* has A1 output coefficients, its contribution is E5 and negligible. This proves the outer logarithm with `beta xi=b` and the radiation constant scaled by `xi^(1/3)`.

22. **Optional isolated central range.** For l>=2, the displayed real part `p_l/Im(tau_l)` is well-defined and has finite support. The imaginary part `-q_a,l*` decreases factorially. Thus c_l is rapidly decreasing and supplies a smooth outgoing m=1 series in the stated divisible class. Directly, `Im c_l=-q_a,l*` and `Im(tau_l c_l)=p_l-Re(tau_l)q_a,l*=-q_b,l*`. At l=1 the only condition is `B_1=tau_1 A_1`; the real part is free. No other azimuthal or physical first-order condition follows or is claimed.

23. **J=84 finite-evidence specialization.** Taking A_l,B_l to be exact actual coefficients makes the finite interpolation apply literally. All consequences depending only on those finite coefficients match, while the model's later completed defect coefficients vanish. The construction does not enforce `q_R*=Q(K_R,L_R,P_R)` and explicitly says so. This is the precise reason that the countermodel does not answer the physical nonrange problem.

## Result and reproducibility boundary

At root's request, an additional adversarial check of the weak-remainder paragraph in main Theorem 5.2 confirms its directional scope. When A=0, only `limsup T^(-1)log|M(iT)| <= max(b-delta,0)<b` follows; r in E2 and the removed constant explain the maximum with zero. A global smaller exponential type does not follow from bounds only on the two imaginary rays: `Z_0=i exp(t^2)` provides a counterexample to that broader interpretation. The submitted paragraph expressly modifies the displayed positive-ray type conclusion, and is read in that scope. A final report should retain this qualification.

Critical errors: none in assigned material. Substantive gaps: none in assigned material. No first unsupported implication occurs within these scoped statements once the separately audited carrying premises are supplied. The first unproved physical arrow remains the actual completed-channel endpoint representation and its nonzero final contrast; this is expressly outside the theorem, not a gap in its conditional statement.

This subtask performed analytic reconstruction and source-text inspection. It did not rerun code, use the submitted JSON as a correctness premise, or inspect earlier verification results. Root is responsible for the requested fresh exact/Arb replay and its logs. All source bindings, final strict verdict, and required round artifacts are to be incorporated by root.
