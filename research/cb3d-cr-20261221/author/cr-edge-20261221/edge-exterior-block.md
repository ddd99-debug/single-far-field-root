# A coupled exterior and chamber block with analytic open faces

## HE1. Moving the actual envelope

Use HS, HP and HN. Fix an SN member with its signed analytic graph at the whole circle and analytic connected open exposed face. Use the actual plane $e^{iz_{\rm phys}}$ at unit frequency, the prescribed symmetries, the true complete isolated chamber pair with no additional modes at one, the three buried spectral controls and the interior frame tests. Use the nondegenerate leading $c,\omega$ of HS for the chamber and also for the exterior. The two leading data agree at the seed and the regular polynomials are ordinary through eight. Higher true exterior logs are allowed.

On the exposed wall $\Sigma$ use the physical dimensionless ray parameter $q=a$ of the second ray of the exterior quadrant, also the second ray of the chamber, with the unit fixed as in F1. All readings use the two actual conormal components in the **same** direction and the same physical scaling. The notation $[q^j(\log q)^k]$ means the coefficient in that variable in the full power-log expansion. Write $P_E$ for the exterior pressure and $P_Q$ for the pressure of the retuned frame. For an even grade $n$ consider
$$
 \begin{array}{ll}
   d_n=[q^{n-1}(\log q)^0](P_Q-P_E), & n=2,4,6,\ldots,\\[2pt]
   e_n=[q^{n+3}\log q]P_E, & n=6,10,14,\ldots,\\[2pt]
   e_2=[q]P_E .
 \end{array}                                                     \tag{HE.1}
$$
The first family uses every even grade and the second uses the indicated parity. The single $e_2$ is a pair. The notation $[q]$ means log degree zero.

**Theorem HE.** Fix $3/4<\sigma<1$. For some $\varepsilon>0$ and all sufficiently large even $M$ put
$$
                \delta=M^{-\sigma},\qquad K=\lfloor M^\varepsilon\rfloor.
$$
Use all even Fourier coefficients through frequency $K$ of each of the two real components in (HE.1) at grades through $M$. There is a finite-dimensional chart of actual coupled wall directions with the following properties.

1. Normalize each reading by $\delta^{n-1}/n$. The real derivative onto the whole normalized list has a right inverse with cost at most $C_a M^{C_a} C^M$ in every fixed real order $a$, with common exponential base. The normalized nonlinear image about the seed contains a ball of radius $e^{-A M}$ in the increments. The movements retain an analytic open positive wall and signed analyticity in a collar of radius $c\delta$.
2. Consequently, for a sufficiently large fixed $A_*$ all the specified readings at $A_*M/\log M\le n\le M$ can be set **exactly to zero**, keeping all specified readings at $n<A_*M/\log M$ equal to the seed values. The cost can be bounded by $C_a e^{-cM}$ in each fixed real wall order, preserving the isolation of the whole pair, its frame conditions and all physical material requirements. The signed wall jets through $M+6$ are unchanged. The positive chart can be kept uniformly analytic on compact parts of the open face and on a fixed small sector of half-width greater than $\pi/2$ at the edge with a fixed angular strip, with its uniform cubic bound there. The incident wave is never changed.

If a low exterior log was already nonzero and its reading lies in the retained prefix, this operation retains that failure. The new result permits moving the **exterior log coefficients themselves** with the chamber readings. It does not make an arbitrary fixed seed one with all low failures removed. In particular the physical meanings of $e_n$ at higher orders must not be confused with highest independent first obstructions if earlier logs are present. They are the indicated actual log coefficients even in that case. As in HN, all other angular readings, the lower prefix, and the nonlinear iteration remain separate issues.

## HE2. Singular readings in the exterior

Use the analytic chart of HS2 in the positive exterior quadrant $p=u,\ q=a$. Here $k_3=1/4$, $k_{41}=k_{42}=h_4$. It commutes with ordinary interchange. The variable $s$ denotes the first-ray parameter there. At an even degree $n=2\bmod 4$ use $\mathcal C^E_{n,\psi}$, the cylinder constant of HS1–HS3, with a symmetric test of leading sine degree $n$. Variation on the analytic positive open face of $A$ is accompanied by the reflected variation on the other face of the envelope. Their contributions add with factor two.

Here are the global details for that derivative. Pair the complex variation of the total field with the singular test of leading coefficient $\psi_1-i\psi_2$ using the bilinear Green identity, then take real part. Use the outgoing correction solving off the $L^2$ residual of (HS.7) with zero sides. The exterior inverse exists by the ordinary outgoing Dirichlet problem, with norm on a fixed truncation bounded on the fixed compactly supported sources. Equivalently use the outer sphere Dirichlet-to-Neumann form of the exterior calculation. Its inverse and its small angular translations are bounded as in AS2, by analytic perturbation on that truncation. The source and the real chart agree with the ones used in HS3 after the sign changes. There is no additional kernel or frame term. The outer-sphere Wronskian is zero since both the derivative and the correcting solution are outgoing, by taking the sphere to infinity. This procedure is essential because the separate real components of an outgoing field do not themselves satisfy the complex outgoing condition. Near the edge we can take the real and negative imaginary parts of the full corrected test for its two components. The singular terms come from the real local recurrence. The regular part obeys the same energy estimates including complex angular shifts, applied to the two components by holomorphic extension from the real angles.

For a smooth variation supported in the scaled first-ray annulus and its mirror the resulting exact density for $\delta^{n-1}\dot{\mathcal C}^E_{n,\psi}/n$ is (HS.10) with factor two, up to a global sign. The derivation in HS4–HS5 uses only the analytic chart and the stated energy bounds. It applies with the present $P_3=-\sqrt2(\sin\phi+\cos\phi)Y$. In particular (HS.18)–(HS.19), (HS.21) and their narrower-strip versions hold with the same growth orders. We use only even relative indices for the low-degree extraction. The identities needed from (HS.20) are
$$
 \begin{split}
       A_{n,0}&=2P(\psi),\qquad A_{n,2}= B_n(\psi),\\
       [L] A_{n,4}&=2\lambda^E_n P(\psi),\qquad
       [L] A_{n,6}=\lambda^E_n B_{n-4}(\psi)\quad(n\ge10),
                         \qquad \lambda^E_n=-\lambda_n .
 \end{split}                                                     \tag{HE.2}
$$
For these formulas divide out the common factor two of the two faces. The order-two term is unchanged. The log sign is reversed by (HL.4) for the exterior, or by repeating LM2 with both the cubic and the $p q$ term in the potential reversed. The extra sine at relative two is antisymmetric and cannot enter the symmetric test. At relative six this is also true for the order-two correction to the first log. The regular field has no logs through degree eight and no degree-four sine by interchange symmetry. This proves (HE.2), including the zero order-four log at $n=6$. It is immaterial that the true regular exterior may have higher logarithms.

## HE3. Using log coefficients as the readings

For a symmetric homogeneous solution in the collar, expand using pressure coefficients at even indices $l=2\bmod4$ on the second face as in HP2. At the missing even indices the sine harmonic is antisymmetric and absent. The inverse of the angular pencil on the symmetric space has the same estimates as in HS. The pressure coefficient at the second ray at grade $l$ has leading $l y_l$ since $\epsilon_l=1$. Normalize physical pressures by the fixed nonzero unit factor as in HP. The leading dependence of the pressure log $e_l$, $l\ge6$, on this ordinary pressure coefficient is multiplication by
$$
                  \nu_l=\frac{l+4}{l}\frac{4\beta_l}{\pi},
       \qquad \beta_l=\frac{b^2 l(l-2)(l+6)}{120(l+1)(l+3)}.
                                                               \tag{HE.3}
$$
Indeed if this harmonic alone begins the solution, relative two is compatible, relative three nonresonant and the first possible log at relative four has precisely the sine coefficient in (HL.4) and its resonance calculation with positive degree $l$. The latter calculation uses only the two denominators nonzero here and the same traces. Taking the second-ray derivative multiplies by $l+4$. The free sine at that later degree affects only the ordinary part there. This also shows why no $e_2$ log is used. For the normalized $e_2$ ordinary pressure take $\nu_2=1$. Thus $\nu_l$ is bounded below by a fixed positive multiple of $l$ on the whole list.

Use the Green dual transformation of HP2–HP3 in two parts. First divide the new readings by $\nu_l$ and convert to ordinary pressure readings. Then use (HP.2) to convert to cylinder readings. The former conversion is a unit triangular change, with a modified bound replacing (HP.3). In detail let $n>l$ be two list indices, $\Delta=n-l\ge4$, and use the same reciprocal width $L$ and $B=L n^{1+\xi}$ as in HP2. On a strip loss $c_1\Delta/B$ the angular operator adjoint in the first conversion has norm at most
$$
                C^{\Delta+1}
                   \frac{(L n^{1/2+\xi})^{\Delta+4}}{n}.
                                                               \tag{HE.4}
$$
To check this, the output at degree $n+4$ for the input beginning at $l$ uses total increase $d=\Delta+4\le2\Delta$. The proof of (HP.3) gives a cost at most $(C B/\sqrt n)^d$ for this increase. The extra four frequency units only change absolute constants since all frequencies are between $l$ and $n+4$. Indeed the leading regular size $1/l$ pays for the final pressure derivative, allowing the ratio $(n+4)/l\le 1+d/2$. Taking the first divided log coefficient costs a fixed factor in the norm there. Change to the physical $q$ variable just as in HP5: the coefficient of $\log q$ in $(\log q+\log f)^j/j!$ is $(\log f)^{j-1}/(j-1)!$ for $j\ge1$, with the same Cauchy bounds. A total differentiation order at most $d$ of the input Fourier function is handled by the same symbol argument with half the strip loss left for the adjoint. The constant in the derivative loss can be adjusted since $d\le2\Delta$. Finally divide by $\nu_n$, proving (HE.4).

Including the normalization, each such dual step costs at most
$$
                  (C\delta L^2 M^{3/4+2\xi})^\Delta ,
                                                               \tag{HE.5}
$$
since $\Delta\ge4$. Steps in the second conversion cost no more. The strip losses sum as in HP3. There is no new angular differentiation of $\nu_l$, which is a real constant. Take $3/4+2\xi<\sigma$, and choose $\varepsilon$ sufficiently small afterwards. For an input of collective norm one in the real trigonometric pair tests of the **divided** readings $e_n/\nu_n$, the resulting cylinder vector $\psi$ still has fixed-strip norm at most $C e^{C K}$. On the strip of width $c_2/L$, $L=1+K$, it differs from that trigonometric vector $\psi^0$ by at most
$$
             C\sqrt L (\delta L^2 M^{3/4+2\xi})^4              \tag{HE.6}
$$
in the combined $\ell^2$ index norm of suprema. This follows by summing the finite triangular paths of drops at least four, using (HE.5) and the Fourier bound of HP3. Decreasing $\varepsilon$ pays any fixed further power of $L$ in (HE.6).

## HE4. Exterior rank on the real annulus

The contour lower bound (HS.23) holds for this new family. We give the extraction explicitly. Apply the narrow-strip estimate (HP.5) and truncate to $i\le I$ as in HP5 with $\gamma=2\sigma-1$, $I$ fixed sufficiently large. If (HS.23) fails the coefficients $b_{k,j}$ obey (HS.24). At the powers $k=n$ the relative indices are $0,4,8,\ldots$. Hence from the ordinary terms
$$
             \|P_n\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M .
$$
At $k=n-2$ they are $2,6,10,\ldots$, giving
$$
             \|B_n(\psi_n)\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M .
$$
These bounds include $n=2$. At $n\ge10$ use $k=n-6$, log order one. The available relative indices are $2,6,10,\ldots$. The order-two term has no log. Consequently
$$
      \|\lambda^E_n B_{n-4}(\psi_n)\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M^2 .
$$
Indeed after the indicated $\delta$ factors are divided out, the residual bounds follow from the narrow-strip version of (HS.21) for these fixed $i$. Subtracting $\lambda^E_n B_n(\psi_n)$ gives the same bound on the difference. Since $|\lambda^E_n|/(n-5)$ is bounded below, the calculation following (HS.27) gives
$$
                 \|\omega'\psi_n\|_{\ell^2 L^2}
                           \le C_I L^{C_I}\delta^4 M^2
                                             \qquad (n\ge10).
$$
For $n=2,6$ use the low-order estimate (HS.29) as in HS6. Replacing $\psi$ by $\psi^0$ and using the Fourier concentration inequality as in HP5 gives the same contradiction by taking $\varepsilon$ small enough. All angular exponents needed in this last step are fixed before that choice.

In particular on any fixed small real interval in $s/\delta$ about a fixed positive center, for a unit dual vector the finite density (HS.18) now has $L^2$ norm at least $e^{-C_I' M}$. This is the real continuation argument of HL4 and HS7. Fixed larger rectangles in the log variable are allowed in that argument, with upper bounds $C^M$ in a fixed angular strip by the fixed-strip estimate of HE3. The true remainder on any such compact interval is at most $e^{-cM\log M}$ in $L^1$ as before.

## HE5. An analytic chart on the full positive wall

One cannot simply cut off a displacement on the positive annulus. We construct real directions analytic on the whole open positive arm, already compatible with the signed graph on a small disk, and give the real transpose estimate **including the tails**.

Let $X=x/b$, $\xi=\sqrt2 X=u-a$, $t=\xi/\delta$ and use the scaled transverse vector $Y_0=(y_{\rm phys},z_{\rm phys})/b$ on $A$. Multiply this vector by a real scalar displacement, leaving $X$ fixed. The ring is at $|Y_0|=1$. Use the following scalar chart on the whole positive arm:
$$
 \begin{split}
      w(t)&=\frac{4t}{(1+t)^2},\qquad v(t)=\frac{t-1}{t+1},\\
      w(t)^{HM}
            \sum_{0\le l\le L_1 M}
                      q_l(v(t))\mathfrak c_l(X,Y_0),
       &\qquad
       \deg q_l\le L_1 M,\\
      \mathfrak c_l(X,Y_0)
           &=\frac{\Re((Y_{0,2}+iY_{0,1})^l)}
                           {(|Y_0|^2+X^2)^{l/2}} .
 \end{split}                                                     \tag{HE.7}
$$
In analytic continuation use the real polynomial version of the numerator. The integers $H,L_1$ will be fixed independently of $M$. The coefficient space has Euclidean norm in the polynomial and angular indices. The formula is real analytic including axial parts of the positive arm because the denominator is positive, with a fixed lower bound by compactness and the single intersection circle in $X=0$. It is even under $J$. On the real positive arm the factors $w(t),|v(t)|,|\mathfrak c_l|$ are at most one. Thus real $C^a$ costs on that arm are polynomial in $M,\delta^{-1}$ for fixed $a$. For example derivatives of the angular factors of fixed order can be bounded by a polynomial in $l$ by differentiating powers of the normalized complex coordinate of modulus at most one.

On the signed collar extend the same formula to $-\eta<t\le0$ with $\eta>0$ small and fixed. On the negative side only use a smooth cutoff equal to one near $[-\eta/2,0]$ and zero at and below $-\eta$. Since $|w(t)|\le C\eta$ there and $|v(t)|\le1+C\eta$, the same polynomial real costs hold on choosing $\eta$ small and $H\ge L_1$. The signed displacement vanishes to order $HM$ at the edge. The additional independent buried chart is the compact HP profile in its own annulus, with zero positive variation. The local maps are small real ambient deformations for sufficiently small coefficients by the usual extension of a smooth graph vector in a fixed tubular neighborhood. They can also be extended by using (HE.7) in a small ambient neighborhood near the edge itself, with the same sign cutoff, the other extensions and cutoffs supported off that smaller collar. All extensions can be chosen equivariant for $J$. The opposite material is always the reflection of the resulting first material.

## HE6. Interpolation by the actual positive chart

On the fixed real interval $J_1=\{t: |v(t)|\le1/4\}$, $\xi=\delta t$ is an analytic change from the first-ray parameter $s$. In the initial signed chart $\xi=s+O(s^3)$ with angular dependence allowed. We have
$$
            s/\delta=t+O(\delta^2),
$$
uniformly holomorphic on the larger disk $|v(t)|\le1/2$ with a fixed angle strip. The graph speed of a radial multiplication in (HE.7) at fixed $p$ equals that scalar times an analytic factor bounded away from zero there. In fact in (ST.2) the radial multiplier uses the actual radius in place of $R_0$, which has nonzero leading value. Include this factor and the real Jacobian of $s/\delta$ in the finite density of HE4, and call the result $B(t,\theta)$. It has upper bound $C^M$ on the larger disk with a fixed angular strip, by analytic substitution in (HS.18). It has lower bound $e^{-C_I M}$ in $L^2$ on any fixed smaller real interval $I$ about one. Indeed the image of $I$ contains a fixed shorter real interval in $s/\delta$ for every angle for large $M$, with uniformly bounded inverse Jacobian. On $J_1$ the true remainder still has norm at most $e^{-cM\log M}$ in $L^1$.

We can approximate $B$ on $J_1$ by the sum in (HE.7) without $w^{HM}$, with error at most $C^M e^{-c L_1 M}$ and coefficient norm at most $e^{C(1+L_1)M}$. Here and below constants multiplying $L_1$ in upper exponents can be chosen before $H,L_1$. There is a minor point with the radius depending on angle. In the collar
$$
       \mathfrak c_l
           =\cos(l\theta)
                    \left(1+\frac{X^2}{|Y_0|^2}\right)^{-l/2}.
$$
The correction factor need not be independent of $\theta$, so a direct division of each Fourier coefficient would not be justified.

Instead use the Fourier algebra with norm $\sum_l e^{d|l|}|\hat f(l)|$ for fixed $d>0$ below the strip width, and the supremum in $|v|\le1/2$. On this disk, for each $l\le L_1 M$ the correction factor minus one has algebra norm at most $C l\delta^2$. This follows from its holomorphic expression on a larger angular strip and $L_1 M\delta^2\to0$. Multiplying the $l$th cosine by this correction and summing therefore changes the synthesis map on that finite band by operator norm at most $C L_1 M\delta^2$ in the algebra. Project onto the same band, and invert the perturbed identity there by a Neumann series. This gives holomorphic coefficient functions of $v$ with weighted norm $\le C^M$, whose synthesized sum agrees in the band with $B$. The remaining angular tail on real angles is bounded by $C^M e^{-d L_1 M}$. Truncate each of the coefficient functions to its Taylor polynomial of degree $L_1 M$ at $v=0$. This adds at most $C^M 2^{-L_1 M}$ in the smaller disk and proves the approximation and coefficient norm asserted above.

Testing the actual transpose on this polynomial vector, after choosing its sign, gives on $J_1$ at least
$$
              \int_{J_1\times S^1}w^{HM}|B|^2\,dt\,d\theta
                           - C^M e^{-c L_1 M}- e^{-c' M\log M}.
                                                               \tag{HE.8}
$$
Here $L_1,H$ are fixed when estimating the last term.

We detail the cost outside $J_1$, where the actual shape is still moving. Off $J_1$ on $t>0$,
$$
      -\log w(t)\ge c_4(1+|\log t|),\qquad |v(t)|\le1 .
$$
In a fixed collar the singular leading sum (HS.7) at $s$ and its first derivative on the ray, after the normalization in (HS.10), are bounded by
$$
                    e^{C M(1+|\log t|)}
$$
where the cutoff is nonzero. Indeed $s/\delta$ is comparable to $t$ there and $s\le h_n$ on that support. Use (HS.8) with the fixed-strip input of HE3, the elementary polynomial-log bound from HS3 and the fixed analytic factors of the chart.
 The base regular pressure on the compact face is bounded near the edge by the ordinary low expansion and elsewhere by ordinary regularity. The regular correction to the singular test, including on the rest of the face, has $L^2$ normal derivative bounded by $C^{n+1}e^{C K}(1+n)^{n/2}$ per unit of fixed-strip input after allowing the indicated exponential factor for all inputs. Indeed the residual bound (HS.9), the local energy inverse and the right-angle $H^2$ estimate of FC2 apply with the $L^2$ source by the same odd reflection. Use ordinary fixed compact smooth charts elsewhere. Multiplication by $\delta^{n-1}/n$ gives an upper bound $C^M$. This controls all regular corrections also at axial points of the face, with ordinary physical variables away from the conjugated edge chart. There is no assumption of a radial graph on the rest of the face.

Thus outside $J_1$ the actual paired contribution in absolute value is at most
$$
                     \exp[C_5(1+L_1)M-c_5 H M],
                                                               \tag{HE.9}
$$
for all sufficiently large $H\ge C_6(1+L_1)$, with fixed constants. In the collar absorb the $|\log t|$ growth and integrate using a fixed part of the remaining exponent of $w$. On the rest use the $L^2$ bound and the real scalar chart estimate. This calculation uses the exact Green formula also where the positive variation reaches zero. The inner trace variation induced by (HE.7) vanishes to order $HM$ and gives no endpoint correction for these readings, as follows also from the fixed chart argument in HE7 below.

Choose $H=B_0 L_1$ with $B_0$ a sufficiently large fixed integer. Choose $I$ so small that $B_0\max_I(-\log w)$ is less than one half of the Taylor and angular error rate $c$ in (HE.8) and less than one half of the remaining rate per $L_1$ in (HE.9). Now choose $L_1$ sufficiently large. The lower bound $e^{-2 C_I M-H M\max_I(-\log w)}$ on the main term of (HE.8) exceeds twice the sum of all errors for large $M$. With the coefficient cost already bounded this proves a right inverse of norm $C^M$ onto the normalized exterior readings. Undoing the division by $\nu_n$ is harmless by (HE.3).

## HE7. Bounds with the real change extending to the vertex

We verify the estimates for the joint nonlinear map. Use the finite real coefficient spaces above, including both (HE.7) and the compact buried chart of HP, with the same joint retuning and frame as in HN. On a complex coefficient ball of radius $c M^{-C}$ the actual fields pulled back by the charts are holomorphic with bounded local energy. The chamber uses HN2. The outer envelope is parametrized in the exterior chart by its two changed sides. Locally the additive flattening from the two graphs over their respective real arm variables, or the two profiles extended into disjoint angle sectors around the two faces with an angular cutoff in the **transverse** angle, gives its real reparametrization. For the latter construction transport the given graph vector at the face parameter into the sector keeping that parameter fixed and cut off before the opposite sector. The cost from a derivative of that cutoff is $O(1/r)$ and is absorbed by the high vanishing order. One can use this same extension separately in $Q$. There is no input composition with a complex inverse required for these metric pullbacks. Off the rim use fixed smooth extensions away from the other faces. For real small parameters these are bi-Lipschitz deformations with the prescribed faces. For complex parameters the coefficients are holomorphic form perturbations with the same fixed bounds on that ball. The exterior total uses the outgoing problem with the original incidence and a fixed sphere beyond all changes. In particular there is no extra incident datum when the sphere solution is differentiated.

On an inner collar $r<c_7\delta$ the compact buried chart vanishes and the signed analytic chart has order $HM$. For the chosen extensions its change of the gradient matrix and density there is bounded by
$$
                  C^{M}\delta^{-1}(r/\delta)^{HM-1}.
                                                               \tag{HE.10}
$$
Take $c_7$ sufficiently small. This follows from (HE.7), comparability of $|\xi|$ with the ray parameter on either signed arm, a first derivative and the transverse cutoff. The estimate holds in Cartesian coordinates before taking scaled gradients. Terms from conjugating the field by the fixed smooth factor near the rim have the same bound. On the real chart each fixed number of derivatives has the corresponding vanishing to the order after differentiation. In particular the pullback does not change any pressure or cylinder coefficient in question, since it is tangent to the identity through much higher degree than $M+6$ and the two physical graphs have their jets unchanged to that order.
Use the local cylinder readings of the base operator for the pulled-back fields. Their triangular conversions through degree $M+4$ depend only on the fixed wall jets and thus remain valid. For ordinary pressure readings on the exterior, including even grades missing from the symmetric free list, one may use the full local cylinder transformation of HP2–HP3 without assuming symmetry of the test: that calculation is merely an upper bound here. The actual field is still symmetric. For the log readings use HE3. In all cases the cost of the dual inputs to the cylinders is bounded by $C^M$ on a fixed strip.

The normalized upper bound $C^M$ from HN2 now applies with an extra volume pairing of the form perturbation against the raw test times an outer radial cutoff supported in $r<c_7\delta$. To verify it, use Green's identity with this cutoff equal to one up to half that radius. In the interior use the weak perturbed equation on the pulled-back field. The derivatives of the outer cutoff give the averaged-annulus type terms of HN2. The residual against the field costs (HS.9) as there. For the additional form term the norm needed, using scaled derivatives and the energy bound, is controlled by
$$
         C^M\delta^{-1}
         \left\|(r/\delta)^{HM-1}
                   (\nabla\Xi_{n,\psi},\Xi_{n,\psi})\right\|_{L^2(r<c_7\delta)}
                    \le C_8^M\delta^{-1-n}.
                                                               \tag{HE.11}
$$
Indeed apply the annular bound in HN2 on each dyadic annulus down to zero, now using $r^{-n}$ at its radius. The summation is geometric since $HM-1-n\ge 1$. The trace-free test kills all side boundary terms. Contributions of the perturbed conormal on the innermost cylinder tend to zero by (HE.10) with this same margin, for example along a sequence of radii by Cauchy–Schwarz and the finite energy on shrinking annuli. This proves the formula for the real fields and the required bound after normalization. It also gives a holomorphic expression for the real readings on the complex ball via the volume integrals. The regularity needed to extract real cylinder constants is supplied by the ordinary finite expansions on the actual smooth charts. The real pullback errors disappear at the required finite orders as just checked. This argument equally justifies the linear Green identity used on the full positive variation in HE6.
## HE8. Returning to a pair of legal materials

The normalized joint nonlinear readings are bounded by $C^M$ on the complex ball. In particular the derivative of the $d_n$ rows on the positive chart is bounded by a possibly larger $C^M$ by Cauchy. First use the inverse from HE6 to set all the $e_n$ derivatives. Subtract its full effect on the $d_n$ derivatives, and use HP to prescribe the remainder by the buried chart alone. This leaves the $e_n$ exactly unchanged and gives a joint derivative inverse of cost $C^M$, since two exponential constants only multiply their bases.

Apply HN3 to this joint map. Its normalized nonlinear ball thus has radius $e^{-A M}$ as asserted. Increasing $A$ we can prescribe arbitrarily large fixed exponential rates for the decay of the resulting coefficient vector. The high-block targets in HE1 fit this ball by the same estimate on the two fixed seed fields as in HN3. Indeed (HS.16) at index zero also bounds the first log coefficient at the four-order shift, and a fixed shift and the physical parameter conversion absorb only a new exponential base. Their normalized costs are at most
$$
                  C M^C C_9^n M^{-(\sigma-1/2)n}.
$$
Thus choose $A_*$ sufficiently large. Set the required low increments zero and the high increments to the negatives of the measured values. The result concerns the actual nonlinear pressures on the new envelope and the same retuned chamber.

It remains to check analytic margins. The holomorphic factors in (HE.7) are bounded by $C^M$ in a fixed sector $|\arg\xi|<\pi/2+\eta_1$ of small radial extent with a fixed angular strip, for any fixed sufficiently small $\eta_1>0$. Use $|1+t|\ge c(1+|t|)$ there and the nonvanishing denominator on the analytic ring chart. The same exponential bound holds on $|\xi|\le c_{10}\delta$ for a sufficiently small fixed $c_{10}$, before the negative cutoff. The factors $w^{HM}$ vanish to high order, and division by $|\xi|^3$ for the bound costs at most an additional $C^M\delta^{-3}$, by the three retained powers of $t$. On each compact part of the positive open surface use a complex neighborhood with $\Re X>0$, away from the denominator zero set. The constants in the exponential bounds for the chart can be taken common over this cover by shrinking neighborhoods pointwise so the normalized complex angular factors have moduli at most two before exponentiation.
Choose the coefficient decay rate larger than all these fixed exponential rates. In particular the signed chart near zero and the positive sector still have the cubic bound. The return to the physical graph variable uses $u=\xi+a$ with $a=O(\xi^3)$ on these charts. By Cauchy's estimate on a smaller sector and signed disk its derivative perturbation is $O(\xi^2)$. The inverse exists on fixed smaller sectors still wider than $\pi/2$ and on a disk of radius a fixed fraction of $c_{10}\delta$, by solving $\xi=u-a(\xi,\theta)$ on small disks of relative radius about $u$ with contraction, and at zero by the analytic inverse function theorem. The compact buried chart is zero there. Away from the rim the movement is a small real analytic perturbation of the open positive surface on each compact subpatch with uniform margins by the preceding estimates.

The real changes in each fixed order tend to zero exponentially and the gaps persist by the spectral and geometric neighborhoods at the seed. The perturbed full wall is a smooth ambient graph change, with the same crossing and opening and no new contact because the two graphs have the unchanged transverse first jets and are uniformly separated off a fixed collar at the seed. One can also identify the two-sided configuration by a small ambient isotopy: near the circle flatten both transverse surfaces simultaneously by the two local defining functions and the unchanged angle, and use these coordinates to transport the old surfaces to the new ones. The induced vector field along the path of small shapes can be cut off and joined by a partition of unity to the separate wall velocity fields away from the circle, preserving the prescribed normal components on both walls. Its compactly supported smooth flow preserves material and fluid topology, including both own exteriors and the single room. This proves the real claims in HE1.

The theorem concerns a moving positive analytic face, a moving buried face, the real prescribed plane and an actual block of log readings on the first simultaneous construction. It is not the removal of the entire exterior-log list or the payment of the lower prefix needed to pass to matching. The next use of a new seed cannot silently reuse constants proved at this one.
