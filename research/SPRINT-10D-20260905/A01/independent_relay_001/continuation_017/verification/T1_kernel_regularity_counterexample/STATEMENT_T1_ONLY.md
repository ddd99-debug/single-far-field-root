# T1 only: explicit physical counterexample to distributional kernel regularity

Fix any real k>0. For a bounded open sound-soft obstacle D in R3 with C-infinity boundary and connected exterior, define F_D g as the complete complex far field for the incident entire Helmholtz solution

    v_g(x)=<g(omega), exp(ik x dot omega)>.

The bracket is linear distributional pairing, without a conjugation. For a finite measure this is the ordinary integral. The far-field convention is

    u^s(r theta)=exp(ikr)F_D g(theta)/r+O(r^-2).

The physical scattered field satisfies (Delta+k^2)u^s=0 in R3\closure(D), the total field v_g+u^s vanishes on the ENTIRE boundary of D, and u^s satisfies the outgoing Sommerfeld radiation condition.

Set M=N=2048. For 0<=i<M and 0<=j<N define the exact directions and weights

    theta_i=(i+1/2)pi/M, phi_j=2pi(j+1/2)/N,
    omega_ij=(sin(theta_i)cos(phi_j),sin(theta_i)sin(phi_j),cos(theta_i)),
    w_ij=[cos(i pi/M)-cos((i+1)pi/M)]/(2N),
    g=sum_(i,j) w_ij delta_(omega_ij),
    V(y)=sum_(i,j) w_ij exp(i y dot omega_ij),  v_g(x)=V(kx).

Then g is a positive antipodally invariant finite atomic probability measure with all M N directions distinct. For each theta in S2 there are unique radii r_1(theta),r_2(theta) satisfying

    |r_1(theta)-pi|<1/4,  |r_2(theta)-2pi|<1/4,
    V(r_a(theta)theta)=0  (a=1,2).

The two radii are real-analytic functions on S2. The sets

    D_a={0} union {x!=0: k|x|<r_a(x/|x|)},  a=1,2,

are distinct bounded open star-shaped obstacles with real-analytic entire boundaries and connected exteriors; in fact closure(D1) is contained in D2. Their physical scattered fields for the SAME incidence v_g are both exactly zero. Their total fields vanish on their ENTIRE respective boundaries. Consequently

    F_D1 g = F_D2 g = 0,
    g not in L2(S2), and g not in C-infinity(S2).

Thus the assertion that every distributional kernel element of every physically realized difference F_D1-F_D2 is L2 or smooth is false. The same g belongs separately to the two distributional kernels ker(F_D1) and ker(F_D2). The grid, weights and zero-band definitions are exact finite formulas. No large numerical table, fitted boundary, approximate equality, floating-point residual, or unproved obstacle-realization hypothesis is an input.

Scope: this is T1 only, and the submitted complete PROOF.md addresses precisely this explicit construction. No assertion labeled T2 and no general boundary-system or time-reversal theorem is included in this statement. The example uses a standing superposition of many plane waves, NOT the prescribed single coefficient-one plane wave exp(ik x dot d). It is NOT a counterexample to the original fixed-single-plane-wave inverse obstacle problem, does not establish original uniqueness or its failure, and does not resolve exclusion of delta_d from a physical difference kernel. Nested connected star-shaped examples suffice to refute the universal stronger kernel-regularity bridge; they impose no restriction on the original admissible class. The original problem remains UNRESOLVED. This is a scoped bridge-failure check, not original-goal completion.
