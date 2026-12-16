# N347. Two ordinary marks anywhere on a finite joint path determine the input variations from the physical low velocities

Use the genuine one-sheet case with a nondegenerate full omitted continuum $L$ inside the signed material, $D=\mathbb C\setminus L$. Take an arbitrary finite actual path with low physical arguments $a=x_0,\ldots,x_m=c$ and one ordinary mark at each end, with respective opposite positions $A,B$. The intervening vertices need not carry marks, and the joint links need not be through or unramified at their terminal points. Assume $a\ne c$ as analytic germs. All the arguments and marks have nonconstant projections. Use the common-future finite-clock regular charts of NSC22-01, N161, with distinct adjacent low endpoints and the two true independent physical entries. For the assertion at a terminal state assume the usual pivot property there (in particular it holds a.s. on the ordinary terminal paths with finite states).

Then all anchor input variations, memory increments and **both mark velocities** are given on the simultaneous germ by bounded analytic linear combinations of $dx_0,\dots,dx_m$ on some state neighborhood of the terminal state. The coefficients may be different on different charts. The result concerns the velocities on the genuine solution. It does not assert a flat system on arbitrary independent paths. In particular it is not necessary to start by assuming independence of the ordinary pressure directions at the two ends.

## 1. Actual differential equation and a jet test

Write the end ordinary equations as $W(a,A)=0$, $\widetilde W(c,B)=0$. In a variable test argument $t$ they use the actual weighted fields, with the common anchor coefficient normalized to one at each end. On their determinations $W_{at}=V(a-t)W$ with
\[
                     V(s)=h^2+1/(4s^2),\qquad h=k/2 .
\]
All evaluations below are off the diagonal. Put $p=W_t(a,A)$, $q=\widetilde W_t(c,B)$, and $p_2,q_2$ for the ordinary second partials there. The two determinants $\det(p,p_2),\det(q,q_2)$ are nonzero as germs by N161: $dp=p_2\,dA$ and the corresponding formula at the other end, and a fixed projective pressure direction would give zero Cauchy data for a nontrivial combination on an ordinary arc. Use the true pair for this assertion.

The ordinary equation at the first mark solves its input, and each successive joint equation solves the next input by a nonzero incidence factor. The memory increments are now analytic coefficients times their respective low velocities, by NSC22-01 (1). Differentiation of the ordinary and joint equations and cancellation of the free input derivatives gives
\[
              p\,dA-\theta q\,dB=\sum_{i=0}^m C_i\,dx_i,\qquad
                                \theta\ne0 .                        \tag{1}
\]
The sign and constant normalization are fixed by the incidence products. The $C_i$ consist of ordinary analytic state evaluations including the kernel terms, exactly as in the summation in N262, without imposing $x_i=f_i(a)$. If the two pressure columns are independent as germs, (1) suffices.

Otherwise put $p=\theta\mu q$ with $\mu\ne0$ given by a pressure ratio. Differentiate and take determinant with $q$. Then
\[
         dB=\omega\,dA,\qquad
         \omega=\frac{\det(p_2,q)}{\theta\mu\det(q_2,q)} .
\]
If $\omega\not\equiv\mu$, use (1). It remains to analyze $dB=\mu\,dA$ exactly.

Choose coordinate 1 with $q_1\ne0$ as a germ, on an ordinary open chart with all these pivots nonzero. Define $s(t)$ by scalar inversion
\[
       W_1(a,t)=\theta \widetilde W_1(c,s(t)),\qquad s(A)=B .
\]
Take
\[
                   R(t)=W_2(a,t)-\theta\widetilde W_2(c,s(t)).
\]
Then $R(A)=R'(A)=0$ and $s'(A)=\mu$. The coefficients $R^{(j)}(A)$, $j\ge1$, are analytic expressions of finitely many ordinary test derivatives, obtained by implicit differentiation. These higher derivatives of $W,\widetilde W$ in the test variable use the memories and regular fields, without the free additive input. Their differentials are analytic coefficients of $da,dc,dA,dB$. In particular the part of $d(R^{(j)}(A))$ with low positions fixed and with $dB=\mu\,dA$ is exactly
\[
                               R^{(j+1)}(A)dA .                    \tag{2}
\]
To verify, keep the two profiles fixed and slide $A$ on the first and $B=s(A)$ on the second. This has exactly those velocities, and the same scalar inverse is used at the moving center. For $j\ge1$ a possible change of either additive input is irrelevant in the test derivatives and the formula for the scalar inverse jets at the center. That proves (2) without asserting the existence of an independent variation of the physical obstacle or of a second family of real incident data.

If the first nonzero residual derivative as a germ is order $j+1\ge2$, differentiate the vanishing $j$-th derivative. Formula (2) solves for $dA$ in terms of $da,dc$, as desired. All denominator choices are among countably many regular evaluations and derivatives on restart charts. The a.s. pivots of N161 apply to each nonzero germ. Once $dA,dB$ have been obtained, the input formulas give all the other claimed velocities.

## 2. Identical ordinary profiles force a rational coordinate identity

Suppose every residual derivative vanishes identically. Then on a product neighborhood, writing $a$ for the local parameter of the actual path, there is an equality
\[
        W(a,t)=\theta\widetilde W(c(a),s(a,t)) .                     \tag{3}
\]
Use a point where $\lambda=dc/da$ is nonzero and all ordinary derivatives are regular. The end-zero identities and $dB=\mu\,dA$ give
\[
                 W_a(a,A)=\theta\lambda \widetilde W_c(c,B).
\]
Differentiate (3) in $a$ with $t$ fixed. The vector
\[
             K(t)= W_a(a,t)-\theta\lambda \widetilde W_c(c,s(a,t))
\]
is tangent to $W(a,t)$ as a curve in $t$, and $K(A)=0$. At this fixed $a$ the mixed equation gives
\[
         K'(t)=\{V(a-t)-\lambda V(c-s)s_t\}W(a,t).
\]
Therefore $\det(W,K)$ is constant and zero. But $W,W_t$ are generically independent (already by $\det(p,p_2)\ne0$ at the center). Thus $K=0$, and
\[
 j_a(t)-j_a(A)=\lambda\{j_c(s)-j_c(B)\},
 \qquad j_b(t)=h^2(t-b)-\frac1{4(t-b)}.                              \tag{4}
\]
This derives the rational integral relation using the actual variation in $a$. No commutation of the state controls in §1 is required.

## 3. Continuation on the true profiles

At the fixed ordinary $a,c$, continue $t$ in $D$ avoiding the finite set of poles, critical points and inverse critical preimages in (4). The inverse $s$ continues along these paths and remains in $D$. Otherwise at the first meeting with $L$ it is locally invertible with finite value, different from the ordinary $c$. Then (3) continues the true second profile across that point. This contradicts the first inward definition in the interior of the material. In detail subtract the entire half-sum with the weight, undo the weight off the diagonal and transport the cosine trace from the ordinary anchor $c$ to a remote anchor by the mixed equation with paths compact in $D$ off the encountered point. This is the ordinary-anchor version of N323 §1. The first variable $t$ on this path remains in the ordinary domain. Changes of determination are accounted for by analytic continuation. No connectedness assertion for intersections of translated exteriors is needed.

At large $t$ equation (4) has two single-valued inverse types, one tending to $c$ and one of the form $s=t/\lambda+O(1)$ with a convergent Laurent expansion. The former is impossible by (3), since the unweighted field is regular at the ordinary diagonal by NRS-8, while one first plane grows on a positive real ray. For the latter use the two physical estimates on the double exterior
\[
 W_\pm(a,t)=\epsilon\sqrt{t-a}\,e^{\pm h(t+a)}
                            +O(e^{C\sqrt{|t|}}),
\]
and the corresponding estimates at $c,s$ with a common coefficient $\tilde\epsilon$. These are the fixed ordinary-anchor estimates in N323, using the same sign in both entries. On an open sector with $\Re t$ positive comparable to $|t|$, comparison of the first entries forces $\Re(t/\lambda)=\Re t$ to leading order in every direction of the sector, so $\lambda=1$. The ratio of the two leading plane terms in (3), including the factor $\theta$, is now holomorphic in $1/t$ at zero. It differs from one by an exponentially small amount on the positive ray, hence equals one identically. Continue on the same turn to a negative growing ray and use the other entry in the same way. Multiplication gives $t-a=\theta^2(\tilde\epsilon/\epsilon)^2(s-c)$. The leading coefficients give the constant factor one, hence $s=t+c-a$ identically.

By the continuation just proved this translation sends $D$ minus finitely many points into $D$. The excluded points do not affect the implication $L-(c-a)\subset L$: any point of the translated continuum in the open domain has other such points arbitrarily near it. Iteration and boundedness of the nonempty $L$ force $c=a$. This is impossible at ordinary points of the prescribed distinct germ. It excludes the infinite-jet alternative, finishing the proof.

The prescribed axial wave is used in (3)–(4) at infinity against sublinear logarithmic growth of the true scattered remainders. For a true forward active path the two end germs differ by strict increase of the Green height. A finite chain with unmarked internal vertices is permitted. Only a.e. limiting states with the required actual data are being treated; no uniform constants over all chains or all possible marks are claimed.
