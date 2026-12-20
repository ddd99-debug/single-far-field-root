# Quantitative recovery from one real pressure law on the algebraic insertion

HM author estimate for the full shape correction at (D25). This concerns **one** real determinant on a real exposed wall patch, without assuming a small complex Dirichlet value on it. The finite recursion here needs both Cauchy orders of a comparison field, although only one scalar measurement is used. It yields an all-budget estimate for the perpendicular part of (10). The applications to the visible projected experiment use an additional argument in mirror-dense-projection-price.md.

## 1. Local quantitative assertion

Use a fixed body of (D25), the fixed comparison ball and the true physical pressure $q_T$ of (D1). Let $Y$ be any complex Helmholtz solution on this ball with supremum at most $M\ge2$, and suppose on a fixed smaller ball its supremum is at least $M^{-C_0}$ for a fixed $C_0$. On a fixed small open real neighborhood $\Gamma$ of the marked point in the tested wall,
$$
              \|[Y,q_T]\|_{L^2(\Gamma)}
                      \ge c\exp(-C\log M\,\log(2+\log M)).             \tag{Q1}
$$
Here and below the physical determinant is $[a,b]=\Im(\bar a b)$. Constants can depend on the fixed body, ball, patch and $C_0$. The positive parameter $T$ has been selected small enough after the ball as in (D1). Only the central pressure is fixed. Both real components of the comparison wave vary without a bandwidth constraint.

Set $x=T-q$, $t=x^{1/16}$, $u=s-m_0(q,\phi)$ as in §5 of mirror-dense-tests.md. In these variables
$$
                 U_*:=m-m_0=t^{97} D_*(t,\phi)                     \tag{Q2}
$$
with $D_*$ analytic near $t=0$ by (D25)–(D26). We use the symbol $U_*$ only for this shift, not for a physical field. Let $\mathcal A_i(u,x,\phi)$ be the two continued real components of $\sqrt h\,Y$ after any chosen constant invertible complex change of basis. They satisfy (D35) and each has norm $O(M)$ on a fixed polydisk about a small open subarc of the terminal graph. Apply the same basis change to the actual pressure derivative $\mathsf P$ and its model. Write as in (D27)
$$
 \pi_i=x^{-j_i}\mathsf P_i
   =b_i(x,\phi)+U_* B_i(x,\phi)+x^{\sigma+1} C_i(x^{1/4},\phi)
                            +O(x^{\sigma+1+3/4}),                   \tag{Q3}
$$
where $b_i^*(\phi)=b_i(0,\phi)\not\equiv0$, $B_i$ have at worst simple poles in $x$, $\sigma=97/16$, and
$$
           C_i(z,\phi)=\frac{L(A b_i^*)}{4}
                     \sum_{l=0}^2\frac{z^l}{\sigma+j_i+1+l/4} .
$$
The operator $L$ is the angular operator of (D27) with its varying terminal coefficient. The vector $\pi$ is holomorphic in $t,\phi$ near $t=0$. Indeed the actual backward equation in (D16) can be solved with terminal data $H(s,T)$ in the analytic parameter $t$ by writing each $b=T-v^{16}$ and $db=-16v^{15}dv$. The moving endpoint is analytic in $v,\phi$ there by (Q2). Use straight segments in $v$ from zero to small complex $t$, keeping $s$ in the same rectangle as in §3 of mirror-dense-transfer.md. The $N$ ordered outer variables give a bound $(16|t|^{16})^N/N!$ and the inner variation argument (D17) gives a local constant to the $N$th power divided by $N!$, since the endpoints have bounded local derivatives in $v,\phi$. These bounds pay for the angular Cauchy costs and give joint analytic convergence for small $t$. Uniqueness on the real segment identifies it with the actual continuation. Evaluating at the actual endpoint gives $\mathsf P$ analytic in $t$, and (Q3) on the real ray removes any possible poles from division by $x^{j_i}$. Thus (Q3) is also a Taylor order estimate.

Define the normalized Laurent series
$$
         \mathcal R=
          [\, (x^{-j_i}\mathcal A_i(U_*,x,\phi))_{i=1,2},\ \pi\,] .   \tag{Q4}
$$
It is the bilinear determinant after continuation, with an overall factor $x^{-j_1-j_2}$ and a constant basis factor. For $\delta=\|[Y,q_T]\|_{L^2(\Gamma)}$ sufficiently small, its coefficients satisfy on a fixed small angular disk
$$
                   \|[t^m]\mathcal R\|\le D\, C^{1+|m|},
                   \qquad D=C M^{1-\theta}\delta^\theta              \tag{Q5}
$$
for some $\theta>0$. To justify this first use the unnormalized determinant. On the real patch the continued derivative $u_s$ of the physical field is a known bounded nonzero scalar times the pressure pair by §3 of the transfer file, and the other pair has its density factor. Thus the unnormalized determinant has real $L^2$ norm at most $C\delta$. Its fixed complex-chart bounds are $O(M)$ by the actual pressure continuation (D16), the preceding terminal argument and the analytic comparison on the fixed ball. The propagation proof in §§4–5 of mirror-dense-tests.md applies to this holomorphic scalar function along exactly the same path, yielding a terminal polydisk bound $C M^{1-\theta}\delta^\theta$. One can start on any smaller real neighborhood and continue along the connected initial analytic patch first. Then the Cauchy estimate and the fixed power shift in (Q4) give (Q5).


## 2. Two independent rows for each comparison Cauchy coefficient

Write $\Pi_r$ for the projection of a Laurent series onto powers of $t$ congruent to $r$ modulo $4$. From the analytic implicit equation of (D26), $D_*$ is an analytic series in $t^4,t^{97}$ near zero. Put
$$
       D_0=\Pi_0 D_*,\qquad D_1=x^{-\sigma}\Pi_1 D_* .
$$
These are analytic in $t^4$ and
$$
               U_*=x^\sigma D_0+x^{2\sigma}D_1+O(x^{3\sigma}),
               \qquad D_0=A(1+t^4+t^8)+O(t^{16}) .
$$
Choose the constant component basis and one $r_*\in\{1,2\}$ so that the two vectors
$$
      b^*,\qquad c_*=[t^{4r_*}]\big(C(t^4,\phi)/D_0(t^4,\phi)\big)     \tag{Q6}
$$
are independent on a small complex angular disk with $A\ne0$. This is possible by the argument of (A12) applied in §3 of mirror-dense-algebraic.md. Explicitly, failure of both coefficients there to be independent of $b^*$ means both equations (A12) after multiplication by the nonzero factors. Unequal $j_i$ give the contradictory angular ODE with a double zero. Equal $j_i$ first put the leading pair on a fixed complex line by the same derivative identity, allowing a basis with unequal finite orders. Thus in some basis one determinant is a nonzero analytic function off the double zero of $A$. We may choose the disk about a nearby real angle within the path in (Q5), with both $A$ and that determinant bounded away from zero. All subsequent estimates use this disk or smaller ones with the same center.

Expand
$$
                  \mathcal A_i=\sum_{a,b\ge0} Y_{i,a,b}(\phi)\,u^a x^b .
$$
Use zero coefficients when $b<0$. The two Cauchy blocks for an integer $l\ge-\max j_i$ are
$$
 \begin{aligned}
       V_l&=(Y_{i,0,l+j_i})_{i=1,2},\qquad &&\text{weight }16l,\\
       W_l&=(Y_{i,1,l+j_i})_{i=1,2},\qquad &&\text{weight }16l+97 .
 \end{aligned}                                                       \tag{Q7}
$$
The weights are distinct. For coefficients in a power of $x$ in a Laurent series in $t$, $[x^\lambda]$ means $[t^{16\lambda}]$ at the listed exponents. Consider the following two observations assigned to each weight:
$$
\begin{array}{lll}
 V_l:&[x^l]\mathcal R,\qquad&
       [x^{l+\sigma+1+r_*/4}](\Pi_1\mathcal R/D_0),\\[2mm]
 W_l:&[x^{l+\sigma}]\mathcal R,\qquad&
       [x^{l+2\sigma+1+r_*/4}]
          \big((\Pi_2\mathcal R-x^\sigma(D_1/D_0)\Pi_1\mathcal R)/D_0^2\big).
\end{array}                                                         \tag{Q8}
$$

These are triangular in the weights. More precisely if all lower Cauchy blocks are zero, then the two observations in the respective rows of (Q8) equal
$$
             ([V_l,b^*],[V_l,c_*]),\qquad
             (A[W_l,b^*],[W_l,c_*]) .                              \tag{Q9}
$$
This assertion is formal and linear in the Cauchy coefficients. To verify it expand the shifted comparison at $u=0$ and divide its components by $x^{j_i+l}$, writing the resulting vector coefficients as $a_0,a_1,a_2,\ldots$ in powers of $u$. The recursion (D35) gives precisely the order estimate (A3). If lower blocks than $V_l$ vanish, then $a_0$ is analytic with value $V_l$ at zero, $a_1=O(x^{-6})$, $a_2=O(x^{-7})$. Since $u=U_*$, the series in degrees at least three has order at least $3\sigma-8$. As in the expansion (A8), with $F=[a_1,b]+[a_0,B]$, this gives
$$
 \Pi_1(x^{-l}\mathcal R)
       =x^\sigma D_0 F +x^{\sigma+1}[a_0,C]+O(x^{\sigma+1+3/4}).
$$
Terms quadratic in the shift to this order are in class $2$, and the order-zero coefficient of $x^{-l}\mathcal R$ is $[V_l,b^*]$. Dividing the displayed relation by $D_0$, the meromorphic $F$ has integral powers of $x$ and cannot enter the second coefficient of the first row of (Q8). This proves the first assertion.

If lower blocks than $W_l$ vanish then $a_0=O(x^7)$, $a_1$ is analytic with value $W_l$, and $a_2=O(x^{-1})$. The terms of degrees at least three now cost $O(x^{3\sigma-2})$. With the same $F$ and $G=[a_2,b]+[a_1,B]$, the expansion through errors $O(x^{2\sigma+1+3/4})$ is
$$
 \begin{aligned}
 \Pi_1(x^{-l}\mathcal R)&=x^\sigma D_0 F,\\
 \Pi_2(x^{-l}\mathcal R)&=x^{2\sigma}D_1 F+x^{2\sigma}D_0^2 G
                                   +x^{2\sigma+1}D_0[a_1,C] .
 \end{aligned}
$$
Indeed the discarded $x^{\sigma+1}[a_0,C]$ has order at least $\sigma+8>2\sigma+1+3/4$. This time the $D_1 F$ term must be removed even for **nonzero** observed data. The subtraction in (Q8) does exactly this. The integral powers of $G$ cannot enter the remaining fractional coefficient. Also $F(0)=[W_l,b^*]$. This proves (Q9). In both computations the error orders and the pure classes use the disjoint residue sets (A7). No bound on the component orders $j_i$ beyond finiteness is used.


## 3. Quantitative estimate for the triangular system

For any $N\ge2$ we claim on a smaller fixed angular disk
$$
                \|Y_{i,a,b}\|\le D(C N)^{C N},\qquad a+b\le N.        \tag{Q10}
$$
We give the dependence on the weight to avoid compounding a separate exponential loss at each coefficient.

First solve for the Cauchy blocks (Q7) through weight $16N+97$ in increasing order. Each observation (Q8) has norm bounded by $D C_1^{1+N}$ on the starting angular disk by (Q5), since the fixed multipliers in (Q8) have analytic Taylor bounds and the Laurent series has a fixed finite pole order. The contribution of the current block is the uniformly invertible matrix (Q9) by (Q6). By linearity the rest consists only of contributions of strictly lower blocks. This follows formally by assigning zero to the lower blocks and leaving all others free in (Q9). The comparison Taylor recursion (D35) is linear and defines the higher coefficients for arbitrary analytic Cauchy coefficients, so this triangular argument is valid coefficientwise without any global solvability assertion for arbitrary comparison waves.

Here is a bound for the contribution of a lower block of weight $w'$ to a row of weight $w>w'$. Use disks shrinking linearly with integer weight from the starting disk to a disk of half the radius at the top weight. The margin is at least $c(w-w')/N$, with constants allowed to depend on the fixed $j_i$. Let $\Lambda=97+16+8$, an upper bound for the increase in order of $t$ from the row weight to its coefficient in (Q8). A possible coefficient $Y_{i,a,b}$ used in (Q4) satisfies
$$
                 W_*=97 a +16(b-j_i)\le w+\Lambda .
$$
All remaining scalar multipliers in extraction, including the powers $D_*^a$, the analytic pressure coefficients and the inverses in (Q8), have cost bounded by
$$
                                C^{1+a+w+\Lambda-W_*}
$$
by Cauchy estimates, allowing a fixed larger $C$ for the finite projections and products. In particular $a+b=O(N)$.

Express $Y_{i,a,b}$ by successive use of (D35) down to a Cauchy coefficient $Y_{i,a',b'}$ with $a'=0,1$ contributing to this lower block. Put $L_*=(2a+b)-(2a'+b')$. In §6 of mirror-dense-tests.md it is proved directly from (D35) that each substitution lowers $2a+b$ by at least one, never increases $a+b$, and has at most $C N^2$ summands with analytic coefficient cost $C^{\text{weight drop}}$ up to an enlarged constant and polynomial factors in $N$. In fact the transverse degree strictly decreases too. Along every such path,
$$
                       W_*-w'=16 L_*+65(a-a') .
$$
It follows that $w+\Lambda-W_*$, $a$, and $L_*$ are all bounded by a fixed multiple of $w-w'$, since $w-w'\ge1$. The number of substitutions in a path is at most $L_*$. The angular differentiations of order at most two at each step can use a radius loss of size $c'/N$ per step by the available margin. This costs at most $C N^2$ per step by Cauchy estimates, including when derivatives hit the previously constructed expressions. Counting the $O(N^2)$ choices of starting $a,b$, the finitely many components and the choices along each path, the full contribution has norm at most
$$
                           (C N)^{C(w-w')}\, \|\text{block of weight }w'\|
$$
from its wider disk to the disk at weight $w$. This estimate only counts lower blocks. Same-weight and higher-block terms were evaluated or canceled exactly by (Q9).

Induction now gives $D(CN)^{C N}$ for all the Cauchy blocks through the stated top weight. For example absorb the at most $O(N)$ lower choices per step and the uniform matrix inverse by increasing the exponent per positive weight drop. The total possible drop along any path is $O(N)$, and the inhomogeneous cost $D C_1^{1+N}$ occurs once at the end of each path. With an additional fixed angular shrink, apply (D35) by the weight $2a+b$ once more through total degree $N$. Its Cauchy predecessors have already been bounded, and this final recursion costs at most a further $(CN)^{CN}$ by the proof of (D37). This proves (Q10).

## 4. From the jets to the pressure price

On a fixed smaller polydisk in $u,x,\phi$, the analytic bound on $\mathcal A$ and geometric summation give a Taylor tail at most $C M e^{-c N}$ past total degree $N$ in $u,x$. The coefficients through degree $N$ are bounded by (Q10). Thus on an open complex set reached within the fixed comparison ball the comparison pair has size at most
$$
                          C\big(D(CN)^{CN}+M e^{-c N}\big).
$$
The local analytic coordinates, the factor $\sqrt h$ and the constant basis are invertible. Propagate this bound to the smaller real ball of the hypothesis by the same finite-chain analytic estimate as in §4 of mirror-dense-tests.md. All real interior compact subsets have bounds on a fixed complex neighborhood of size $C M$ by the local Green formula and interior derivative estimates. The lower bound in §1 implies
$$
                       D(CN)^{CN}+M e^{-c N}\ge c_1 M^{-C_2}.
$$
Take $N=\lceil C_3\log M\rceil$ with $C_3$ large, making the second term at most half the right side. Substituting (Q5) proves (Q1).

This proof requires quantitative use of the complete true pressure. A single analytic scalar observation of the comparison value with an arbitrarily chosen direction on the real patch does not supply the two independent rows (Q6).

