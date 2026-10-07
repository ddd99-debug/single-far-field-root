# Independent first-order subaudit

No concrete mathematical error or unsupported local implication detected in this bounded audit. The fresh finite Arb certificate passed, and the infinite bridge and Y asymptotic were reconstructed independently. External primary-source validation was performed separately by the root, who retains the complete second-order theorem and final adjudication.

RH_MODE: AUDIT_RH. Visibility: current packet and required skills only. No final run verdict is issued by this subagent.

## Sequential reconstruction

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §1 (prompt lines 1420–1460)

1. The specified root boxes are disjoint positive intervals; fresh Arb endpoint signs and g'(r)=r sin(r) of fixed nonzero sign give one simple root in each box. Their widths are 10^-3/2^320 < 10^-99.
2. j_1(r)=(sin r-r cos r)/r^2 implies that these are simple j_1 zeros and kappa_R is nonzero real.
3. Integrating exp(i r theta·omega)(omega_x+i omega_y)/(4 pi i) over S² gives j_1(r)Psi by differentiating the elementary spherical plane-wave integral. Thus U_0 is entire and has zero full Dirichlet trace on both spheres.
4. Zero scattered fields solve the exterior problems at the base; exterior uniqueness identifies the physical scattered fields. This does not assert equality at nonzero epsilon.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §2 (prompt lines 1462–1492)

1. At fixed angle, differentiation of the Dirichlet trace gives W_R=-kappa_R f_R Psi. Since the base scattered field is zero, the common outgoing correction V would be the scattered-field derivative for each obstacle.
2. For v_epsilon=(1-epsilon)U_0+epsilon exp(iz), the incident derivative is exp(iz)-U_0. Hence W=W_p-U_0 with W_p=exp(iz)+V; the traces agree because U_0 vanishes at a,b.
3. The passage to physical differentiability depends on the quoted Kirsch theorem. The local specialization uses smooth real radial deformation fields and a linear incident perturbation; root is independently checking the primary theorem.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §3 (prompt lines 1494–1552)

1. Q_l exp(2i phi)=Psi² P_l'' is globally smooth and is the degree-l order-two harmonic; no singular azimuthal factor is needed at the poles.
2. For the two-mode trace W_0+exp(2i phi)W_2, W_0=overline(W_2) implies that W/Psi is real away from the poles. Global divisibility is subsequently supplied by §8.
3. The telescoping identity for P_l' and Legendre recurrence give Q_l=-l(l-1)P_l+2 sum_{j<l, parity}(2j+1)P_j. In particular the top coefficient has the stated negative sign.
4. At a, p(a)+X=overline(BY), hence X=overline(BY)-p(a). Conjugating the analogous b equation gives B diag(tau)Y-diag(overline(tau))BY=d(b)-diag(overline(tau))d(a), exactly (3.6).

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §4 (prompt lines 1554–1601)

1. With Y_j=S_j-S_{j+2}, the difference of consecutive parity residuals has S_j coefficient e_j+d_j*delta_j+d_{j-2}*delta_{j-2}; its S_{j-2} coefficient is -d_{j-2}*delta_{j-2}; its S_{j+2} coefficient is -(1+d_j*)delta_j.
2. Dividing by e_j gives exactly H in (4.3), and L_{j-2}-L_j=e_j(HS)_j-(R_{j-2}-R_j). This establishes the direction needed after decay, without prematurely assuming the residual limit.
3. d_0*=d_1*=0 removes S_0,S_1 rather than removing the degree-zero and degree-one original equations. Once residuals tend to zero, all parity residuals, including those two, vanish.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §5 (prompt lines 1603–1680)

1. The positive Hankel-square polynomial's leading term is D_l² z^(-2l-2). For p=1,...,l, the ratio of its normalized terms is 2(l-p+1)z²/[p(2l-2p+1)(2l-p+1)], bounded by 2z²/[p(l+1)]. Summing gives (5.1). Root independently checks the cited DLMF identity.
2. The stated integral for j_l has the correct normalization, including l=0. For real z its exponential has modulus one; integrating the positive beta weight gives |j_l(z)|<=z^l/(2l+1)!!.
3. The ratio bound for tau_j/tau_{j-2} follows by applying the upper Hankel bound to h_j(b),h_{j-2}(a) and lower bounds to the other two factors. For j>=128 it is at most (3/5)² exp(64/129+25/127)<3/4.
4. The reverse triangle inequality and |tau_{j-2}|>=xi^(j-1) exp(-25/(j-1)) imply |e_j|>xi^(j-1)/5. The exponential constant is verified in the fresh replay.
5. Writing Im(h_b/h_a) through real j,y gives the two-term bound in (5.6). After using 4<a<5 and 7<b<8, it is bounded by 2 xi^(l+1)H_l*[1+xi^(2l+1) exp(64/(l+1))], hence by 8 xi^(l+1)H_l* for l>=126.
6. Consequently |delta_j/e_j|<40 xi² H_j*<15H_j*, and |delta_{j-2}/e_j|<40H_{j-2}*. Since 0<=d_j*<=j/4, the row sum is at most 15(1+j/2)H_j*+20(j-2)H_{j-2}*<=30jH_{j-2}*.
7. H_{l+1}*/H_l*=64/[(2l+1)(2l+3)] is exact. In the specified tail it implies H_j*<=H_{j-2}* and monotonic decrease of jH_{j-2}*, establishing all-index rather than sampled bounds.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §6 and certify_complex_dipole.py (prompt lines 1682–1725 and 1890–2021)

1. The extracted Python source is byte-exact from the uniquely named source fence, SHA256 12286057a442f0949742e4a825e3527f61bdc5c8ff7cb7485e34a9bae41fc99a. No author certificate or previous verifier verdict is used as the replay result.
2. At 768 bits the installed python-flint 0.7.1 run exited 0, bracketed both roots, verified every e_j for 2<=j<=129, enclosed the inverses of the two 64x64 parity blocks, and bounded each of the 128 inverse row sums strictly below 1000.
3. The source uses exact fmpq bisections and Arb/Acb operations. The spherical Hankel initial values and three-term recurrence are correct. Matrix entries match (4.3), including the absent outside-block upper entries.
4. For j>=130 every row of H-H_0 is bounded by 30*130*H_128*. The only additional entries are in rows 128,129, and their bounds 15(1+j/4)H_j* are each smaller than that same quantity.
5. The exact rational tail inequality is <10^-200, while ||H_0^-1||<1000. Therefore ||H_0^-1(H-H_0)||<10^-197<1/2 and the ordinary Neumann series on l-infinity proves invertibility of H with norm <2000.
6. This is a finite directed-ball certificate plus an independently reconstructed infinite-tail bridge. The fresh JSON's PASS field is limited to its declared finite scope.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §7 (prompt lines 1727–1782)

1. The factors 2j+1 cancel in R_j, leaving (-i)^j[j_j(b)-overline(tau_j)j_j(a)]/2. Bounds from §5 and xi>1/2 give |q_j|<=C16^j/(2j-3)!! for all sufficiently large j. The finite exceptions are harmless because e_j is nonzero.
2. S=H^-1 q is bounded. Rewriting each tail row as S_j=q_j-((H-I)S)_j gives |S_j|<=|q_j|+30jH_{j-2}*||S||. Both terms decay faster than every geometric sequence, so S,Y and the parity tails used in B all have this decay.
3. The inverse relation telescopes absolutely to S_j because S_j tends to zero. Polynomial multiplication and tail summation preserve the decay; thus BY and X=overline(BY)-p(a) do too.
4. The finite Legendre coefficient formula bounds P_l and each fixed derivative geometrically on compact complex t sets. This yields entire K_a,K_b; tau_l is geometrically decreasing for fixed a<b.
5. On any compact radial interval in [a,infinity), the Hankel quotient is bounded geometrically, and h_l'=h_{l-1}-(l+1)h_l/r iterates to fixed radial-derivative bounds with polynomial l factors. Together with the globally smooth harmonic form this proves convergence with all spatial derivatives up to a.
6. The resulting field equals the standard outgoing exterior solution for its smooth Dirichlet data at a, mode by mode. This gives outgoing radiation and the far field without interchanging a nonuniform large-r asymptotic with the series.
7. The convergent original residuals L_j tend to zero, while (4.5) makes each parity constant, so every original row of (3.6) holds. Uniqueness among supergeometrically decreasing m=0/2 solutions follows from bounded S and invertible H; the same argument gives zero homogeneous kernel for smooth rapidly decreasing m=0/2 coefficients.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §8 (prompt lines 1784–1812)

1. At real t, W_2=(1-t²)K_R and W_0=overline(W_2). Therefore the full trace is |Psi|² overline(K_R)+Psi²K_R=2Psi Re(Psi K_R). This is an exact global Cartesian identity.
2. f_R=-2Re(Psi K_R)/kappa_R is real analytic and real-valued on S²; kappa_R is nonzero. It vanishes at both poles. Multiplication by Psi reproduces the full complex trace there as well as away from them.
3. The m=0 term has the factor theta_x²+theta_y² and vanishes to second order at either pole. No division by the zero base normal derivative is used to establish smoothness.

Critical errors: none. Gaps: none in the checked local implications.

### COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§9–11 (prompt lines 1814–1882)

1. Bounded analytic velocities and the positive initial gap b-a give positive, smooth, strictly nested radial graphs for all sufficiently small real epsilon. Their exteriors are connected.
2. W=W_p-U_0 has the correct interpolating incident derivative and the same boundary traces as W_p; its outgoing correction V is common to both obstacles. The physical shape-derivative characterization then yields identical scattered far-field derivatives.
3. The additive path has derivative W_p; the interpolating path has derivative W_p-U_0. Their radial derivatives differ by kappa_R Psi, exactly as recorded, so they must be distinguished in second order.
4. Rotation and x->kx divide physical radii and speeds by k. The statement stops at first-order equality and makes no nonlinear continuation or original uniqueness claim.

Critical errors: none. Gaps: none in the checked local implications.

### FAR_FIELD_TOPOLOGY_ADDENDUM.md (prompt lines 2221–2313)

1. An ambient compactly supported deformation fixes a collar of an enclosing sphere. Fixed-domain H¹ differentiability therefore supplies ordinary H¹ convergence of the scattered-field remainder on this collar; a linear incident perturbation adds its continuous scattering response.
2. Trace continuity gives convergence in H^(1/2) on the fixed sphere. The outgoing exterior DtN map is bounded into H^(-1/2); it has no interior eigenvalue obstruction.
3. The stated outgoing Green representation has the correct sign with the radial outward normal. Every fixed number of observation-direction derivatives of its kernels is smooth and uniformly bounded in the relevant Sobolev norms.
4. Sobolev duality hence bounds every fixed C^m far-field norm by the H^(1/2) boundary remainder. This verifies the local topology bridge to o(|epsilon|) in each C^m, subject to the root's Kirsch source audit; no bound uniform in m is asserted.

Critical errors: none. Gaps: none in the checked local implications.

### HIGHER_ORDER_ASYMPTOTIC_NOTE.md, formula (1) and derivation (prompt lines 2451–2516)

1. For fixed z in [a,b], the power series gives j_j(z)=z^j/(2j+1)!!(1+O(1/j)). The positive-square bound gives |h_j(z)|=(2j-1)!!z^(-j-1)(1+O(1/j)).
2. For large j, |j_j(z)| is uniformly smaller than the leading lower bound for |h_j(z)| on 0<z<=b. Thus y_j cannot vanish there and retains its negative small-z sign. This gives h_j(z)=-i(2j-1)!!z^(-j-1)(1+O(1/j)) with controlled complex error.
3. Therefore e_j=xi^(j-1)(xi²-1)(1+O(1/j)), R_{j-2}=(-i)^(j-2)b^(j-2)/[2(2j-3)!!](1+O(1/j)), and R_j/R_{j-2}=O(1/j²). The correction overline(tau_j)j_j(a)/j_j(b) is O(xi^(2j+1)).
4. Since (-i)^(j-2)=-(-i)^j and xi²-1 is negative, q_j=A(-i)^j beta^j/(2j-3)!!(1+O(1/j)), where beta=b²/a and A=xi/[2b²(1-xi²)]>0. Both the displayed sign and normalization agree with the independently reconstructed inverse.
5. Dividing 30jH_{j-2}*||S|| by this nonzero |q_j| leaves a fixed exponential times a polynomial divided by (2j-5)!!, which is supergeometric. Thus S_j/q_j=1+o(1/j), and S_{j+2}/S_j=O(1/j²). Subtracting yields exactly the asserted Y_j asymptotic through either parity.
6. Replacing beta^j/(2j-3)!! by (2j+1)(2j-1)j_j(beta)(1+O(1/j)) gives formula (2). The note correctly declines to infer noncancellation or a full quadratic growth lower bound from this individual coefficient asymptotic.

Critical errors: none. Gaps: none in the checked local implications.

### HIGHER_ORDER_ASYMPTOTIC_NOTE.md, formulas (3)–(5) (prompt lines 2518–2561)

1. At R, W_p=|Psi|² overline(K_R)+Psi²K_R and partial_r W_p=P_R+Psi²L_R. Multiplying by f_R=-(Psi K_R+overline(Psi)overline(K_R))/kappa_R gives the three terms of (4), including |Psi|² overline(K_R)L_R in the central sector.
2. The order-zero DtN decomposition uses the exact plane residual j_l'-h_l'j_l/h_l=-i/(R²h_l), hence G_R has coefficient -i(2l+1)i^l/(R²h_l). This agrees with the stated Wronskian sign.
3. Dividing only the central Psi factor and taking its imaginary part gives (5). The interpolation correction -kappa_R f_R Psi has real quotient and leaves this imaginary phase forcing unchanged. All factors have global smooth Cartesian forms, so the displayed load does not discard pole conditions.

Critical errors: none. Gaps: none in the checked local implications.

## Boundaries and reproduction

- No previous certificate, verifier verdict or model consensus is a proof premise.
- Fresh directed-ball PASS is finite computation evidence only; the report separately checks its infinite operator bridge.
- No claim about actual second-order noncancellation, nonlinear continuation or original inverse uniqueness is made.
- Root adjudicator owns the combined final verification verdict and external-source checks.

External source validation is delegated to the root; it is not silently treated as completed here.

Run the installed interpreter on the byte-bound `certify_complex_dipole.py` with `--output` set to a new path. `source_binding.json` records packet/source hashes and byte offsets. `replay_metadata.json` records the exact command, installed versions, times, exit status and fresh certificate hash. Full unedited subprocess streams are saved as `certificate.stdout.log` and `certificate.stderr.log`.
