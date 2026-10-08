# Complete phase comparison, a nonconfocal diagnostic, and paid source tails

Independent AUTHOR derivation on the unchanged J034/v1. This supplements EARLY_EQUATIONS_001; no current peer work has been read. The old prolate source proof was read in full; its verdict is not a premise. All farfield norms below are in the project normalization.

## 1. The modal phase formula is convergent, not a formal cancellation

Write c=2, a1=5/4, a2=3, p_j=a_j^2-1. Use the full angular operator A=-Delta_S2+c^2 t^2, with azimuthal eigenfunctions Phi_nm. Its eigenvalues satisfy n(n+1)<=lambda_nm<=n(n+1)+c^2, n>=|m|, by the min-max principle within each azimuthal sector. The axial functions are Phi_n=S_n/sqrt(2pi). Their parity is (-1)^n; scalar Sturm ordering or continuous bounded even-potential deformation from the Legendre operator establishes that parity without a three-dimensional simplicity assumption.

Let P_n^reg(1)=1 be the radial regular solution, distinguished from the plane coefficient I_n. Put tau_a=arcosh(a) and K_n(a)=sqrt(lambda_n+c^2 a^2). The regular integral equation gives

    |P_n^reg(a)|<=exp(K_n(a) tau_a),
    |(P_n^reg)'(a)|<=K_n(a) exp(K_n(a)tau_a)/sqrt(a^2-1).

Here P_n^reg satisfies P_tautau+coth(tau)P_tau=(lambda_n-c^2 cosh^2(tau))P; absolute Volterra iteration gives the first inequality and its differentiated integral equation gives the second.

An explicit superalgebraic bound improves the fixed-X statement in the old source proof. For n>2ca, choose X_n=n/(2c)>a and ell_n=floor(sqrt(3)n/2). On [1,X_n],

    lambda_n-c^2 xi^2 >= 3n^2/4+n >= ell_n(ell_n+1).

Positive Volterra comparison therefore gives P_n^reg(X_n)>=P_ell_n^Legendre(X_n)>0. The positive Laplace integral for P_ell on X>1 gives P_ell(X)>=X^ell/3 (integrate 0<=theta<=pi/3). Since the actual plane projection I_n(X)=integral exp(icXt)S_n(t)dt obeys |I_n(X)|<=sqrt(2),

    |I_n(1)| <= 3sqrt(2)(2c/n)^ell_n.

Consequently, for every n>2ca,

    |I_n(a)| <= e_n(a),
    |I_n'(a)| <= [K_n(a)/sqrt(p_a)] e_n(a),
    e_n(a)=3sqrt(2)exp(K_n(a)tau_a)(2c/n)^ell_n.

This bound contains no unquantified asymptotic constant and uses the original plane, not a fictitious L2 incident delta density. All smaller degrees are retained exactly. e_n decays like exp[-(sqrt(3)/2)n log n+O_a(n)]. The cutoff n>2ca is only the threshold for a bound; no degree is removed.

Define the following exact full-spectrum quantities at each fixed wall:

    D_a=sup_nm |H_nm'(a)/H_nm(a)|/(1+lambda_nm)^(1/2),
    T_a=sup_nm |4pi c/H_nm(a)|/(1+lambda_nm)^(1/4).

These are explicit norms of the diagonal coordinate DtN and farfield maps; the complete physical DtN additionally multiplies by h_a^-1. Finiteness follows from the fixed smooth-body forward and trace estimates reconstructed in T025/PROOF_A section1, plus the positive smooth metric pullback. These constants are not matching inverses. Their numerical size has not been evaluated. They can be bounded using exact radial functions and a certified tail; a finite sample would not compute either supremum.

For the axial radial normal coefficient Q_n=sqrt(2pi)[I_n'-H_n'I_n/H_n],

    |Q_n| <= sqrt(2pi)[K_n(a)/sqrt(p_a)+D_a sqrt(1+lambda_n)]e_n(a).

For the individual farfield coefficient,

    |F^y_(a),n| <= sqrt(2pi) T_a (1+lambda_n)^(1/4)e_n(a).

These bounds and elliptic polynomial eigenfunction bounds pay every fixed Sobolev norm of the actual normal/source and the full residual. They justify all phase-sum, first-derivative and multiplication-series operations in this report. In particular, the separately polynomially large incoming/outgoing plane terms are never summed separately after a spurious cancellation.

## 2. Joint level-speed diagnostic

The exact formula from 001 is

    E'=32pi^2 c^2/k^2 sum_n |beta_n|^2 sin(2Delta_n)
                     [v2 omega_n(a2)-v1 omega_n(a1)].

Thus the actual complete derivatives for (v1,v2)=(1,0) and (0,1) are respectively the negative inner and positive outer weighted phase sums. They are not determined by omega_n>0. The tail bounds above, applied also to I_n' and Q_n, control the full differentiated farfield tail; no sign for the finite head is inferred from the high-degree confocal energy obstruction.

There is a precise phase-versus-norm distinction: |R_n| depends on sin(Delta_n), while the derivative pairs sin(2Delta_n) with the two unequal omega_n. A small per-mode discrepancy does not itself give favorable joint response, and a norm upper bound for either response does not determine their target correlation. No assertion that the actual two sums vanish, or are unfavorable, is made.

## 3. A real nonconfocal weighted direction on exactly the same pair

As a diagnostic independent of A's eventual choice, take W(t)=(1-t^2)^2 and eta_j=v_j h_aj(t)W(t). These are smooth real normal speeds on the complete physical walls (physical speed eta_j/k); they vanish at the poles but no division by q is involved. They are not an infinitesimal change of the two spheroid semiaxes. Indeed an arbitrary semiaxis variation satisfies

    eta/h_a=(sqrt(p_a)/c)
       [a delta_b(1-t^2)+sqrt(p_a)delta_z t^2]/(a^2-t^2),

whereas (a^2-t^2)W has degree six with nonzero leading coefficient. This direction therefore genuinely leaves the old spheroidal family at first order unless v_j=0.

Define the REAL complete multiplication matrix

    C^W_nl = integral_S2 W Phi_n Phi_l dOmega.

It has both indices unbounded; it is not banded in the spheroidal eigenbasis. Parity kills n+l odd, but leaves every allowed even coupling. The actual first derivative is

    R_y',n=8pi i c^2 [v1/p1 sum_l C^W_nl beta_l/(H_n(a1)H_l(a1))
                    -v2/p2 sum_l C^W_nl beta_l/(H_n(a2)H_l(a2))].

Pair this with R_y,n=-4pi c beta_n(Z_n(a1)-Z_n(a2)). This is an explicit source-dependent DOUBLE phase comparison, not an unspecified forward inverse. It retains cross-degree phase products and both actual walls. The proved source tails and the bounded multiplication operator W justify the sums in strong Sobolev spaces.

The first remaining nonautomatic quantity for this diagnostic is the sign and useful magnitude of

    a_W=-k^-2 Re sum_n R_y',n conj(R_y,n),

relative to the finite B and s_geom in report003. No exact sign enclosure has been established. Merely replacing W by a smoothed residual gradient would be the already-known gradient construction, not a new prolate mechanism.

## 4. Actual compact-source tail, including the optional sharper focal support

The whole-wall representation gives an immediately usable physical source estimate. With Q_j=sum Q_jn Phi_n,

    ||q_j^y||_L2(ds_y)^2 <= p_j sum_n |Q_jn|^2,
    M_y=sum_j ||q_j^y||_L1(ds_y)
        <=sum_j sqrt(Area_j p_j) (sum_n |Q_jn|^2)^(1/2),
    Area_j=2pi c^2 p_j[1+a_j^2/sqrt(p_j) asin(1/a_j)].

The inequality uses w_j/h_j^2=p_j^(3/2)/sqrt(a_j^2-t^2)<=p_j. Both physical walls lie in |y|<=6. The complete spherical coefficient vector of g=conj(R_x) consequently obeys, for every ell>=0,

    ||g_ell||_ell2m <= (4pi M_y/k)e^6
          sqrt((2ell+1)/(4pi)) 6^ell/(2ell+1)!!.

This is the actual source class; g is not chosen independently. It follows directly from the regular spherical Bessel series and the addition identity, as reconstructed in the read T033 source chain.

The FULL old T025 proof additionally gives each actual scattered field as the potential of a density h_a supported on the SAME focal segment [-c,c], with

    h_a(ct)=sum_n d_n(a)S_n(t),
    d_n(a)=B_n I_n(a)/H_n(a),
    B_n/H_n(a)=(p_a/2)[P_n^reg(a)H_n'(a)/H_n(a)-(P_n^reg)'(a)].

Its logarithmic endpoint proof was read, so this use does not assume a source representation from an old label. The explicit bound in section1 yields

    |d_n(a)| <= (p_a/2)[D_a sqrt(1+lambda_n)+K_n(a)/sqrt(p_a)]
                    exp(K_n(a)tau_a)e_n(a)

above the same exact threshold, with the finite head exact. Put Delta d=d(a1)-d(a2),

    M_focus=4pi ||h_a1-h_a2||_L1(-c,c)
            <=4pi c sqrt(2)(sum_n |Delta d_n|^2)^(1/2).

Then the preceding spherical source bound improves to

    ||g_ell|| <= (4pi M_focus/k)e^(c^2/6)
             sqrt((2ell+1)/(4pi)) c^ell/(2ell+1)!!,  c=2.

This is an alternative exact bound, not automatically a smaller numerical constant: M_focus may be large. The useful certified bound is the minimum of the TWO full expressions. Both sum every mode. Moving to a nonconfocal graph loses this special focal representation; the finite remainder in003 uses the full outgoing PDE instead and makes no continuing focal-support claim.

## 5. Stress tests and scope

For a common translation t0 of BOTH physical bodies the exact response acquires the unit factor exp(i(d-theta).t0) in normalized coordinates, so E is unchanged. Its actual paired normal direction is eta_j=t0.nu_j. This provides an exact nonzero joint control kernel that any claimed positive-definite all-control response must respect. It does not imply the quartic direction is null.

Nonzero azimuthal controls have zero first target pairing at this axial anchor but can contribute to second order; report001 gives their full return. A positive scalar W, a positive radial flux and positivity of a norm do not jointly determine the sign of a_W. No false conclusion about the actual pair is drawn from this failed sign shortcut.

Old confocal/coaxial uniqueness remains REUSE and excludes a terminal equal-data pair that remains within those classes. The quartic diagnostic has no proved favorable correction yet. CB and SC are unchanged.

Dependencies: fixed-domain forward facts and exact prolate equations/source realization from the FULL read T025 packet, explicitly reconstructed above; actual whole-wall source identity and Bessel tail from the FULL read T033 source-chain file; elementary spectral theorem, trace/Sobolev facts and ODE uniqueness. No peer/report verdict or external paper is a premise.

Reproduction: use the stated angular normalization, outgoing radial ODE and exact integral coefficients. For a proposed finite-head calculation, bound EVERY omitted term by e_n, the actual full DtN/farfield norm and the explicit absolutely convergent series; do not identify a sampled supremum with D_a or T_a. No numerical scattering computation was run here.
