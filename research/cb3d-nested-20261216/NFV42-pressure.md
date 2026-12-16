# NFV42-3. All-order pressure test of a closed through diagram

Use the regular, balanced, single-input through equations of NBC41-06. Work on an ordinary common disk, with coordinates $X=x_i(s),Y=x_j(s)$ on edge $e=ij$, and $a_i=x_i'\ne0$. No variation of the physical obstacles is assumed. The perturbations below test identities of the *homogeneous* through maps on arbitrary scalar data, which are available because the closed affine transfer in NBC41-06 is the identity. In particular the calculation is stronger in scope of allowed scalar test data than applying the original equation only to its two given entries. It does not add a second physical incidence.

Write $D=\partial_s$ and use the normal symbol convention of NFV42-2. The adjoint $^*$ is formal bilinear transpose, so $D^*=-D$; there is no complex conjugation. A normalized Volterra operator $I+\int K(s,r)$ has adjoint $I-\int K(r,s)$ in this algebra, by the normal-order rule. A zero strictly integral symbol with analytic kernel gives a zero kernel on the whole small bidisk, by Taylor expansion at the diagonal. This makes the operator identities below local, without boundary evaluation terms from an artificially chosen initial time.

## 1. The Riemann pairing

Let $G_{ij}$ now denote the **actual anchored** leg from scalar input in the $i$ slot to the evaluation on the edge, without the right-gauge change of NFV42-2. Write $R(X,Y;u,v)$ for the regular mixed Riemann function with value 1 on $X=u$ or $Y=v$. It satisfies the same mixed equation in both argument pairs, is symmetric under their interchange and is unchanged on simultaneously swapping the two slots in both pairs. These facts follow by the rectangular Volterra series: reversal of the two integration intervals changes no product of paired differentials, and $V(X-Y)=V(Y-X)$.

For any two edges $ij,il$ with the same first source, one has
\[
 G_{ij}D^{-1}G_{il}^*=
      \int R(x_i(s),x_j(s);x_i(r),x_l(r))\,dr .                      \tag{1}
\]
The kernel in (1) uses its regular $x_i(s)\simeq x_i(r)$ branch, with the transverse path corresponding to the common chart. For the equal-edge case only the local regular Riemann germ at the indicated two points is needed. Indeed $G_{ij}D^{-1}$ has kernel $R(x_i(s),x_j(s);x_i(r),T_i)$ by differentiating in the lower source of the ordinary leg. For a fixed transverse location $u$ the horizontal evolution from $t=T_i$ to $t=u$ has inverse the evolution from $u$ to $T_i$. This follows either from uniqueness of $\partial_t G=\partial_X^{-1}V(X-t)G$ in the normal symbols with identity initial condition, or by composition in the rectangle. Applying this inverse on the right of the integral kernel gives the transposed factor in (1): its correction is
\[
      \int_{x_i(r)}^{x_i(s)}
         R(x_i(s),x_j(s);v,T_i)
              \partial_v R(v,T_i;x_i(r),x_l(r))\,dv .
\]
The symmetry of $R$ identifies the derivative with the source derivative from the transposed $G_{il}$. In this formula the two endpoint transverse values are parameters. Thus they can be substituted at $s,r$ afterwards, as required. The change of variables in the displayed integral accounts for the $a_i$ factor at its running point. This proves (1). One can choose the regular branch at a common fixed test as in N129, since the source and endpoint first coordinates remain close. In particular for $e=ij$,
\[
                       G_{ij}D^{-1}G_{ij}^*
                         =G_{ji}D^{-1}G_{ji}^*.                     \tag{2}
\]

Take one vertex as root and propagate a scalar input by normalized through maps, setting $P_{\rm root}=I$. With $Q_e=G_{ij}P_i=G_{ji}P_j$, equation (2) implies
\[
         P_iD^{-1}P_i^*=D^{-1},\qquad
         Q_eD^{-1}Q_e^*=\int R(x_i(s),x_j(s);x_i(r),x_j(r))\,dr       \tag{3}
\]
by induction on the tree. Here and below $G_{ji}$ uses its own anchor and the transposed slot order.

Define the signed pressure operator on this scalar input by
\[
 S_e=a_i\left[\partial_X G_{ij}\,P_i-\partial_X G_{ji}\,P_j\right].
\]
The derivatives are in the independent evaluation argument before restriction. The first derivative is in the moving source slot of the evaluated solution and includes its leading differentiation. The second is only in the opposite slot of $G_{ji}$. This is the $x_i$ normal component of the unscaled difference field multiplied by $a_i$. The tangential derivative of its zero shows $S_e$ is unchanged on reversing $i,j$ and taking the difference in the new order. Put $T_e=Q_e^{-1}=I+\int U_e(s,r)\,dr$. Then
\[
                        S_e=T_e^*D .                               \tag{4}
\]
In fact multiply the displayed definition on the right by $D^{-1}Q_e^*$ and use (3) separately at the two ends. The first term is the first-coordinate derivative of the equal-edge Riemann kernel times $a_i$ **plus the identity** from the moving upper integration limit. The opposite-slot derivative of the transposed representation gives exactly the same integral, without an upper limit term. This proves $S_eD^{-1}Q_e^*=I$. Equivalently, differentiate (1) before substituting the first evaluation location, using $x_i^{-1}(X)$ for the first upper limit and keeping the other endpoint fixed. No assumption about pressure on a nonphysical affine comparison cell has entered (4).

## 2. Variation on a closed word

Let $\xi_i=\delta x_i$ in a differentiation commuting with $D$, preserving all the through-symbol identities. For example one may use the simultaneous translation $\xi_i=1$ or a reparametrization $\xi_i=a_i\varphi$. The differential-algebraic variations in §4 also have this property. Put $\eta_i=\xi_i/a_i$, and use the same notation for a scalar function and its multiplication operator. Then on every cycle
\[
              \sum_{i\to j}T_e\,(\eta_i-\eta_j)\,T_e^*=0 .            \tag{5}
\]
This is an exact identity of normalized integral operators, of unbounded Taylor order.

To verify it, varying an anchored trace on the edge gives
\[
 \delta G_{ij}=\xi_i \partial_X G_{ij}
                   +\xi_j\partial_Y G_{ij}-G_{ij}\eta_i D .
\]
Indeed the first two terms are the evaluation variation at fixed input function of $X$. Holding its pullback to $s$ fixed changes that input by $-\eta_i D$. Direct differentiation of the integral against $-\partial_u R\,du$ gives the same formula by parts, ignoring only the lower-bound term absent in the normal symbols. Equivalently this is the chain rule on input jets under coordinate change. Subtract the two differentiated representations of $Q_e$. The zero tangential derivative gives
\[
 T_e(\eta_i-\eta_j)S_e=B_i-B_j,\qquad
            B_i=P_i^{-1}\left(\eta_i D P_i-\delta P_i\right).
\]
Sum over a cycle and cancel $D$ on the right by (4). This proves (5).

For the translation example the derivative is available even if the original analytic profiles have no translational symmetry. Translating every $x_i$ and every $T_i$ by the same constant preserves the homogeneous kernels. With fixed $T_i$ instead, the anchored maps differ just by a vertexwise right factor, hence the closed identities remain valid. This uses the identity of the homogeneous operators on a whole input space. It is not a proposed translation of the true two obstacles relative to their incident wave.

## 3. End and interior tests for a freely varying scalar function

Suppose $\eta_i=\sum_{p=0}^d c_{ip}D^p\varphi$ is an admitted variation for arbitrary scalar $\varphi$, with analytic coefficients on a generic disk. Put $c_{ep}=c_{ip}-c_{jp}$ for the orientation, and $c_i=c_{id}$. Then
\[
 \sum_{i\to j} (c_i(r)-c_j(r))U_e(s,r)=0,\qquad
                  \sum_{i\to j}T_e(c_i-c_j)=0                        \tag{6}
\]
and
\[
 \sum_{e\ {\rm on}\ C}\sum_{p=0}^d(-\partial_t)^p
             \big(c_{ep}(t)U_e(s,t)U_e(r,t)\big)=0 .                 \tag{7}
\]
All these hold on the indicated independent-variable germs. To see this, the strictly integral kernel in (5) is the sum of
\[
 U_e(s,r)\eta_e(r)-\eta_e(s)U_e(r,s)
              -\int_r^s U_e(s,t)U_e(r,t)\eta_e(t)\,dt ,
 \qquad \eta_e=\eta_i-\eta_j .
\]
For each polynomial $\varphi$ the zero symbol gives zero kernel, and all the kernels continue on a common small bidisk. Take real segments in an ordinary local parameter. Polynomials are dense with their first $d$ derivatives among $C^d$ functions on the segment, by approximation of the last derivative and integration. Thus one may integrate by parts and compare endpoint distributions and the interior separately. The integral cannot contribute a derivative of order $d$ at an endpoint. Its interior terms give (7) and its top endpoint coefficient gives (6), with the multiplication terms in the second identity telescoping. Identity on a real interval suffices for the stated analytic germs.

As one check, write $p_i-p_j=(a_i+a_j)H(x_i-x_j)$ as in NFV42-2, using the leading terms of the ungauged-to-gauged vertex identification there. The diagonal value of $U_e$ is $r_e=p_i-a_i H(x_i-x_j)=p_j+a_j H(x_i-x_j)$ up to a common choice of origin. Thus (6) begins with another weighted cycle test. It contains all the Taylor orders in $s$ as well. In particular if a leading vector is constant on each of the two arcs cut by two consecutive active edges of a cycle but has different constants on the arcs, (6) forces equality of the two adjacent $T_e$. This is impossible for distinct opposite arguments with no affine edge of slope one. In fact equality of $Q_{ij},Q_{il}$ gives equality of $G_{ij},G_{il}$ by their common invertible right factor. Use NFV42-2 (4) in their common gauge. The first two coefficients force $H(x_i-x_j)=H(x_i-x_l)$ and $V(x_i-x_j)=V(x_i-x_l)$. For distinct opposite arguments the two differences must be opposites and have square $1/k^2$, giving a prohibited constant difference.

## 4. A differential independence consequence

Form the matrix $\mathcal B$ on the vertex columns with rows the cycle sums of weights
\[
                   \partial_s^h U_e(s,r)\big|_{s=r},\qquad h\ge0,
\]
meaning that a column vector $c$ is tested by $\sum_{i\to j}(c_i-c_j)$ times the indicated individual edge weights inside the sum. Rank is over the field of meromorphic germs and uses the finite column count. If the coordinate functions have differential transcendence degree $d_0$ over $\mathbb C$ with respect to $D$, then
\[
                              d_0\le n-\operatorname{rank}\mathcal B . \tag{8}
\]
Here differential independence of selected coordinates means algebraic independence of their entire families of derivatives including order zero. The consequence concerns analytic coordinate motions, not independent free shape perturbations of a physical field.

For clarity, an elementary construction of the required differential variations follows. Work in the differential field $K$ generated by the coordinates and their derivatives. Every coefficient of the anchored Volterra symbols and their inverses belongs to $K$. In fact the $n$th normal coefficient uses only the Taylor expansion of the regular Riemann function at equal first arguments, which is rational by N129 (2) and the finite-index property used in N161 (7). The derivatives of these coefficients and all finite tree products are still in $K$.

Over $K$ let $\mathcal P=K[D]$ denote scalar differential operators with coefficients on the left, with $Dg=gD+g'$. For every polynomial relation in the jets over the constants form its linearized row as an operator on the tuple $(\xi_i)$, and take their left module of row relations. This includes the derivatives of the relations. A finite echelon basis exists: in the first nonzero column choose an element of minimum order and divide on the left by canceling leading coefficients successively. Any nonzero remainder there would contradict minimality. Continue in the remaining columns on the submodule with that column zero. This gives $p$ pivot rows. The module of their solutions in operator columns has at least $n-p$ independent directions in the following concrete sense. Assign one free column a nonzero operator and the other free columns zero and solve the echelon equations backward. To solve $A X=B$, allowing right multiplication of the already solved column by a new nonzero operator, use a common nonzero right multiple of $A,B$ when $B\ne0$. Such a multiple exists by writing the coefficients of the multipliers on the right and comparing coefficients on the right: for multipliers of order at most $N$ there are $2N+2$ unknowns and at most $N+\max(\operatorname{ord}A,\operatorname{ord}B)+1$ equations over $K$, linear in those right coefficients. The ring has no zero divisors by leading order. Thus we obtain $n-p$ columns independent under right-operator combinations, as seen on their free positions.

One has $n-p\ge d_0$. Indeed through order $N$ the derivatives of the pivot linearizations give at least $pN-O(1)$ independent algebraic differential rows on the $n(N+1)$ ordinary jet differentials; in the echelon order the successive derivatives of every pivot row have distinct highest orders in its pivot column. Their vanishing in the space of field differentials follows from the chain rule on the true algebraic relations. The $d_0(N+1)$ differentials of the chosen independent coordinates and their derivatives are independent over $K$, by extension to a transcendence basis and characteristic-zero implicit differentiation. The dimension count proves the assertion.

Each solution column applied to arbitrary $\varphi$ gives a differentiation on the coordinate field into the field enlarged by its scalar test jets. Indeed it assigns consistent differentials to all polynomial expressions and hence fractions, and commutes with $D$ by construction. Thus it differentiates the actual symbol identities. Divide each row by $a_i$ to obtain the corresponding columns of $\eta_i$. Make their highest coefficient vectors independent over $K$ by ordinary order reduction. If a relation among leading vectors exists, pick a participating column of largest order and subtract a combination of the other participating columns multiplied on the right by operators of the necessary orders and leading coefficients. This lowers its order, preserving right independence. The sum of orders decreases, so the process terminates. The resulting $n-p$ leading vectors all lie in $\ker\mathcal B$ by (6), proving (8). Denominators in any chosen finite set of tests are nonzero on smaller ordinary disks. The leading-vector test is formal and does not require a path of genuine matched bodies.

## Scope

Equations (5)–(7) give simultaneous tests at independent times, including the correction integral in the middle variable. Even a maximal rank $n-1$ in (8) only forces differential algebraicity of all through positions relative to a clock when that clock is chosen to be one of them and the coefficient field is adjusted appropriately. It does not contradict arbitrary given real-analytic coordinate data. In particular one must not call the actual coordinate velocities algebraically independent, treat $\xi_i$ as arbitrarily variable independently, or apply the two-edge test when other edges in the cycle have nonzero differences of the leading vector. The argument does not furnish the integrated terminal charge bound.
