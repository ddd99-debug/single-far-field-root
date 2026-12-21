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

The additional problem beyond RH is the signed test at $p=-6$. Its shift-four logarithm is zero by (RH.3). The shift-eight logarithm has an angular symbol of order six. It must be used together with a correction in a shared radial moment. We compute the symbol and prove that it removes the finite angular defects of this row.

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

Use (RH.5) also for the integer frequencies. The proof is unchanged when all lower free modes are included. In the deleted-tube Green identity the constant terms at a row $\mu$ come from lower free frequencies differing by positive multiples of four, possibly now integer frequencies. The triangular subtractions for the normalized test use precisely those lower rows. Changing from the wedge to the unflattened convention in RI2 at a negative starting degree changes the freely added lower branches. For row six the only lower singular branch that can enter is degree $-2$. The tests can have a regular remainder as before. The negative branches in (RH.6) for $p=-\mu$ still give the three displayed log and ordinary terms for every $\mu$ including $2$ and $6$. For $p=-2$ the shift-two trace correction is a constant harmonic, with zero normal derivative. There is no singular denominator in (RH.3) or (RH.4) for the integer frequencies here. The only failure for these columns is $\beta_{-6}=0$.

Use the union of radial powers and log orders from RH4, now including the full list. For $\lambda\ne6$ retain the three selected pairs (RH.10). For $\lambda=6$ retain instead
$$
                         (-6,0),\quad(-4,0),\quad(2,1).
$$
These pairs are again distinct. Use the dual profiles of RH4, with $H_{6,8,s}$ denoting the profile at $(2,1)$, and $H_{2,0,s}$ the one at $(-2,0)$. Modify the row-six third control in (RH.11) to
$$
              -\frac\alpha2
                  \left(s^{-9}H_{6,8,s}(r/s)
                              -\beta_{-2}s^{-5}H_{2,0,s}(r/s)\right)
                                                           h_{6,8}.
                                                                    \tag{RI.6}
$$
All other entries of (RH.11) are unchanged. Use $s^{-10-k}$ in place of $s^{-8-k}$ in (RH.12). The derivative in (RH.9) is now that of the scaled mismatch $\mathbf e_s$, since the target is fixed.

To state the main part of the resulting six-row operator let $Q_4\psi$ denote the ordinary relative degree-four coefficient of the normalized $p=-6$ normal derivative in the convention of RI2. Write $Q_{Y,4}$ for the ordinary shift-four coefficient of $q/r$ and $Q_{Y,8}^\ell$ for its log-order-one coefficient at shift eight in the integral part of (RH.8). Define a real-input complex-output operator $\mathcal A$ by its formal **bilinear** transpose
$$
 \begin{split}
       \mathcal A^{\mathsf t}\psi={}&G\mathcal C\psi+Q_{Y,8}^\ell\psi\\
           &-\beta_{-2}\left(
                G Q_4\psi+
           \left(-\frac{\mathcal L G}{12}\right)
                         \frac{\mathcal L\psi}{20}
                                   +Q_{Y,4}\psi\right).
 \end{split}                                                       \tag{RI.7}
$$
We use complex linear extension in taking transposes. By (RI.5) this has the structure
$$
      \mathcal A^{\mathsf t}\psi
              =c G\psi^{(6)}+d G\psi^{(4)}
                         +\sum_{j=0}^3 f_j\psi^{(j)},\qquad
        c=-1/(768 b^2),\quad d\ \text{real smooth},                \tag{RI.8}
$$
where $f_j$ can be complex. The reality and the factor $G$ of the fourth derivative will matter. The coefficient $Q_{Y,8}^\ell$ is allowed to be nonzero here.

The diagonal row replacing (RH.13) at six is
$$
              G h_{6,0}+D_{-6} h_{6,2}+\mathcal A h_{6,8}.        \tag{RI.9}
$$
We verify the pairing and all cancellations. With normalized dual normal derivative in row six, the shift-eight log of its product with $q/r$ is
$G\mathcal C\psi+Q_{Y,8}^\ell\psi$. There are no earlier logs in the two integral expansions concerned, since $\Delta_{-6}=\Delta_2=0$. The ordinary shift-four product is precisely the parenthesis in (RI.7) by (RH.4). In (RI.6) the first profile picks the shift-eight log and the second the ordinary shift-four term. If the singular branch at row six contains an additional degree $-2$ term, write its **normal** leading coefficient in this normalization as $B\psi$. It adds $G B\psi$ at ordinary shift four and $\beta_{-2}G B\psi$ at shift-eight log by (RH.4). These cancel in (RI.7) irrespective of the angular operator $B$. This proves the independence from the normalization used for the negative branch in (RH.5).

On the lower row two, the first profile of (RI.6) gives $s^{-4}\beta_{-2}G$ and the second gives $-s^{-4}\beta_{-2}G$ in the same entries. They cancel **before** any low norm estimate. No other lower row can receive a formal contribution since its frequency would have to differ from six by an integer multiple of four. At a higher row the nonzero formal contributions scale by $s^{\mu-6}$ and thus gain at least four powers. The other profiles have precisely the same diagonal and off-diagonal rules as in RH4, including the possible overlap of ordinary shift two with another shift-six logarithm. Regular corrections (RH.7) cannot contribute to the new positive ordinary exponents since none has been added. The new positive selected log powers include $2$ from (RI.6) and $4$ from the shift-six log profile at row two. Even the earliest regular log would start at $2/3+4>4$. The ordinary terms have no log there. All correction estimates from RH4 therefore persist. With the two extra powers in the profile bound the remainders now cost at most $C_m s^{10+1/2-9}\|\boldsymbol\psi\|_{C^{d_m}}\|\mathbf h\|_\infty$, still bounded by the right side of (RH.14). This proves (RH.14) on the full list with (RI.9) replacing row six.

## RI4. Angular inverse for the exceptional row

We prove that (RI.9) has a continuous real smooth right inverse with finite loss of angular derivatives, with exactly the bounds used in RH4. By (RH.15) the bracket with $G$ of $D_{-6}h$ is a nonzero constant multiple of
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

We claim that
$$
                 k\longmapsto \mathcal L_J [G,\mathcal A k]        \tag{RI.12}
$$
are independent for real smooth $k$. It suffices to test within each open interval separately, since $\mathcal A$ is differential. If (RI.12) were zero for all $k$ compactly supported in that interval, set $f=|\omega|^{-4/3}$ in its interior. The test is equivalent by (RI.7) to
$$
                      \Re \mathcal A^{\mathsf t}(i\bar G f)=0
                                    \qquad\text{on }J ,           \tag{RI.13}
$$
up to an overall sign. No distributional extension of $f$ past the endpoint is needed here. Near a left endpoint, with increasing coordinate $t>0$ from that endpoint and $a=\omega'(0)\ne0$,
$$
 \begin{split}
   \Re\{G(i\bar G f)^{(6)}\}
        &=6\omega f^{(5)}+15\omega' f^{(4)}
                                      +O(t^{-4/3-3})\\
        &=-17 a f^{(4)}+O(t^{-4/3-3}).
 \end{split}                                                       \tag{RI.14}
$$
Indeed the coefficient of $f^{(6)}$ is zero, those of the next two derivatives use $\Re(i G\overline{G'})=\omega$ and $\Re(iG\overline{G''})=\omega'$, and $f$ is $t^{-4/3}$ times a smooth function nonzero at zero. Hence $t f^{(5)}=(-4/3-4)f^{(4)}+O(t^{-4/3-3})$. The fourth derivative term in (RI.8) contributes at most $O(t^{-4/3-3})$ since its coefficient is a real multiple of $G$. The lower terms have that same bound. The leading coefficient in (RI.14) is nonzero and $|f^{(4)}|\asymp t^{-4/3-4}$. This contradicts (RI.13). It proves (RI.12) without an extra finite rank assumption.

Choose one fixed real bump test within each interval giving a nonzero reading, shrinking the low chart around the initial geometry if needed. Such bumps can be taken of either sign on a small open region where (RI.13) fails. The supports remain away from moving zeros and the nonzero finite readings persist by the finite coefficient bounds and continuity. For a prescribed complex output in (RI.9), choose $h_{6,8}$ as a linear combination of these tests so that the remaining bracket with $G$ has zero readings (RI.11). Solve (RI.10) with the indicated nonzero multiplier for $h_{6,2}$, then use the parallel scalar for $h_{6,0}$. All inputs are real.

This construction has the same estimates as (RP.14)–(RP.15) with fixed extra angular orders. For the finite readings use their $C^1$ bound and only the fixed bump matrix. In the subtraction formula for $g$ the undifferentiated expression needs one derivative, and derivatives of every positive order use at most that order of $F$. Away from the zeros use integration of the scalar equation with fixed margins. All coefficient products, divisions and derivatives of $v$ are controlled exactly by the angular interpolation and Taylor division in RP4. The fixed angular coefficients in (RI.7) use finitely many low wall jets and regular coefficients of the field through degree ten. The latter obey the same estimates as $G,C$ in (RP.4) by the finite extension of (RP.7) through that degree. This needs only a fixed increase in $j_0,k_*$ independent of the terminal list size. The jets of the wall at the seam are fixed during the iteration. These facts also justify the continuity of (RI.12) for the selected fixed bump tests. In the bound $\|T\mathbf h\|_2\le C_m\|\mathbf h\|_{C^2}$ of RH4 replace the order two by six to cover (RI.8).

## RI5. Applying the same weighted nonlinear selection

We state the changes to the estimates RH5–RH7 explicitly. All additions to the proof have finite differential order independent of the terminal frequency $m$.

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
