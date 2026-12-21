Run_id: 20261221T135302Z_fb44014aa1bc. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the incident direction $e_z$ as above. Include the stated scaling to arbitrary frequency and direction. 
Use the same one-room model for two actual chambers of one fixed envelope. Prove Theorem RR below. In addition check PD included here for its notation and actual pressure continuation argument. RR uses PD2–4 locally only, with its own local positive graph assumption. Check the inhomogeneous frequency lemma, the restriction to retained scales and the comparison of two deformed inverses on shrinking boxes. No existence of a matching geometry asserted.
## RR3. Comparison in a common quadrant

Use two copies of the real quadrant charts of PD2 for $Q$ at $y=0$:
$$
     u=X+H_i(-Y,y),\qquad a=-Y+H(X,y).
$$
Use $y$ as third coordinate; the weak principal matrix at the origin is the identity after constant normalization. Denote the pulled solutions by $W_i$, and the real pulled equations by $\mathcal L_i W_i=0$ in divergence form, with their mass terms. The coefficients depend smoothly on the charts and their first derivatives. Their differences and all derivatives are flat at the point. Both solutions have zero values on $X=0$ and $Y=0$. Since $H_{i,u}(0,y)=0$, the $Y$ derivatives at $Y=0$ are $-\partial_a$ in physical chart coordinates. The normal derivative is this signed derivative times a common smooth nonvanishing factor, using the zero boundary value. Thus $W=W_1-W_2$ has zero Taylor series in value and in $Y$ derivative along $Y=0$ at the point. The equation
$$
                   \mathcal L_1 W=(\mathcal L_2-\mathcal L_1)W_2
                                                                    \tag{RR.12}
$$
has flat right side there. Solving for $W_{YY}$ and differentiating inductively in $Y$ proves that every derivative of $W$ vanishes there.

Here and below a subscript $i$ on the variable coefficient operators includes their volume density. With $R=R_N$, on $Y+|y|\le s\le R/4$ the first and second derivatives of $h$ are bounded by
$$
             C \big(e^{-N}(2s/R)^N\big)^{1/2} .                  \tag{RR.13}
$$
Indeed take the fourth root of the parenthesized bound as the step size in one-sided finite differences using polynomials exact through degree three, including mixed derivatives by directional polarization. To control this step uniformly, we restrict the indices as follows. **Use only indices with $R_N\ge N^{-2}$** throughout the proof of (RR.4). Dropped dyadic indices contribute at most $\sum 2^{-j}$. For the retained indices the ratio of step to $s$ is at most $C N^2 e^{-N/4}$, tending to zero. The stencils can point toward increasing $Y$; their Taylor errors after differentiation of order at most two are controlled by the bounded fourth derivatives times the step squared or smaller. This gives (RR.13). In particular, on a ball of radius $r_0=c_* R$ in the quadrant the right side of (RR.12) is bounded by $C e^{-cN}(|(X,Y,y)|/r_0)^{cN}$ with $c>0$, reducing $c_*$ if necessary. Only the corresponding fixed derivatives of $W_2$ are needed.

For clarity, the frequency lemma is applicable to (RR.12) even at the edge. First remove the mass of $\mathcal L_1$ by dividing $W$ by a positive local real solution $v$ of $\mathcal L_1v=0$ equal to one at the center. For example take the pullback of $\cos(X_{\rm phys,1}-X_{\rm center,1})$. The new weak gradient matrix is the old one multiplied by $v^2$ and the source is multiplied by $v$. In coordinates $x_1=X,x_2=Y,x_3=y$ denote this matrix by $A$. It equals identity on the edge in these arclength coordinates. Near $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ the correction
$$
    -x_i \zeta(x_i/x_{3-i})\,
          A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
with $\zeta$ smooth, one near zero and supported on $(-1/3,1/3)$. The quotient is $O(x_{3-i})$ with bounded derivatives. The corrections have disjoint collars, are $C^{1,1}$ with zero first derivatives along the edge by differentiation, and preserve both faces. Their near-identity change eliminates the mixed normal entries on each side by conjugation with its derivative followed by division by the Jacobian determinant. The transformed matrix is Lipschitz, still identity at zero. The scalar source is changed only by a bounded Jacobian factor and change of arguments. Extend the transformed function and source oddly across the two planes and reflect both indices of the matrix. The matrix stays Lipschitz by the vanishing entries, and the equation holds by testing against the doubly odd part. The reflected solution is $C^{1,1}$ since tangential derivatives of the zero trace vanish and the normal derivative is reflected evenly. It is flat in value at the center.

Choose a sufficiently small fixed multiple of $R$ as radius, now in the new coordinates. The source after rescaling satisfies the bound of RR2 by (RR.13) and the fixed bi-Lipschitz constants, reducing the multiple to absorb all constant factors inside powers. The rescaled Lipschitz bounds and solution and gradient bounds are uniform. By (RR.8) and return to the real quadrant,
$$
         \|W_1-W_2\|_{H^1(\{|(X,Y,y)|<c_3 R\})}
                               \le C e^{-c_4 N}.                 \tag{RR.14}
$$
Here use first the $L^2$ estimate, then interpolation on a scaled quarter ball with bounded higher derivatives, or the energy inequality for (RR.12) on a smaller ball with its two homogeneous faces. Fixed powers of $R^{-1}$ are absorbed on the retained indices.

## RR4. The tangent disk of the difference

A real flat estimate on the radius alone would not suffice. We prove the needed smallness on arcs reaching the tangent boundary. Take the same small real quadrant box for both comparisons near the point. With $t>0$ small, $\delta=\kappa\sqrt t$, use
$$
   f_t=\delta\eta(X/t)\beta(Y/(L\delta))\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\qquad
      |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
Here the smooth real cutoffs bounded by one equal one near $1,0,0$ and vanish outside $(1/2,2),[0,1),(-1,1)$ respectively. Choose $L$ large to ensure $|\nabla_{Y,y}f_t|<1/10$ and then $\kappa,c_0$ small. This is the localized version of PD2–4. The argument in $H$ lies in (RR.1) with margins comparable with $t$ in both complex variables. Its first derivatives are $O_L(\delta)$ by separating the quadratic term and using Cauchy on the cubic remainder. All higher fixed derivatives have polynomial bounds in $1/t$. The negative graph is used only on the real variables $-Y,y$.

For the extra cutoff in $y$ the principal blocks from the central identity matrix are
$$
      (1+h_1^t h_1)/d_1,\quad -h_1^t,\quad -h_1,\quad d_1\,\mathrm{Id},
 \qquad h_1=\lambda\nabla_{Y,y} f_t,\quad d_1=1+\lambda(f_t)_X .
$$
Weight the first variable by $|d_1|$. The real first entry is
$$
 (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
      2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1 .
$$
The real mixed entries are $O(c_0)$ and $\Re d_1=1+O(c_0)$, $|\Re\lambda||d_1|\le C c_0$. The errors from actual geometry are bounded in these weights by $C_L|d_1|\delta=O_L(\delta+\kappa^2)$, as in PD3. The real mass is bounded, absorbed by the $Y$-derivative on a small box. Thus the deformed operators $\mathcal L_{i,\lambda}$ have zero-boundary inverses from $H^{-1}$ to $H^1_0$ of polynomial norm in $1/t$. Use the actual lifts $W_i$ on all sides as in PD4 and denote the solutions by $W_{i,\lambda}$. For real $\lambda$ these are the physical compositions. They are holomorphic in $\lambda$, with all fixed smooth bounds polynomial in $1/t$ on half balls of radius comparable to $t$ about $(t,0,0)$ by the tangential estimates of PD4.

For $\sqrt t\le c_5 R$, with $c_5$ sufficiently small, the entire support of the change lies in the ball in (RR.14), with $Y+|y|\le R/4$. Write $D_i=W_{i,\lambda}-W_i$. We verify an important locality detail here. It is **not** generally true that $\mathcal L_{1,\lambda}-\mathcal L_{2,\lambda}$ is small throughout the fixed box. Therefore for the comparison use instead a box of side $C_L\delta$ about the point, $0<X,Y<C_L\delta,\ |y|<C_L\delta$, containing the support with a margin, chosen inside the same ball. Take the actual real lifts on its boundary. The inverse estimates hold there with the same polynomial bounds. The resulting holomorphic **readings** coincide with those on the fixed box by identity for real $\lambda$, so no analytic continuation is lost. On this box
$$
 \mathcal L_{1,\lambda}(D_1-D_2)=
       (\mathcal L_1-\mathcal L_{1,\lambda})W
     +[(\mathcal L_1-\mathcal L_{1,\lambda})
         -(\mathcal L_2-\mathcal L_{2,\lambda})]W_2
     +(\mathcal L_{2,\lambda}-\mathcal L_{1,\lambda})D_2 .
$$
The notation $D_i$ in this formula refers to the new box. The first term has $H^{-1}$ norm at most $C t^{-M}e^{-c_4 N}$ by (RR.14). The second and third have the same type of estimate by (RR.13), the polynomial bounds on the inverses and the explicit dependence of the weak coefficients on the two graphs and first derivatives. In particular their complex arguments on the positive side are identical. Hence
$$
                  \|W_{1,\lambda}-W_{2,\lambda}\|_{H^1}
                                  \le C t^{-M'} e^{-c_6N}.       \tag{RR.15}
$$
Use local interpolation in the rescaled half balls with sufficiently high polynomially bounded Sobolev norms to obtain this form of bound for any fixed number of derivatives at $(t,0,0)$, decreasing $c_6$ if necessary. The box side is much larger than $t$ for small $t$.

## RR5. Consequences of holomorphy

At $(t,0,0)$ the localized shift is constant in a neighborhood. Thus the $l$th $y$ derivative of the difference of the signed $Y$ derivatives gives the continuation $D_l(z)$ of that test in the physical $u$ variable at $y=0$, with $z=t+\lambda\delta$. These functions are well-defined by overlapping rectangles (an overlap also contains a real interval), in a disk $\Re z>D_1|z|^2$ after increasing $D_1$. They have at most polynomial growth at zero by the fixed-box bounds. On multiplying by an adequate power of $z$ one obtains bounded holomorphic functions there and, for each fixed $l$, from (RR.15) the bound
$$
    |z^{M_l}D_l(z)|\le C_l e^{-c_lN}
   \quad\text{for }\sqrt{\Re z}\le c_5 R_N
                      \quad(N\ \text{retained}).                 \tag{RR.16}
$$
This uses $t^{-1}\le C |z|^{-2}$. If such a function is nonzero take a sufficiently small positive $p$ with nonzero value there and $|z-p|\le p$ contained, except at zero, in the holomorphy disk. Normalize to modulus at most one. The integral on that circle of minus its log modulus is finite by the submean inequality on smaller concentric circles and Fatou's lemma. But on an upper arc at zero of length at least $c' R_N$ it is bounded below pointwise by $c'_l N$, for all large retained dyadic $N$, since $\Re z=|z|^2/(2p)$ there. Use layer integration over **value** intervals $[c'_l N/2,c'_l N]$, disjoint up to endpoints. The integral is therefore infinite by (RR.4), a contradiction. This handles arbitrary plateaux in the radii. All $D_l$ vanish, so all tangential $y$ derivatives of the conormal difference vanish on a real interval on the chosen meridian. The open face is analytic, and both conormals are real analytic there by local elliptic analytic boundary regularity with zero data. Thus $B_1=B_2$ throughout the connected open face.

For (RR.5) take $R=c'/(N\log N)$ for large $N$. At $s=R e^{-v}$, $v\ge0$, the reciprocal $1/(s\log(1/s))$ is bounded below by $c'' N e^v/(c'(1+v))$ for $N$ sufficiently large at fixed $c'$. Since $\inf_{v\ge0}e^v/(1+v)^2>0$, decreasing $c'$ gives (RR.3) and harmonic divergence on the dyadic indices. Under (RR.7) all increments through $\lfloor b/(s\log(1/s))\rfloor$ vanish on the region defining $m(s)$ for small enough $b>0$ and small $s$. Summing the remaining exponential tail gives (RR.5).

Finally if a completion matches the true plane, equality of far fields by Rellich identifies both totals on the envelope exterior. The common total has zero Dirichlet data there on both faces and hence is $Z$. Its two real components on the room are genuine Dirichlet solutions with conormals $g_1,g_2$ by interior regularity across $\Sigma$. They are smooth in the quadrant even at the edge because the original physical wall is smooth and the field is smooth up to it. Apply RR to each and its probe counterpart. A single strict discrepancy therefore implies (RR.6), as claimed. This comparison does not depend on there being only two modes in a putative replacement.
. Proof:
# theorem thm:rim_relative_quadrant

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the incident direction $e_z$ as above. Include the stated scaling to arbitrary frequency and direction. 
Use the same one-room model for two actual chambers of one fixed envelope. Prove Theorem RR below. In addition check PD included here for its notation and actual pressure continuation argument. RR uses PD2–4 locally only, with its own local positive graph assumption. Check the inhomogeneous frequency lemma, the restriction to retained scales and the comparison of two deformed inverses on shrinking boxes. No existence of a matching geometry asserted.
## RR3. Comparison in a common quadrant

Use two copies of the real quadrant charts of PD2 for $Q$ at $y=0$:
$$
     u=X+H_i(-Y,y),\qquad a=-Y+H(X,y).
$$
Use $y$ as third coordinate; the weak principal matrix at the origin is the identity after constant normalization. Denote the pulled solutions by $W_i$, and the real pulled equations by $\mathcal L_i W_i=0$ in divergence form, with their mass terms. The coefficients depend smoothly on the charts and their first derivatives. Their differences and all derivatives are flat at the point. Both solutions have zero values on $X=0$ and $Y=0$. Since $H_{i,u}(0,y)=0$, the $Y$ derivatives at $Y=0$ are $-\partial_a$ in physical chart coordinates. The normal derivative is this signed derivative times a common smooth nonvanishing factor, using the zero boundary value. Thus $W=W_1-W_2$ has zero Taylor series in value and in $Y$ derivative along $Y=0$ at the point. The equation
$$
                   \mathcal L_1 W=(\mathcal L_2-\mathcal L_1)W_2
                                                                    \tag{RR.12}
$$
has flat right side there. Solving for $W_{YY}$ and differentiating inductively in $Y$ proves that every derivative of $W$ vanishes there.

Here and below a subscript $i$ on the variable coefficient operators includes their volume density. With $R=R_N$, on $Y+|y|\le s\le R/4$ the first and second derivatives of $h$ are bounded by
$$
             C \big(e^{-N}(2s/R)^N\big)^{1/2} .                  \tag{RR.13}
$$
Indeed take the fourth root of the parenthesized bound as the step size in one-sided finite differences using polynomials exact through degree three, including mixed derivatives by directional polarization. To control this step uniformly, we restrict the indices as follows. **Use only indices with $R_N\ge N^{-2}$** throughout the proof of (RR.4). Dropped dyadic indices contribute at most $\sum 2^{-j}$. For the retained indices the ratio of step to $s$ is at most $C N^2 e^{-N/4}$, tending to zero. The stencils can point toward increasing $Y$; their Taylor errors after differentiation of order at most two are controlled by the bounded fourth derivatives times the step squared or smaller. This gives (RR.13). In particular, on a ball of radius $r_0=c_* R$ in the quadrant the right side of (RR.12) is bounded by $C e^{-cN}(|(X,Y,y)|/r_0)^{cN}$ with $c>0$, reducing $c_*$ if necessary. Only the corresponding fixed derivatives of $W_2$ are needed.

For clarity, the frequency lemma is applicable to (RR.12) even at the edge. First remove the mass of $\mathcal L_1$ by dividing $W$ by a positive local real solution $v$ of $\mathcal L_1v=0$ equal to one at the center. For example take the pullback of $\cos(X_{\rm phys,1}-X_{\rm center,1})$. The new weak gradient matrix is the old one multiplied by $v^2$ and the source is multiplied by $v$. In coordinates $x_1=X,x_2=Y,x_3=y$ denote this matrix by $A$. It equals identity on the edge in these arclength coordinates. Near $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ the correction
$$
    -x_i \zeta(x_i/x_{3-i})\,
          A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
with $\zeta$ smooth, one near zero and supported on $(-1/3,1/3)$. The quotient is $O(x_{3-i})$ with bounded derivatives. The corrections have disjoint collars, are $C^{1,1}$ with zero first derivatives along the edge by differentiation, and preserve both faces. Their near-identity change eliminates the mixed normal entries on each side by conjugation with its derivative followed by division by the Jacobian determinant. The transformed matrix is Lipschitz, still identity at zero. The scalar source is changed only by a bounded Jacobian factor and change of arguments. Extend the transformed function and source oddly across the two planes and reflect both indices of the matrix. The matrix stays Lipschitz by the vanishing entries, and the equation holds by testing against the doubly odd part. The reflected solution is $C^{1,1}$ since tangential derivatives of the zero trace vanish and the normal derivative is reflected evenly. It is flat in value at the center.

Choose a sufficiently small fixed multiple of $R$ as radius, now in the new coordinates. The source after rescaling satisfies the bound of RR2 by (RR.13) and the fixed bi-Lipschitz constants, reducing the multiple to absorb all constant factors inside powers. The rescaled Lipschitz bounds and solution and gradient bounds are uniform. By (RR.8) and return to the real quadrant,
$$
         \|W_1-W_2\|_{H^1(\{|(X,Y,y)|<c_3 R\})}
                               \le C e^{-c_4 N}.                 \tag{RR.14}
$$
Here use first the $L^2$ estimate, then interpolation on a scaled quarter ball with bounded higher derivatives, or the energy inequality for (RR.12) on a smaller ball with its two homogeneous faces. Fixed powers of $R^{-1}$ are absorbed on the retained indices.

## RR4. The tangent disk of the difference

A real flat estimate on the radius alone would not suffice. We prove the needed smallness on arcs reaching the tangent boundary. Take the same small real quadrant box for both comparisons near the point. With $t>0$ small, $\delta=\kappa\sqrt t$, use
$$
   f_t=\delta\eta(X/t)\beta(Y/(L\delta))\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\qquad
      |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
Here the smooth real cutoffs bounded by one equal one near $1,0,0$ and vanish outside $(1/2,2),[0,1),(-1,1)$ respectively. Choose $L$ large to ensure $|\nabla_{Y,y}f_t|<1/10$ and then $\kappa,c_0$ small. This is the localized version of PD2–4. The argument in $H$ lies in (RR.1) with margins comparable with $t$ in both complex variables. Its first derivatives are $O_L(\delta)$ by separating the quadratic term and using Cauchy on the cubic remainder. All higher fixed derivatives have polynomial bounds in $1/t$. The negative graph is used only on the real variables $-Y,y$.

For the extra cutoff in $y$ the principal blocks from the central identity matrix are
$$
      (1+h_1^t h_1)/d_1,\quad -h_1^t,\quad -h_1,\quad d_1\,\mathrm{Id},
 \qquad h_1=\lambda\nabla_{Y,y} f_t,\quad d_1=1+\lambda(f_t)_X .
$$
Weight the first variable by $|d_1|$. The real first entry is
$$
 (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
      2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1 .
$$
The real mixed entries are $O(c_0)$ and $\Re d_1=1+O(c_0)$, $|\Re\lambda||d_1|\le C c_0$. The errors from actual geometry are bounded in these weights by $C_L|d_1|\delta=O_L(\delta+\kappa^2)$, as in PD3. The real mass is bounded, absorbed by the $Y$-derivative on a small box. Thus the deformed operators $\mathcal L_{i,\lambda}$ have zero-boundary inverses from $H^{-1}$ to $H^1_0$ of polynomial norm in $1/t$. Use the actual lifts $W_i$ on all sides as in PD4 and denote the solutions by $W_{i,\lambda}$. For real $\lambda$ these are the physical compositions. They are holomorphic in $\lambda$, with all fixed smooth bounds polynomial in $1/t$ on half balls of radius comparable to $t$ about $(t,0,0)$ by the tangential estimates of PD4.

For $\sqrt t\le c_5 R$, with $c_5$ sufficiently small, the entire support of the change lies in the ball in (RR.14), with $Y+|y|\le R/4$. Write $D_i=W_{i,\lambda}-W_i$. We verify an important locality detail here. It is **not** generally true that $\mathcal L_{1,\lambda}-\mathcal L_{2,\lambda}$ is small throughout the fixed box. Therefore for the comparison use instead a box of side $C_L\delta$ about the point, $0<X,Y<C_L\delta,\ |y|<C_L\delta$, containing the support with a margin, chosen inside the same ball. Take the actual real lifts on its boundary. The inverse estimates hold there with the same polynomial bounds. The resulting holomorphic **readings** coincide with those on the fixed box by identity for real $\lambda$, so no analytic continuation is lost. On this box
$$
 \mathcal L_{1,\lambda}(D_1-D_2)=
       (\mathcal L_1-\mathcal L_{1,\lambda})W
     +[(\mathcal L_1-\mathcal L_{1,\lambda})
         -(\mathcal L_2-\mathcal L_{2,\lambda})]W_2
     +(\mathcal L_{2,\lambda}-\mathcal L_{1,\lambda})D_2 .
$$
The notation $D_i$ in this formula refers to the new box. The first term has $H^{-1}$ norm at most $C t^{-M}e^{-c_4 N}$ by (RR.14). The second and third have the same type of estimate by (RR.13), the polynomial bounds on the inverses and the explicit dependence of the weak coefficients on the two graphs and first derivatives. In particular their complex arguments on the positive side are identical. Hence
$$
                  \|W_{1,\lambda}-W_{2,\lambda}\|_{H^1}
                                  \le C t^{-M'} e^{-c_6N}.       \tag{RR.15}
$$
Use local interpolation in the rescaled half balls with sufficiently high polynomially bounded Sobolev norms to obtain this form of bound for any fixed number of derivatives at $(t,0,0)$, decreasing $c_6$ if necessary. The box side is much larger than $t$ for small $t$.

## RR5. Consequences of holomorphy

At $(t,0,0)$ the localized shift is constant in a neighborhood. Thus the $l$th $y$ derivative of the difference of the signed $Y$ derivatives gives the continuation $D_l(z)$ of that test in the physical $u$ variable at $y=0$, with $z=t+\lambda\delta$. These functions are well-defined by overlapping rectangles (an overlap also contains a real interval), in a disk $\Re z>D_1|z|^2$ after increasing $D_1$. They have at most polynomial growth at zero by the fixed-box bounds. On multiplying by an adequate power of $z$ one obtains bounded holomorphic functions there and, for each fixed $l$, from (RR.15) the bound
$$
    |z^{M_l}D_l(z)|\le C_l e^{-c_lN}
   \quad\text{for }\sqrt{\Re z}\le c_5 R_N
                      \quad(N\ \text{retained}).                 \tag{RR.16}
$$
This uses $t^{-1}\le C |z|^{-2}$. If such a function is nonzero take a sufficiently small positive $p$ with nonzero value there and $|z-p|\le p$ contained, except at zero, in the holomorphy disk. Normalize to modulus at most one. The integral on that circle of minus its log modulus is finite by the submean inequality on smaller concentric circles and Fatou's lemma. But on an upper arc at zero of length at least $c' R_N$ it is bounded below pointwise by $c'_l N$, for all large retained dyadic $N$, since $\Re z=|z|^2/(2p)$ there. Use layer integration over **value** intervals $[c'_l N/2,c'_l N]$, disjoint up to endpoints. The integral is therefore infinite by (RR.4), a contradiction. This handles arbitrary plateaux in the radii. All $D_l$ vanish, so all tangential $y$ derivatives of the conormal difference vanish on a real interval on the chosen meridian. The open face is analytic, and both conormals are real analytic there by local elliptic analytic boundary regularity with zero data. Thus $B_1=B_2$ throughout the connected open face.

For (RR.5) take $R=c'/(N\log N)$ for large $N$. At $s=R e^{-v}$, $v\ge0$, the reciprocal $1/(s\log(1/s))$ is bounded below by $c'' N e^v/(c'(1+v))$ for $N$ sufficiently large at fixed $c'$. Since $\inf_{v\ge0}e^v/(1+v)^2>0$, decreasing $c'$ gives (RR.3) and harmonic divergence on the dyadic indices. Under (RR.7) all increments through $\lfloor b/(s\log(1/s))\rfloor$ vanish on the region defining $m(s)$ for small enough $b>0$ and small $s$. Summing the remaining exponential tail gives (RR.5).

Finally if a completion matches the true plane, equality of far fields by Rellich identifies both totals on the envelope exterior. The common total has zero Dirichlet data there on both faces and hence is $Z$. Its two real components on the room are genuine Dirichlet solutions with conormals $g_1,g_2$ by interior regularity across $\Sigma$. They are smooth in the quadrant even at the edge because the original physical wall is smooth and the field is smooth up to it. Apply RR to each and its probe counterpart. A single strict discrepancy therefore implies (RR.6), as claimed. This comparison does not depend on there being only two modes in a putative replacement.

## proof
# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

## PD2. Two real quadrants and a localized complex change

Use a small box $0<X<R,\ 0<Y<R,\ \theta\in\mathbb R/(2\pi\mathbb Z)$ and one of the two charts
$$
       u=X+H(\sigma Y,\theta),\qquad
       a=\sigma Y+H(X,\theta),\qquad
       \sigma=1\ (E),\quad -1\ (Q).
$$
These are true smooth real quadrant charts by the first jets. The fields have finite local energy and zero Dirichlet values on the two adjacent sides $X=0$ and $Y=0$. In $(u,a,\theta)$ the gradient matrix of the weak Helmholtz equation is $\operatorname{diag}(\rho,\rho,\rho^{-1})$ and the mass density is $\rho=b+(u+a)/\sqrt2$. Write $A(X,Y,\theta),m(X,Y,\theta)$ for their pullbacks by the real chart. For example with Jacobian $J$ the first matrix is
$\sigma\det J\, J^{-1}\operatorname{diag}(\rho,\rho,\rho^{-1}) J^{-t}$.
Use the algebraic extension in $X$, with no complex conjugation in the coefficients. Put $A_0=\operatorname{diag}(b,b,b^{-1})$.

Write $p=2$ in the general case and $p=3$ under the stronger graph estimate. Fix $t>0$ small. Let $\delta=\kappa t^{2/(p+1)}$, $\kappa>0$ a small fixed constant. Put
$$
  f(X,Y)=\delta\,\eta(X/t)\,\beta(Y/(L\delta)),
$$
where $\eta,\beta$ are real smooth cutoffs, between zero and one, $\eta=1$ near 1 with support in $(1/2,2)$ and $\beta=1$ near zero, supported for $Y/(L\delta)<1$. First choose $L$ large so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. In the box use
$$
      X\mapsto Z_\lambda=X+\lambda f(X,Y),\qquad
      |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1               \tag{PD.4}
$$
leaving $Y,\theta$ unchanged. For real parameters in this range we have a diffeomorphism of the box to itself, fixed on the two far sides and $X=0$, preserving $Y=0$. Choose $c_0$ small. On the support, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. Hence (PD.1) holds with room for disks of radius $c' t$ in both arguments about each such point with real $\theta$ for small $t$, choosing $\kappa$ sufficiently small also in the $p=3$ case. Cauchy estimates give
$$
 |\partial_z H|+|\partial_\theta H|
      \le C (t+\delta)^p/t,
 \quad
 \|A(Z_\lambda,Y,\theta)-A_0\|+|m(Z_\lambda,Y,\theta)-b|
      \le C\big((t+\delta)^p/t+L\delta\big).                       \tag{PD.5}
$$
The $Y$ arm is evaluated only on the real line. Its first derivatives are $O(Y)$ and its value is $O(Y^2)$. Derivatives of every fixed order in the three real coordinates of these coefficients grow at most polynomially in $1/t$ by the same estimates and ordinary smoothness of the $Y$ arm.

## PD3. Coercivity in the deformed variables

Apply the algebraic change with Jacobian
$$
       J_f=\begin{pmatrix}d&h&0\\0&1&0\\0&0&1\end{pmatrix},
       \qquad d=1+\lambda f_X,\quad h=\lambda f_Y .
$$
The new gradient matrix and mass are
$$
    A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},\qquad
    m_\lambda=d m(Z_\lambda,Y,\theta).
$$
One must check ellipticity even where $|d|\gg1$. For $\lambda=i\tau$ the real part of the principal matrix with $A$ replaced by $A_0$ is diagonal,
$$
      \operatorname{diag}\big(
       b(1-\tau^2 f_Y^2)/|d|^2,\ b,\ b^{-1}\big).
$$
This is also its Hermitian part since the matrix is symmetric. For $\lambda=\lambda_0+i\tau$ the real part from $A_0$ has first entry
$$
 b\,\frac{(1+(\lambda_0^2-\tau^2)f_Y^2)\Re d
                       +2\lambda_0\tau f_Y^2\Im d}{|d|^2},
$$
off-diagonal entry $-b\lambda_0 f_Y$, and other diagonal entries $b\Re d,b^{-1}\Re d$. Since $|\lambda_0|(1+|f_X|)\le C c_0$ for small $t$, it still dominates $c_b\operatorname{diag}(|d|^{-2},1,1)$ by taking $c_0$ small. The matrix error in these weights is bounded by
$$
 C |d| \|A-A_0\|
       \le C (1+\delta/t)((t+\delta)^p/t+L\delta),
$$
because $J_f^{-t}\operatorname{diag}(|d|,1,1)$ has bounded norm. The bound can be made arbitrarily small, first fixing $\kappa$ small and then $t$ small, since $\delta^{p+1}/t^2=\kappa^{p+1}$ and $\delta^2/t\le\kappa^2$ for $t<1$. The real part of the mass is bounded by the same calculation and bounded $\Re d$. Outside the support use the unchanged real coefficients. Choose the box size $R$ small so that the mass term is absorbed by the $Y$-derivative on zero-boundary tests using one-dimensional Poincaré. This proves coercivity on $H^1_0$ of the box with periodic angle, with inverse bound polynomial in $1/t$ in the ordinary energy norm. Smallness choices are compatible: the constants in the local estimates are bounded on a previously fixed chart, and shrinking $R$ only requires using smaller $t$ afterward.

## PD4. From the local inverse to the conormal

Take any one of the four real fields $Z_l,v_l$ in its own box. Use the actual field in the real chart as the fixed $H^1$ lift of the box boundary values. The coefficients in PD3 are holomorphic functions of $\lambda$ with values in the bounded coefficients on the real box, by the disk margins and the explicit formula. Solving for the difference with the lift on the zero-boundary space gives an $H^1$-valued holomorphic family $W_\lambda$ by local inverse series, of norm bounded by a polynomial in $1/t$. For real $\lambda$ in (PD.4) it is exactly the transformation of the actual field, by the weak change of variables and uniqueness. All far-side data stay unchanged and the other two data are zero. This local inversion has no spectral assumption on the full room.

Near $(t,0,\theta)$ the solutions are smooth up to the flat zero boundary $Y=0$. On half balls of radii comparable to $t$, separated from $X=0$, the bounds on all fixed derivatives are at most polynomial in $1/t$ uniformly on (PD.4). Indeed use tangential difference quotients in $X,\theta$ with nested cutoffs of derivative $O(1/t)$, testing the differentiated equation against the cutoff square times the differentiated unknown. The inverse ellipticity constant, coefficient norms through each fixed order and inverse cutoff margins are polynomially bounded by PD2–PD3. All gradient terms with differentiated coefficients use previously bounded derivatives, and a first differentiated $L^2$ norm is controlled by the preceding gradient norm. Absorption therefore costs only a fixed additional power at each finite step. The missing double $Y$ derivatives follow by solving the equation for $\partial_Y^2$ since $\Re (A_\lambda)_{YY}$ is uniformly positive, and higher ones by repeated differentiation in increasing normal order. Scaled Sobolev embedding gives the asserted bounds, also for fixed angular derivatives of the resulting conormal. The evaluations of these derivatives are holomorphic in $\lambda$: approximate them by tests in the half balls, using the uniform higher estimates for local uniform convergence.

At $(t,0,\theta)$ the real change has $f=\delta$ and $f_Y=0$, and $\partial_Yu=0$, $\partial_Ya=\sigma$ at the boundary in the original quadrant map. Thus
$$
        \sigma\partial_Y W_\lambda(t,0,\theta)
       =\partial_a W^{\rm phys}(t+\lambda\delta,
                          H(t+\lambda\delta,\theta),\theta)
$$
for real $\lambda$, writing $W^{\rm phys}$ for the corresponding field in $(u,a,\theta)$. Its derivative in direction $\nu$ is this expression times
$$
        \big(1+H_u^2+\rho^{-2}H_\theta^2\big)^{1/2}
$$
by the boundary condition, with positive sign since $E$ is on the side $a>H$. The factor extends on (PD.4) by (PD.5) with its branch near one. Thus the measured conormal extends to the rectangles
$|\Re z-t|<c_0 t$, $|\Im z|<\delta$. Every pair of overlapping rectangles intersects on the real line, so the functions agree by uniqueness. Their union covers (PD.3) with exponent $(p+1)/2$ for sufficiently large $D'$ and small $r'$. The polynomial bounds in $1/t$ imply polynomial bounds in $1/|z|$ there since $\Re z\ge D'|z|^{(p+1)/2}$. This proves the continuation. The angular parameter and all its real derivatives are retained.

## PD5. Zeros and the borderline weight

Put $\zeta(w)=w-w^{5/4}$ using the principal branch for $\Re w>0$. For all sufficiently small $w$ in this half-plane the image is inside (PD.3) for either exponent. Indeed in fixed narrow sectors next to the two imaginary rays the real part of $w^{5/4}$ is negative with magnitude at least $c|w|^{5/4}$, and in the remaining sector $\Re w\ge c|w|$. Moreover $|\zeta(w)|\asymp |w|$, and on the short positive interval $\zeta$ increases with derivative bounded above and below by positive constants. Take a small disk $|w-h|<h$, $h>0$, mapped into this region. A real meridian discrepancy gives a bounded holomorphic function there after composition with $\zeta$ and multiplication by $w^N$ with a sufficiently large fixed integer $N$. The same is true for every fixed finite collection of angular derivatives by increasing $N$.

If the resulting function is not identically zero, choose a center with nonzero value (decrease $h$ if needed). If its supremum is at most $M$ and center modulus is $m>0$, then all the positive zeros $u_i=\zeta(w_i)$ for $0<w_i<h/2$ satisfy
$$
       \sum_i m_i u_i\le
       \sum_i m_i w_i\le h\log(M/m).                            \tag{PD.6}
$$
In fact on the unit disk with coordinate $(w-h)/h$ divide by any finite collection of zero Blaschke factors, respecting multiplicities. By the maximum principle on circles approaching radius one, the quotient has the same upper bound. Evaluate at the center and use $-\log(1-w_i/h)\ge w_i/h$. Thus (PD.2) forces meridian identity. The two fields have real analytic conormals on the open analytic arm by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. In particular identity on the set of meridians in PD1 gives identity on the connected open face, first by angular analyticity for fixed small radii and then by continuation on the surface.

For uniformity in angle suppose one discrepancy is nonzero on the open face. It cannot be identically zero on the open collar by analyticity. Take one fixed small positive radius where its analytic angular function is nonzero as a function. Meridians of identity belong to its finite zero set. Near any such angle $\theta_0$ divide the discrepancy by $(\theta-\theta_0)^k$, where $k$ is the first angular derivative order for which the meridian function is not identically zero. This $k$ is finite by the chosen radius, and lower derivatives vanish also on the continuation by holomorphic identity. Taylor's integral formula in the real angle and PD4 give the same polynomial growth for the quotient with a possibly increased exponent. At the central angle this quotient has a nonzero meridian function. Hence after choosing $h$ with nonzero center evaluation, (PD.6) has a uniform bound on a neighborhood by continuity and the uniform upper bounds. Near every other angle apply the same argument with $k=0$. Take a finite cover and the smallest of the resulting positive collars. This proves the uniform necessary bound when one discrepancy is nonzero.

## PD6. Returning to the actual pure incident wave

When both pressure equalities hold on $\Sigma$, glue $v_1+i v_2$ on $Q$ to $Z$ on $E$. The traces are both zero and the same-direction normal derivatives agree. The combined function belongs locally to the energy space with zero physical trace on $I$ and $M\Sigma$. This follows from trace gluing on the smooth interface and integration of first derivatives on the two Lipschitz pieces, the edges being surface null. Compact interior tests in $G_A$ avoid the edge on $\partial A$, so Green's identity gives the homogeneous equation throughout $G_A$. The outgoing condition is that of $Z-e^{iz_{\rm phys}}$ outside a ball. Uniqueness gives the actual $U_A$. By reflection the analogous solution for $MA$ agrees with it on $E$ since $Z$ is mirror even by the same exterior uniqueness. Thus all observed complex amplitudes agree. The individual materials are legal by hypothesis and unequal because $Q$ is nonempty. For prescribed $k,d$ choose a rotation $P e_z=d$ and scale the bodies by $k^{-1}P$. The fields are evaluated at $kP^\top X$, preserving unit incident coefficient, with the FF4 amplitudes transformed to $k^{-1}F(P^\top\omega)$. The density hypothesis has not been realized here.


## RR3. Comparison in a common quadrant

Use two copies of the real quadrant charts of PD2 for $Q$ at $y=0$:
$$
     u=X+H_i(-Y,y),\qquad a=-Y+H(X,y).
$$
Use $y$ as third coordinate; the weak principal matrix at the origin is the identity after constant normalization. Denote the pulled solutions by $W_i$, and the real pulled equations by $\mathcal L_i W_i=0$ in divergence form, with their mass terms. The coefficients depend smoothly on the charts and their first derivatives. Their differences and all derivatives are flat at the point. Both solutions have zero values on $X=0$ and $Y=0$. Since $H_{i,u}(0,y)=0$, the $Y$ derivatives at $Y=0$ are $-\partial_a$ in physical chart coordinates. The normal derivative is this signed derivative times a common smooth nonvanishing factor, using the zero boundary value. Thus $W=W_1-W_2$ has zero Taylor series in value and in $Y$ derivative along $Y=0$ at the point. The equation
$$
                   \mathcal L_1 W=(\mathcal L_2-\mathcal L_1)W_2
                                                                    \tag{RR.12}
$$
has flat right side there. Solving for $W_{YY}$ and differentiating inductively in $Y$ proves that every derivative of $W$ vanishes there.

Here and below a subscript $i$ on the variable coefficient operators includes their volume density. With $R=R_N$, on $Y+|y|\le s\le R/4$ the first and second derivatives of $h$ are bounded by
$$
             C \big(e^{-N}(2s/R)^N\big)^{1/2} .                  \tag{RR.13}
$$
Indeed take the fourth root of the parenthesized bound as the step size in one-sided finite differences using polynomials exact through degree three, including mixed derivatives by directional polarization. To control this step uniformly, we restrict the indices as follows. **Use only indices with $R_N\ge N^{-2}$** throughout the proof of (RR.4). Dropped dyadic indices contribute at most $\sum 2^{-j}$. For the retained indices the ratio of step to $s$ is at most $C N^2 e^{-N/4}$, tending to zero. The stencils can point toward increasing $Y$; their Taylor errors after differentiation of order at most two are controlled by the bounded fourth derivatives times the step squared or smaller. This gives (RR.13). In particular, on a ball of radius $r_0=c_* R$ in the quadrant the right side of (RR.12) is bounded by $C e^{-cN}(|(X,Y,y)|/r_0)^{cN}$ with $c>0$, reducing $c_*$ if necessary. Only the corresponding fixed derivatives of $W_2$ are needed.

For clarity, the frequency lemma is applicable to (RR.12) even at the edge. First remove the mass of $\mathcal L_1$ by dividing $W$ by a positive local real solution $v$ of $\mathcal L_1v=0$ equal to one at the center. For example take the pullback of $\cos(X_{\rm phys,1}-X_{\rm center,1})$. The new weak gradient matrix is the old one multiplied by $v^2$ and the source is multiplied by $v$. In coordinates $x_1=X,x_2=Y,x_3=y$ denote this matrix by $A$. It equals identity on the edge in these arclength coordinates. Near $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ the correction
$$
    -x_i \zeta(x_i/x_{3-i})\,
          A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
with $\zeta$ smooth, one near zero and supported on $(-1/3,1/3)$. The quotient is $O(x_{3-i})$ with bounded derivatives. The corrections have disjoint collars, are $C^{1,1}$ with zero first derivatives along the edge by differentiation, and preserve both faces. Their near-identity change eliminates the mixed normal entries on each side by conjugation with its derivative followed by division by the Jacobian determinant. The transformed matrix is Lipschitz, still identity at zero. The scalar source is changed only by a bounded Jacobian factor and change of arguments. Extend the transformed function and source oddly across the two planes and reflect both indices of the matrix. The matrix stays Lipschitz by the vanishing entries, and the equation holds by testing against the doubly odd part. The reflected solution is $C^{1,1}$ since tangential derivatives of the zero trace vanish and the normal derivative is reflected evenly. It is flat in value at the center.

Choose a sufficiently small fixed multiple of $R$ as radius, now in the new coordinates. The source after rescaling satisfies the bound of RR2 by (RR.13) and the fixed bi-Lipschitz constants, reducing the multiple to absorb all constant factors inside powers. The rescaled Lipschitz bounds and solution and gradient bounds are uniform. By (RR.8) and return to the real quadrant,
$$
         \|W_1-W_2\|_{H^1(\{|(X,Y,y)|<c_3 R\})}
                               \le C e^{-c_4 N}.                 \tag{RR.14}
$$
Here use first the $L^2$ estimate, then interpolation on a scaled quarter ball with bounded higher derivatives, or the energy inequality for (RR.12) on a smaller ball with its two homogeneous faces. Fixed powers of $R^{-1}$ are absorbed on the retained indices.

## RR4. The tangent disk of the difference

A real flat estimate on the radius alone would not suffice. We prove the needed smallness on arcs reaching the tangent boundary. Take the same small real quadrant box for both comparisons near the point. With $t>0$ small, $\delta=\kappa\sqrt t$, use
$$
   f_t=\delta\eta(X/t)\beta(Y/(L\delta))\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\qquad
      |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
Here the smooth real cutoffs bounded by one equal one near $1,0,0$ and vanish outside $(1/2,2),[0,1),(-1,1)$ respectively. Choose $L$ large to ensure $|\nabla_{Y,y}f_t|<1/10$ and then $\kappa,c_0$ small. This is the localized version of PD2–4. The argument in $H$ lies in (RR.1) with margins comparable with $t$ in both complex variables. Its first derivatives are $O_L(\delta)$ by separating the quadratic term and using Cauchy on the cubic remainder. All higher fixed derivatives have polynomial bounds in $1/t$. The negative graph is used only on the real variables $-Y,y$.

For the extra cutoff in $y$ the principal blocks from the central identity matrix are
$$
      (1+h_1^t h_1)/d_1,\quad -h_1^t,\quad -h_1,\quad d_1\,\mathrm{Id},
 \qquad h_1=\lambda\nabla_{Y,y} f_t,\quad d_1=1+\lambda(f_t)_X .
$$
Weight the first variable by $|d_1|$. The real first entry is
$$
 (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
      2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1 .
$$
The real mixed entries are $O(c_0)$ and $\Re d_1=1+O(c_0)$, $|\Re\lambda||d_1|\le C c_0$. The errors from actual geometry are bounded in these weights by $C_L|d_1|\delta=O_L(\delta+\kappa^2)$, as in PD3. The real mass is bounded, absorbed by the $Y$-derivative on a small box. Thus the deformed operators $\mathcal L_{i,\lambda}$ have zero-boundary inverses from $H^{-1}$ to $H^1_0$ of polynomial norm in $1/t$. Use the actual lifts $W_i$ on all sides as in PD4 and denote the solutions by $W_{i,\lambda}$. For real $\lambda$ these are the physical compositions. They are holomorphic in $\lambda$, with all fixed smooth bounds polynomial in $1/t$ on half balls of radius comparable to $t$ about $(t,0,0)$ by the tangential estimates of PD4.

For $\sqrt t\le c_5 R$, with $c_5$ sufficiently small, the entire support of the change lies in the ball in (RR.14), with $Y+|y|\le R/4$. Write $D_i=W_{i,\lambda}-W_i$. We verify an important locality detail here. It is **not** generally true that $\mathcal L_{1,\lambda}-\mathcal L_{2,\lambda}$ is small throughout the fixed box. Therefore for the comparison use instead a box of side $C_L\delta$ about the point, $0<X,Y<C_L\delta,\ |y|<C_L\delta$, containing the support with a margin, chosen inside the same ball. Take the actual real lifts on its boundary. The inverse estimates hold there with the same polynomial bounds. The resulting holomorphic **readings** coincide with those on the fixed box by identity for real $\lambda$, so no analytic continuation is lost. On this box
$$
 \mathcal L_{1,\lambda}(D_1-D_2)=
       (\mathcal L_1-\mathcal L_{1,\lambda})W
     +[(\mathcal L_1-\mathcal L_{1,\lambda})
         -(\mathcal L_2-\mathcal L_{2,\lambda})]W_2
     +(\mathcal L_{2,\lambda}-\mathcal L_{1,\lambda})D_2 .
$$
The notation $D_i$ in this formula refers to the new box. The first term has $H^{-1}$ norm at most $C t^{-M}e^{-c_4 N}$ by (RR.14). The second and third have the same type of estimate by (RR.13), the polynomial bounds on the inverses and the explicit dependence of the weak coefficients on the two graphs and first derivatives. In particular their complex arguments on the positive side are identical. Hence
$$
                  \|W_{1,\lambda}-W_{2,\lambda}\|_{H^1}
                                  \le C t^{-M'} e^{-c_6N}.       \tag{RR.15}
$$
Use local interpolation in the rescaled half balls with sufficiently high polynomially bounded Sobolev norms to obtain this form of bound for any fixed number of derivatives at $(t,0,0)$, decreasing $c_6$ if necessary. The box side is much larger than $t$ for small $t$.

## RR5. Consequences of holomorphy

At $(t,0,0)$ the localized shift is constant in a neighborhood. Thus the $l$th $y$ derivative of the difference of the signed $Y$ derivatives gives the continuation $D_l(z)$ of that test in the physical $u$ variable at $y=0$, with $z=t+\lambda\delta$. These functions are well-defined by overlapping rectangles (an overlap also contains a real interval), in a disk $\Re z>D_1|z|^2$ after increasing $D_1$. They have at most polynomial growth at zero by the fixed-box bounds. On multiplying by an adequate power of $z$ one obtains bounded holomorphic functions there and, for each fixed $l$, from (RR.15) the bound
$$
    |z^{M_l}D_l(z)|\le C_l e^{-c_lN}
   \quad\text{for }\sqrt{\Re z}\le c_5 R_N
                      \quad(N\ \text{retained}).                 \tag{RR.16}
$$
This uses $t^{-1}\le C |z|^{-2}$. If such a function is nonzero take a sufficiently small positive $p$ with nonzero value there and $|z-p|\le p$ contained, except at zero, in the holomorphy disk. Normalize to modulus at most one. The integral on that circle of minus its log modulus is finite by the submean inequality on smaller concentric circles and Fatou's lemma. But on an upper arc at zero of length at least $c' R_N$ it is bounded below pointwise by $c'_l N$, for all large retained dyadic $N$, since $\Re z=|z|^2/(2p)$ there. Use layer integration over **value** intervals $[c'_l N/2,c'_l N]$, disjoint up to endpoints. The integral is therefore infinite by (RR.4), a contradiction. This handles arbitrary plateaux in the radii. All $D_l$ vanish, so all tangential $y$ derivatives of the conormal difference vanish on a real interval on the chosen meridian. The open face is analytic, and both conormals are real analytic there by local elliptic analytic boundary regularity with zero data. Thus $B_1=B_2$ throughout the connected open face.

For (RR.5) take $R=c'/(N\log N)$ for large $N$. At $s=R e^{-v}$, $v\ge0$, the reciprocal $1/(s\log(1/s))$ is bounded below by $c'' N e^v/(c'(1+v))$ for $N$ sufficiently large at fixed $c'$. Since $\inf_{v\ge0}e^v/(1+v)^2>0$, decreasing $c'$ gives (RR.3) and harmonic divergence on the dyadic indices. Under (RR.7) all increments through $\lfloor b/(s\log(1/s))\rfloor$ vanish on the region defining $m(s)$ for small enough $b>0$ and small $s$. Summing the remaining exponential tail gives (RR.5).

Finally if a completion matches the true plane, equality of far fields by Rellich identifies both totals on the envelope exterior. The common total has zero Dirichlet data there on both faces and hence is $Z$. Its two real components on the room are genuine Dirichlet solutions with conormals $g_1,g_2$ by interior regularity across $\Sigma$. They are smooth in the quadrant even at the edge because the original physical wall is smooth and the field is smooth up to it. Apply RR to each and its probe counterpart. A single strict discrepancy therefore implies (RR.6), as claimed. This comparison does not depend on there being only two modes in a putative replacement.


Use AGENTS.md to verify the above proof for the statement.