# Extension of the finite wall-jet test to radial sign bounds

HM author supplement to ring-jet.md. Use any finite complex source measure in a fixed closed planar annulus $0<c_-\le c\le c_+<b$ at $x=0$. The full outgoing kernel and unit-coefficient plane are unchanged. For angular order $m$ let $d\mu_m(c)$ denote the projected complex measure at frequency $m$, with angular factor $e^{-im\psi}$ in the source integral. There is no restriction to $J$ symmetry.

Fix $N\ge2$. Suppose for every sufficiently large $|m|$ the real and imaginary parts of $\mu_m$ each have at most $N-1$ radial sign changes in the sense of radial-signs.md. Even an order-dependent common phase rotation before testing the two parts is allowed. Suppose the local zero wall at $b$ satisfies (W1)–(W2) of ring-jet.md for this $N$. Then the physical completion by a distinct legal mirror pair with the entire support strictly in the common material is impossible.

This includes, for example, densities of the form
$$
              d\sigma(c,\psi)=\sum_{j=0}^{N-1} c^j h_j(\psi)\,
                                      d\rho(c)\,d\psi
$$
with any nonnegative compact radial measure $\rho$ and integrable complex angular factors. Both projected polynomials have the sign bound. More generally the changes and their radii can vary arbitrarily with the order. The source need not have finite radial rank.

## Proof

Use the same variables as ring-jet.md and first take positive $m$. Put
$$
         d\nu_m(c)=d_m^*(c/b)^m\,d\mu_m(c),\qquad
                       d_m^*=4^{-m}\binom{2m}m .
$$
The extracted derivative entries of the real cosine kernel are the functionals on this measure with weights
$$
 A_{i,m}(c)=
     \partial_S^i\big[b^2(1+S)^2-c^2\big]^{-1/2}\big|_{S=0}
                         +O_i(1/m),\qquad 0\le i<N ,
$$
by (S4). Uniform convergence in $C^{N-1}$ holds on the fixed radial interval since the radii are separated, as seen by the complex-parameter estimate in rings.md §2. The same extraction on the imaginary sine kernel gives weights $B_{i,m}$ of $C^{N-1}$ norm at most $C_i^m/(2m)!$, by the entire sine series and the fixed lower bound $c_->0$. Both facts hold for any further fixed $i$ as well.

The $N$ real functions $A_{i,m}$ for $0\le i<N$ give uniform estimates
$$
       \|\eta\|_{(C^{N-1})^*}\le C\max_{i<N}
                               \left|\int A_{i,m}\,d\eta\right|     \tag{J1}
$$
for all real measures $\eta$ with at most $N-1$ changes, with **constant independent of $m$**. To check this, their limiting initial Wronskians are bounded away from zero by the power and monotone-node calculation in radial-signs.md §4. The finite $C^{N-1}$ convergence gives uniform upper derivative bounds and lower Wronskian bounds. Thus the proof of (V9)–(V10) there has uniform constants in this normalized setting. No lower bound on cut spacings is used.

The actual derivative entries $m^i a_{i,m}$ of ring-jet.md §2 are the integrals of $A_{i,m}+iB_{i,m}$ against $\nu_m$. Both real projections after the allowed rotation preserve the sign counts since the radial weight is positive. Apply (J1) to those projections. The sine terms can be absorbed for large $m$ because their operator bounds tend to zero. Thus
$$
          \|\nu_m\|_{(C^{N-1})^*}\le C m^{N-1}\|a_m\| .
$$
The complex measure norm here can be taken as the sum of its two real-part norms up to absolute constants. For each fixed $i\ge N$ the same uniformly bounded derivative weights now imply exactly (W4). The initial vectors are bounded because the unprojected measure has finite total variation and $c_+<b$.

The Taylor recurrence (W5)–(W6) holds unchanged. Although the higher moment rows are no longer fixed linear combinations of the first $N$ for all possible measures, this causes no difficulty in the shift proof. For the actual sequence, an error vector $e_m$ with $\|e_m\|\le C m^{-1}\|a_m\|$ can be written as $E_m a_m$ using the linear map
$$
         E_m=e_m a_m^*/\|a_m\|^2
$$
when the input is nonzero and the zero map otherwise. Here $a_m^*$ denotes its conjugate transpose. These matrices have norm at most $C/m$. Freeze them for this sequence and all weights in (W7). Necessity of the resulting finite-shift system and uniqueness of the bounded tail system are all that is used in (W8)–(W11). It follows that $\|a_m\|\le C D^m/m!$. Multiplication by the inverse radial weight costs at most another fixed exponential in $C^{N-1}$, giving
$$
                 \|\mu_m\|_{(C^{N-1})^*}\le C D_1^m/m! .
$$
Reflected azimuth gives the result for negative modes as well.

These bounds are sufficient at infinity. In the exterior radial complex neighborhood with the axial coordinate in a fixed bounded complex disk, the outgoing kernel after removing $e^{ikr}/r$ has uniformly bounded $C^{N-1}$ derivatives in the source radius. Indeed the usual large-radius root expansion is uniform on a complex neighborhood of the source radii for real source angles. Its projection against $e^{im\psi}$ retains the same uniform bound. Pairing with the estimated measures gives factorial bounds on the actual outgoing angular amplitudes, exactly the input used in rings.md §4. The conjugate amplitudes obey the same bounds. The compact-cut proof and the rotated incident family of R191 then forbid a complete physical realization.

This test assumes the finite angular jet condition of ring-jet.md. It does not impose a sign bound on arbitrary planar sources by any physical principle. Families with unbounded radial oscillation, as required for the fine one-window approximation in radial-cost.md, need not satisfy it.
