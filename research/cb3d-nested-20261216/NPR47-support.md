# NPR47-01. Two inverse branches with marked support determine the dominant physical differential

Use the finite expanding collar of N371, the true two-component normalization of N161 and NSC22-01 and the genuine limiting pivots of N347. Work on a common projection path as in N361. Let two distinct actual inverse joint edges have a common vertex $c$ and opposite physical arguments $a_1,a_2$. Suppose that without the common vertex each $a_i$ can be joined on its own side to two *distinct* projected ordinary marks by finite joint walks. One may for instance use its entire component under steps with both prices positive, provided that component omits $c$. Use any finite supports for those walks. Then, almost surely, on a regular buffered terminal state neighborhood,
\[
        dc=\sum_{j\in J} b_j\,da_j,\qquad
        dG=\sum_{j\in J} B_j\,da_j .                               \tag{1}
\]
Here $G$ is the actual two-entry remote anchor of the common vertex, and $J$ contains the physical lows of the two supports including $a_1,a_2$, **not** $c$. The coefficients are bounded analytic state evaluations. A nonzero coefficient in the first equation can be retained with a fixed lower bound on the chosen neighborhood. Neither ordinary marks at the neighbors themselves nor physical through-analyticity of the other edges are required. Coincidences between the two supports are permitted.

## Proof

Keep actual ordinary charts with separated adjacent and opposite arguments as in N371. The two inverse edges have distinct limiting opposite arguments a.s. by difference polarity, and the supports may be treated simultaneously with the original identifications of repeated variables. Take a walk between the distinct marks on either support and attach the other slots by their connecting edges. N347 on the walk and substitution in the differentiated joint equations give the input variations at every support vertex as bounded analytic coefficients of its low differentials alone. On these finite choices all the ordinary and velocity pivots can be tested by the same countable terminal projection rule as in N371. In particular none of the coefficients just obtained has involved the common vertex as a driver.

Normalize the field $Z_i(c,a_i)$ on the edge to have coefficient one on the single $G(c)$, including the actual incidence signs in all the other terms. At an ordinary germ denote its partial in the common argument by
\[
                    (Z_i)_c=G'(c)+E_i .
\]
Here $E_i$ is a regular analytic state evaluation: differentiate the held-argument memory formula NSC22-01 (1). In the first differential of the equation $Z_i=0$ the opposite input increment is already controlled on its support. Consequently
\[
                   dG+E_i\,dc=\sum_{j\in J} C_{ij}\,da_j.            \tag{2}
\]
If $E_1-E_2$ is nonzero as a column germ, subtract and divide in one nonzero component, using the terminal pivot property, to obtain (1).

Suppose $E_1-E_2\equiv0$, writing $E=E_i$. Differentiate the *difference* once more. Exactly as in NDT44-01 (3), prior to eliminating the common input differential the result has the form
\[
  0=d(E_1-E_2)=L\,dc+I\,dG,\quad
  I=J_c(a_1)-J_c(a_2),\qquad \partial_z J_c(z)=V(c-z),
                \quad V(u)=\tfrac14(k^2+u^{-2}).                   \tag{3}
\]
Indeed all the opposite-slot terms in this derivative evaluate the two mixed partials $(Z_i)_{ca_i}=V(c-a_i)Z_i=0$ at the actual zeros. Terms from $G'$ canceled before differentiation. The coefficient of $dG$ comes from the primitive on the two test legs starting with the same common anchor; its difference is $I$. Remaining common memory increments and ordinary evaluation derivatives enter $L$ regularly. Thus no limit of $G'(c)$ was assumed.

If $I\not\equiv0$, substituting (2) yields a coefficient $L-IE$ on $dc$. This column is nonzero as a germ. Otherwise (3) would force $dG+E\,dc=0$ identically, so the whole vector $(Z_i)_c$ vanishes identically on a noncharacteristic joint zero germ, impossible by analytic Cauchy uniqueness for the actual field (NSC22-01). Divide by a nonzero component, again using the pivot rule. Finally if $I=0$ identically, the explicit primitive $J_c(z)=k^2 z/4+1/(4(c-z))$ gives
\[
                 (c-a_1)(c-a_2)=-1/k^2
\]
since the opposite germs differ. Differentiation solves for $dc$ in the two opposite differentials unless $2c-a_1-a_2$ vanishes identically. In that case $2dc=da_1+da_2$ already. This exhausts (3). Equation (2) supplies the second part of (1). Since $c$ is not a constant germ, not all the coefficients in the first part of (1) vanish identically. This proves the assertion.

The genuine two-entry ordinary comparison of N347 is essential for the two supported sides. An arbitrary mixed incident construction need not give those controls by the proof of N347. The local differential identities by themselves do not imply a bound on all angular dilation ratios.
