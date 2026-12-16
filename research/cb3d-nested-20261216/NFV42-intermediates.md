# NFV42-4. At most ten through intermediates between two fixed projected germs

Use the common through chart and actual hypotheses of NBC41-06. The graph is unmarked here. Retain two distinct projected coordinates $x,y$ and any finite family of paths of length two from $x$ to $y$. Write $z$ for an intermediate coordinate. All are nonconstant, off each incident diagonal, with distinct projected intermediates. On the actual edges exclude $x+z$ or $y+z$ identically constant, as for a germ continuing to the complete analytic outer wall. No bounded trace limit and no free control is needed.

**Then there are at most ten distinct intermediate coordinates.** Equivalently, these hypotheses exclude a complete $K_{2,11}$. If $x',y'$ are not in constant ratio, the proof also supplies a degree-ten polynomial over the endpoint differential field augmented by the first and third transfer differences, vanishing on every such intermediate. The estimate applies equally when the endpoint germs on a larger through system are fixed first and the paths are taken from that system. The proof uses only the complete transfer through order three. The first matrix alone admits arbitrarily many intermediate coordinates.

## 1. Two differences between fixed endpoints

Use the functions $H,V,G,M,N,\kappa$ from NFV42-2 and put
\[
 a=x',\quad b=y',\quad c=z',\quad d=y-x,\quad
 u=x-z,\quad w=y-z=u+d .
\]
Write $p_i$ for the first potentials with $p_i-p_j=(a_i+a_j)H(x_i-x_j)$. Shift them all by the same function to set $p_y=0$ and $p_x=P$. The summand of NFV42-2 (1) is an antisymmetric edge quantity with zero cycle sums, so the sum along any path $x,z,y$ is one common function $Q_0$. In particular
\[
 \begin{split}
 P&=(a+c)H(u)-(b+c)H(w),\qquad p_z=-(b+c)H(w),\\
 Q_0&=G(u)(a c'-c a')-G(w)(b c'-c b')+\tfrac12(Pp_z'-p_zP')\\
 &\quad +(a+c)^3M(u)-(b+c)^3M(w)
                 +c\{a(a+c)N(u)-b(b+c)N(w)\}.                   \tag{1}
 \end{split}
\]
These are identities of meromorphic germs. For a single path take the potentials and the common sum on that path. For a larger family all comparisons use the same endpoint choices, so no normalization of one intermediate can change the values in (1).

Regard $u$ for the moment as an independent algebraic indeterminate. Put
\[
 \Delta=H(u)-H(w)=\frac{d(1+\kappa uw)}{4uw},\qquad
 C=\frac{P-aH(u)+bH(w)}{\Delta},
 \qquad
 C_1=\frac{P'-a'H(u)+b'H(w)+(a^2-C^2)V(u)-(b^2-C^2)V(w)}{\Delta}.
\]
They equal $c,c'$ for any actual intermediate with $\Delta\ne0$ as a germ. In the right side of the second line of (1) and all the terms following it replace
\[
      c=C,\quad c'=C_1,\quad p_z=-(b+C)H(w),\quad
              p_z'=-(b'+C_1)H(w)+(b^2-C^2)V(w).
\]
Call the resulting rational expression $\Psi(u)$. Throughout the calculation a prime on $C$ along the prescribed velocity is equivalently the derivation $\partial_s+(a-C)\partial_u$ on the rational field. In particular it gives $C_1$. The actual labels with $\Delta\ne0$ satisfy $\Psi(u)=Q_0$.

## 2. Degree and a first nonconstancy test

We claim
\[
             \mathcal P(u)=uw(1+\kappa uw)^3\{\Psi(u)-Q_0\}             \tag{2}
\]
is polynomial of degree at most ten, with degree-ten coefficient
\[
                                \frac{\kappa^5}{32}(ab'-ba').         \tag{3}
\]

The only possible finite poles before clearing are at $u=0,w=0$ or the roots of $1+\kappa uw$. At simple roots $C$ has at most a simple pole and $C_1$ at most a triple one. At a double root $C$ has order at most two and $C_1$ at most five by the derivation formula, so the clearing factor still suffices.

At $u=0$ write
\[
 q=4(P+(b-a)H(d)),\qquad R=4(qH(d)-(b-a)V(d)).
\]
Then $C=-a+qu+Ru^2+O(u^3)$ and
\[
 C_1=-a'+2aq+(q'+4aR-q^2)u+O(u^2).
\]
The only possible double pole in (1) comes from the $G(u)$ and $N(u)$ terms. They cancel, with coefficients $9a^2 q/16$ and $-9a^2 q/16$. The remaining simple residue is
\[
              \frac9{32}\{a q'-q a'+2a^2R+a q^2\}.                  \tag{4}
\]
All other terms are regular there. Exchange the endpoints for the same bound at $w=0$, shifting the potentials by a common function if necessary. This shift changes the path sum by an endpoint term independent of the intermediate: in the bracket term use the telescoping differences of $p_i,p_i'$.

For the degree at infinity, set $l=(a-b)/d,\ m=4P/(\kappa d)-b$. We have
\[
 C=l u+m+O(u^{-1}),\qquad C_1=L u+R_0+O(u^{-1}),
 \quad L=l'-l^2,\quad R_0=l(a-m)+m',
\]
and $p_z\sim \kappa l u^2/4$ in the sense of the coefficient at degree two. The coefficient of degree two in $p_z'$ is $\kappa(l'-2l^2)/4$. There are no terms above the cubic in $\Psi$, the fourth-order ones canceling by subtraction. The cubic coefficient after multiplying by $32/\kappa^2$ is
\[
 (a-b)l'-l(a'-b')-2(a-b)l^2+dl^3=0.
\]
At degree two, in the same normalization the two $G$ terms, the pressure bracket, and the combined $M,N$ terms give respectively
\[
  (a-b)R_0-m(a'-b')-2d(bL-lb'),\qquad
       4\{P(l'-2l^2)-lP'\}/\kappa,\qquad d l^2(m-a).
\]
Their sum is $d(lb'-bL)=ab'-ba'$, proving (3).

An actual resonant intermediate with $\Delta=0$ as a germ is counted by (2) as well. At a simple such root the numerator of $C$ also vanishes, by the first line of (1), so $C$ is regular there over the germ field. The derivation used for $C_1$ is then regular there too. Hence (2) vanishes. At a double root one has $d^2=4/\kappa$, so $a=b$ and $P=0$ by the first line of (1); $C=-a$ is regular and gives the same conclusion. No equation is divided by the zero value of $\Delta$ on a true resonant branch.

## 3. Constant velocity ratio

It remains to exclude the case $\Psi$ is identically constant in $u$ when $ab'-ba'=0$. Here $a/b$ is a nonzero constant. We can use any local clock, since NFV42-2 can be derived in that clock from the original operators. We only need to find one clock yielding a nonzero polynomial for this case.

First suppose $a\ne b$ as germs. Use $d$ as the clock. Then $b-a=1$ and $a,b$ are constants. Work over the algebraic extension adjoining $s$ with $s^2=d^2-4/\kappa$. At the two roots of $\Delta$, indexed by the signs of $s=u+w$, one has
\[
        uw=-1/\kappa,\quad h=H(u)=H(w)=-\kappa s/4,\quad
        P_*=P-(a-b)h.
\]
If $P_*\ne0$ the pole of $C$ is simple with leading coefficient $c_*=P_* /(V(w)-V(u))$ in $u$ minus the root. Thus the leading triple-pole coefficient of $C_1$ is $c_*^2$ by the derivation formula. After division by $c_*^2$, the triple-pole coefficient of $\Psi$ is
\[
       aV(u)-bV(w)-P_*\,\frac{J(u)-J(w)}{V(w)-V(u)},
 \qquad J(v)=(\kappa^2v-2\kappa/v-1/(3v^3))/16 .
\]
Indeed the bracket contributes $-Ph/2$, the $M$ difference uses $M=-J-HV/2$, and the $N$ terms have order at most two. Since
\[
      J(u)-J(w)=\kappa^3 d^3/48,\qquad V(w)-V(u)=-\kappa^2 ds/4,
\]
absence of this pole requires
\[
            P+\tfrac74(a-b)\kappa s+
                       \tfrac32(a+b)\kappa s^2/d=0.                 \tag{5}
\]
At each of the two roots either $P_*=0$ or (5) holds. The same choice cannot work for both signs because $a-b\ne0$. If $P_*=0$ at one sign and (5) holds at the other, substitution forces $(a+b)/(a-b)=4d/(3s)$ for the first sign. This is impossible as an identity in the nonconstant clock $d$ since $s^2=d^2-4/\kappa$. Thus $\Psi$ is nonconstant.

Now suppose $a=b$. Then $d$ is a fixed nonzero constant and we use $x$ as clock, so $a=b=1$. If $P=0$ as a germ the first equation in (1) forces $c=-1$ or $\Delta=0$ identically for each actual intermediate. The former is excluded by the nonconstant-height assumption. The latter gives at most two possible $u$ directly. We can therefore assume $P\ne0$.

If $d^2=4/\kappa$, the pole of $C$ at the double root has order two. In (1) the difference $(1+C)^3(M(u)-M(w))$ has a sixth-order pole because $H(u)=H(w)=0$ and $J(u)-J(w)\ne0$ there. All other terms have smaller order. Otherwise (5) at the simple roots gives
\[
                         P=-3(\kappa d^2-4)/d.
\]
Thus $P$ is constant. Equation (4) gives $P=-2H(d)$ and hence $\kappa d^2=25/7$. Even here $\Psi$ is nonconstant. For completeness rescale every coordinate by $1/d$ and the clock by $1/d$, so $d=1,\ \kappa=25/7,\ P=9/7$ in the formulas. This change only multiplies the rational expression by a constant scale: $H,V,M,N$ have degrees $-1,-2,-3,-3$ under joint length and inverse-frequency rescaling, respectively. Evaluate (1) with $C=P/\Delta-1$, $C_1=P(V(u)-V(w))(1-C)/\Delta^2$. At $u=1$ one obtains $C=5/19,\ C_1=1176/6859,\ \Psi=26475/17689$. At $u=2$ one obtains $C=59/157,\ C_1=123480/3869893,\ \Psi=1481400/1207801$. The values differ. The rescaling is only an algebraic evaluation of the identity; it changes no stipulated physical geometry.

This proves the bound by counting distinct roots over the meromorphic germ field. A different chart at every zero of the polynomial on the *same projected intermediate* is not counted as a new root.

## 4. Why this uses more than the first constraint

For endpoint germs $x=s,y=d_0+2s$ and, for example, a generic fixed $P$, the first line of (1) alone allows solving $z'=C(s,x-z)$ through arbitrarily many distinct generic initial $z$ values. The rational right-hand side is regular away from a finite exceptional set and gives moving, separated local coordinates. Initial values can avoid zero or constant-height velocities at the base, since $C$ takes the distinct limiting values $-1,-2$ at $u=0,-d_0$ with $d_0\ne0$, and is nonconstant. These stars glued at both endpoints satisfy all first-order cycle constraints with $p_z=-(b+C)H(w)$, yet any eleven such intermediates contradict (1). This is a coordinate-only countertest to using differentiated first identities alone, not a physical construction.

No high-girth graph contains a large complete two-row block. This bound on the number of intermediates therefore does not by itself give the required bound on all edges. It also does not imply a uniform bound on the number of through maps with endpoints varying on the fiber.
