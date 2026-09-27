# C088 ANALYSIS independent exact review of the leading resonant block

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware nonauthor review. The complete mathematical addendum, complete executable source, and full rational-endpoint JSON were read. The author source was not edited or executed in its own directory. No verifier, model service, descendant, installation, or original endpoint claim was used.

## Frozen inputs and exact selected claim

- `phase_082/tasks/R3/RESONANT_SCHUR_ADDENDUM.md`: SHA256 `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a`.
- `phase_082/tasks/R3/resonant_schur_exact.py`: SHA256 `eb3ed2cba31b7852bcc763258c94ab0061a4c32d6a1002f03436a77cd54b2daf`.
- `phase_082/tasks/R3/RESONANT_SCHUR_EXACT.json`: SHA256 `e1f5ef22e6ea4bcbd0280ed9134080e0f00a0444d9fa7e11618b32c0a8362b48`.

At the specified concentric auxiliary radial seed, with y-x=2pi and the exact algebraic condition on xy, the complete real shell eigenspace comprises degrees 0 and 3 and has dimension eight. The complete real shape kernel and continuous modal range annihilator have the same dimension. For each fixed finite cutoff L>=6, along the actual R1 real correction h=epsilon h^L and incident family I0+epsilon(p_d-I0), the fixed reference resonant cokernel projection of the actual full shape derivative restricted to its reference kernel equals -epsilon B+o(epsilon). The symmetric real leading matrix B has exactly zero radial row and column and an invertible seven-dimensional degree-three block. Its rank is exactly seven.

No unsupported implication was found in this exact selected rank statement. This is an exact finite certificate together with a reconstructed physical derivative argument. The terminal CHECKPOINT does not mean the original inverse problem is solved. The addendum's final paragraph separately points to RADIAL_OPTICAL_COMPATIBILITY.md and asserts optical redundancy; that distinct claim is explicitly outside this assigned rank-seven audit and receives no acceptance by reference here.

## Physical mixed derivative and orientation

The author's convention is Delta=F_b-F_a. Both obstacle material normals are the increasing radial direction; no inner-shell outward normal is substituted for the normal of the inner ball. A common reference kernel shape field v_kappa has normalized field W=exp(ix)v_kappa with real traces -A kappa_j/r_j. Its imaginary part f is a real Dirichlet shell eigenfunction. Conversely, for f=c1 j_n+c2 y_n the outgoing function (c2+i c1)H_n has imaginary part f, real endpoint values, and gives real controls through that same boundary formula. The map is injective by the real independence of j_n,y_n. This accounts for the entire kernel, not a selected seven-dimensional subspace.

Differentiating the exact moving radial-wall condition in epsilon and in a second real control parameter t produces the wall value

    -h_j partial_r v_kappa - kappa_j partial_r v_j^H - h_j kappa_j partial_r² U0.

Here v_j^H includes the actual incident derivative J=p_d-I0, while the mixed derivative has zero mixed incident term and is outgoing. There is no derivative of an unspecified normal vector because the coordinates are the exact additive radial graphs. The fixed-domain analytic inverse and higher regularity for the finite smooth directions justify this as the physical Eulerian mixed derivative; it is not an identification of a zero-trace material derivative with its Eulerian counterpart. The author's construction is consistent with the previously read complete Kirsch proof and with the explicit material/Eulerian bridge in the separately reviewed R1 V2 argument.

For a resonant degree, R_n=H_n(y)/H_n(x) is real and nonzero. At an endpoint where W is real, the spherical Wronskian gives

    Im W'(r_j)=W(r_j)/(k r_j² |H_n(kr_j)|²).

Consequently f_n'(b)/f_n'(a)=a²/(b²R_n), including its sign. Endpoint derivatives cannot vanish for a nonzero radial Dirichlet solution. For outgoing coefficients t_b,t_a and delta t=t_b-t_a, the functional a²f_m'(a) Im(exp(ix)H_m(x)delta t) therefore equals the outer wall term b²f_m'(b)Im(exp(ix)B_b) minus the inner wall term a²f_m'(a)Im(exp(ix)B_a). This confirms both the complete-wall formula and the sign convention.

In all modes entering a resonant output, exp(ix)v_j^H and its radial derivative are real. The angular product rule forces the participating incident/control degree to be at most m+n<=6; all unmatched degrees above L>=6 have exactly zero projection here. The term U0''=-2q_j/r_j also has real normalized phase. Hence the only imaginary mixed wall contribution is -h_j f_n'(r_j)Y_n. Substitution gives precisely -B, with

    B_mn=integral [b² h_b f_m'(b)f_n'(b)-a² h_a f_m'(a)f_n'(a)]Y_mY_n.

The unmatched high modes remain in the full residual and other derivative blocks. The finite projected calculation does not assert their vanishing.

## Exact radial cancellation

Take f0(r)=sin(k(r-a))/r. Then f0'(a)=k/a and f0'(b)=k/b. For a radial output, orthogonality selects only the resonant degree n of h. Because both j_n and y_n acquire the same real endpoint multiplier R_n, the actual R1 correction satisfies h_bn=(b/a)R_n h_an. Combining this with the derivative ratio makes

    kb h_bn f_n'(b)-ka h_an f_n'(a)=0

identically, without dividing by a possibly zero h coefficient. In degree zero the correction itself has zero endpoint coefficients, since its real radial combination is (1-A)sin(z-x)/z. The radial row vanishes exactly. The displayed form is symmetric, so the radial column vanishes as well. This is an analytic zero, not an interval that happens to include zero or a small singular value.

## Degree-three coefficients and complete resonance exhaustion

For degree three, R_3 may be computed from the imaginary parts of the exact polynomial P because its ratio is real. Since 6x²-15 is nonzero, this yields exactly the author's ratio and gamma=x²/(y²R_3²)>0. The physical derivative ratios factor the degree-three matrix by the positive constant a²f3'(a)²/(Ak). Its remaining angular multiplier has weights gamma E_l(y)-E_l(x).

The even control formulas were independently derived from the finite outgoing polynomial. At either endpoint exp(i(z-x))=1, and

    E_l(z)=-(2l+1)(-1)^l Im S_l(z).

For l=2,4,6 this gives exactly -15/z; -90/z+945/z³; and -273/z+16380/z³-135135/z⁵. No trigonometric approximation or arbitrary rescaling enters these weights.

Since H_l(z)=(-i)^(l+1)exp(iz)S_l(z)/z and y-x=2pi, the actual Dirichlet determinant is the computed polynomial determinant divided by the strictly positive xy. The sign is therefore unchanged. The exact rational bounds exclude degrees 1,2,4,5,6. Degrees 0 and 3 are exactly resonant by the phase relation and the displayed polynomial identity, not by interval testing near zero.

For every degree l>=7, the radial Dirichlet energy identity gives

    integral r²|f'|² + l(l+1) integral |f|²
      = k² integral r²|f|² <= y² integral |f|².

The certificate has y²<56 and l(l+1)>=56, so no nonzero radial solution is possible. Separation into complete spherical harmonics therefore excludes every unexamined higher mode. In each remaining degree the radial Dirichlet solution space has dimension one by the second-order ODE and its initial value condition. Thus the real shell dimension is exactly 1+7, not merely at least eight.

The modal cokernel claim is also correctly limited. Every finite angular output satisfying the eight resonant real constraints is realized by finite real controls, using the two-by-two nonresonant systems and rank-one resonant systems. Such finite sums are dense in the smooth angular subspace satisfying the same constraints. Thus the continuous range annihilator is exactly their eight-dimensional span. This does not imply closed range, a Fredholm map, or a bounded inverse for the full smoothing scattering derivative.

## Exact arithmetic audit

Every arithmetic operation used for a sign decision is over integers or Fractions. The only floating-point conversions are the separately labeled display values in data serialization. No displayed decimal participates in an assertion, branch, or matrix calculation.

The interval constructor uses floor(lo*2^180) and ceil(hi*2^180), with the ceiling implemented as minus the floor of the negative numerator. This rounds outward also for negative endpoints. Addition, negation and the four endpoint products enclose their exact interval operations. Reciprocation first checks that zero is excluded and returns [1/hi,1/lo], correct on both positive and negative intervals. Repeated multiplication for integer powers may over-enclose dependent variables but cannot lose the exact value. In particular all inverse denominators used here are bounded away from zero.

For a positive rational q the square-root routine computes n=floor(sqrt(floor(q*2^360))) and returns [n/2^180,(n+1)/2^180]. Since floor(sqrt(floor z))=floor(sqrt z) for z>=0, these endpoints rigorously enclose sqrt(q); applying this monotonically to the interval endpoints is valid.

The arctangent series partial sum and the next alternating term enclose arctan(1/n). The 38- and 12-term choices are exact rational sums. Independently recomputing their unrounded bounds confirmed that the serialized pi interval encloses the full Machin interval. The angle branch was checked as well: tan(2 arctan(1/5))=5/12, tan(4 arctan(1/5))=120/119, and subtraction of arctan(1/239) gives tangent one. The angle is positive from its rational lower bound and is less than 4/5<pi/2, so it is pi/4. This proves the stated Machin identity rather than selecting an unsupported branch of tangent.

The source script was copied into reviewer-owned SCHUR_REPLAY and executed with the allowed installed interpreter. Its generated JSON is byte-for-byte equal to the author certificate, with the same SHA256 `e1f5ef22e6ea4bcbd0280ed9134080e0f00a0444d9fa7e11618b32c0a8362b48`. REPLAY.log preserves the actual run. The rank value in the JSON is a declared mathematical conclusion, not an automatically computed matrix rank; its support is the inspected analytic zero row and the four certified nonzero eigenvalue intervals.

The independent script `SCHUR_REPLAY/independent_algebra_audit.py` checks all 34 serialized rational interval endpoints, verifies their dyadic denominators and strict stated integer sign enclosures, derives the even control polynomials, and computes the Gaunt coefficients independently through the exact beta-moment recurrence for the weight (1-t²)^m. This avoids relying solely on a replay of the author's expanded-polynomial integration routine. Its actual successful output is preserved in INDEPENDENT_AUDIT.log.

The resulting normalized Gaunt rows are exactly (4/15,2/11,100/429), (1/5,1/33,-25/143), (0,-7/33,10/143), and (-1/3,1/11,-5/429). Axisymmetry makes different azimuthal orders orthogonal; the sine and cosine partners for nonzero order have the same normalized polar density. Their multiplicities are 1,2,2,2. The four exact eigenvalue intervals lie respectively in (165903,165904), (-129365,-129364), (55547,55548), and (-9135,-9134). Every one is separated from zero. The rank is therefore seven, and the physical -B block has the opposite signs.

## Dependencies, reproducibility and scope

The local primary source already read in full is Kirsch, *The domain derivative and two applications in inverse scattering theory* (1993), paper_id Kirsch1993DomainDerivative, theorem_id Theorem 2.1 and following remarks, DOI 10.1088/0266-5611/9/1/005, no arXiv id. For bounded connected C² sound-soft obstacles in dimensions two or three, fixed positive k, fixed plane incidence and real C² boundary deformation H, it identifies the far-field derivative with the outgoing Helmholtz field whose whole boundary trace is -(H dot nu) partial_nu U, with compact-exterior physical field differentiation. The present proof supplies its mixed differentiation and does not falsely attribute a second-derivative theorem to that source. The auxiliary radial incidence is obtained by linear Herglotz superposition. Native theorem lookup returned no carrying theorem; none was imported.

To reproduce, execute the reviewer copy of resonant_schur_exact.py and then independent_algebra_audit.py with the installed Python interpreter. All outputs remain in SCHUR_REPLAY. Check the exact source, script and JSON hashes above; decimal displays are optional. No numerical PDE solver or large-integer runtime limit change is involved.

The statement is for every fixed finite L>=6. Independence of the leading coefficient from L does not by itself make the o(epsilon) remainder uniform when L grows with epsilon. No all-mode inverse or actual updated residual correction is proved by this certificate. No assertion that the exact eight-dimensional block remains singular at nonzero epsilon follows either: the radial row could have higher-order behavior, subject to separately proved physical constraints.

The rank-seven selected statement has no unsupported line identified by this review. The first open route arrow is control of the complete projected nonlinear residual at the actual nonspherical updated geometries, including the infinite angular inversion cost and admissibility. The original arbitrary-smooth-obstacle plane-wave problem remains UNRESOLVED.
