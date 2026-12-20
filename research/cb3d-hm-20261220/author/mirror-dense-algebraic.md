# Algebraic perturbations at arbitrary real analytic exposed points

HM author variant of (D1)–(D24). All those conclusions hold if the localizing factor $E_T$ of (D3) is replaced by
$$
    E_T=V_T^\sigma(1+V_T^\eta+V_T^{2\eta}),\qquad
                        \sigma=6+1/16,\quad \eta=1/4,                \tag{D25}
$$
again using positive powers on real points. The deformation is now described by real algebraic functions on the wall neighborhood if the weight $B$ is polynomial, as in the stated options. It preserves the class of walls given locally by smooth real analytic algebraic branches. Indeed composing a local algebraic defining function with the analytic algebraic inverse deformation gives an algebraic defining function of the new wall, using the local branches throughout. For a local algebraic graph one can use its defining height minus the graph function. A nonzero analytic algebraic defining function with nonzero transverse derivative also gives an algebraic graph by setting it to zero in its minimal polynomial relation with nonzero constant term as a polynomial in that function. This does not assert that a single polynomial has precisely this wall as its entire real zero set.

The proof introduces no additional hypothesis on the order of any zero of the physical pressure. We specify the changes to the preceding proof, including the links to the algebraic comparison argument.

## 1. Endpoints and characteristic derivative

The real bounds and geometry in §§1–2 of mirror-dense-body.md use analyticity of (D3) near the whole wall and polynomial bounds for fixed derivatives there. These hold for (D25) since the arguments of the positive powers are bounded above and below by powers of $T$ on that real neighborhood. The same factor $\varepsilon_T=e^{-1/T^2}$ is kept. The tangential estimate (D7) uses the same factors with positive real parts there, now giving a polynomial bound instead of the exponential upper estimate. The contraction and the $C^\infty$ convergence are unchanged. In (D8)–(D9) the identity $V_T=(T-q)\Lambda_T$ with $\Lambda_T(s,T)=1$ is unchanged. Contraction and (D10) still hold since the new powers and their first derivatives are bounded by powers of $1/T$ on that path, including at $q=T$ since $\sigma>1$.

Near $q=T$ put $x=T-q$. Treat $x$ and $v=x^\eta,\ \lambda=x^\sigma$ first as independent, writing
$$
 E_T=\lambda\,\Lambda_T^\sigma(1+v\Lambda_T^\eta+v^2\Lambda_T^{2\eta})
$$
in (D6). Use the analytic implicit function theorem in $s$ with the nonzero derivative $1-i\,\partial_z F_T^0$ at the terminal graph. At $\lambda=0$ the solution is $m_0$. Therefore
$$
 \begin{aligned}
      M_*=m-m_0&=x^\sigma D_1+x^{2\sigma-1}D_2+O(x^{3\sigma-2}),\\
        D_1&=A(\phi)(1+x^\eta+x^{2\eta})+O(x),
 \end{aligned}                                                       \tag{D26}
$$
where $D_1,D_2$ are analytic in $x^\eta,\phi$ near the terminal point and $A$ is given by (D11). In fact the quadratic term begins at $x^{2\sigma}$, with the factor $x$ absorbed into $D_2$. To verify the coefficient, differentiate the implicit equation in $\lambda$ at zero, then put $x=0$ keeping $v$ independent and use (D9). Thus the leading amplitude has the same double zero. The expansion is uniform on a small complex angular disk for this fixed $T$.

The proof of (D12)–(D18) in mirror-dense-transfer.md uses (D7), (D10) and real smooth convergence, not any flatness at the endpoint. It thus applies intact. In particular we have the actual pressure continuation, the terminal analytic model with every nonzero complex combination nontrivial, and the terminal estimate $O_T(x)$ times the source for the terms beyond the first.

## 2. Pressure transfer with the varying terminal point

The comparison is multiplied by $\sqrt h$ and both pairs transformed by any fixed invertible complex matrix, as in mirror-algebraic-law.md. In that basis put
$$
          \mathsf P_{0,i}=x^{j_i}b_i(x,\phi),\qquad b_i^*=b_i(0,\phi)
                                        \not\equiv0 .
$$
Each $j_i$ is finite by the transfer proof. The recursion (A3) of mirror-algebraic-body.md holds near the present model graph. In shifted coordinates $s-m_0(q,\phi),q,\phi$ the transverse coefficient in the equation $4V_{sq}=\mathcal P V$ is $-4(m_0)_q-h^{-2}(m_0)_\phi^2\ne0$ by (D10), while the only $q$ derivative off this coefficient is the mixed transverse and $q$ derivative. Each step therefore loses at most one $x$ order. This applies both to the comparison field and to the primitive of the model derivative in (D18).

Consequently the normalized pressure expansion (A5) there becomes
$$
 \begin{aligned}
   x^{-j_i}\mathsf P_i
     &=b_i+M_* B_i+x^{\sigma+1} C_i+O(x^{\sigma+1+3\eta}),\\
      C_i&=\frac{L(A b_i^*)}{4}
                \sum_{\ell'=0}^2\frac{x^{\ell'\eta}}{\sigma+j_i+1+\ell'\eta},
 \qquad L=k^2+h_*^{-2}\left(\partial_\phi^2+\frac1{4R^2}\right),       \tag{D27}
 \end{aligned}
$$
with $h_*=1+(m_0(T,\phi)-T)/(2R)$ and $B_i=x^{-j_i}\bar H_{s,i}(m_0,q,\phi)$ meromorphic with at most a simple pole. To check the only estimate affected by the moving terminal point, the first integral of (D19) at $y=T-b$ is
$$
          y^{j_i+\sigma}\left(A b_i^*(1+y^\eta+y^{2\eta})+O(y)\right)
$$
by the model coefficient orders and (D26). The integrated source has size $O_T(x^{j_i+\sigma+1})$ on the entire rectangle in $s$, after angular differentiation at fixed $s$. The further $O_T(x)$ factor in the backward iteration estimate suffices since $3\eta<1$. After the substitution $s=m(q,\phi)$ the change in operator coefficients to those of $L$ is also $O_T(x)$ as in (D20). Integrating the powers of $y$ gives (D27). Analytic Taylor terms of the shifted model after its linear term are $O_T(x^{j_i+2\sigma-2})$ by the same recursion (A3).


## 3. Exact use of the two leading comparison data

Apply §§2–3 of mirror-algebraic-law.md to (D26)–(D27). To make the dependency explicit, the proof of (A6) through (A11) is algebra on the expansions with the order loss (A3). It uses $\sigma=6+1/16$, $\eta=1/4$ and disjointness of the classes $\mathbb Z,\sigma+\eta\mathbb Z,2\sigma+\eta\mathbb Z$. These are unchanged. The only variable rescaling there is to use $\rho=x^\eta$ instead of $(2T x)^\eta$ in the algebraic polynomial factors. If $d_r$ is the minimum componentwise order of the $r$th comparison coefficient minus $j_i$, the case $d_0<d_1+\sigma$ uses the comparison value as the leading vector via (A9). The case $d_0>d_1+\sigma$ uses its derivative via (A11). Both give (A12) on an open subarc with $A\ne0$, hence on the whole angular neighborhood by analytic identity. In (A12) use exactly $L$ of (D27). If $j_1\ne j_2$, the two unequal coefficient ratios force $L(A b_1^*)=0$, impossible by the double zero of $A$ and the analytic nonsingular leading coefficient of $L$. For $j_1=j_2$ one first gets $[b^*,L(A b^*)]=0$. Multiplying by $A h_*^2$ gives the derivative of $A^2[b^*,b^*_\phi]$. The zero of $A$ again forces $b^*$ onto one fixed complex line. The constant basis change giving unequal finite orders is valid by the nontrivial model property. This proves the same contradiction.

Thus (D1), (D23) and (D24) hold with (D25), including the allowed support choices, $J$ and jet preservation in the specified alternatives. The proof only requires an analytic neighborhood of the given point before the perturbation. If the original wall has no algebraic description, the new factor can still be chosen as (D25) but the resulting wall need not be algebraic.

