from pathlib import Path
import re
D=Path('review-proposal.md').read_text('utf8').splitlines()
T=Path('roots-tilted-power.md').read_text('utf8').splitlines()
def d(i,j=None):return '\n'.join(D[i-1:j or i])
def t(i,j=None):
 s='\n'.join(T[i-1:j or i])
 return re.sub(r'\bR\b','X',s).replace('D(', '(')
p=d(1,22).replace(D[2],"## Necessary local field growth at the critical radial separation for a single incident plane").replace('x_*','x_o')
p+=r"""
We also prove a stronger localized conclusion. For any tilted supporting point defined in §6 at scale $X=R=(1-\pi^2/W^2)^{-1}$, at least one true total must attain logarithmic amplitude at least $c R^{.01}\log R$ plus a positive power of scaled distance to that point, at some point in its own exterior. In particular the largest unit-ball norm has a comparable exponential lower bound. We do not prescribe any housing radius, angular regularity bounds or uniform separation.

The argument uses both real projections to obtain a scale for an outgoing multiplier. A pressure estimate then places mass near the backward direction. A tilted supporting plane selects a patch of low angular energy. A frequency cutoff and comparison with the actual plane force small upper pressure there if the fields do not have the stated growth. An independent test deeper in the material contradicts this. Each estimate uses only the original physical fields.

"""
p+=d(25,330)+r"""
### 6. Tilted supporting point and the growth to be proved

Continue along a sequence satisfying (11), keeping the same $R$ and $\lambda_0$ in all spectral inequalities. From here on $H$ is reassigned to the disk radius $X^{.49}$. Use $J=\lfloor X^{.01}\rfloor$. The symbol $\mathcal E$ denotes any error bounded by $C\exp(-cJ\log X)$, with possibly different numerical constants at different occurrences. This class absorbs factors $\exp(o(J\log X))$, polynomial losses in $X$, and taking any fixed positive power, a fixed number of times. All decimal exponents are exact rational numbers.

"""
p+=t(52,67).replace("This is the selection proof of D, §6, with different powers and without the cap restriction on centers.",r"""This uses (14) since $s\ge cX$ and the taper derivative and the disk derivatives $O(1/H)$ are in the physical metric. The norm vanishes for $b_*<s$. Selecting by the ratio of these two sums gives the desired quotient for large $X$.""").replace('as in D.',r"""passing to the limit. Indeed the witness norms in $H^1$ are bounded at fixed geometry, since $s$ is bounded by the largest radius. Any compact set in the complement of the limiting closed support misses all sufficiently late supports.""").replace(r'\tag{T4}',r'\tag{19}')
p+=r"""

We will prove that for every such choice of $x_*$ and some numerical $c_*>0$, one of the two totals at some $x$ in its own fluid satisfies
\[
        \log |U_{D'}(x)|>c_* J\log X+(|x-x_*|/X^2)^{.15},
                        \qquad D'\in\{A,B\}.                       \tag{20}
\]
Otherwise we can take a sequence of failures with coefficients tending to zero. More precisely we disprove along any sequence satisfying (11) the simultaneous bounds
\[
      |U_{D'}(x)|\le\exp\{\gamma_X J\log X+(|x-x_*|/X^2)^{.15}\},
      \qquad \gamma_X\ge0,\quad\gamma_X\longrightarrow0 .
\]
For both fields this holds by hypothesis of contradiction throughout the respective own fluid. The label $D'$ can vary in the estimates. By (1)–(3), with fixed unit cutoffs and the bounded incident modulus,
\[
 \begin{split}
  &|w(y)|+|F^s(y)|+|\beta|(B_1(y))+
           \int_{|y-y'|<1}|y-y'|^{-1}d|\beta|(y')\\
  &\hspace{18mm}\le C\exp\{\gamma_X J\log X+C(|y-x_*|/X^2)^{.15}\}.
                                                                    \tag{21}
 \end{split}
\]
Here fixed additive changes in distance are absorbed in $C$. No estimate on total pressure variation over the whole obstacle is assumed.

#### 6.1. Bounds above the supporting plane

If $P(y)-P_*\ge a D$ with any fixed $a>0$ and $D\ge H$, the following estimate holds for any positive integer $l$:
\[
 \begin{split}
  \|w\|_{H^1(B_3(y))}+|\beta|(B_1(y))
   &\le C(1+D)^2 \exp\{\gamma_X J\log X+
                     C((|y-x_*|+D)/X^2)^{.15}\}\\
   &\qquad\qquad \times(C l X^{.47}/D)^l.                         \tag{22}
 \end{split}
\]
In a ball of sufficiently small fixed relative radius $a'D$ about $y$, every $r\omega$ has $r\ge c_0 X$ and is ineligible as a center at that radius. Indeed the linear score there exceeds $P_*$, and (19) and $|P|_{\rm op}<2$ give the radius condition. For each radius, cover the angular support of a cutoff room field in this ball by disks of physical radius $H$ centered on the support, with smooth cutoffs having bounded overlap, squares summing to at least one there, and physical gradients at most $C/H$. This follows by maximal separated nets since $H\ll r$. By ineligibility each such product has angular Rayleigh quotient at least $X^{-.94}$ if nonzero, as its support is contained in $\{b_*\ge r\}$. Summing, the cutoff cost $CH^{-2}$ is absorbed by that lower bound. Thus the angular term in (13) bounds $c X^{-.94}\|\xi u\|_2^2$ from below for spatial cutoffs supported in this ball. The radial difference is nonnegative and $1/R\le1/X$. Apply (13) with $l$ nested cutoffs between two radii comparable to $a'D$, with gradients $O(l/D)$. The norm contracts by $C l X^{.47}/D$ per step. Use (21) for the initial mass and a fixed unit cutoff in (13), or the ordinary energy test, for the final gradient, then (2) for variation. This proves (22). The fixed ball sizes on the left may be increased by any fixed factor.

Here is a summation convention for later uses. Suppose a length $d$ is comparable to a distance from a test center within $O(X)$ of $x_*$, and the gain in score is at least $a D$, with $D=d$ or $D=d X^{-.10}$ and $D\ge H$. For $d\le C X^2$ use $l=J$, giving ratio at most $C X^{-.01}$ in (22). The bound is $\mathcal E$ after any fixed polynomial cost. For $d>X^2$ use $l=\lfloor d^{.20}\rfloor$, giving ratio at most $C d^{-.515}$ since $X^{.57}\le d^{.285}$. The resulting decay is summable with any fixed polynomial losses in $d$ even after the exponential factor in (22). These assertions apply to unit-ball covers of dyadic shells, costing only $O((1+d)^3)$ balls per shell, and to shells with fixed enlargement margins, after decreasing $a$. For a shell one may split into the two alternatives using the actual distance; no regularity of the threshold set is required.

#### 6.2. A nearly occupied disk

"""
p+=t(89).replace("as in D, §7.1 (the gradient convolution with $|x|^{-1}$ and Young's inequality).",r"""as follows. """+d(401).split('Indeed average')[1].split('Apply it')[0].join(['Indeed average','']).strip())
p+=r"""

### 7. Testing the true outgoing layer at unrestricted distances

#### 7.1. Profiles and oscillatory integrals

Use fixed smooth bumps of integral one, supported in a prescribed small ball or interval, with derivatives of order $l$ bounded by $C^{l+1}(l!)^2$. """+d(403).split('Such profiles')[1].split('By angular projection')[0].join(['Such profiles',''])+r"""Fixed cutoffs equal to one on smaller balls and zero outside larger ones are obtained by convolving characteristic functions with such bumps. All directional derivative bounds follow by the multinomial formula.

"""+d(410,418)+r"""

#### 7.2. Remote sources

"""

p+=t(93,107).replace(r'\mathbb X',r'\mathbb R').replace('as in D, §7','as in §7.1').replace('X^{10}','X^2').replace('|x_c-x_*|\\le X^2','|x_c-x_*|\\le C X')
p+=r"""

For the proof take $\delta=c'X^{-.20}$, with $c'$ sufficiently small compared with the constant in the second alternative, and multiply the Fourier transform of $f$ by an order-two Gevrey cutoff equal to one on $|\xi|\le\delta/2$ and zero on $|\xi|\ge\delta$. Write $\tilde f$ for the resulting function in the spatial variable. Our Fourier convention uses $e^{-it\cdot\xi}$. We have
\[
 \|\tilde f-f\|_{1}=\mathcal E,\qquad
 \int |t|^n|\tilde f(t)|\,dt\le [C(JT+n^2 X^{.20})]^n
                    \quad(n\ge1).
\]
Indeed after removing the translation the transform of the original profile is $\widehat\chi(T\xi)$. Off the inner ball, $J$ integrations by parts in the frequency direction give the bound $C^{J+1}(J!)^2(T|\xi|)^{-J}$, also for fixed transform derivatives up to polynomial costs by using fixed monomials times the profile. Since $T\delta\ge c X^{.20}$ this proves the $L^1$ bound by Fourier inversion with sufficiently many fixed derivatives of the transform difference and integration of the frequency bound. For the moments use convolution. The inverse transform of the unscaled cutoff is bounded by $C\exp(-c\sqrt{|t|})$, by $n$ integrations by parts with $n$ a small constant times $\sqrt{|t|}$. Its rescaling has absolute moment at most $(Cn^2/\delta)^n$ and the original profile has absolute moment at most $(CJT)^n$. This proves the claims. For $|t|\ge X^2$ one has also $|\tilde f(t)|\le C\exp(-c(\delta |t|)^{1/2})$, since the original support is in $|t|\le C X^{.87}$.

Replace $f$ by $\tilde f$ in the field pairing. The cost is $\mathcal E$ by (21) and the last tail bound, since $\delta |t|\gtrsim |t|^{.9}$ beyond $X^2$. Use the layer representation in (1) and Fubini, valid at each fixed geometry by compactness of the charge and (3). For sources $d\le X^2$ restore $f$ at cost $\mathcal E$: their absolute potential is bounded uniformly by $\exp(o(J\log X))$ by (21) and a unit-ball cover, even at points on the charge.

Consider the remaining dyadic shells $d\asymp D$, $D\ge X^2$. Their absolute potentials, uniformly in the sampling point, are bounded by a fixed polynomial in $D$ times
$\exp(\gamma_X J\log X+C(D/X^2)^{.15})$
by (21) and unit covers. For $n=\lfloor D^{.17}\rfloor$ the moment ratio
\[
           C(JT+n^2 X^{.20})/\sqrt D
                       \le C'(D^{.435}+D^{.44})/\sqrt D
                       \le C''D^{-.06}
\]
therefore discards $|t|\ge c_2\sqrt D$ at summable $\mathcal E$ cost, for any small fixed $c_2>0$. On the remaining part, the kernel is bounded by $C/D$ and the first alternative is handled by (22). In the second expand
\[
 \frac d{|y-x_c-\mathcal P t|}
       \exp i\big(|y-x_c-\mathcal P t|-d+v\cdot\mathcal P t\big)
\]
to order $n-1$ in $t$. This extends holomorphically with a uniform bound to a polydisk of radius $c_3\sqrt D$, by the bilinear distance formula and the $O(|t|^2/D)$ remainder in the distance after the linear term. For sufficiently small $c_2$ the error is bounded by $(C|t|/\sqrt D)^n$ and the degree $l$ coefficients by $C^{l+1}D^{-l/2}$. Each polynomial term integrates to zero against $\tilde f(t)e^{i(\lambda-\mathcal P^t v)\cdot t}$ on full space by the exact frequency support. The restoration of their tails past $c_2\sqrt D$ costs at most the same $n$-th moment bound with a changed constant, since there $(|t|/\sqrt D)^l\le C^n (|t|/\sqrt D)^n$ for $l<n$. Thus the remainder and tails cost at most
$\exp(-c D^{.17}\log D)$ after the shell variation factor. This proves (T7) without a global bound on diameter or source strength.

#### 7.3. A test in the material and separation of radial slices

"""
p+=t(139,165).replace('§2.2','§6.2').replace('X^{10}','X^2').replace('of D, §7.2','of §7.1').replace(r'C e^{X^{.01}} X^{C(P_0+1)}',r'\exp(o(J\log X))').replace(r'\exp(C X^{.01})',r'\exp(o(J\log X))')
p+=r"""

### 8. Comparing the outgoing kernel to the actual radial modes

Put $u_-(\omega)=|\omega+e_3|$. """+d(443,457).replace('10X^{.54}','10X^{.59}').lstrip()+r"""
In both cases $JT=o(H_0)$ and $H_0=o(S)$.
"""
p+=t(179,194).replace('These replace (27).','Both thresholds are $o(H_0)$.').replace(' as in D.', '.').replace(' as after (T5)',' as after (22)')
p+=r"""

"""+d(466,519).replace('by (23), (27)','by (22), (27)')+r"""
Indeed the angular Laplacian is obtained from $r^{-2}\Re(\bar u\Delta_\omega u)$, leaving a nonnegative angular energy on the left. The radial inequality is that in (13). Through $2S$ the right side is at most $C m_{j+2}^2$, bounded in $L^2_Q$ by $C M_+^2+\mathcal E$ by (6) in uniformly comparable conformal charts on fixed enlarged disks. For $r>2S$, the $L^2(dr)$ norm of $(r/S)w$ has $H^1_Q$ norm $\mathcal E$ on a slightly enlarged disk by (22), (27), the derivative inequality for a Hilbert norm, and the same summation with powers of $r/S$. Hence its square has $L^2_Q$ norm $\mathcal E$ by the same local estimate. In conformal coordinates subtract the logarithmic potential for $-\Delta$ of the right side with cutoff and metric factor on a larger disk, including the factor two in the inequality. Its supremum is bounded by a constant times the $L^2$ norm of that right side. The submean inequality for the remaining subharmonic function now gives the supremum in (28). The radial norms have continuous representatives at fixed geometry.

"""+d(529,542)+r"""
"""
p+=t(227,239).replace('X^{10}','X^2').replace('As in D, §8.2, the analytic distance formula','The analytic distance formula above').replace(r'C e^{X^{.01}}X^{C(P_0+1)}',r'\exp(o(J\log X))').replace('As in D use','Use').replace('and zero below $S-(j+7)T$.','and zero below $S-(j+7)T$. The product derivative costs $C/T$.')
p+=r"""

"""+d(547,562).replace('as in §7.1','from §7.1')+'\n'+d(563).split(' Finally for')[0]+' Integration of the retained bounds proves (31). The support exponents are $.470$ and $.340$, both below $1/2$.'+r"""

"""+d(565,572).replace(r'\int_{S^2}K_j',r'\int_{v_0\le10H_0}K_j')+r"""
For a constant, changing variables from polar angle to distance has area differential $2\pi d_1\,dd_1/(rr')$, giving
"""+t(256,266).replace('The lower endpoint is the same as in D.',r'The lower endpoint for $r>r^\prime$ has phase derivative two. For $r<r^\prime$ it has constant phase, and replacing $r^\prime/r$ by one costs $O(H_0/S)$.')+r"""
On the upper graph where $g\ne0$ the cumulative integral equals one since $b_*\ge S-(j+1)T$.

"""+d(584,618)

p=p.replace("and (19)–(22). This function",r"""and the truncation (T14). Indeed the area $r'^2\int_{v_0\le10H_0}d\omega$ is at most $CH_0^2$, and $r'^2\int|g|\,d\omega\le C X$. Thus the additive error has only polynomial losses and can be taken zero outside the physical enlargement by $10H_0$ of the disk at radius $S$. The main majorant $B_g$""").replace("The uniform error uses (20).",r"""For the uniform error without $|g|$ use (21) and a unit-ball cover inside this physical enlargement of diameter $O(H_0)$, at distance $O(X)$ from $x_*$. Its cost is $\exp(o(J\log X))$ times the raw error. The term with $|g|$ uses (33).""")
p+=r"""

"""+d(620,752).replace('the displaced direction','the transverse direction').replace('bounded by $\\exp(CX^{.01})$ by (20) since the lowest radius is above $S/2$.',r"""bounded by $\exp(o(J\log X))$ by (21), (22), (27). Indeed up to the threshold in (27) the slab has polynomial length and physical diameter $O(X)$ with $r/S\sim1$. The remaining tail is $\mathcal E$.""").replace('8X^{.54}','8X^{.59}').replace(r'$\omega_\dagger$',r'$-e_3$').replace('by (22).','by the axial case assumption.').replace(r'2X^{.53}',r'2X^{.53}')
p+=r"""
An adjacent square with center at distance at most one has overlap at least nine. It therefore satisfies (40) at the decreased threshold. Move the center in the positive first coordinate in this chart a total scaled distance $X^{.585}/\sqrt X$. This takes $O(X^{.085})=o(T)$ steps. The threshold stays at least $v_0/2$, the index $j$ stays fixed and all squares remain inside the patch of radius $8X^{.59}$. In the chart at unit sphere scale with first tangent axis $e_1$ the derivative of $P(\omega)$ in that coordinate is $1/2+o(1)$ uniformly on the chain, including if it passes through the pole. The initial offset in physical units at $S$ costs $O(X^{.53})$ and the fixed square diameter $O(\sqrt X)$. Thus on the whole final square
\[
                       S(P(\omega)-p_0)\ge c X^{.585} .
\]
At any $r\ge S-(j+3)T$ the gain $P(r\omega)-P_*$ is at least $c' X^{.585}+c'(r-S)_+$ since $(j+3)T=O(X^{.58})$ and $P(\omega)\ge1/2$. Apply (22) and sum as in (27). The scaled slab norm is $\mathcal E$, contradicting (40) on the final square. This proves the uniform $o(1)$ assertion also for varying indices up to any fixed multiple of $J$.

"""+d(760,766)+r"""

The ball in (T9) centered at $(S-10D_0)\xi$ has radius $C_3 H$, so with fixed margins fits inside this last patch and the first slab $r\ge S-T$. Conversion to physical volume costs only a fixed power of $X$ since $dx=X(r/S)^2dr\,dQ$ and $r/S=1+o(1)$ on the ball. Hence (2) with a smooth cutoff supported on a fixed enlargement gives $\mathcal E$ pressure variation there, contradicting (T9). This finishes the contradiction to a failure of (20).

### 10. The localized necessary condition

Let $A_{\rm phys},B_{\rm phys}$ be distinct legal materials as in §1, with smooth positive radial graphs about a common center. Let $W_{\rm phys}$ be the maximum absolute radial difference, $V=k^3\min(|A_{\rm phys}|,|B_{\rm phys}|)$, and $W=kW_{\rm phys}$. If the complete complex far fields coincide for the one prescribed incident plane, then $W>\pi$. For all sufficiently large $R=(1-\pi^2/W^2)^{-1}$ there is an eligible pair in §6 with $X=R$. At **every** maximizing point $x_*$ of that definition and for a numerical $c>0$, there are a label $D'\in\{A,B\}$ and a point $x\in G_{D'}$ (normalized coordinates) with
\[
              \log |U_{D'}(x)|>
                        c R^{.01}\log R+(|x-x_*|/R^2)^{.15}.
                                                                    \tag{42}
\]
In particular, writing $D$ for physical labels in the next display,
\[
 \log V\ \ge\ c' R^{.01}\log R,\qquad
 \log\!\left(\max_D\sup_y
             k^3\int_{B_{1/k}(y)\cap G_D}|U_D|^2\,dx\right)
                        \ge c'R^{.01}\log R .                       \tag{43}
\]
The point in (42) is within $C R^2(\log(2+V))^{20/3}$ of the selected point in the scaled lengths.

**Proof.** The strict inequality follows from §3. Along any sequence of matched pairs with $R\to\infty$, (11) first holds at $X=\sqrt R$ since $\mathcal V_*\ge cR$. By (12), $\mathcal V\le C N$. We have $M\le2N$ by §4. The submean inequality gives $\sup |w|\le C\sqrt{N}$, since $e^t w(x)$ is harmonic in the lifted rooms and its squared modulus is subharmonic after zero extension, by the zero traces and bounded derivatives at fixed geometry. Also by Hölder and the interval length,
\[
 \int_{\rm occupied}r^{-1}dx
 \le 4\int b_*\,d\omega
 \le C\mathcal V^{1/3}\left(\int(1-\omega_3)^{-1/2}d\omega\right)^{2/3}
 \le C\mathcal V^{1/3}.
\]
Equation (2) with a cutoff one on all the support, followed by Cauchy–Schwarz against $r|w|^2dx$, gives $\|\beta\|_{\rm TV}\le C N^{2/3}$. Equations (1) and (3) give $\sup|F^s|\le C(\sqrt N+N^{2/3})$. Thus both total fields are bounded by $C(1+N)$ everywhere in their own exteriors.

At $X=\sqrt R$, (20) now forces $N\ge\exp(c R^{.005}\log R)$ eventually, so (11) holds also with $X=R$. Use (12) and (20) again at that scale on the very same pair and experiment. This proves (42) with uniform constants by contradiction along sequences. Indeed a failure with coefficient tending to zero at some maximizing point would give exactly the simultaneous bounds contradicted in §§6–9. The selection in §6 works for a fixed sufficiently small numerical $c_0$, which can be chosen for both passes. The bounds $N\le C\mathcal V\le C|O|\le C(1+V)$ follow from (12) and $b_*\le a+4,b+4$ with the cubic volume formula. These give the volume and distance conclusions. Finally the submean bound on $e^tU_{D'}$ using the squared modulus extended by zero at its own wall bounds the pointwise modulus squared by $C$ times the unit-ball integral. Scaling back proves (43). $\square$

This is a necessary condition for pairs with radial graphs. It includes half-turn pairs, any number of crossing seams and strict nesting. The argument does not rule out arbitrarily large local responses or settle the full uniqueness question.
"""
for i,j in [(25,23)]:p=p.replace(r'\tag{25}',r'\tag{23}').replace('(25)','(23)')
for i,j in [(3,21),(5,22),(6,13),(7,24),(9,25),(10,26),(11,'26a'),(12,27),(14,'31a')]:
 p=p.replace('T'+str(i)+')',str(j)+')').replace('T'+str(i)+'}',str(j)+'}')
p=p.replace("§7.2. Integrate","§7.1. Integrate").replace(' bounds of §7.2',' bounds of §7.1')
p=p.replace(r'C e^{X^{.01}}X^{C(P_0+1)}',r'\exp(o(J\log X))')
p=p.replace('These replace (27).','').replace('Both thresholds are $o(H_0)$. Both thresholds are $o(H_0)$.','Both thresholds are $o(H_0)$.')
p=p.replace('This is before pairing','This is before pairing')
p=p.replace('\r','')
for i,l in enumerate(p.splitlines(),1):
 if re.search(r'as in D\b|\bD, §|\bD\(|T\d+|P_0|mathbb X|dagger|\.54\}|X\^\{10\}|bound .*by \(20\)|\(23\).*tail',l):print(i,l[:543])
Path('tilted-integrated.md').write_bytes(p.encode('utf8'))
print(len(p),re.findall(r'\\tag\{(.+?)\}',p))
p=Path('tilted-integrated.md').read_text('utf8')
p=p.replace(r'CR^{-.07}',r'CX^{-.07}').replace(r'2R^{-.40}',r'2X^{-.40}').replace(r'cR^{-.10}',r'cX^{-.10}')
p=p.replace('The same argument uses $U_B$ for the other sign.',r'The same argument uses $U_B$ for the other sign. In taking the Taylor coefficients, the difference of the smooth expressions and every derivative of that difference are zero on the open positive set. Their values at its boundary are therefore zero even for a very narrow positive set.')
p=p.replace(r'Choose a fixed transverse unit vector, written $e_1$, and the linear function',r'Choose any fixed transverse unit vector, written $e_1$, in the normalized frame. From this point on $P$ denotes the linear function')
p=p.replace('and the mean has modulus at least $1/2$.',r'and the mean has modulus at least $1/2$ by the unit-square Poincaré inequality, using Euclidean area on that square for the normalization.')
p=p.replace('as follows. Indeed average differences','by the following argument. Average differences')
p=p.replace('in the frequency direction','in the direction of the fixed frequency of evaluation, integrating in the profile variable,')
p=p.replace('Here are the iteration details.',r'In these estimates the taper norm in the $H^1_Q$ pairing is $O(M_++\mathcal E)$ by (28). Products of a raw $\mathcal E$ with one factor $M_+$ can be estimated by Young’s inequality with a fixed power of $X$ in front of the resulting squared error. Here are the iteration details.')
p=p.replace('Its multiplier is at most','The multiplier of the terminal squared norm is at most')
p=p.replace('Each estimate uses only the original physical fields.',r'Each estimate uses only the original physical fields. In particular no extension of a scattered field across its own wall and no second incident wave enter the argument.')
p=p.replace('There is a nonnegative radial majorant with','Within (31a) there is a nonnegative radial majorant with')
p=p.replace(r'$c_*>0$',r'$\kappa_*>0$').replace(r'c_* J\log X',r'\kappa_* J\log X')
p=re.sub(' +\n','\n',p)
Path('tilted-integrated.md').write_bytes(p.encode('utf8'))
