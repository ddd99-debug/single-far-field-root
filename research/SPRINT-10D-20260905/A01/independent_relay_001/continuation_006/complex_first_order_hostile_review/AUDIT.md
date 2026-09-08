# Independent hostile review of the complete first-order packet

Date: 2026-09-09 (Asia/Shanghai). Reviewer: A independent helper, Astra/ultra.
This is a complete mathematical review and independent finite-certificate replay, not a native Rethlas verdict, formalization, or solution of the original single-plane-wave obstacle problem.

## 1. Exact reviewed packet and conclusion

The final reviewed packet consists of:

* `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`, SHA256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`;
* `RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md`, SHA256 `e9d71c26e7075cbf5a65df933366bd1b795689086f99c38f0b95f8641a314091`;
* `FAR_FIELD_TOPOLOGY_ADDENDUM.md`, SHA256 `ec36c0ffb4d012f474f4e50b2a11e23ba972ece88c4361cc508d09a2f6143545`;
* frozen `certify_complex_dipole.py`, SHA256 `43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`;
* `complex_dipole_certificate.json`, SHA256 `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.

Exact local snapshots are preserved in this review directory. The final manifest binds their bytes. I found no remaining substantive mathematical gap in these scoped statements after the two clarifications in section 2 below. This conclusion comes from checking the full proofs, not from any earlier PASS or desired verdict.

The positive construction is an infinite, exact first-order compatibility result at the genuinely complex dipole base `j_1(r)(theta_x+i theta_y)`. The incident path starts at that base and has the coefficient-one plane-wave direction. It does not produce a nonlinear equal-data family, does not reach the plane-wave endpoint, and does not produce a pair for the original conjecture. The radial obstruction applies to the stated constant-phase-normal-derivative bases. Its real standing-wave control uses a different incidence class.

## 2. Issues detected and repaired without overwriting originals

The original radial proof, SHA256 `fff28175dc093a5664b6c971a3d2112687037fe5fd0af04f2ac0c970f0b20730`, was preserved. Its section 5 said all of sections 3–4 remained valid for arbitrary unit phase gamma. The distributional contradiction did remain valid, but the optional L2 weights `|sin a|` and `|cos a|` had used the special phase gamma = exp(-ia). V2 explicitly inherits the phase-general equations and writes gamma = exp(-i alpha) for the optional L2 weights. This repairs the only literal overextension I found there.

Kirsch's quoted theorem states uniform far-field differentiability. The complex theorem claimed the usual smooth far-field topology. The separate topology addendum supplies the missing explicit promotion to every fixed C^m observation-angle seminorm. I checked its fixed-sphere trace/DtN argument in full; section 11 below records why it works. This is a proof supplement, not a claim that Kirsch's theorem statement literally says C-infinity.

The certificate author's later source revision only adds argparse and an explicit output destination. The complete diff is saved as `CERTIFIER_REVISION.diff`; its mathematics is unchanged. Both source versions were actually replayed independently, with matching certificate bytes.

## 3. Base, physical derivative, and normalization

The two roots are isolated in (4.493,4.494) and (7.725,7.726). For g(r)=sin r-r cos r, g'=r sin r has a fixed nonzero sign on each complete initial interval. Opposite endpoint signs give unique simple roots. At each root, kappa_R=j_1'(R)=sin(R)/R is real and nonzero. The asserted Herglotz representation follows from the differentiated plane-wave sphere integral; its density `(omega_x+i omega_y)/(4 pi i)` has the correct factor. Thus the base total field is entire and has identically zero scattered field for both balls.

Differentiating the full Dirichlet condition with a real normal speed gives W(R theta)=-kappa_R f_R Psi, Psi=theta_x+i theta_y. For the stated incident path `(1-epsilon)U_0+epsilon p`, W=p+V-U_0. Since U_0 vanishes on both base spheres, constructing W_p=p+V with these two boundary traces gives the requisite W. Exterior uniqueness then identifies the same outgoing V with both physical scattered derivatives. This uses equality of outgoing derivatives, not an unsupported claim that the imaginary part of an outgoing field is outgoing.

The plane term has coefficient exactly one. The additive path U_0+epsilon p has a different total derivative, W_p; the subtraction of U_0 for the interpolating path is explicitly tracked. No first-order assertion implies either the endpoint epsilon=1 or a nonlinear equality.

## 4. Angular identity and commutator

Using Q_l=(1-t^2)P_l'', the identity

`Q_l=-l(l-1)P_l+2 sum_{j<l, same parity}(2j+1)P_j`

follows from the Legendre equation, derivative telescoping, and multiplication by t. Direct low cases are Q_2=2P_0-2P_2 and Q_3=6P_1-6P_3. Thus the real matrix B in the proof is exact, including its diagonal and the two low rows.

The m=2 expression has the global form Psi^2 P_l'' and is smooth at both poles. The condition W_0=conjugate(W_2) leads at the inner sphere to X=conjugate(BY)-p(a). Conjugating the corresponding outer trace yields exactly

`(B diag(tau)-diag(conjugate(tau)) B)Y=d(b)-diag(conjugate(tau))d(a)`.

I checked the conjugation, order of the multipliers, and forcing sign. They are consistent with the coefficients of the coefficient-one plane wave.

## 5. Tail-sum inversion and the low rows

Let S_j=sum_{l>=j, same parity}Y_l and Y_j=S_j-S_{j+2}. With the proof's delta_j, e_j, d_j^*, and R_j, put

`L_j=sum_{l>j}(tau_l-conjugate(tau_j))Y_l-d_j^* delta_j Y_j-R_j`.

Direct subtraction gives L_{j-2}-L_j equal to e_j times the stated tridiagonal row, minus R_{j-2}-R_j. The coefficients of S_{j-2}, S_j, S_{j+2} are respectively

`-d_{j-2}^* delta_{j-2}`,

`e_j+d_j^* delta_j+d_{j-2}^* delta_{j-2}`,

`-(1+d_j^*)delta_j`.

This verifies the infinite matrix and forcing without a formal inversion assumption. Since d_0^*=d_1^*=0, the j=2,3 rows need no nonexistent S_0,S_1 variables. Once decay is established, L_j tends to zero, so the constant parity residual is zero. In particular the original degree-zero and degree-one equations have not been discarded.

## 6. Bounds for every large index

Write D_l=(2l-1)!! and E_l=(2l+1)!!. The exact positive spherical-Hankel square polynomial has coefficient

`c_m=(2m)!(l+m)!/[4^m(m!)^2(l-m)!]`

at z^{-2m-2}. Its highest coefficient is D_l^2. Counting backwards p=l-m, the successive term ratio is

`2(l-p+1)z^2/[p(2l-2p+1)(2l-p+1)] <= 2z^2/[p(l+1)]`.

For u=l-p>=0, the needed denominator comparison reduces to u(l+2u+2)>=0. Summing the exponential majorant proves, for every real z>0,

`D_l z^{-l-1} <= |h_l(z)| <= D_l z^{-l-1} exp(z^2/(l+1))`.

The integral representation of j_l and its beta integral give `|j_l(z)|<=z^l/E_l` with the stated constant. These are analytic bounds, not sampled tail estimates.

Put q=a/b in (1/2,3/5) and H_l^*=8^{2l+1}/(D_l E_l). For every j>=128, the manuscript estimates give

`|tau_j|/|tau_{j-2}| < 3/4`,

`|tau_{j-2}| > (4/5)q^{j-1}`,

and consequently `|e_j|>q^{j-1}/5`.

The imaginary-part formula for h_l(b)/h_l(a), the j_l bound, and the two Hankel bounds imply `|delta_l|<=8 q^{l+1}H_l^*` for l>=126. The constants are conservative. Dividing by the e_j lower bound gives the manuscript's 15 H_j^* and 40 H_{j-2}^* estimates. Since d_j^*<=j/4, the row sum of H-I is at most 30jH_{j-2}^*.

The exact ratio `H_{l+1}^*/H_l^*=64/[(2l+1)(2l+3)]` proves that jH_{j-2}^* decreases for all j>=130. This closes the entire infinite tail, not merely the first omitted row.

## 7. Finite inverse plus infinite perturbation

The even block has indices 2,...,128 and the odd block 3,...,129, each of size 64. The independently replayed ball computation certifies all finite denominators nonzero and both inverse infinity norms strictly below 1000 throughout the complete true-root enclosures.

Take H_0 to equal these finite blocks and the identity on the tail. Rows j>=130 of H-H_0 are bounded by 3900H_128^*<10^-200. The only omitted finite-to-tail entries are 128 to 130 and 129 to 131. Their bounds `15(1+j/4)H_j^*` are also below 3900H_128^*. Thus the infinity-operator norm, including both interfaces, is below 10^-200.

The Neumann product is below 1000*10^-200<1/2. This proves an inverse on complex ell-infinity with norm below 2000. There is no hidden weighted-space invertibility claim, and the matrix is a bounded operator because it has finitely many controlled low rows and the uniform tail estimate.

## 8. Supergeometric decay, convergence, and radiation

For n>=126, the explicit plane-wave forcing satisfies `|R_n|<=(3/2)8^n/(2n+1)!!`. Combining the two adjacent parities with the e_j bound gives, for j>=128,

`|q_j| <= (15/128)16^j/(2j-3)!!`.

The ratio of this majorant is 16/(2j-1), which tends to zero. The exact tail equation then yields

`|S_j| <= |q_j|+30jH_{j-2}^* ||S||_infinity`.

Therefore S, Y, BY, and X decay faster than every geometric sequence. The tail representation S_j=sum Y_l is now a convergent telescoping identity, so it is justified after, rather than assumed before, the inversion.

Legendre derivatives grow at most geometrically times a fixed-degree polynomial on each compact complex t-set. Hence the K_a and K_b series are entire in t. On every compact radial interval [a,R_max], the Hankel ratio is bounded by `(a/r)^{l+1} exp(R_max^2/(l+1))`; derivative recurrences add only controlled fixed-order polynomial/geometric factors. All spatial derivatives converge, including up to the inner sphere. The global Psi representation handles the polar charts.

For radiation one may take the unique outgoing solution with the resulting smooth Dirichlet trace on the inner sphere. Its spherical-harmonic coefficients are exactly the displayed outgoing Hankel coefficients. The constructed convergent series has those same coefficients at each radius, hence equals that outgoing solution. This avoids unjustified interchange of the infinite sum with large-radius asymptotics. The residual L_j tends to zero and closes both parity constants as noted in section 5.

## 9. Real, smooth shapes including the poles

The boundary identity is

`W_p=|Psi|^2 conjugate(K)+Psi^2 K=2 Psi Re(Psi K)`.

Accordingly `f_R=-2 Re(Psi K_R)/kappa_R` is a globally real-analytic function on the sphere. It vanishes at the poles, and the complete boundary identity remains true there. There is no division by Psi and no pole regularity inferred from a punctured-sphere formula.

For sufficiently small positive or negative epsilon, boundedness of f_a,f_b and b-a>0 give positive, disjoint, nested smooth radial graphs. Each bounds an admissible obstacle with connected exterior. Rotation and dilation provide the claimed arbitrary fixed k>0 and unit d with velocities scaled by 1/k. These admissibility facts concern the small shape paths; their equal far fields are asserted only to first order.

## 10. Complete radial obstruction, extension, and control

The radial total field for the j_0 incident base is `U_R=e^{-iR} sin(r-R)/r`. If b=a+n pi, the two total fields coincide and their normal derivatives are gamma/a and (-1)^n gamma/b, gamma=e^{-ia}. Real shape velocities force the imaginary part of gamma^{-1}(w+V) to vanish on both spheres.

Expanding in real orthonormal spherical harmonics, each mode gives

`(Im beta+Im eta)j_l+(Re eta)y_l=0`

at both radii. Whenever the determinant D_l is nonzero this forces `c_lm=-(b_lm-gamma^2 conjugate(b_lm))/2`. The exceptional set is finite: a nonzero radial Dirichlet mode on [a,b] obeys the integrated radial energy identity, and strict positivity of its radial derivative term implies l(l+1)<b^2. No simplicity of the annulus spectrum is assumed.

For the coefficient-one plane wave, all sufficiently high b_lm are `4 pi i^l Y_lm(d)`; subtracting any finite-angular-degree base changes only finitely many modes. Multiplication by the outgoing Hankel far-field phase gives

`V_infinity=2 pi i(delta_d-gamma^2 delta_{-d})+finite spherical harmonics`.

The two antipodal delta masses have nonzero coefficients and distinct support, so this cannot be a smooth or L2 outgoing far field. Fixed-mode projection justifies this coefficient argument without interchanging a far-field asymptotic and an infinite series. The phase-general statement needs no division by the real angular factor Y at its zeros. V2's optional parity/L2 argument now correctly uses gamma=exp(-i alpha). The stated dilation introduces the correct 1/k far-field factor without changing the contradiction.

For the real control, `v_epsilon=(1-epsilon)j_0+epsilon cos(x dot d)` is an exact real entire Helmholtz solution. The radial derivatives at pi and 2pi are nonzero. Real analytic implicit-function arguments, compactness of the sphere, and local uniqueness produce global analytic radial zeros near both spheres for all sufficiently small epsilon. They remain positive and nested and give two actual sound-soft obstacles with exactly zero scattering under this real incident field. The incidence is a real standing-wave mixture, not the original single complex plane wave. There is no claim of continuation to epsilon=1.

## 11. Shape derivative source and smooth far-field topology

Kirsch's original paper was read directly from the primary ETH-hosted PDF. Printed pages 83–87 give the fixed-domain material derivative, its conversion to the Eulerian derivative, and the normal boundary condition. The trace convergence used by the addendum is supplied by that H1 differentiability argument. The paper's stated far-field topology alone is uniform, so the following extra step matters.

Choose the deformation vector field to vanish on a collar of a fixed enclosing sphere. On that collar the material and ordinary scattered difference quotients agree. The quotient remainder tends to zero in H1 there, so its Dirichlet trace phi tends to zero in H^{1/2}. The remainder solves the outgoing homogeneous Helmholtz equation outside this fixed sphere; its Neumann trace is T phi, and the fixed exterior DtN map is bounded H^{1/2} to H^{-1/2}. The standard fixed-sphere Green representation for its far field has kernels smooth in observation direction. Differentiating the kernel any fixed number m of times and applying Sobolev duality yields

`||remainder_farfield||_{C^m(S^2)} <= C_m ||phi||_{H^{1/2}} -> 0`.

Thus the original far-field difference is o(|epsilon|) in each fixed C^m seminorm. No constant uniform in all m is asserted. For variable incidence, linearity and continuous dependence of the response to its derivative give the same conclusion. The topology addendum makes this bridge explicit and closes the earlier presentation omission.

## 12. Actual arithmetic and limitations

Both copied certificate versions were run using the pre-existing Rethlas Python 3.12.14 runtime with python-flint 0.7.1 and 768-bit Arb/Acb arithmetic. Both exited zero. The author certificate and both replay files are byte-identical. Root brackets have exact width 1/(1000*2^320), less than 10^-99. A second independent script parsed all 128 inverse-row bounds and verified that each is strictly below 1000 using Arb, and checked the exact rational bracket widths and byte binding.

The script's endpoint signs, full-interval derivative signs, rational bisection, interval construction, h_0/h_1 seeds, Hankel recurrence, all low-index denominators, verified matrix inverses, row norms, and exact tail comparison were inspected. FLINT's verified inverse semantics, not an approximate inverse routine, are used. The finite program proves the finite arithmetic statements only. The all-index estimates, convergence, physical shape derivative, and scope require the mathematical arguments reviewed above.

No formalization was performed. No native verification was initiated by this review. No nonlinear family, exact original plane-wave pair, full obstacle uniqueness theorem, or original-goal completion is established by this packet. These are substantive scoped first-order results and a contrasting incidence-class control.
