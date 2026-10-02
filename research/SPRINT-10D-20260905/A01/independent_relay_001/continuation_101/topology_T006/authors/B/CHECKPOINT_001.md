# B first substantive checkpoint

2026-10-02, author B, C101 / c018_topology/T006. Requested Astra/ultra; backend UNKNOWN; fork NONE. RH_MODE=RETHLAS_ONLY. No descendants, verifier, Goal, Git or floating scattering actions.

The actual state is the explicit auxiliary seed at t=0,z=0, with A=B_a, B=B_b, b=a+2pi, and U=exp(i chi)(phi_0+zeta phi_3 P_3). The exact a,b and source/outgoing decomposition are those displayed in C100 GLOBAL_RETURN_OR_OBSTRUCTION section 1 and C095 infinite_inverse, seed-data/seed proof. This is not an original-plane state or an assumed positive-t starter. Write the actual inner normal as A_n=gamma exp(i chi)(1+zeta P_3), and the outer normal as B_n=exp(i chi)(alpha+beta zeta P_3). Neither vanishes on the real spheres; no division is used below.

For a real normalized zonal harmonic Y_N, take the actual boundary density psi_N=i B_n Y_N. Its outer adjoint component Re(conj(B_n)psi_N) is identically zero. The physical pairing is b^2 Re integral_S2 conj(psi_N) F. The remaining inner coefficient with respect to unit-sphere measure is

    d_N = -b^2 Re[conj(A_n) Ebar psi_N],

where Ebar is the full diagonal multiplier conj(H_l(b)/H_l(a)). Thus d_N is supported between degrees N-6 and N+6, without truncating the operator. For N>=8, centering removes only degree 1 and changes none of this defect. The actual z column has degrees 1,2,4; lambda columns have zero mismatch at the seed; the actual Q controls have degrees 1,2. Every one of these full physical pairings with psi_N vanishes for N>=8. All m!=0 geometry modes are also retained: this zonal density pairs with them as zero by axial symmetry.

The incoming Green realization is explicit. If psi=sum psi_l Y_l, then in a<r<b,

    Z_psi(r,omega)=-b^2 sum_l conj(E_l) phi_l(r) psi_l Y_l(omega),

and outside b,

    Z_psi(r,omega)=-b^2 sum_l phi_l(b) conj(H_l(r))/conj(H_l(a)) psi_l Y_l(omega).

These formulas give zero inner trace, continuity at b, derivative jump -psi, and inner normal (b^2/a^2)Ebar psi. The Wronskian verifies the jump. For psi_N both sums are finite exact identities. This is an incoming physical boundary source, not a prescribed far-field polynomial.

The true forcing here is e=M(q0-p)=-Mp, where the complete plane coefficients are sqrt(4pi(2l+1)) i^l [j_l(b)-E_l j_l(a)] in Y_l. Its pairing with psi_N is therefore exactly a finite linear functional of these complete coefficients, rather than a fitted residual.

Strongest countertest in progress: a small inner defect by itself cannot obstruct this forcing. On the correct analytic dual, the expected defect scale is exp(-sigma N) Q^N N^(-1/4), whereas the numerator has factorially small plane coefficients. The ratio must be computed before any cost claim. No exact annihilator or divergent true-forcing ratio is asserted at this checkpoint.

The first nonautomatic calculation is the degree N+3 inner-defect coefficient, proportional to

    v(beta Re E_(N+3)-alpha Re E_N)
      -u(beta Im E_(N+3)+alpha Im E_N).

This term retains the nonconstant-phase coupling missing from the old common-phase high-mode calibration. A complete proof and exact analytic-dual normalization are being written.

An exact symbolic attempt through the Windows python alias exited 1 with empty output. It supplies no evidence. No installation or environment change follows. Generic theorem search returned unrelated results; DLMF fixed-argument large-order identities are being checked locally. The old certificate specification was read, but no actual finite certificate payload was inspected or relied upon.

Current result: no forcing has yet been proved attainable or unattainable beyond the old section. Owned pending requests: zero at this checkpoint. Author continues the concrete defect/forcing comparison, not an auxiliary replacement of CB/SC.
