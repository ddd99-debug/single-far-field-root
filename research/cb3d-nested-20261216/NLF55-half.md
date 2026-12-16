# NLF55-3. The physical half-order estimate after angular transfer

Use the finite expanding alternative, the physical normalization of N454 and NOP54-3, $0\in L$, $x=\psi(X)$ and $y=\psi(Y)$. The incident phase in these coordinates is $e^{\sigma ik(x+y)/2}$ with $\sigma=\pm1$. In the estimates below $W_\sigma(x,q)$ denotes the true unweighted cosine, $S_\sigma(x,q)$ the entire physical sine term. In particular changing the determinations of $W$ does not change the bounds. Use products with an even total number of cosine factors so they are unambiguous on the two punctured disks. This includes $W_\sigma^2$ and the products of the two signs. The sine can enter by itself.

## 1. One analytic factor for all high tests of order one half

The weight of NOP54-3 can be strengthened once, still with all the stated finite logarithmic moments, so that for every $\beta>0$ and a fixed compact-range lower radius $a>0$ in the disk chart,
\[
     \sup_{a\le |X|<1}|H(X)|^\beta
                |W_\sigma(\psi(X),q)|
                         \le C_{\beta,a}\exp(C_a\sqrt{|q|}),
                            \qquad |q|\ge R_a.                     \tag{1}
\]
Here $R_a$ may depend on the physical bound on $\psi(X)$ in that annulus. The same holds for fixed derivatives in $q$ and the entire sine, the latter without the weight. The actual unweighted cosine is used; the square-root factor in N454 costs only a polynomial on the separated tests.

For the proof, take the low chart radial legs $\psi(r\xi)$ up to the varying input radii near one. Their portions after the last crossing of modulus $1/16$ meet the requirements of N454. Such a crossing exists since $\psi$ has a pole at zero and the image close to the unit circle lies in the small physical disk containing $L$ as normalized there. The crossing radii lie in a fixed compact annulus, so all relevant lengths are bounded by
\[
                  L(\xi)=\int_{r_c}^1|\psi'(r\xi)|\,dr
\]
for a fixed $r_c>0$. This is in $L^2(d\ell)$ by Cauchy–Schwarz and bounded area of the annular image under the univalent map. By (6) of NOP54-3 the short logs on those legs are bounded by $C+C\sup_r P_{r\xi}g$ with $g$ in every finite $L^p$; on fixed compact portions increase $C$. This radial supremum belongs to every finite $L^p$. Indeed dyadic decomposition of the Poisson kernel bounds it by a constant times the maximal centered arc average. For completeness, the arcs of average above $t$ admit a disjoint subcollection whose fixed enlargements cover the set of centers up to arbitrarily small error, by taking a finite subcover of compact subsets and greedily retaining disjoint arcs of greatest remaining length. For any $p>1$ Jensen on these arcs bounds the measure of the set by $C_p\|g\|_p^p/t^p$. Taking $p$ larger than the desired moment gives the assertion.

N454 therefore gives simultaneously for all the high arguments on the outer collar
\[
       \log(2+|W_\sigma(\psi(r\xi),q)|)
          \le C\sqrt{|q|}+w(\xi),
       \qquad
       w=C+C\sup_r P_{r\xi}g+C\log(2+L(\xi)).
\]
The same log estimate with a constant $w$ holds on the fixed inner circle of the collar by the compact high test bound of N287. For each high $q$ the log on the left is subharmonic in $X$, since the ambiguity is only a sign. Use the Poisson integral of $w$ on increasing outer circles and the inner constant as a majorant on the annulus. Let the outer radii tend to one to give $C\sqrt{|q|}+C+P_X w$. The addition of $w^2$ and its reflection to the density in the exponent of $H$ gives (1), since $P_Xw\le\sqrt{P_X(w^2)}$. At the other $X$ in the given annulus the compact estimate applies. A fixed high Cauchy circle proves the derivative statement. The sine estimate follows from the compact source formula, whose squared range is affine in $q$ at bounded $x$.

## 2. True high profile tests

Fix the circles of NLF55-2. For complex $s$ of large modulus consider the test
\[
 K_s(X,Y)=H(X)^\beta
        F\big(\psi(X),\,s\psi(Y)+q_0\big),\qquad \beta>0,           \tag{2}
\]
with $q_0$ bounded and $F$ any fixed polynomial in the cosine and sine products just specified, their fixed $q$ derivatives and the two spatial arguments. Then
\[
          |\mathcal T_*(A K_s)|
                \le C\|A\|_{H^2}\exp(C\sqrt{|s|}).                \tag{3}
\]
For an additional $X^{-j}$, $j\ge0$, multiply the bound by $\exp(Cj)$. There is no frequency restriction for a positive analytic input $A$. The weight $H^\beta$ in (2) is held fixed throughout the separate limit (4) of NLF55-2.

Indeed $1/\psi$ is holomorphic up to zero with a zero there, because $0\in L$. On the closed subdisk of radius $r_2$ it is bounded. Thus $s\psi(Y)+q_0$ stays in the high exterior disk on its punctured interior for large $|s|$, including a small buffer. For the whole punctured $X$ disk holomorphy of the even cosine products follows from NRS-8 with the ordinary diagonal included. In (1) of NLF55-2 we only need $a\le|X|<1$ and $Y$ on two fixed circles where $|s\psi(Y)+q_0|\le C(1+|s|)$. Hence (1) above, distributing the fixed positive exponent among the factors, gives the claimed bound there. On actual high pairs the log of the remaining growth for fixed $s$ is bounded by $C_s(1+|\psi(Y_i(X))|)$ and absorbed by the extra $H^\epsilon$ of NLF55-2 by NOP54-3 (7) and its outer construction. On compact $Y$ sets the same bound yields locally uniform angular completion, for instance by taking the bounded holomorphic input tests on a countable dense family, passing to their a.e. angular limits and using compact normality. This proves all the hypotheses for (3).

For comparison take a single plane $F(x,q)=e^{\sigma ik(x+q)/2}$. Its estimate in (3) becomes
\[
        C_\delta\|A\|_2\exp\left(
           \max_{z\in L}\Re(\sigma iks z/2)+\delta|s|\right)
\]
if the circles were initially chosen sufficiently close to one, as in NLF55-2. This is an upper bound, not a nonvanishing indicator. Plane times nonplane products enjoy the additional factor $\exp(C\sqrt{|s|})$ by the same proof. At $s=1,\ q_0=0$, the two genuine squared cosine entries at a true survivor equal the corresponding squared sums of the plane and the sine with their actual signs. For a probe at large $s$ we have **not** moved the retained zero or changed the incidence. Nothing gives a whole ray of such equalities. Knowing the angular measurement at one displacement does not contradict the half-order bound for the other displacements. In particular the estimate does not by itself supply the full proof.

The analytic order separation uses the actual pure plane and compact scatter, as in N454. Replacing the nonplane probe by an arbitrary extra incident belt is not licensed by the proof of (1).
