# Conditional composition: obstruction to every affine quadratic wall jet

AUTHOR INTERFACE DRAFT. At the start of this audit root reported M104 and M105 as submitted and running. No live verifier proof, response or result has been read. Neither candidate is treated as accepted. This package proves an implication between their scoped mathematical theorem conclusions, with their full proofs and dependencies still subject to their separate reviews.

Fix k>0 and d in S2. Choose one orthonormal transverse frame and use it consistently to define phi. Set xi=kx, r=|xi|, t=xi dot d/r, rho=sqrt(1-t^2), chi=rho exp(i phi). Let a<b be the first two positive zeros of spherical j1, A_r=j1'(r), h_l=j_l+i y_l, and U0=j1(r)chi. All radial derivatives in the following statement are with respect to dimensionless r. Let

    p=exp(irt),  I_epsilon=(1-epsilon)U0+epsilon p.

Assume the following two scoped theorems.

T104. The exact selected forced field F_* defined by the M104 actual bounded mode02 solution exists, has the stated factorial traces and real smooth first heights, and its literal scalar coefficient sequence s_l^* fails

    for every integer N>=0,
    sum_(l>=2)(1+l)^N |s_l^* h_l(a)|<infinity.          (Q*)

T105. The complete smooth outgoing homogeneous first-variation kernel at both seed spheres is exactly {i eta h1 chi : eta real}. The exact scalar second-source change under this addition is -2eta^2 y1(r)rho at r=a,b. Its proof includes the all-m finite and infinite operator lemmas; these are not extra hypotheses of the present composition. The outgoing derivative and smooth-trace statements in its specified pullback C2 setting also hold.

Then there is NO real smooth second-order wall jet with the following data:

* W and Z solve unit-wavenumber Helmholtz for r>a, are smooth up to r=a, and W-(p-U0) and Z are outgoing.
* H_a,H_b,K_a,K_b are real C-infinity functions on S2.
* At both r=a,b the two exact jet identities hold:

      W+H_r A_r chi=0,
      Z+2H_r W_r+H_r^2 (U0)_(rr)+K_r A_r chi=0.       (J)

Here Z is the SECOND derivative, so the convention is U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2), and wall r_epsilon=r+epsilon H_r+epsilon^2 K_r/2+o(epsilon^2). The impossibility includes every first derivative W satisfying these hypotheses, not just the selected forced 0,2 derivative.

Consequently there is no branch with the exact affine incidence above, initial total field U_(epsilon=0)=U0, and both initial zero spheres a,b, satisfying the M105 regularity: real wall graphs C2 in epsilon with values in C-infinity(S2), spatially C-infinity and parameter-C2 radial pullback of the inner exterior that is the identity outside a fixed large sphere, C2 pulled-back fields in C-infinity on compact sets up to the boundary, and outgoing scattered fields for each epsilon. The proof takes its Eulerian derivatives to obtain (J).

In physical coordinates the initial radii are a/k and b/k, and the radial heights are H_r/k and K_r/k. The illumination p is exactly the coefficient-one fixed plane wave at the endpoint epsilon=1; the local statement concerns the auxiliary incidence path through epsilon=0. It does not assert global fixed-plane far-field uniqueness, construct any equal-data obstacle pair, or cover other incidence paths, other seeds, QTAIL4, or unexamined weaker parameter regularity.
