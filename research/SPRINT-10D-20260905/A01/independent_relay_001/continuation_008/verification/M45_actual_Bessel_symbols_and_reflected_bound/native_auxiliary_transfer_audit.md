# Independent auxiliary transfer and endpoint audit

Run: `20260908T220432Z_588a8c1209c3`  
Role/model: `/root/kernel_audit`, GPT-6 Astra / ultra  
RH_MODE: `AUDIT_RH`  
Visibility: supplied packet and current isolated verification workspace only.

This is a supplementary audit of the supplied localized-transfer proof and its M40/M37 carrying arguments. Historical submission instructions do not expand the final four-conclusion theorem. The arguments are checked as supplied mathematical dependencies, without accepting any previous verification verdict. This report complements `kernel_audit.md`; it does not adjudicate the full first-order inverse certificate, which the root assigned separately.

## 1. Exact checker replay

The two supplied Python sources were transcribed verbatim into `kernel_replay/` and executed with the permitted installed interpreter

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -X utf8 <script>`.

Both returned exit code zero. Their SHA-256 values exactly equal the supplied source hashes, so the replay uses the same source bytes, not a rewritten mathematical check:

| Script | Source SHA-256 | Fresh checks |
| --- | --- | --- |
| exact_shifted_kernel_checks.py | c8b11062ac8711bb0e82c848fdbf3c7b4d90b333327d715140cf534f8010104e | 184 |
| exact_localized_kernel_checks.py | 564ece1e42b6a57067b6be6d9a6b6fe8c6588c6f3ac2b1def83964d32132b077 | 820 beta + 41 angular + 72 density + 648 quotient |

Fresh complete JSON, stdout, stderr, command/timestamp/exit metadata, and checksums are retained in `kernel_replay/`. The checkers contain no floating-point arithmetic and use only existing standard-library integers/Fraction. The finite identities are transcription checks; the infinite estimates below are separately checked from the written proofs. In the localized checker, each order-at-most-eight coefficient is a polynomial of degree at most eight separately in each radial parameter, so the stated 9-by-9 interpolation-grid interpretation is valid for those finite polynomial identities.

## 2. Localized Mellin transfer proof, in textual order

### Section 1: exact carrying reduction and scope

The objects are completed products of the actual fields, with the physical plane term retained. Writing `H=P-(1-t^2)L#` gives `q=-Im_#(KH)/kappa` with the correct signs. Expansion into standing, mixed, and double-error products is exact. The double-error product is E3 as an ordinary function product. The `(T-V)q_a` coefficient multiplier is A4 times the A1 coefficients of the completed load, hence A5 and therefore E3. These facts yield the stated six-channel reduction and, using standing reflection parity, the even four-channel reduction. They do not make an E1-times-E3 mixed product small. The quoted inputs from the complete first-order/M35 argument remain carrying dependencies, not output-label assumptions.

### Section 2: all terms of the normalized Neumann series

For 1<=m<=l, the negative-half-integer Pochhammer denominator has sign (-1)^m; the signed hypergeometric summand equals its positive beta integral exactly. The omitted [0,delta] portion is bounded using `l-m+1/2>=1/2`, giving the stated `2*sqrt(delta)*delta^l` times a convergent series. For m=l+s, the exact absolute Pochhammer factor is `(1/2)_l(1/2)_s`, and `(l+s)!>=l!s!` gives the displayed whole-series tail. Since `(1/2)_l>=l!/2^l`, that tail is smaller than any fixed geometric sequence. The integrated density terms m>l on [delta,1] have the second displayed factorial-tail bound. Its eventual term ratio is bounded by delta/2 after increasing a fixed starting index, so it too is O(delta^l). The three pieces exhaust the error. All finite indices can be included by increasing constants. No global finite-measure statement at x=0 follows or is used.

### Section 3: quotient Volterra equation

The substitution x=exp(-y) gives exactly the stated entire density. Its endpoint values are `rho(0)=A` and `rho'(0)=A/2+A^2/2`, with A=R^2/4. Repeated segment convolution of entire inputs is bounded on each complex disk by the stated factorial denominator, so the resolvent series converges locally uniformly and defines one entire function. The homogeneous equation has only the zero solution by iteration and the same bound.

Multiplication of two truncated Laplace integrals yields the full convolution integral on the triangle y+v<=L plus a square remainder supported on y+v>L. The latter is O(exp(-lL)), since both factors are bounded on [0,L]. Normalized U_l(a) tends to one and is therefore bounded away from zero for sufficiently large l; this is enough for division of the actual sequence. No complex-degree reciprocal or zero exclusion is assumed. Finite prescribed nu values remain in the geometric error. For D=b^2-a^2, evaluating the Volterra equation and its derivative gives `m(0)=D/4` and `m'(0)=D/8+D^2/32`; the second endpoint value includes the subtraction `rho_a(0)*m(0)`.

### Section 4: complete Gegenbauer transfer

The normalized semicircle measure has even moments `(1/2)_r/(2)_r`. Inserting them into the binomial generating series gives `(1-2tz+z^2)^(-3/2)`, so the integral produces precisely `C_n^(3/2)=P_(n+1)'`. The coefficient generator uses `(3)_n/n!`, and the transfer multiplier is s^(n+2); these give the prefactor 2*s^2/pi in the displayed integral.

The projection formula has `L_n=2^n(3/2)_n/n!`. Multiplying it by `(3)_n/n!` yields exactly (4.3a), including its inner factor 1/n!. If `|a_m|<=C B^m/m!`, absolute summation of the r terms yields

`|f_n^G| <= C B^n/[2^n(3/2)_n] * exp(B^2/[4(n+5/2)])`.

The remaining ratio `(3)_n/(3/2)_n` costs only a polynomial. Thus J_f has type at most B/2 and the completed S_s action type at most Bs in the explicitly enlarged-constant sense. The same bound holds for arbitrary-sign diagonal coefficients bounded by a constant times s^n. This uses the full polynomial bound `|C_n^(3/2)(t)|<=(3)_n/n!*(2|t|+1)^n`, not just a leading monomial.

### Section 5: exact localized action and error

At derivative-Legendre index l=n+1, the identity

`exp(y)*(xi*exp(-y))^(l+1)=xi^(l+1)*exp(-ly)`

checks the otherwise essential exp(y) factor. Compact-set absolute series bounds justify integration of the complete f, and no transfer through a product factor occurs. The coefficient error has geometric scale xi*exp(-L), so its entire output type can be made smaller than any prescribed epsilon by enlarging L. The remainder function changes with L; the proof does not assert that one fixed remainder has zero type or order at most one half. Finite-mode polynomial corrections also obey every positive exponential-type bound. Substitution in the carrying reduction gives the asserted exact N formula and the even formula. The # operation requires both conjugate functions and is not a numerical imaginary part at iT.

### Section 6: pure-carrier endpoint expansion and strict-amplitude nonclosure

For the purely geometric transfer, the M37 coefficient calculation applies with normalized radial corrections zero. It gives

`g1(s)=z*(s^2-1)/(4s)` and `g2(s)=g1(s)^2/2+3*(1-s^2)/(8s^2)`.

All Poisson means z*s*T are bounded above and below by positive multiples of T on the fixed scaling interval, so the all-tail estimates are uniform there. The substitution u=1-exp(-y) gives `exp(y)*s^2*dy=xi^2*du` exactly. The near-zero expansion of m contributes `m(0)/(z*xi*T)` and `[m'(0)/(z^2*xi^2)+g1(xi)*m(0)/(z*xi)]/T^2`. Variations of g1, the g2 term inside this integral, and the quadratic density remainder are all O(T^-3) after integration. The complementary u interval is exponentially small. Hence the stated c1 and c2 agree with the independent M37 derivation below.

The slit-plane lemma is valid at the strict threshold sigma<1/2. Choose a positive s with sigma<s<1/2. On the slit plane, `Re(z^s)>=cos(pi*s)*|z|^s>0`. Apply the maximum principle to `F(z)exp(-eta*z^s)` on a cut annulus: the outer boundary vanishes as the radius grows; the slit boundaries are bounded; and the inner circle tends to |F(0)|. Let eta decrease to zero and use Liouville/Cauchy. Thus an entire function of the stated growth bounded on one ray is constant.

At z=b, the carrier expansion has nonzero positive `c2=(1-xi^2)/(2xi^2)`. If the hypothesized strict entire-amplitude decomposition held, its growing-ray quotient would make F bounded and hence constant xi^2. The remaining terms are at most exp(O(sqrt(T))) plus a decaying carrier times a sublinear-order function, whereas the exact leftover is asymptotic to `xi^2*c2*exp(a*T)/T^2`. This is a contradiction. It disproves exactly the stated strict representation class, not any actual completed-load noncancellation claim.

## 3. M40 complete output channels and sign-free contrast, in textual order

### Sections 1–3: function classes and reduction

Cauchy estimates with radius proportional to n^s give Taylor coefficients bounded by a constant times A^n/(n!)^s. The weighted derivative-Legendre projection annihilates the lower Taylor polynomial and introduces only polynomial losses through the norm `2*l*(l+1)/(2*l+1)` and the polynomial suprema. This proves the asserted E_s-to-A_s implication. Conversely the geometric polynomial-coefficient bound for P_l' and the factorial exponential-series majorant give E_s. Fixed index shifts and polynomial factors are absorbed in geometric constants. Ordinary E3 products remain E3 because their growth exponents add; they are not treated as coefficientwise products. The exact H identity, expansion into four products at each radius, and the retained E3/E5 remainder then prove the six-channel identity. Standing #/reflection symmetry makes the pure-standing Im_# term odd and removes it only in the even reduction.

### Section 4: Borel action

Every completed product has exponential type, so its ordinary Borel transform converges outside a fixed disk. The coefficient-extraction contour is outside every involved convergence radius. The exact jointly entire kernel from M37 permits projection and summation under that fixed contour. Thus (4.2) is an exact representation of the completed products. It does not classify their endpoint singularities or factor V(fg).

### Section 5: sign-free contrast criterion

The slit-plane lemma just checked implies that a nonzero low-order entire amplitude cannot decay exponentially along a fixed ray. In the proposed paired representation,

`Z-Z#=exp(-ibt)*(F-G#)-exp(ibt)*(F#-G)+(Z0-Z0#)`.

If A=F-G# vanishes identically, the completed result is E2. If A is nonzero, there are arbitrarily large T for which `|A(iT)|>=exp(-epsilon*T)`. On that sequence the growing term has size at least exp((b-epsilon)T), while the other carrier decays and the E2 terms have sublinear logarithmic growth. The triangle inequality supplies limsup at least b-epsilon, and the global bound gives at most b. This is a valid limsup argument requiring no eventual sign. The same reasoning works for the weaker explicitly stated directional remainder with a fixed exponential gap.

For the even part, the carrier amplitudes are `(F(t)+G(-t))/2` and `(G(t)+F(-t))/2`. Their # contrast is exactly `[A(t)-A#(-t)]/2`, as displayed. A nonzero coefficient test is `a_n-(-1)^n*conj(a_n) != 0`. The actual representation and its nonzero contrast remain hypotheses to establish, not consequences of a nonzero individual radiation component.

### Section 6: finite-data load countermodel

Adding the displayed finite polynomial gives q_a* its prescribed first J real coefficients. Defining q_b*=T q_a*-P then gives exactly the desired outer coefficients and polynomial completed defect. The operators have real coefficients, so both loads are real-entire of exponential type. The construction deliberately does not compute q_b* from the fixed physical load law.

The first growing-ray formula follows from `q_*=(F+F#)/2`: F(iT)=exp(beta*T)R(iT), while F#(iT)=exp(-beta*T)R#(iT) is exponentially smaller. For the transferred load one must retain the coefficient operation. M37 gives

`F_n^G=-i*(-i)^n*L_n^(-1)*c_n*(1+o(1))` with c_n>0.

Taking coefficientwise real parts retains the leading term for odd n and only o(c_n/L_n) terms for even n. After evaluation at iT, every retained odd leading term has phase -i. Their positive sum is `[C(xi*T)-C(-xi*T)]/2`, asymptotic to C(xi*T)/2 because C(s)=exp(beta*s)A(s) and A is E3. The full angular corrections change the positive sum by O(1/T), using C'<=K*C and the all-index angular exponential bound. The spectral o(1) errors have total magnitude o(C(xi*T)) by discarding a fixed finite set and bounding the rest by the same positive sum. Therefore `Vq_*(iT) ~ -i*xi^2*C(xi*T)/2`; the E5 T-V error and finite polynomials are negligible. This verifies both large-carrier formulas without confusing Re_# with numerical real part at iT.

For the optional isolated central range statement, `C_l*=p_l/Im(tau_l)` has finite support for l>=2, and q_a* has factorially decaying coefficients. Thus `c_l*=C_l*-i*q_a,l*` is rapidly decreasing. With the stated l=1 compatibility, the two imaginary traces are satisfied exactly. The supplied spherical range theorem yields the smooth outgoing isolated m=1 extension. No other azimuthal or nonlinear condition is inferred. Choosing the finite values from the actual loads matches those finite values by construction and gives no information about their actual infinite completed defect.

## 4. M37 exact output transfer, in textual order

### Sections 1–2: output basis and jointly entire carrier kernel

Rodrigues' formula with weight 1-t^2 and n integrations by parts yields the monomial projection coefficient

`L_n^(-1)*(n+2r)!/[n!*4^r*r!*(n+5/2)_r]`.

The boundary terms vanish because the Rodrigues factor is `(1-t^2)^(n+1)`. At r=0 the coefficient is fixed by the leading monomial, and the beta integral supplies the ratio for every r. Substituting a_m=w^m/m! gives the stated 0F1 kernel with exactly the parameter n+5/2 and prefactor w^n/[2^n(3/2)_n]. The 0F1 absolute bound and the factorial denominator give local uniform convergence on every compact set of (w,t). Ordinary Borel coefficient extraction and that convergence prove the exact action on a completed entire function of exponential type.

### Section 3: complete negative-parameter radial tail

For l=n+1, the parameter is -n-1/2. Set k=floor(n/2). The first k Pochhammer factors have modulus at least n/2; every further half-integer factor has modulus at least 1/2. Hence for m>k the reciprocal product is at most `2^m*n^(-k)`, and the entire absolute tail is bounded by `n^(-k)*exp(R^2/2)`. The initial range m>=3 is O(n^-3) by its exponential-series majorant. Therefore the full normalized radial expansion is

`1+R^2/(4n)+(R^4/32-R^2/8)/n^2+O(n^-3)`.

Dividing the two expansions gives the claimed D/4 and D^2/32-D/8 corrections. The positive-parameter 0F1 series gives its displayed z-dependent coefficients and uniform whole tail. Their product has A=(D-z^2)/4 and B=(D-z^2)^2/32+(5*z^2-D)/8. These are real fixed-parameter estimates, and no alternating reflected sum is evaluated from them.

### Section 4: all-index angular and Poisson estimates

The Gegenbauer finite formula at iT has a common phase i^n. Its successive positive term ratio is precisely the displayed expression and is bounded by n/(4*r*T^2). Thus the exponential angular bound holds at every n. In the central interval n in [mu/2,2mu], its first two terms give

`E_n(T)=1+n/(4*T^2)-3/(8*T^2)+n^2/(32*T^4)+O(T^-3)`.

The omitted terms are O(T^-3) by the same all-index majorant. Exponential Markov bounds applied after the angular weight show that the whole complement of the central Poisson interval contributes exponentially little. Fixed low-mode modifications are also negligible. The reciprocal-moment identities follow from Taylor expansion about mu with the fourth centered moment controlling the remainder; excluding the finite low indices does not affect those asymptotics.

Direct multiplication gives

`c1=A/(z*xi)+z*xi/4`,

`c2=(A+B)/(z^2*xi^2)-3/8+z^2*xi^2/32+A/4`.

The identity `B=A^2/2+(5*z^2-D)/8` reduces the second formula to

`c2=c1^2/2+[D+3*z^2*(1-xi^2)]/(8*z^2*xi^2)`.

Using D=b^2(1-xi^2) gives the displayed c1, and z=b gives c1=0 and `c2=(1-xi^2)/(2*xi^2)>0`. All remainders are O(T^-3) after full summation.

### Section 5: phase-controlled transfer lemma

The ratio assumption implies `c_(n+2r)/c_n<=K^(2r)*n!/(n+2r)!`. The complete r>=1 alternating projection tail divided by c_n is therefore at most `C0*(exp(K^2/[4(n+5/2)])-1)=O(1/n)`. The r=0 term is d_n/c_n->1. This proves the asserted spectral asymptotic after controlling the entire alternating tail. C'<=K*C bounds the complete angular correction by 1+O(1/T); positivity and polynomial domination make every finite initial set negligible. The proof also controls complex relative coefficient errors by absolute comparison. No bare coefficient-asymptotic-to-reflected-growth inference occurs.

### Section 6: radiation model and mixed carrier

The Legendre sign (-1)^r cancels the shift phase from l=n+2+2r, giving exactly the positive Taylor formula for a_n. The actual Taylor errors are positive weighted averages of epsilon_l and hence O(1/n). Comparing equal-r summands at n+1 and n gives

`b^3*(2n+5+2r)/[(n+1)(2l-1)(2l+1)(2l+3)] <= b^3/[4(n+1)^3]`.

Summing yields a_(n+1)<=A*a_n/(n+1)^3. Multiplication by exp(-izt) gives the displayed positive convolution c_n and perturbed d_n. The ratio bound for c_n follows coefficientwise from C'=z*C+exp(zs)*A'. The proportion of any fixed initial set of m tends to zero by comparing it with the positive m=M+1 term; this proves d_n/c_n->1. The lemma applies to the complete product.

The positive forward radiation sum has coefficients `4^(-l)*r_l/(l!)^3` with the displayed r_l. Elementary central-binomial bounds give the claimed polynomial bounds on r_l. One term near l=x^(1/3) gives the lower logarithmic bound, and the full exponential-series majorant gives the upper bound. The all-index angular multiplier changes x only by exp(O(T^-2)). Tail complex coefficient errors are uniformly small and cannot cancel that positive comparison; finite modes are polynomial. This proves the radiation growth and eventual nonvanishing used by the mixed-carrier result.

### Sections 7–8: finite-mode reflected obstruction and actual identification

For sufficiently high l, j_l(a),j_l(b)>0 and `nu_l*j_l(a)/j_l(b)<1`, so the exact difference Re(tau_l)-nu_l is strictly positive. Two permitted adjacent cutoffs therefore differ at one nonzero multiplier. The derivative-Legendre coefficient of exp(iat) at a sufficiently high index is nonzero by its exact 0F1 formula. Their transferred fields differ by a nonzero polynomial. They cannot both satisfy the same relative exponentially decaying ray law. This proves the stated universal-law obstruction without deciding the individual complete transforms.

The identification of actual R_rad multiplies the explicit actual Y asymptotic by `tau_l-nu_l=[j_l(b)-nu_l*j_l(a)]/h_l(a)`. The phases give i*a*C*(-i)^l, the geometric factors give b^(3l), and the three shifted double factorials match (1.7). The actual Y asymptotic remains a dependency on the separately supplied full infinite-system proof. No mixed-carrier hypothesis is silently assigned to the actual completed load.

### Special carrier product identity

Differentiating the convergent plane Legendre series and dividing by -iz gives exactly the stated derivative-Legendre coefficients for exp(-izt). The undivided coefficient identity with M_l checks algebraically; resonant low values of j_l(a) are kept in a finite polynomial, not divided by. Normalized j and y have cancelling 1/l terms; their product satisfies

`R*j_l(R)*y_l(R)=-(2l+1)^(-1)*(1+R^2/(2*l^2)+O(l^-3))`.

The R^4 terms cancel at second inverse degree. Therefore M_l has no 1/l term and has the stated D/(2*l^2) correction. The same controlled forward Poisson sum turns l^-2 into 1/(a^2*T^2)+O(T^-3), agreeing with the independently derived c2.

## 5. Findings and boundary

No critical error or mathematical gap was found in the auxiliary arguments examined here. The replayed finite source hashes exactly match the supplied sources, and every fresh assertion passed. The strict-amplitude nonclosure and artificial-load constructions have the stated restricted meanings. They establish neither a physical same-data pair nor actual completed-defect noncancellation. The actual first-order construction, its interval certificate and full E7 identification remain separate carrying audits under the root's task allocation. No original proof source, branch, control state, Goal state, or external workspace was changed.
