# Independent hostile audit of actual product reduction and carrier asymptotics

Date: 2026-09-09, Asia/Shanghai. A-only independent reviewer, Astra/ultra.
The author sources were snapshotted unchanged before this review; exact hashes are in `INPUT_SNAPSHOTS.json`.

## 1. Verdict and exact scope

I read the complete frozen `ACTUAL_PRODUCT_REDUCTION.md`, SHA256 `ede7e573595460f18fc09f473674c2b3002508893148f194d318497b39731204`, and the complete `HIGHER_ORDER_ASYMPTOTIC_NOTE.md`, SHA256 `ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3`. Their full first-order dependency, at SHA256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`, has the same bytes as the immediately preceding complete proof audit and is included again as a snapshot. Its actual mathematical derivation and certificate, not an earlier PASS label, are used as the dependency.

The exact product reduction and the actual infinite coefficient asymptotic are correct. The two claimed single-carrier asymptotics are also correct. One abbreviated comparison in section 2 of the product note omits a positive Legendre correction factor when read as an exact ratio of full polynomial values. Its omission does not change the leading asymptotic, but the equality should be qualified. The complete `UNIFORM_SUMMATION_SUPPLEMENT.md` in this directory supplies the exact factor and an all-index proof that closes the surrounding tail estimates without any unstated saddle-window argument.

Thus this review supports the carrier result with that explicit supplementary proof. It does not certify noncancellation of the full quadratic load or of the two-radius transfer defect. No bound making K# or D K# slowly growing is established or assumed. No finite numerical probe is used in the proof.

## 2. Exact DtN residual and central phase forcing

The boundary m=0 amplitude is s^2 K_R#. Its exact outgoing normal derivative plus the plane residual is

`P_R=(C_R^0+iJ_R^0)(s^2 K_R#)+G_R`.

For each plane harmonic, the residual coefficient is `(2l+1)i^l[j_l'-lambda_l j_l]`. Since `j_l h_l'-j_l' h_l=i/R^2`, this is exactly `-i(2l+1)i^l/(R^2 h_l)`, with the displayed sign. The argument works for the physical total field because its scattered part uses the outgoing DtN, while the known plane term supplies this residual; the plane is not silently treated as outgoing.

The central forcing is `-Im[K_R P_R+s^2 K_R# L_R]/kappa_R` on real t, with entire extension obtained by the reflected conjugation F#(t)=conjugate(F(conjugate(t))). This is real on the real axis, and its derivative-Legendre coefficients have the positive-basis convention of the independent range theorem. It describes the phase quotient in the smooth m=1 sector, not the full physical load by itself. Interpolation changes the full load by a real multiple of Psi and leaves these imaginary coefficients unchanged.

All relevant coefficient sequences are supergeometric and the DtN multipliers grow only polynomially. Hence the displayed series converge on compact complex t sets, reflected conjugation commutes with the real-coefficient C and J operators, and the products are legitimate entire functions.

## 3. Commutator cancellation and every sign

Substitute `L=(C^2+iJ^2)K` and the exact P formula into the numerator S-S#. The real part equals

`K[C^0(s^2 K#)-s^2 C^2 K#]-K#[C^0(s^2 K)-s^2 C^2 K]`.

This is exactly K D K#-K# D K. The symmetric terms containing s^2 K# C^2 K and its reflected counterpart cancel in this regrouping. For the J terms, reflection changes i to -i, so all four terms enter with the same plus sign inside the bracket and acquire the overall negative 1/(2kappa) coefficient. The G difference retains the overall negative 1/(2i kappa) factor. These agree with all three formulas in the author note.

The triangular identity `s^2 P_m''=-m(m-1)P_m+2 sum_{j<m}(2j+1)P_j` gives the exact D(P_m'') formula. The degree-m diagonal terms cancel; its remaining degree is at most m-2. This is a genuine algebraic cancellation, so an estimate retaining just one of the original symmetric real-DtN products would not describe the actual phase forcing.

## 4. Actual Y_l asymptotic and its complex phase

For fixed positive z, the integral formula for j_l gives `j_l(z)=z^l/(2l+1)!!(1+O(1/l))`, uniformly on the fixed interval [a,b]. One direct bound integrates cos(zs)-1 against the even weight (1-s^2)^l; its weighted second moment is 1/(2l+3). Thus no unjustified expansion uniform in a growing argument is involved.

The positive Hankel-square estimates give `|h_l(z)|=D_l z^{-l-1}(1+O(1/l))` on that interval. The ratio |j_l|/|h_l| is eventually uniformly small even on 0<z<=b. Therefore y_l has no zero there for large l, and its small-z negative sign persists. This proves the complex asymptotic `h_l(z)=-iD_l z^{-l-1}(1+O(1/l))`, rather than just its modulus. Its errors can be complex; their uniform O(1/l) size is sufficient.

With xi=a/b, the resulting e_l is `xi^{l-1}(xi^2-1)(1+O(1/l))`, bounded away from cancellation relative to its scale. In the forcing R_l, the transferred j_l(a) term is O(xi^{2l+1}) relative to j_l(b). The ratio R_l/R_{l-2} is O(1/l^2). Dividing R_{l-2} by e_l gives exactly

`C(-i)^l beta^l/(2l-3)!!`,

where beta=b/xi=b^2/a and C=xi/[2b^2(1-xi^2)]>0. The minus sign in (-i)^{l-2} is canceled by xi^2-1<0. This checks both the phase and the constant through either parity.

The actual infinite tail equation gives `|S_l-q_l|<=30l H^*_{l-2}||S||_infinity`. Dividing by the just-established nonzero q_l asymptotic leaves at most a fixed exponential times a polynomial divided by (2l-5)!!. It is smaller than every geometric sequence and hence negligible relative to 1/l. The ratio of consecutive parity tails is O(1/l^2), so Y_l=S_l-S_{l+2} has the claimed asymptotic. This is for the actual inverse on ell-infinity, not a finite truncation.

Multiplying by h_l(b)/h_l(a)=xi^{l+1}(1+O(1/l)) changes the carrier parameters to z_b=b and A_b=C xi. At a they are z_a=beta and A_a=C. Errors remain uniform O(1/l) for each of these fixed parameter sets.

## 5. Transition to the imaginary ray

For P_l''(iT), the alternating Legendre coefficients become the same phase after factoring i^{l-2}. The remaining factor is positive and lies between 1 and exp(l/(2T^2)) for every l. This controls all indices, not just l near zT. The leading coefficient identity reduces the positive main sum exactly to `-A[2z^3 T+3z^2]exp(zT)`.

The O(1/l) coefficient error has an absolute bound by a lower-degree polynomial-exponential sum and hence relative size O(1/T). The extra exp(l/(2T^2)) replaces x=zT by x exp(1/(2T^2)); this shifts the exponent by O(1/T). Both errors, including their product, are controlled uniformly after summation. The first line of the carrier asymptotics therefore is rigorously justified. There is no generic inference from coefficient magnitudes to directional growth: the aligned phases and absolute error bounds are essential and are explicitly used.

## 6. Precise local correction to the abbreviated D comparison

Write `P_n(iT)=i^n c_n T^n E_n^0(T)` and `P_l''(iT)=i^{l-2}l(l-1)c_l T^{l-2}E_l^2(T)`. The exact ratio of the highest j=l-2 summand of D(P_l'')(iT) to P_l''(iT) is

`[2(C_{l-2}-C_l)/(2l-1)] [E_{l-2}^0(T)/E_l^2(T)]`.

The first bracket alone, shown in the author note, is the ratio of highest monomial coefficients. It is not the exact ratio of the full polynomial values. For l comparable to T the second bracket is 1+O(1/T), so this is a presentation omission rather than a false final asymptotic. The author and root were informed immediately.

The supplement supplies a stronger fully uniform argument. The recurrence `h_l'=h_{l-1}-(l+1)h_l/R` and the exact Hankel bounds imply `C_l=-(l+1)/R+O(1/l)`, without differentiating an asymptotic remainder. For every index l, the entire lower-j sum in D(P_l'') is bounded relative to its ideal top monomial by `M T^-2 exp((l-2)/(2T^2))`. This follows from the exact c_j/c_{l-2} product estimate, the global bound `|C_j-C_l|<=M_R(l-j+1)`, and a convergent geometric series in 1/(4T^2).

After multiplication by the carrier coefficients, the ideal D sum is exactly `-4Az^2 exp(zT)/R`, using `(2l-3)c_{l-2}/(2l-3)!!=1/(l-2)!`. Its coefficient and Legendre-factor errors sum to O(exp(zT)/T), and its lower-j remainder to O(exp(zT)/T^2). This proves the remaining two lines of the carrier theorem with all tails covered. Neither a saddle-point theorem nor differentiating a big-O expression is required.

For a complete submission, include `UNIFORM_SUMMATION_SUPPLEMENT.md` or incorporate its explicit factor and all-index estimates into a separately versioned author proof. The frozen originals need not be altered.

## 7. What is and is not controlled for the full product

The exact rewriting of q_R^C using the nonzero forward carrier K_R(iT) is valid for all sufficiently large T. The bracket contains D K_R# and K_R#, which the forward asymptotics do not control. In particular, O(1/l) relative coefficient errors can behave very differently in a reflected alternating sum; no growth estimate for that sum follows merely by reflecting a one-ray asymptotic. The numerical suggestion of a slower reflected factor is not a proof premise.

The output-coefficient multiplier Re tau_l acts on the actual product's derivative-Legendre coefficients, not independently on its two factors. Thus unequal forward scales beta and b before this output transfer cannot prove that the two-radius defect is nonzero. The heuristic reinforcement factor xi^5 kappa_a/kappa_b is explicitly confined to a leading homogeneous model and is not certified here. The signs of kappa_a and kappa_b are indeed opposite, but that fact alone does not bound the omitted terms.

The radiation and plane terms remain part of the exact load. No claim that they are lower order relative to the commutator product has been proved. The independent outgoing range theorem therefore has not been contradicted by these carrier results.

## 8. Source, computations and original-goal status

The proof uses the exact spherical identities from the full first-order dependency and primary DLMF 10.49, 10.50 and 10.51, plus the Legendre coefficient formula derivable from DLMF 14.7 Rodrigues representation. Those sources were directly read during the preceding complete reviews; the bounds needed here are derived explicitly in this review and supplement. The special functions are evaluated at fixed positive radii, so no unstated large-argument uniform special-function asymptotic is required.

No finite complex-direction probe was rerun. Their recorded cutoff sensitivity is historical exploratory evidence only, with no enclosure of the actual infinite tail. I make no independent claim about their reported numerical values. No new numerical certificate is needed for the exact positive-sum proof in the supplement. No native request, publication, B action, environment change, recursive worker, or formalization was performed.

This packet proves the exact central-load reduction and growth of two individual forward functions for the auxiliary first-order field. It does not prove a second-order obstruction, nonlinear continuation, an exact admissible original-plane-wave pair, or full uniqueness of original obstacles. The actual two-radius noncancellation remains an explicit open mathematical step.
