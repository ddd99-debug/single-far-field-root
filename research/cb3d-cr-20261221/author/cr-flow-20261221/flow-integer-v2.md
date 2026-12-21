# Prescribing the entire reentrant Taylor series from the true exterior pressure

## RI1. Scope

This continues [flow-hierarchy.md](flow-hierarchy.md) (RH) on the same actual intersection exterior and smooth physical graph. Use (RH.1)–(RH.2), including $B_4=-\sqrt2/(192b^3)$ for definiteness. Write
$$
          \mathcal S=\{(2j+1)2/3:j\ge0\},
                  \qquad\mathcal S\cap\mathbb N=\{2,6,10,\ldots\}.
$$
Use the free coefficients $a_\mu$ of $\widetilde Y$ for **all** $\mu\in\mathcal S$, with the same log-polynomial normalization as in RH1. In particular $a_2=G/2$ in (RP.2). The prescribed sequence $a_\mu^*$ consists of arbitrary smooth complex functions for integer $\mu\in\mathcal S$ and zeros for noninteger $\mu$. No growth bound as $\mu\to\infty$ is assumed.

**Theorem.** With the fixed low margins of RH, a finite initial smallness condition on $\|a_\mu-a_\mu^*\|_2$ through a sufficiently large finite list permits a real smooth buried graph change realizing
$$
                            a_\mu=a_\mu^*\quad(\mu\in\mathcal S) .  \tag{RI.1}
$$
The same conclusion holds under initial exact agreement through that list. The graph change is flat at the entire rim, supported in an arbitrarily prescribed fixed collar, and has summable ordinary $C^k$ costs at every fixed order. Its total size through any prescribed finite order can be made as small as desired by choosing the list and smallness thresholds accordingly. As in RH7 the entrance thresholds require only finite bounds, now also on the finite initial target list. The methods do not give an initial threshold uniform under collapse of charts or inverse bounds.

In particular suppose the true exterior field $Z$ of the fixed envelope for the specified unit plane has its complete smooth edge expansion with **no logs**. Use its Taylor series as in RI6 for the target. Subject to the finite entrance condition this gives an actual intersection field $Y$ agreeing to **every order around the complete circle** with this prescribed exterior. Its Dirichlet trace on $\Sigma$ is flat at the circle. Its conormal agrees to every order there with the actual exterior pressure, with both phases and their correct normalization. This control imposes no angular cutoff on any final coefficient. It still leaves a possible nonzero flat discrepancy on the open face, and does not solve CB. We give the connection of the entrance condition to the true pressure loss and the precise remaining test in RI6.

The two low tests $p=-2,-6$ require a coupled correction. At $p=-2$ a radial source resonance adds a fourth-order angular operator. At $p=-6$ the shift-four logarithm is zero by (RH.3). We compute its shift-eight symbol and use two real interval tests to separate the two rows and remove their finite angular defects.

## RI2. The shift-eight logarithm at $p=-6$

Use the notation of RH2, first with the physical length changed to $\sqrt2 b$ and the angular variable $\theta=\sigma/b$. Thus use dimensionless polar variables $R=\widehat r/(\sqrt2 b)$ and $\phi=\widehat\phi$ **only in this calculation**, with transverse components $(R\sin\phi,-R\cos\phi)$. Put
$$
                  D=b^2,\qquad x=\partial_\theta^2+1/4,\qquad
                  g=\sin\phi-\cos\phi .
$$
In these units the potential after conjugation is $2(D+x/(1+R g)^2)$. The first side angle has expansion
$$
               \delta(R)=-R^2/2-R^3/48-D R^4/30+O(R^5) .
$$
Use the negative branch normalized so its leading normal derivative coefficient is one. In its regular part through shift seven write the field as
$$
                  R^{-6}\sum_{k=0}^7 R^k P_k(\phi)\psi ,
              \qquad P_0=\sin(6\phi)/6,\qquad P_1=0 .
$$
Any angular operators act on $\psi$. There is no log through these orders by (RH.3). At $k=4$ first omit the free harmonic of frequency two. A different choice can be kept separately as an added degree $-2$ branch. We will see why that choice disappears.

To find the terms of differential order at least five in the first log coefficient it suffices to keep the constant side coefficients through order four above and to use $x$ as an indeterminate. Indeed the step of adding a longitudinal operator costs at least two powers of $R$, and all side coefficients of shifts less than five are constants. A term involving a side coefficient of shift at least five can use at most one additional second order operator through shift eight, whether acting before or after that coefficient. All such terms have differential order at most two. The same power count shows that the remaining terms of orders exceeding four come from $x^3$ or $x^4$, with no independent fifth derivative. Work in the actual unflattened variables here, so the higher angular dependence of the graph occurs through side traces. The normal derivative for the first logarithm uses only the leading flat normal derivative, since no lower term has a logarithm.

Here is the finite calculation. For $k=2,\ldots,6,8$ use
$$
 \begin{split}
    F_k &= -2(D+x)P_{k-2}
            -2x\sum_{j=1}^{k-2} (-1)^j(j+1) g^j P_{k-2-j},\\
    T_k &=-[R^k]\sum_{l<k} R^l P_l(\delta(R)).
 \end{split}                                                       \tag{RI.2}
$$
The term with $l=7$ is unnecessary at $k=8$ since the angle starts at two. Through $k=6$ solve
$$
           (\partial_\phi^2+(k-6)^2)P_k=F_k,\qquad
                                     P_k(0)=P_k(\alpha)=T_k .
$$
For reproducibility, on a mode of frequency $n$ first divide its coefficient in $F_k$ by $(k-6)^2-n^2$. None of the modes needed here has zero denominator. Call this particular sum $V_k$. Add
$$
   (T_k-V_k(0))
        \{\cos(l\phi)+\tan(l\alpha/2)\sin(l\phi)\},\qquad l=|k-6|
$$
when $l\ne2$. This includes the constant correction at $l=0$. At $l=2$ the trace is already correct and we use $P_4=V_4$. These rules preserve reflection symmetry. Denote $\sin(n\phi),\cos(n\phi)$ by $s_n,c_n$. The entries needed for the two highest orders are
$$
\begin{array}{c|l}
 (k,j)&[x^j]P_k\\ \hline
 (2,0)&c_4/2+D s_6/60\\
 (2,1)&s_6/60\\
 (3,1)&(c_3+s_3)/80+(-c_5+s_5)/48+(c_7+s_7)/120\\
 (4,1)&c_4/24+(1/32+D/480)s_6+c_8/120\\
 (4,2)&s_6/960\\
 (5,2)&(-c_1+s_1)/960+(c_3+s_3)/320+(-c_5+s_5)/320+(c_7+s_7)/960\\
 (6,2)&1/640+s_2/80+(67/8640+D/5760)s_6+c_8/640\\
 (6,3)&s_6/17280 .
\end{array}
$$
For example $T_4$ at order $x$ comes from the order-two angle times $[x]P_2'(0)$ and equals $1/20$. This equals $[x]V_4(0)$ from the table. At the next two steps the homogeneous correction at frequency one and the constant correction at frequency zero are included. Substitution into (RI.2) gives
$$
 \begin{split}
   [x^4]F_8&=-s_6/8640,\qquad [x^4]T_8=0,\\
   [x^3]F_8&=1/960-s_2/24+c_4/320
                   -(83/2160+D/2160)s_6-c_8/96,\\
   [x^3]T_8&=1/5760 .
 \end{split}                                                       \tag{RI.3}
$$
In the last line only the leading side angle times $[x^3]P_6'(0)$ enters. These tables can be checked by ordinary trigonometric multiplication, using $g=\sin\phi-\cos\phi$ in (RI.2).

Let the log term at degree two be $R^2\log R\,A\sin(2\phi)$. Removing it from the equation leaves angular source $F_8-4A\sin(2\phi)$ and side values $T_8$. Integration against $\sin(2\phi)$ gives
$$
                     2\alpha A=\int_0^\alpha F_8\sin(2\phi)\,d\phi
                                                    -4T_8 .        \tag{RI.4}
$$
The integral against $1,c_4,c_8$ is $1,-1/3,-1/15$, respectively. Thus their combined contribution in (RI.3) is $1/1440=4[x^3]T_8$. The $s_6$ term is orthogonal. Consequently $[x^4]A=0$ and $[x^3]A=-1/96$. For the normalized normal derivative the factor is $2A$. Returning to the original units, $x=b^2\partial_\sigma^2+1/4$ and relative degree eight costs $(\sqrt2 b)^{-8}$. The coefficient of relative degree eight and log order one, in the normalized normal derivative of the $p=-6$ branch, is therefore
$$
                \mathcal C\psi
                =-\frac{1}{768 b^2}\partial_\sigma^6\psi
                                +\sum_{j=0}^4 c_j\partial_\sigma^j\psi ,
                         \qquad c_j\ \text{real smooth}.           \tag{RI.5}
$$
This form uses the stated convention of omitting the unflattened free $-2$ term. In this convention the normalized ordinary coefficient of relative degree four is a real differential operator of order at most four, by the same recurrence and taking the physical normal. Normal projection and angle evaluation use only the fixed low graph jets there. In RI3 we remove all dependence on the convention for the free $-2$ term.

## RI3. Separating the order-six row from order two

Fix a finite list $\mathcal S_m=\mathcal S\cap(0,m]$ with $m>50$. Use the unchanged tube of RH3 at $R=s^{2/3}/4$, restoring here all the chart notation of RH. The scaled vector is now
$$
                     \mathbf e_s=(s^\mu(a_\mu-a_\mu^*))_{\mu\in\mathcal S_m}.
$$
The near-state condition $\|\mathbf e_s\|_2\le s^L$ with $L\ge50$ implies exactly the previous smallness for every noninteger mode in the list, sufficient for (RH.8). Integral coefficients in (RH.8) are actual ones. They are controlled in the needed low norms, and need not equal their targets during a motion.

Use (RH.5) also for the integer frequencies. The proof is unchanged when all lower free modes are included. In the deleted-tube Green identity the constant terms at a row $\mu$ come from lower free frequencies differing by positive multiples of four, possibly now integer frequencies. The triangular subtractions for the normalized test use precisely those lower rows. Changing from the wedge to the unflattened convention in RI2 at a negative starting degree changes the freely added lower branches. For row six the only lower singular branch that can enter is degree $-2$. The tests can have a regular remainder as before. The negative branches with $p=-\mu\le-6$ integral give (RH.6) too, including $\beta_{-6}=0$. There is a separate radial resonance at $p=-2$ that must be kept. At shift two the trace correction there is a constant harmonic with zero normal derivative. At shift four the terms of the right side proportional to $\sin(p\widehat\phi)$ before radial inversion include
$$
     \left(\frac{\mathcal L^2}{4(p+1)}-\frac{3K}{2b^2}\right)\psi,
           \qquad K=1/(4b^2)+\partial_\sigma^2,\quad\mathcal L=1+K .
$$
These are exactly the contribution from the radial shift-two term and the radial part of the quadratic potential. At $p=-2$, $p+4=-p$, so the particular solution for this sine uses $\widehat r^2\log\widehat r$ divided by four, and has zero angular side values. The remaining cosine inversions and the side correction give exactly the trace $\Delta_{-2}$ and its normalized log term $\beta_{-2}$ by RH2. Thus the full shift-four logarithmic multiplier at $p=-2$ in the normalized normal derivative is
$$
       P=\beta_{-2}\mathrm{Id}-\mathcal L^2/16-3K/(8b^2),
             \qquad\beta_{-2}=2(2)\Delta_{-2}/(-2\alpha).          \tag{RI.6a}
$$
This is self-transpose. We will not divide by it. The older RI3 incorrectly used just the trace contribution here, and is withdrawn. The new proof solves both low rows together by real variations.

Use the union of radial powers and log orders in RH4 on the full list, with these selected entries. For every $\lambda$ other than two and six retain (RH.10). For $\lambda=2$ take
$$
                   (-2,0),\qquad (0,0),\qquad (2,1)
$$
and for $\lambda=6$ take $(-6,0),(-4,0)$. The selected pairs are distinct. Denote the three dual profiles for row two by $H_A,H_B,H_C$ in the displayed order, with the scaling and logarithm conventions of RH4. For real functions $w=(u,v,h)$ set
$$
        \mathcal J_s(w)=-\frac\alpha2\left(
                 s^{-1}H_A(r/s)u+s^{-3}H_B(r/s)v+s^{-5}H_C(r/s)h
                                     \right).                     \tag{RI.6b}
$$
The row-two principal response to this is
$$
                 T_2(w)=G u+D_{-2}v+P(G h),                      \tag{RI.6c}
$$
by (RH.13) and (RI.6a). Use two forms of this control. The row-two trial uses arbitrary $w$ and the expression (RI.6b). The row-six trial uses its own two ordinary profiles as in (RH.11), **plus**
$$
                 s^{-4}\mathcal J_s(w_0),\qquad T_2(w_0)=0 .      \tag{RI.6}
$$
Here $w_0$ will be a linear combination with real scalar coefficients of a fixed finite number of smooth kernel triples calculated on the current geometry in RI4. This removes the potentially large $s^{-4}$ effect of (RI.6) on row two exactly in the formal derivative. The differential of the fixed target itself is zero.

To compute the contribution of (RI.6) to row six, work in the unflattened negative branch of RI2. Write $Q_j$ for the operator on $\psi$ giving the ordinary shift-$j$ normalized normal derivative for this branch, $Q_{Y,j}$ for the ordinary shift-$j$ coefficient of the integral part of $q/r$, and $Q_{Y,8}^\ell$ for its shift-eight log coefficient of log order one. Use $Q_0=\mathrm{Id},Q_1=0$, $Q_{Y,0}=G,Q_{Y,1}=0$. With bilinear transposes define
$$
  A_j^{\mathsf t}\psi=\sum_{l=0}^j Q_{Y,j-l}Q_l\psi
                      \quad (j=4,6),\qquad
  C_*^{\mathsf t}\psi=G\mathcal C\psi+Q_{Y,8}^\ell\psi .          \tag{RI.7}
$$
These are exactly the selected products. There is no log before shift eight in either integral expansion used in this row because $\Delta_{-6}=\Delta_2=0$. The extra singular branch of degree $-2$ allowed in the row-six test normalization adds only an angular differential operator applied to $T_2(w_0)$ on the selected terms. Indeed it starts at relative shift four with arbitrary test coefficient, and the three picked pairs then read its ordinary shifts zero and two and its log shift four, including (RI.6a). Its contribution is zero by the kernel condition. Regular branches do not affect the selected terms as checked below.

Here are the high angular orders of (RI.7). Write $\partial=\partial_\sigma$ and $O_j$ for differential operators of order at most $j$ with smooth coefficients. Both $d_j$ below are real. We have
$$
 \begin{split}
 A_4^{\mathsf t}
      &=G\partial^4/640+(d_4 G-G''/240)\partial^2+O_1,\\
 A_6^{\mathsf t}
      &=G\partial^6/23040+(d_6 G-G''/7680)\partial^4+O_3,\\
 C_*^{\mathsf t}
      &=-G\partial^6/(768 b^2)+O_4 .                            \tag{RI.8}
 \end{split}
$$
In fact $Q_2=\mathcal L/20$, $Q_{Y,2}=-\mathcal L G/12$. The highest pieces of $Q_4,Q_6$ are $\partial^4/640,\partial^6/23040$ by the $s_6$ coefficients of $(4,2),(6,3)$ in RI2. The angular derivative of the sine gives a factor six, and the length factors in these two terms are $1/4,1/8$ after canceling the powers of $b$. The change of angle and normal from the straight rays cannot affect these highest coefficients since it costs positive shifts. There is no piece at orders three and five respectively. A longitudinal Laplacian costs at least two shifts, all wall coefficients through shift four are constant, and the possible angular part of the normal involving a differentiated graph only starts from the higher graph terms. Thus the next pieces at orders two and four are real coefficients. The remaining product $Q_{Y,3}Q_3$ in $A_6^{\mathsf t}$ has order at most two. This proves the first two lines. The last is (RI.5).

The principal operator replacing row six is therefore
$$
      T_6=G k_0+D_{-6}k_2+S(w_0),\qquad
                       S(u,v,h)=A_4u+A_6v+C_*h .                 \tag{RI.9}
$$
The unrestricted row-two trial acts on row six only with scale $s^4$. On every higher integral row $\mu$ the contributions from the low-row controls cost at most a constant times $s^{\mu-6}$ in weak norms. In this statement $w_0$ is measured by the sum of the magnitudes of its scalar parameters, with bounded profile norms in the required low orders as shown below. The other formal off-diagonal rules of RH4 hold, since the overlap of a shift-six log profile with a shift-two term has no log in the latter. There is no integer to noninteger formal mixing. The only positive ordinary power selected is still $4/3$. The new positive selected log power $2$ in (RI.6b) has no regular log contribution in the reentrant problem, since the first possible regular log starts at $2/3+4$. The other positive selected log powers are covered by RH4. Thus all regular correction cancellations in that proof persist. The maximum control cost with logarithms absorbed is $C_m s^{-10}$ before ordinary radial derivatives, so the remainders of RH4 now cost at most $C_m s^{10+1/2-9}$ times the same profile and test bounds. This gives (RH.14) for the full list with (RI.6c) and (RI.9).

## RI4. Angular inverse for the two low rows

We prove that the system (RI.6c), (RI.9) has a continuous real smooth right inverse with finite loss of angular derivatives, with exactly the bounds used in RH4. By (RH.15) the bracket with $G$ of $D_{-6}h$ is a nonzero constant multiple of
$$
                         \omega h'-\tfrac13\omega' h.             \tag{RI.10}
$$
For a real smooth right hand side $f$ consider (RI.10) equal to $f$. There is a unique smooth solution near each simple zero. Indeed in a coordinate $t$ about the zero let $\omega=t v(t)$, $v$ nonzero, and put $h=|v|^{1/3}g$. The equation becomes
$$
             t g'-g/3=F,\qquad F=\operatorname{sgn}(v)|v|^{-4/3} f .
$$
The smooth solution is
$$
             g(t)=-3F(0)+\int_0^1 z^{-4/3}\big(F(zt)-F(0)\big)\,dz .
$$
The integral converges by first-order subtraction and can be differentiated through all positive orders since the factor from one derivative restores integrability. The homogeneous power $|t|^{1/3}$ on either side precludes any additional smooth solution.

On a component $J$ between two zeros, the solutions from both ends agree if and only if
$$
                 \mathcal L_J f=
                      \operatorname{fp}\int_J|\omega|^{-4/3} f\,d\sigma=0 .
                                                                    \tag{RI.11}
$$
Here the finite part deletes distance $\epsilon$ at each endpoint and subtracts the sum of the two divergences $3\epsilon^{-1/3}|\omega'|^{-4/3} f$ evaluated at the respective endpoints. To prove the criterion integrate $(|\omega|^{-1/3}h)'=\operatorname{sgn}(\omega)|\omega|^{-4/3} f$ between the deleted endpoints. For the smooth solutions the endpoint expansions of $|\omega|^{-1/3}h$ have only the leading divergence and an $O(\epsilon^{2/3})$ remainder. The coefficients of those divergences agree with the formula by (RI.10) at the endpoints. A difference between the two solutions adds exactly a constant to $|\omega|^{-1/3}h$. This proves (RI.11) in both directions. The finite-part functionals are continuous on $C^1$, uniformly with the simple-zero margins and fixed low bounds on $\omega$, by first-order subtraction in each local coordinate.

We construct the low-row triples for both finite defects. By (RH.15),
$$
    [G,D_{-2}v]=\tfrac12\omega v'+\tfrac16\omega' v .
$$
There is exactly one scalar condition on each interval for this operator, given by pairing with $|\omega|^{-2/3}$. Indeed multiply the equation by $2\operatorname{sgn}(\omega)|\omega|^{-2/3}$ and integrate $(|\omega|^{1/3}v)'$. The unique smooth solution at each endpoint is obtained by taking zero integration constant there. Locally with $\omega=t b_0(t)$, write $v=|b_0|^{-1/3}z$. The equation becomes $t z'+z/3=F$ with $F$ a fixed smooth multiplier of the original right side, solved by $\int_0^1 x^{-2/3} F(xt)\,dx$. In particular if $h$ is supported strictly inside one interval and
$$
             \ell(h)=\int_J|\omega|^{-2/3}[G,P(G h)]\,d\sigma=0,    \tag{RI.12}
$$
then there is a unique kernel triple of (RI.6c) with this $h$. Its $v$ is supported between the first and last points of support of $h$ by the integral formula. Its $u$ there is
$$
                 u=-\Re\left(\frac{D_{-2}v+P(G h)}{G}\right).
$$
All three vanish off that compact subinterval.

We show on each interval that $\ell$ is a nonzero functional and that a compactly supported kernel triple has nonzero $\mathcal L_J[G,S(w_0)]$. This proves the missing surjectivity in both (RI.6c) and (RI.9). We give the endpoint calculation with scaled bumps, which also verifies the compatibility of the two real corrections.

Measure the coordinate $t$ from the left endpoint into $J$, put $\omega'(0)=d\ne0$, $x=t/\varepsilon$, $E_x=x\partial_x$, and first use $h=H(x)$ for fixed smooth $H$ compactly supported on $1<x<2$. The limit
$$
       \varepsilon^{5/3}\ell(h)\ \longrightarrow\
          -\frac{d\,|d|^{-2/3}}{16}
                    \int_1^2 x^{-2/3}(4E_x+6)H''\,dx
$$
follows from (RI.6a). Indeed $[G,\partial^4(G h)]$ has principal terms $4\omega h^{(3)}+6\omega'h''$, and the remainder is $O(\varepsilon^{-1})$. The displayed limit is a nonzero multiple of $\int x^{-8/3} H$, since $E_x$ paired with $x^{-2/3}$ has multiplier $-1/3$. In particular one can choose a fixed bump on the interval with $\ell\ne0$.

Choose now $H$ with $\int x^{-8/3}H=0$ and $\int x^{-22/3}H\ne0$, possible by independence of the two powers. Subtract from $H$ a multiple tending to zero of another fixed bump on $(1,2)$ with nonzero $x^{-8/3}$ moment so that the scaled $h_\varepsilon$ obeys $\ell(h_\varepsilon)=0$ exactly. Solve for the corresponding kernel triple by the preceding formulas. Its rescaled entries satisfy, in every fixed smooth norm on $[1,2]$,
$$
 \begin{split}
        \varepsilon^2 v(\varepsilon x)&\longrightarrow V(x),
           & (E_x+1/3)V&=(4E_x+6)H''/8,\\
        \varepsilon^4 u(\varepsilon x)&\longrightarrow U(x),
           & U&=H^{(4)}/16-V''/4 .
 \end{split}                                                       \tag{RI.13}
$$
All functions extend by zero outside a compact subinterval. The first convergence follows by the first-order equation after multiplication by $\varepsilon^2$ and division by $d/2$, with the solution starting at zero on the left. The second uses the highest derivative terms of $D_{-2}$ and $P$. All denominators in this limit are bounded away from zero in scaled variables.

The bracket of (RI.9) evaluated on just this kernel direction has the following limit as $\varepsilon\to0$.
$$
 \varepsilon^6 [G,S(u,v,h_\varepsilon)](\varepsilon x)
     \ \longrightarrow\
     d\left\{\frac{1}{160}(E_x+5/6)U''
                    +\frac{1}{3840}(E_x+2)V^{(4)}\right\}.         \tag{RI.14a}
$$
To verify it take transposes in (RI.8). For $A_4u$ the principal bracket terms are
$$
              (4\omega u^{(3)}+6\omega' u'')/640
                           -\omega'u''/240 .
$$
For $A_6v$ they are
$$
              (6\omega v^{(5)}+15\omega' v^{(4)})/23040
                           -\omega'v^{(4)}/7680 .
$$
These use $[G,G'']=\omega'$ and the leading real multiples of $G$ in (RI.8). All remaining terms are $O(\varepsilon^{-5})$ including $C_*h_\varepsilon$, whose sixth derivative coefficient is parallel to $G$. This proves (RI.14a).

Pair with $x^{-4/3}$ on $(1,2)$, using angular brackets below to denote this integral. The multiplier of $E_x$ becomes $1/3$. Differentiate the first equation for $V$ four times, so that $E_x$ is replaced by $E_x+4$ in that pairing. This gives
$$
          \langle V^{(4)}\rangle=\tfrac58\langle H^{(6)}\rangle .
$$
The pairing of (RI.14a), divided by $d$, thus equals
$$
 \frac7{960}\left(\langle U''\rangle+\frac1{12}\langle V^{(4)}\rangle\right)
       =-\frac7{960\cdot24}\langle H^{(6)}\rangle\ne0,              \tag{RI.14}
$$
since integrating by parts six times gives a nonzero multiple of $\int x^{-22/3}H$. In (RI.11) on this compact support there is no endpoint subtraction. Multiplication by $\varepsilon^{19/3}$ makes its applied value converge to (RI.14) times $d|d|^{-4/3}$, so a fixed sufficiently small $\varepsilon$ gives the required nonzero reading.

Fix these bumps once in each interval. In later use reproject the second test onto $\ker\ell$ by subtracting its current reading times the first bump divided by the first bump's current reading. Recompute $u,v$ by the same formulas. The compact support stays in the interval and the nonzero readings persist by continuity in finite norms. Thus for arbitrary row-two data first choose $h$ by a linear combination of the first bumps to give the required readings, then solve for $v$ and for the remaining parallel component by $u$. For row six choose the coefficients of the reprojected kernel triples $w_0$ to eliminate all (RI.11) readings, solve (RI.10) with the nonzero multiplier of (RH.15) for $k_2$, and use $k_0$ for the remaining parallel component. The full prescription is real and linear in the two desired outputs.

This construction has the same estimates as (RP.14)–(RP.15) with fixed extra angular orders. For the finite readings use their $C^1$ bounds and the fixed bump supports and nonzero margins. For the local integrals the undifferentiated expression needs at most one extra derivative, and derivatives of positive order use no more than a fixed loss. Away from the zeros use integration of the first-order equations with fixed margins. All coefficient products, divisions and derivatives are controlled by angular interpolation and Taylor division as in RP4. The coefficients of (RI.7) use finitely many low wall jets and regular coefficients of the field through degree ten. The latter obey the same estimates as $G,C$ in (RP.4) by the finite extension of (RP.7). In particular, under (RH.22) the additional kernel triples are bounded at every fixed low order used in (RH.14) and at growing orders $j$ by $C_j N^{2j/3+d}$ for a fixed $d$. Increase $j_0,k_*$ once for these bounds independently of the terminal frequency. For the direct angular operator $T$ the estimate $\|T\mathbf h\|_2\le C_m\|\mathbf h\|_{C^6}$ holds, with the scalar magnitudes counted in the input norm. The kernel triples are part of the linear map itself. Only their real scalar coefficients are free trial inputs there.

## RI5. Applying the same weighted nonlinear selection

We state the changes to the estimates RH5–RH7 explicitly. All additions to the proof have finite differential order independent of the terminal frequency $m$.

At each current graph freeze the finitely many kernel triples of RI4 during the entire step, including the angular comparison trials and the actual minimization. At the next step recompute them on the new geometry. Treat their scalar parameters as separate inputs on the same closed amplitude ball, with truncation acting as identity on them. The angular functions in the unrestricted slots are still trigonometric polynomials in the trials. This is a compact finite-dimensional choice. The kernel triples need no Fourier truncation. In the estimates of (RH.16), their growth $C_j N^{2j/3+d}$ with $Z\ge N^{2/3}$ costs just a fixed extra angular excess. In the crude polynomial trial estimate, take $B_0$ large enough that $N^d(1+|\log s|)^{C_m}\le s^{-1}$. Thus $s^{-9}$ in the largest profile yields the stated $s^{-10}$ cost also for the scalar slots with $j$ angular derivatives and the usual additional factor $N^j$. The derivative estimate (RH.18) only needs the frequency restriction in the free polynomial slots. Its proof applies by the weighted high angular estimates and the low weak bound for the actual profiles. The angular right inverse has the same finite-loss estimates for its scalar outputs, with no Fourier tail in these slots.

* Use $\mathbf e_s$ instead of $\mathbf a_s$. The first line of (RH.16) gains only a fixed target term from the finite list. For a finite verification at an indicated derivative order only the target bounds through that order are needed. The chart pullbacks for derivatives are unchanged. The shape derivative and all higher shape derivatives of the target itself are zero.
* Increase $j_0,k_*$ once for the finite field and coefficient estimates of RI4. By (RI.6) and the ordinary profiles the cost in (RH.12) is now $C_{m,k}s^{-10-k}$. Thus in the proof of (RH.16) use $s^{-10-j_0}$ instead of $s^{-8-j_0}$ per direction. In (RH.17) the cost before absorbing the angular factor is at most $C_m s^{-1-2(10+j_0)}N^{d_m}$. Use $D_*=2j_0+36$ throughout and take the same sufficiently large list-dependent $B_0$. The unchanged-tube argument and the order of choosing the interpolating $K$ and then $B_0$ in RH5 give (RH.18) with these constants. For $T$ use the six-derivative bound of RI4, costing only a fixed extra angular order.
* In the minimization (RH.20) use the new scaled mismatch and the profiles including (RI.6). The crude trial bound (RH.21) becomes $C_{m,k}s^{-11-2k}\|\mathbf h\|_\infty$. Take $\Lambda>2k_*+j_0+36$ in place of the earlier choice. This preserves all fixed low tests, and (RH.22) follows with $s_i^{-10-j_0}N_i^{k+1}s_i^\Lambda$ in its proof. The angular corrections (RH.24) are unchanged after increasing $q_*$ for the fixed derivative orders in RI4. The Fourier tail bound for $T$ uses six derivatives. Enlarge $B_0$ to preserve $N^{q_*}\le s^{-1/8}$. The common linearization, arbitrarily many fixed angular corrections and true nonlinear minimization therefore give (RH.23) with the new $p_*=D_*+6$ and $L$ as in (RH.19).
* The new weighted errors still obey $\|\mathbf e_{s_{j+1}}\|_2\le\|\mathbf e_{s_j}\|_2$ on each **same** updated material. Hence the initial induction, improvement to every power and summability in RH6 apply, with exponent $L-p_*/2-11-2k$ in (RH.25). For the finite initial list use $L_0$ sufficiently large and take $m_0>2L_0+50$. For each later frequency $m$ all earlier target values are attained exactly at the reference geometry, so $e_0=s_0^m\|a_m-a_m^*\|_2$. This is below $s_0^{m/2}$ for all sufficiently small $s_0$, irrespective of any growth of the prescribed series. Use $L=m/2$ and $k_n=\lfloor(L-p_*/2-12)/2\rfloor$ in RH7. The same choice of arbitrarily small budgets for these increasing orders proves absolute convergence of all the actual motions, including across the limits of the finite lists. The fixed low chart restrictions can be maintained by the sum of these budgets.

This proves (RI.1) with the costs stated in RI1. The limits are actual smooth walls with flat changes at the seam, keeping the geometry and incident wave of RH7. The proof selects legal graphs by their true coefficients. The singular test functions and the linear substeps used for comparison in (RH.23) never alter the physical incoming data.

## RI6. Using the Taylor data selected by the true plane

Let $Z$ be the Dirichlet exterior total of the actual envelope, incident $e^{iz_{\rm phys}}$ and scattered part outgoing. Use the same conjugation $\widetilde Z=\sqrt{\rho/b}Z$. Suppose its complete edge expansion has no logarithms. The polynomial recurrence of Theorem E then gives a symmetric formal Taylor solution in the transverse variables, with smooth angular coefficients. Equivalently, at each degree the lower-order polynomial forcing admits a homogeneous polynomial particular solution and the remaining harmonic terms are integer-frequency homogeneous polynomials. The two side traces and the no-log assumption select a polynomial satisfying the boundary conditions. This is a statement about jets, with no convergence of the formal series required.

Use those polynomials on the reentrant side in the RH chart. The coefficients of the differential equation have the same formal expansions there. The formal traces on the two buried rays are zero, since their boundary graphs use the same transverse Taylor series as the positive continuations on the entire circle. The coefficients are symmetric under reflection. The resulting series therefore obeys the recurrence in the reentrant angle. Define $a_\mu^*$ from its free terms in the RH normalization, setting every noninteger entry to zero. The formal solution with these free entries is unique by the recurrence. Consequently (RI.1) makes the actual $\widetilde Y$ have no logarithms and exactly these Taylor polynomials through every degree. In particular on $\Sigma$,
$$
       \gamma_\Sigma Y=O(r^j),\qquad
                \partial_n Y-\partial_n Z=O(r^j)
                   \quad\text{for every fixed }j,                 \tag{RI.15}
$$
including every fixed finite number of derivatives after taking enough terms. Here $n$ points from the room to $E$ for both normal derivatives. Division by the common smooth conjugating factor is legitimate, and the trace of $Z$ is zero. More generally the full smooth jets of $Y$ in the shared exterior agree with those of $Z$. These smooth estimates are meant up to the edge on the indicated sectors and follow from the differentiated finite expansions to arbitrarily high weights, not from analytic extension through it.

The finite entrance test can be estimated directly by the actual pressure error. In the notation of (G1)–(G2) and (K2) take the fixed impedance $i\,\mathrm{Id}$ on the fixed face, $\tau=\sqrt\Phi$. On a ball containing the envelope,
$$
                    \|Y-Z\|_{L^2(E\cap B_R)}\le K_R\tau .           \tag{RI.16}
$$
Indeed by (K2) the trace of $Y$ on $\Sigma$ has norm bounded by $K\tau$. Since $Y$ is mirror even, the outgoing field $Y-U_A$ on $G_A$ has boundary data of this size on $M\Sigma$ and zero on $I$. It has finite local energy and solves the homogeneous exterior equation. The ordinary outgoing smooth-wall estimate from $L^2$ boundary values to local $L^2$ gives the corresponding volume bound. For a direct verification, test against the outgoing solution with compact volume source in $G_A$ and zero wall value. Its normal derivative is bounded in $L^2(\partial A)$ by local $H^2$ and the inverse. The sphere pairing vanishes and the boundary pairing is bounded by $K_R\tau$ times the source norm. Use duality and then (G2) for $U_A-Z$.

For each fixed list, fixed angular order $k$ and $\epsilon>0$ one obtains under sufficiently high finite bounds
$$
          \sum_{\mu\in\mathcal S_m}
                 \|a_\mu-a_\mu^*\|_{C^k}
                              \le K_{m,k,\epsilon}\tau^{1-\epsilon}.
                                                                    \tag{RI.17}
$$
To check this, take the shared annulus $t<r<2t$ on a closed angular subinterval strictly inside $\pi/2<\phi<\pi$. The scaled $L^2$ norm with measure $d(r/t)\,d\phi\,d\sigma$ of the conjugated difference is at most $K_R\tau/t$ by (RI.16). Expand through a fixed large nonexceptional weight $P>m$. By the finite power-log duality of RH8 applied with values in $L^2(d\phi\,d\sigma)$, each degree through $m$ costs at most
$$
              C_P(1+|\log t|)^{C_P}t^{-m}(\tau/t+t^P)
$$
for the list of coefficients in the angular variables. First take $t=\tau^\zeta$ with $\zeta>0$ sufficiently small and then $P$ sufficiently large. This yields any fixed small loss of exponent in these bounds. Interpolate with sufficiently high fixed angular estimates to retain them with a slightly larger loss at the finitely many differentiated orders needed. At each free frequency subtract the already determined lower forced contributions and project onto the corresponding sine on the chosen fixed angular subinterval, where its squared norm is positive. This finite triangular extraction proves (RI.17). The bounds concern the specified exterior and fixed low priors, with additional finite reference bounds for the estimate. In particular a nonzero leading pair with Morse direction for the true exterior gives (RH.2) at sufficiently small error if it has the required nonempty critical set. The quadratic exterior coefficient in the normalization of (HA.8) multiplies $uv$ and thus equals $-G$ at formal equality.

For any prescribed ordinary motion order $k\ge1$ and $\epsilon>0$ one may choose the finite initial parameters so the total motion in that order costs at most $K_{k,\epsilon}\tau^{1-\epsilon}$ whenever the indicated smallness and margin bounds hold. Indeed choose $L_0$ large enough that $(p_*/2+11+2k)/L_0$ is smaller than a chosen fraction of $\epsilon$, then choose $m_0$ and use (RI.17) through that fixed list with a smaller exponent loss. Let $e_*=\sum_{\mu\in\mathcal S_{m_0}}\|a_\mu-a_\mu^*\|_2$. For $e_*>0$ take $s_0=e_*^{1/L_0}$ in the first list, so the starting weighted error is at most $s_0^{L_0}$. The changed (RH.25) gives the claimed cost there. If $e_*=0$ skip it. The subsequent list costs can be made arbitrarily small in the indicated order as in RI5. If $\tau=0$ the physical equivalence already gives the match without changes. The actual recomputed $\tau$ after the restoration for small positive starting loss is at most $K'_{k,\epsilon}\tau^{1-\epsilon}$ by the fixed-envelope Robin pullback estimate in RP8.

Neither the finite entrance threshold for one specific constructed anchor nor an infinite physical decrease of $\Phi$ has been proved. The unresolved implication here is from (RI.15) on this same smooth geometry to **vanishing on the entire open face**. If $\gamma_\Sigma Y$ vanishes there, (K2) and the physical gluing proof give the legal mirror match. Flatness at the circle alone supplies no such identity in this argument. Status remains OPEN.
