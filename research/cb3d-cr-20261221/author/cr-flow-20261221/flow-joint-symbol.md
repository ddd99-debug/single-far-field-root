# Joint reentrant and chamber rows. Separation by the second logarithm

## JS1. Two actual fields and a shared signed graph

Work with the frozen experiment and local comparison $O,Z,g,w$ of FA2, with $b>0$ sufficiently small. The physical roles are as in [flow-actual-v2.md](flow-actual-v2.md), RA1. We use the same circular orthogonal geometry, $J$ symmetry, and the **entire** retuned even pair in the room at level one. We seek joint control of the two real phases of both fields below, with the same real buried wall and the same physical exterior.

* On the auxiliary intersection exterior $E\cup Q\cup MQ\cup\Sigma\cup M\Sigma$ take its actual total $Y_D$ for the incident $e^{iz_{\rm phys}}$ with coefficient one. Use its mirror-even sector, of opening $\alpha=3\pi/2$ at the rim.
* On $Q$ use $V_Q=v_1+i v_2$, the real normalized pair of the retuned doublet with its two fixed interior moments per column, as in U7 and RA4. Its opening is $\beta=\pi/2$.

In this chapter use the dimensionless physical coordinates
$$
       p=-v/b,\qquad q=u/b,\qquad p+iq=re^{i\phi},
                \qquad \theta=\sigma/b
$$
with $u,v,\sigma$ as in RP1. Both sectors start on the same buried ray. Work after the common conjugation by $\sqrt{\rho/b}$, and let $\mathcal Y=\partial_\theta^2+1/4$, $L_0=b^2+\mathcal Y$. In the physical transverse variables the equation is
$$
       \Delta_{p,q}W+
               \left[b^2+(1+(q-p)/\sqrt2)^{-2}\mathcal Y\right]W=0.   \tag{JS.1}
$$
The first side is $q=h(-p,\theta)$, $p>0$. In the quadrant the other side is $p=-h(q,\theta)$, $q>0$. In the reentrant problem the other side is the mirror of the first. Here $h$ is the signed graph of LM1, starting with
$$
       h(x,\theta)=x^3/4-\sqrt2 x^4/192+b^2x^5/120+O(x^6).
$$
All jets of the graph will be fixed for both sectors. Use the graph value $s=p$ on the first side, so its physical radius is $s+O(s^5)$ in the present units. Physical gradients and area use the cylindrical weight. The conjugation and normal-speed cancellation lead to the same product as (RH.5) up to constant units.

The common **target** is the formal Taylor solution of $\sqrt{\rho/b}\,Z$ in these variables, continued through the signed jets, as in RI6. Denote its leading term by $G(\theta)pq$. Thus $G=b^2 G_*$ from RA2. It is a complex pair, with $|G|>0$ and $\omega=[G,G']=\Im(\bar G G')$ having just the two simple zeros at $0,\pi$. Here prime means $\partial_\theta$. Angular inputs and outputs will be even. The actual fields need not start at this target. The calculations below identify a fixed principal map at the target. The estimates passing to actual fields are separate.

Use singular angular tests at the positive free degrees of each sector, with negative leading term
$$
               K_m[\psi]=r^{-m}\frac{\sin(m\phi)}{m}\psi(\theta)
                               +\text{higher terms}.
$$
Here $m=2,4,6,\ldots$ for the quadrant and $m=(2j+1)2/3$ for the reentrant sector, the latter set denoted by $\mathcal S$. Choose negative-branch free entries as specified below. Allow the use of non-normalized Green rows. In detail, in the deleted-tube Wronskian the top free coordinate enters with multiplier the angular opening, and all other terms involve lower free coordinates by finite angular differential operators, as in (RH.5) or K3. Divide the derivative identity by the number of moved sides, two in the symmetric reentrant calculation and one in the quadrant, and by the common nonzero factor from units and sign, so the leading boundary pairing has coefficient one in each case. This is an invertible triangular change of output coordinates using only the fixed jets. It can be used on all discrepancies and targets simultaneously. We need no subtractions between the negative branches in computing the products. All transposes below are bilinear angular transposes with respect to $d\theta$. Complex notation denotes a real pair, and all velocity functions are real.

For each row, the local formal derivative is read from the product on $I$ of the normal derivative of the target with the normal derivative of $K_m[\psi]$, both in the conjugated metric in these variables. The leading powers of the factors are $sG$ and $s^{-m-1}\psi$. A velocity $F(s,\theta)$ reads the coefficient of $s^d\log^j s$ by prescribing the corresponding moment $\int F s^d\log^j s\,ds$. Smooth metric factors may be evaluated using the same graph normalization as RP2. The target has no logarithms at any degree. A key issue is that the integer rows $m=2,6,\ldots$ of the two problems first give exactly the same ordinary terms. The first two such rows are separated below.

## JS2. Angular shifts and parity

We use unflattened Laurent calculations as in RH2 and LM2. For a normalized signed branch of degree $l$ write the initial term as $r^l\sin(l\phi)\psi/l$. It includes the negative tests with $l=-m$ and the regular positive branches used later. In the normal derivative, after factoring out $s^{l-1}$, the initial coefficient is $\psi$ and the relative shift one vanishes. The shift two is $-L_0\psi/[4(l+1)]$, and the shift three, whenever used below, is
$$
             -\frac{\sqrt2}{4(l+1)}\mathcal Y\psi
                          +d_l\psi,\qquad d_l\text{ real}.          \tag{JS.2}
$$
For shift two the same calculation as (RH.4) applies. We detail shift three at the even signed degrees where we use it, $l\ne -2$. The forcing in the angular equation of frequency $l+3$ is
$$
 \frac{\sqrt2}{2l}
              (c_{l-1}-c_{l+1}-s_{l+1}-s_{l-1})\mathcal Y\psi ,
      \quad c_j=\cos(j\phi),\quad s_j=\sin(j\phi).
$$
Use the two denominators $8(l+1),4(l+2)$ and add a multiple of $c_{l+3}-s_{l+3}$ to correct the side values. Indeed the alternating exchange parity of LM2 in the quadrant is $(-1)^{l/2+1}(-1)^j$ at shift $j$, since interchange reverses $q-p$ and the signed graph terms of degree $n$ differ by $(-1)^{n+1}$. In the reentrant angle use reflection symmetry and $l=2\bmod4$. These both give the indicated harmonic correction. At the first side its coefficient on $\mathcal Y\psi$ is minus the particular value there. Differentiating at that side gives
$$
 \frac{\sqrt2}{2l}\left\{
       -\frac{l-1}{8(l+1)}-\frac{l+1}{4(l+2)}
       +(l+3)\left(\frac1{8(l+1)}-\frac1{4(l+2)}\right)
                  \right\}=-\frac{\sqrt2}{4(l+1)} .
$$
The graph quartic correction contributes a real multiple of $\psi$. Normal projection, evaluation at the moved ray and using $s$ in place of $r$ give no further terms at these shifts. The slope is of order two, the radius changes relatively at order four, and the leading sine has zero second angular derivative on the straight side. These formulas apply also to the first three relative shifts of the highest log term at a given degree, when no new independent mode of that log power enters them. There differentiation in $\log r$ only lowers the power.

Thus the product moments at leading order and shift two, after transposition, give $G f$ and
$$
    D_l f=-\frac{L_0G}{12} f-\frac{L_0(G f)}{4(l+1)},\qquad
    [G,D_l f]=-\frac1{2(l+1)}
                       \left(\omega f'+\frac{l+4}{6}\omega'f\right).    \tag{JS.3}
$$
The regular target at shift two uses $l=2$ since its fourth harmonic is zero. Write $E_l f$ for the shift-three product. By (JS.2) applied to both factors,
$$
                    [G,E_l f]=\sqrt2 [G,D_l f] .                   \tag{JS.4}
$$
Terms parallel to $G$ in $E_l$ are kept when computing actual parallel components.

For even $m\ge8$ in the quadrant or integer $m\ge10$ in the reentrant calculation the relative-four log coefficient in the normalized singular normal derivative is a nonzero scalar $a_m/\gamma$, where $\gamma$ denotes the opening and $a_m$ is **the same** for a shared $m$. Indeed, with signed $l=-m$, the two side traces in the shift-four calculation of RH2 rescaled to the present variable give
$$
          \Delta_l^{\rm sc}
               =-\frac{b^2 l(l-2)(l+6)}{120(l+1)(l+3)} ,
           \qquad a_m=\frac{2(l+4)}l\,\Delta_l^{\rm sc}.           \tag{JS.5}
$$
For clarity the latter formula follows directly from (LM.3), whose $\mathcal Y$ terms cancel. For a shared degree the two ray errors agree in both openings and the angular projection to remove them gives $2/\gamma$ by RH2. For multiples of four in the quadrant the opposite error has the corresponding reversed sign, giving the same $2/\gamma$ by the two endpoint contributions against the Dirichlet sine. There is no relative-two resonance with nonzero obstruction. The shift-five log is absent. For the high rows used later the highest repeated logs through relative fifteen are treated in the joint angular inverse.

## JS3. The first positive logarithm at degree two

Consider the shared tests $m=2,6$. In the quadrant and the reentrant angle take the same Laurent branches through degree zero. Indeed the negative nonleading even steps before degree zero are compatible, including the degree $-2$ correction to the $-6$ branch since $\Delta_{-6}^{\rm sc}=0$. At degree zero the particular inversion uses no term linear in $\phi$ because the two ray values agree after the symmetric Laurent inversion. For an explicit common choice use the unflattened recurrence of RI2 for $m=6$ with no extra free $-2$ sine, and the relative-two solution of RH2 for $m=2$. At every degree through zero in RI2, the trigonometric terms are even or odd under $\phi\mapsto\phi+\pi$ according to the degree. Reflection in the opening $\alpha$ thus gives exactly the alternating exchange parity on the quadrant. This verifies the second endpoint also in the quadrant. In particular the ordinary products from the two problems coincide through exponent zero, inclusive.

Let $P_m^\gamma$ denote the differential operator on $\psi$ multiplying $s^2\log s$ in $s$ times the normalized singular normal derivative. We claim
$$
 \begin{split}
       P_2^\alpha-P_2^\beta&=d_{22}\mathrm{Id},\qquad
           d_{22}=(\alpha^{-1}-\beta^{-1})(-8b^2/15),\\
       P_6^\alpha-P_6^\beta&=D_{62},\qquad
       D_{62}=d_{62}\partial_\theta^4+O_3,\qquad
         d_{62}=(\alpha^{-1}-\beta^{-1})
                              (7/45+O(b^2))/16 .                 \tag{JS.6}
 \end{split}
$$
Here $O_j$ denotes a differential expression of order at most $j$ for fixed $b$. The highest coefficients are constant. First, (RI.6a) in [flow-integer-v2.md](flow-integer-v2.md) gives the same radial resonance operator on both sectors, since the $\sin(2\phi)$ source uses radial inversion. The remaining two-ray part differs by $2(l+4)\Delta_l^{\rm sc}/(l\gamma)$ with $l=-2$. This proves the first line. In particular there is no division by a fourth-order operator in this step.

For the second line use the computations (RI.2)–(RI.4) in their temporary radius $R=r/\sqrt2$, with $x=\partial_\theta^2+1/4$ as indeterminate and $B=b^2$. The forcing $F_8$ and first side value $T_8$ at the first positive resonant degree two are common through the angular orders under consideration. Indeed the first seven steps through degree one use the same Laurent choice where needed, and the seventh step does not enter degree eight. Terms from wall shifts at least five have at most two angular derivatives at this degree. The remaining coefficients are constants in $\theta$. Equation (RI.4) for either opening gives the normalized coefficient
$$
       \gamma^{-1}\left(\int_0^\gamma F_8\sin(2\phi)\,d\phi-4T_8\right).
$$
The integrand has only even frequencies. Its integral consists of the constant Fourier coefficient times $\gamma$ and a common other term, since the two openings differ by $\pi$. The first term cancels in the difference. By (RI.3) the remaining expression including $-4T_8$ has zero coefficients at $x^4,x^3$. We need its coefficient at $x^2$ as $B\to0$. For verification, (RI.2) at $B=0$ gives
$$
 \begin{split}
  [x^2] F_8={}&31/240-(31/80)c_4-(31/48)c_8\\
                 &\ - (17/15)s_2-(559/720)s_6+(1/8)s_{10},\\
  [x^2]T_8={}&7/192 .
 \end{split}
$$
One may obtain this line by the same finite recurrence as in [flow-integer-check.md](flow-integer-check.md). For example the coefficient of $x^2$ through degree four is the combination of evaluations at $0,1,2,3,4$ with weights $(35/24,-13/3,19/4,-7/3,11/24)$. The integrals against $1,c_4,c_8$ in the projection are $1,-1/3,-1/15$. The nonconstant Fourier contribution is thus $217/720$ before subtracting $4T_8$ and $7/45$ afterwards. The dependence on $B$ in this calculation is polynomial, and $R^8=r^8/16$ in the normalized relative order. This gives the second line of (JS.6).

There is a useful consequence for the **whole product** with the target. For moments at $(d,j)=(2,1),(4,1)$ the two shared rows $m=2,6$ receive respectively the operators
$$
               (P_m^\gamma)^{\mathsf t} X,\qquad
                     X=G f+D_{+2} h,                              \tag{JS.7}
$$
where $f,h$ are the two moment functions and the displayed expression gives their combined contribution. The first log coefficient starts a regular degree-two chain. There is no intervening relative-one term. The relative-two coefficient is exactly the regular degree-two shift in (JS.3). In the quadrant the free fourth sine at that log power is absent by the alternating exchange parity, and in the reentrant problem it is excluded by symmetry. These statements can also be seen by taking the top log coefficient in the equation and endpoint conditions. No higher log occurs through degree four in these branches. Thus the differential operator on the test acts first, before the regular shifts, which accounts for the order of composition in (JS.7).

## JS4. The second logarithm at degree ten

For $m=2,6$, let $R_m^\gamma$ be the operator multiplying $s^{10}\log^2 s$ in $s$ times the same normalized singular normal derivative. We prove that
$$
 \begin{split}
   (R_2^\alpha-R_2^\beta)&=a_2\partial_\theta^8+O_7,\\
   (R_6^\alpha-R_6^\beta)&=a_6\partial_\theta^{12}+O_{11},\\
       \lim_{b\downarrow0}a_2&\ne0,\qquad a_6=O(b^2) .           \tag{JS.8}
 \end{split}
$$
Here $a_2,a_6$ denote constants for this display and the next chapter only. They are unrelated to positive coefficients of an actual field.

First consider the first-log chain in these tests through positive degree six, in the unflattened variables. Write $C_j^{m,\gamma}$ for its free sine at $j=2,6$ in the ordinary polynomial convention of K1. It has no fourth free sine by parity or symmetry. There is no squared log through this order. To check it, after the first positive log at degree two its coefficient solves the regular homogeneous equation. The degree-four problem is compatible at relative two and the degree-six problem is compatible by (JS.5) with $l=2$. Thus no higher log is forced there. The same conclusion extends through degree nine, since the ordinary polynomial continuation through that degree is possible by the signed reflection of K1 and there is no new symmetric harmonic at eight. For the quadrant this calculation uses the alternating parity of the singular branch. More explicitly, for even correction degrees the first-log coefficient is symmetric under exchange and for odd degrees antisymmetric, by the signed graph and (JS.1). The new fourth and eighth sines would be antisymmetric. A polynomial at each degree has the symmetry for the reentrant angle exactly when it obeys this alternating exchange rule in the quadrant, since a rotation by $\pi$ changes its sign by parity. Thus the same polynomial chain works in both sectors for the given free inputs. This argument concerns polynomial solutions at the successive degrees. It assumes no continuation of an actual field through a wall.

The needed top angular orders are
$$
 \begin{split}
       C_m^{m,\gamma}
          &=-\frac{\mathcal Y^m}{2m^2 4^{m-1}((m-1)!)^2}
                                      +O_{2m-1},\\
      \operatorname{ord} C_j^{m,\gamma}&\le m+j-2\quad(j\ne m).
 \end{split}                                                       \tag{JS.9}
$$
Indeed the order $m+j$ comes only from the flat constant $\mathcal Y$ insertions, each costing two shifts. For the initial pole of order $m$ they give the polynomial
$$
      r^{-m}\frac{\sin(m\phi)}{m}
        \sum_{l=0}^{m-1}\frac{(m-l-1)!}{4^l l!(m-1)!}
                                         r^{2l}\mathcal Y^l
$$
before the radial resonance. Its first-log multiplier at $r^m$ is the negative of the last coefficient times $\mathcal Y/(2m)$. The flat chain remains on that same angular frequency also after the resonance. Thus the other free sine has no contribution of order $m+j$. There is no order $m+j-1$ either, as every non-flat term through these orders costs at least one extra shift and would require an even total number of derivatives for the constant low wall coefficients. More precisely a spatially variable side Taylor coefficient first costs at least five shifts, leaving at most $m+j-5$ derivatives. All other operators here are polynomials in $\mathcal Y$. We have used no extra free lower sine of maximal order in the negative recursions. These arguments include $C_2^{6,\gamma}$ computed in JS3.

The obstruction at degree ten for the first-log chain is a common operator $T_{10}(C_2^{m,\gamma},C_6^{m,\gamma})$ in the center convention of (T4), after the same constant change to our signed and sine coordinates in both sectors. In particular its dependence on the two free sines has respectively a fourth-order leading coefficient tending to a nonzero constant and an order-zero coefficient $O(b^2)$. To see this directly, in (T4) the coefficient of $A''''$ in $32 b^{10}T_{10}$ is $1/405+2b^2/567$ and the coefficient of the scaled sixth center value is $-128 b^2/105$. The second center value is a fixed nonzero multiple of the second sine. The sixth center value is a fixed nonzero multiple of the sixth sine plus an operator of order at most four on the second sine, whose highest coefficient remains bounded as $b\downarrow0$ by the regular recurrence through six and the fixed low jets. All terms with higher graph data in (T4) have order at most two on $A$. Converting the trace to $r$ in our units only uses fixed nonzero numerical factors. These facts give the claimed orders and limits for the obstruction.

A nonzero first-log obstruction at a resonance produces in the second log precisely the usual first-log correction divided by two. Indeed the radial operator on $r^j v(\log r)$ adds $2jv'+v''$ at that degree. The resonance projection for the common polynomial error on the two sides has the same nonzero numerical factor times $1/\gamma$ in the two openings by the endpoint calculation of RH2. The first-side normal derivative of the resulting degree-ten sine contributes its nonzero frequency. Thus
$$
           R_m^\gamma=\frac{c_*}{\gamma}\,
                         T_{10}(C_2^{m,\gamma},C_6^{m,\gamma})
$$
with the scaled trace convention just specified and $c_*\ne0$ the same for both angles. There is no contribution from a lower squared log to the normal or the coordinate change. By (JS.9) the top-order coefficients of these operators, apart from the factor $1/\gamma$, agree in both angles. At $m=2$ the second-sine route has a nonzero limit at order eight. The other route has order at most six. At $m=6$ the sixth-sine route has order twelve with coefficient $O(b^2)$ and the other route has order at most ten. This proves (JS.8).

Finally the contributions at $(10,2),(13,2)$ in the two shared rows $m=2,6$ are together
$$
             (R_m^\gamma)^{\mathsf t} Z_0,\qquad
                          Z_0=G f+E_{+10} h ,                    \tag{JS.10}
$$
where $f,h$ are the two corresponding moment functions. The next relative degree one of this second log is absent. Relative two is compatible, and there is no intervening new free term of this log power by parity. At relative three the highest log power has the standard shift-three calculation of (JS.2). This proves (JS.10), including the terms parallel to $G$. The regular parts added when passing from formal poles to physical derivatives require a separate annihilation check. It is given in the joint inverse and estimates below.
