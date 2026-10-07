# Independent root calculation of the first inverse-degree coefficients

This is an analytic coefficient cross-check, not a reflected-sector theorem or an actual-N nonrange proof. It was derived by the root after reading the full first-Born formula and independently agrees with the endpoint author's later calculation. The complete all-tail first-Born theorem is submitted separately as M44; this note is not substituted for a full fresh proof.

Put A_a=a²/4 and A_b=b²/4. The normalized large-degree real Bessel series give

    j_l(R)=R^l/(2l+1)!! [1−A_R/l+O(l^−2)],
    y_l(R)=−(2l−1)!!/R^(l+1) [1+A_R/l+O(l^−2)].

In any fixed integer shift of l, the first inverse-degree coefficient is unchanged. The standing ratio therefore has

    nu_l=xi^(l+1)[1+(A_b−A_a)/l+O(l^−2)],
    e_l^0=−(1−xi²)xi^(l−1)
                         [1+(A_b−A_a)/l+O(l^−2)].

In Delta_l, the nu_l j_l(a) term relative to j_l(b) is a polynomial times xi^(2l); it is smaller than every inverse power. In the exact standing formula s_l^0=−(Delta_(l−2)+Delta_l)/(2e_l^0), the unshifted j_l(b) term is relative O(l^−2). Hence the normalized coefficient of s_l^0 is A_a−2A_b. Similarly v_l=−Delta_l/y_l(a) has coefficient −A_a−A_b.

The complete first-Born formula shows its leading term is −2d_(l−2)v_(l−2)s_(l−2)^0/e_l^0. The other terms are relative O(l^−2) or exponentially smaller. Its normalized coefficient is therefore

    (−A_a−A_b)+(A_a−2A_b)−(A_b−A_a)
        = A_a−4A_b.

Multiplication by nu_l gives the outer radiation coefficient −3A_b. Addition of I_(l+2), of relative order l^−6, does not affect it, and the extra v_l f_l^0 in the outer radiation is relative O(l^−7). Multiplication of the standing coefficient by nu_l instead gives −A_b.

There is also an exact algebraic cancellation in the author's prospective leading outer contrast. With the author's notation C=xi/[2b²(1−xi²)], A_b^{carrier}=Cxi and gamma_b=xi³·2bC/(1−xi²), one has

    4 A_b^{carrier}/gamma_b
      =1/(A_b^{carrier} b³)
      =2(1−xi²)/(bxi²).

Here A_b^{carrier} is deliberately distinguished from the radial A_b=b²/4. Equality follows by direct substitution, without numerical root estimates. It checks a coefficient cancellation only after the corresponding sector asymptotics are established; it does not supply those asymptotics.

The next proposed nonzero contrast depends on the subleading cubic-root order, complete angular reconstruction and completed-product transfer. Those steps are active research, not accepted premises in this note. In particular an arbitrary O(1/l) coefficient remainder cannot establish the reflected estimate, as the exact shifted-kernel countertest proves.
