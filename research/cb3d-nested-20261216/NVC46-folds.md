# NVC46-11. Infinite opening with folds, by the oriented real inverse sum

Retain the genuine assumptions of NVC46-9, including the compact companion and the same-side infinite ratio, and suppose that companion converges to a regular curved limiting profile value as in NVC46-8. The following alternative is necessary. For every sufficiently small fixed disk radius on the available physical log strip, the late translates of the true map $\phi$ have unbounded local holomorphic valence. In particular, uniform local univalence or bounded valence, even in the presence of real folds, excludes this return. The claim is about the opposite projection. The degree two of the active projection alone does not supply that bound.

We prove a slightly sharper statement. Let
\[
       m_p(r)=\max_{|z|\le r}|\phi(p+z)-\phi(p)|.
\]
If there are fixed $r>0$ and $C<\infty$ with $4r$ inside the uniform strip and $m_p(2r)\le C m_p(r)$ for all sufficiently negative real $p$, the configuration is impossible. A uniform valence bound $N$ on the disks of radius $4r$ implies this doubling. Indeed apply Jensen to $\phi(p+z)-\phi(p)-\zeta$ up to radius $3r$ with $|\zeta|=2m_p(r)$, so its at most $N$ zeros all lie outside $r$. Average in the phase of $\zeta$ to obtain an upper bound $N\log 3$ for the circular mean of $\log^+(|\phi(p+z)-\phi(p)|/(2m_p(r)))$. Subharmonicity and the Poisson bound through $2r$ give doubling.

## 1. Consequences of one fixed doubling constant

The family $[\phi(p+z)-\phi(p)]/m_p(r)$ is bounded holomorphic through each smaller disk than $2r$ and each of its normal limits has supremum one on the disk of radius $r$. In particular the family has uniformly finitely many critical points on $|z|\le r/2$, by compactness and the isolated-zero theorem for the derivatives. At zero one among a fixed finite number $1\le j\le N_0$ of derivatives has absolute value bounded below uniformly. Otherwise some limiting derivative list would vanish to all orders. Real Taylor expansion and equivalence of norms in the finite-dimensional polynomial space therefore give
\[
     \operatorname{osc}_{[p,p+b]}\phi
            \ge c\,m_p(r)b^{N_0}
                    \quad(0<b\le b_0) .                           \tag{1}
\]
Indeed scale the interval to $[0,1]$ and first retain the polynomial through degree $N_0$; its nonconstant coefficient norm is at least $c b^{N_0}$ and the remainder $O(b^{N_0+1})$ by Cauchy. Use small $b_0$.

When $|q-p|\le r/2$, $m_q(r)\le2C m_p(r)$ by containment and the triangle inequality. With $\ell_p=\phi(p)-p$ we have $\phi(p+\ell_p+1)>\phi(p)+1$ eventually, by $\phi(p)\to-\infty$ and positive displacement. Step along this interval in increments at most $r/2$. The sum of the absolute changes in $\phi$ is bounded by a geometric sum times $m_p(r)$. Thus
\[
                       m_p(r)\ge c e^{-C_1\ell_p}.                  \tag{2}
\]
Constants depend on the original strip and doubling. Both (1) and (2) allow arbitrarily many folds on the whole ray. Locally their number on unit intervals is uniformly bounded.

## 2. The oriented summation lemma

For real $t$ in a fixed bounded test interval and centers $r_n$ of NVC46-7 put
\[
 {\cal P}(t)=\{p:\phi(p)=r_n+t\}
\]
on the final half-line. For all sufficiently late $n$ these sets are finite by $\phi(p)\to-\infty$, continuity and local analyticity. All $p\in{\cal P}(t)$ tend uniformly to $-\infty$ and $\delta_p=e^{p-r_n-t}\to0$ uniformly. At regular values,
\[
               \sum_{p\in{\cal P}(t)}\operatorname{sign}\phi'(p)=1   \tag{3}
\]
by the oriented crossings from below at the negative end to above at the fixed cutoff.

Let $E_n(t,\delta)$ be uniformly bounded and uniformly $C^\kappa$, $0<\kappa<1$, on the test interval with $0\le\delta\le1/4$, vanishing at $\delta=0$. Then
\[
    {\cal R}_n(t)=
       \sum_{p\in{\cal P}(t)}
           \operatorname{sign}\phi'(p) E_n(t,\delta_p)              \tag{4}
\]
tends uniformly to zero and has a common positive Hölder exponent with uniform bound on smaller intervals. Values at critical levels use continuous extension. The uniform smallness follows by summing $C\delta_p^\kappa$ over unit intervals in $p$ with uniformly bounded root count. To see the Hölder estimate, compare two regular levels $t_1<t_2$ at distance $b\le1$. Cut the preimage of $[r_n+t_1,r_n+t_2]$ at critical points and into pieces of length at most $b_0$. The difference of (4) equals the sum over all pieces of the changes of
$E_n(\phi(p)-r_n,e^{p-\phi(p)})$ from left to right. This is the ordinary oriented fundamental sum: endpoints on the same level cancel at internal cuts and turning points. The number of pieces per unit interval remains uniformly bounded by taking a fixed mesh as additional cuts.

Write $\delta=e^{p-\phi(p)}$ at the start of a piece, comparable throughout it by the upper derivative bound. Its length is at most $C (b\delta^{-C_1})^{1/N_0}$ by (1)–(2) since the total oscillation is at most $b$. The change on each piece is therefore bounded both by $C\delta^\kappa$ and by $C (b\delta^{-C_1})^{\kappa/N_0}$ (enlarge constants). Geometric interpolation gives $C\delta^{\kappa/2} b^{\kappa_1}$ for some fixed $\kappa_1>0$. The resulting sum is uniformly bounded by $C b^{\kappa_1}$. This proves (4). The same applies to any fixed product of such functions.

## 3. The weighted graph and the small nonlinear variance

The true graph, absence of exponential decay and selection from NVC46-8 apply using NVC46-9. Use $p_0$ for the norm exponent of that selection, to avoid conflict with the early position $p$. It can be chosen arbitrarily large **after** the constants in §2. Write $f_n=P_1$, $v_n=P_2$ for the normalized translated inputs of NVC46-7. For either of the two inputs $P_j$, the real equation (6) there reads at every inverse
\[
     P_j(p-r_n)=T_{j,n}(t)+E_{j,n}(t,\delta_p),
                \qquad T_{j,n}=\mathcal S P_j+e_{j,n}(t).           \tag{5}
\]
Here $E_{j,n}$ has the properties of §2 with a fixed exponent, say $1/4$, for $p_0>128$, and $e_{j,n}$ tends to zero locally in $C^{1/4}$ (or any smaller fixed exponent). To verify, regard the kernel in (6) of that note as a function of independent $t,\delta$, including $\delta=0$. Remove its common principal part. The translation, parameter, tails and moving cutoff estimates of NVC46-10 §1 give joint Hölder bounds, now with no inverse substitution: the cutoff in physical scaled coordinates moves by $O(|\Delta t|+|\Delta\delta|)$. The actual bounded Abel error and the cosine correction have $1/2$-Hölder estimates in these independent endpoints by the same arcsine-density argument, using the true field on fixed physical integration variables. These errors are defined whether or not that pair is a joint zero. Include their value at zero in $e_{j,n}$ and subtract the entire regular remainder at zero in the definition of $E_{j,n}$. No missing determination at $x=0$ is needed; that value is a convergent integral. This yields (5) with the indicated estimates. The order-zero singular integral bound gives $L^{p_0/j}$ control of $T_{j,n}$ and the Hölder bounds on the local pole remainders.

Let $g_n$ be the oriented sum of $P_1(p-r_n)$ in (5), and similarly $k_n$ the sum for $P_2$. Both have local Hölder errors as in NVC46-10 after subtraction of their universal transforms. By (3) each differs by $o(1)$ uniformly from the corresponding individual value at **every** real preimage, since their correction terms have vanishing sup by §2. At critical values use continuity for the oriented sum and the bound in (5) for each individual lift. We verify that $k_n-g_n^2$ also tends to zero in a common positive Hölder exponent, so that the real square argument of NVC46-10 applies. This verification is needed because the sum is signed.

Write $h=h_n$ and
\[
 \Psi_n(z)=
 \frac{\psi(a_n^0+hz)-\psi(a_n^0)-\psi'(a_n^0)hz}
                   {\psi''(a_n^0)h^2/2}.
\]
At each inverse $P_2(p-r_n)=\Psi_n(P_1(p-r_n))+\mathcal E_n(t,\delta_p)$ with $\mathcal E_n$ bounded by $C e^{r_n}\delta_p h^{-2}$. As a function of the real scaled physical early coordinate this error is Lipschitz with constant $C e^{r_n}h^{-2}$ by the compact graph approximation with its log derivative. Consequently its oriented sum tends to zero in a positive Hölder order by (4).

For clarity set $T=T_{1,n}$, $b_p=E_{1,n}(t,\delta_p)$ and let $\bar b$ be the signed sum of $b_p$. Then $g_n=T+\bar b$. The signed mass and linear terms cancel exactly from
\[
        \sum_p \operatorname{sign}\phi'(p)\,\Psi_n(T+b_p)
                                       -\Psi_n(T+\bar b).
\]
The second-order Taylor residual
\[
  b^2\int_0^1(1-\lambda)\Psi_n''(T+\lambda b)\,d\lambda
\]
is uniformly Hölder as a function of $t,\delta$ for $b=E_{1,n}(t,\delta)$ and vanishes at $\delta=0$. Indeed $\Psi_n''$ is a bounded analytic function of $a_n^0+h(T+\lambda b)$, and $hT$ is uniformly Hölder by the original strip bounds and the Hilbert transform estimate applied to the unnormalized input. Its sup tends locally to zero: the uniform convergence of the unnormalized coordinate to its limit on fixed windows, exponential kernel tails and bounded strip derivative give this also under the localized pole transform. Thus the residual sum is uniformly small and Hölder by §2, and the single term with $\bar b$ has the same property. It follows that $k_n-\Psi_n(g_n)$ tends uniformly to zero with a uniform positive Hölder bound. The local $L^{p_0}$ estimates on $g_n$ and crude $O(1/h)$ Hölder bounds of a fixed positive order now imply $\Psi_n(g_n)-g_n^2=o(1)$ in a smaller Hölder order by interpolation exactly as in NVC46-10 §1. At the late side the same proof applies to $v_n-f_n^2$. All exponents before this interpolation depend only on the uniform doubling constants and the fixed real kernel estimates; thus $p_0$ can be taken sufficiently large for the projection argument.

## 4. Return to the physical ordering

For the two inputs $f_n,g_n$ the hypotheses of NVC46-10 §§2–3 hold. The exact limit $g=\mathcal S f$, $g^2=\mathcal S(f^2)$ is nonconstant with both real functions strictly monotone and the sign of $g-f$ equal to their forward sign. In the limiting equations the common errors disappear by (4)–(5). The positive primitive precludes escape of maximizing windows as there. In particular all true increments of the first scalar $a$ of length at least one have one fixed strict sign on a negative tail. Any actual earlier point $p\in{\cal P}(0)$ lies more than one unit before $r_n$ for sufficiently late centers. Its normalized value differs from $g_n(0)$ by $o(1)$ uniformly by (5) and §2, including at critical levels. The actual earlier-minus-later sign thus contradicts the limit sign as in NVC46-10 §4. This completes the proof.

The use of all signed inverse images in this argument follows the exact scalar and curvature equations at each real pair. It does not treat the signed measure as positive, does not change the scattering determination, and does not assert bounded valence merely from clearance.
