# Finite rows of the actual two-sided pressure problem

## K1. Data and graded equations

This chapter and the next ones extend the rim construction through higher distance orders. We use the scaled geometry, coordinate $p+iq=r e^{i\varphi}$, frame, retuning and unit-wave normalization in F. In particular the real pair is written as a complex function in these coordinates. The chamber has the **full** corrected triplet at eigenvalue one throughout. The actual comparison pair in the original real coordinates is $-T_b^{-1}$ times the chosen even frame, as in F1. The $J$ symmetry, smooth graph through zero, fixed five-jet and $h_6=0$ are retained.

For even $l\ge2$ denote by $y_l$ the coefficient of the harmonic $r^l\sin(l\varphi)$ in the quadrant expansion of the field. At an ordinary homogeneous polynomial use its full trigonometric harmonic decomposition. To make this a fixed linear convention even when there are logarithms, use the degree-zero log coefficient at order $l$ and apply to it the linear functional dual to $\sin(l\varphi)$ in the Gram matrix of the independent trigonometric functions
$$
                 1,\ \cos(j\varphi),\ \sin(j\varphi),
                              \quad j=2,4,\ldots,l
$$
on $[0,\pi/2]$. This convention agrees on ordinary homogeneous polynomials. There is a simple sine kernel for the quadrant at each such degree, so prescribing $y_l$ defines the free coefficient. In the exterior $y_l^E$ vanishes for $l=0\bmod4$ by interchange symmetry. In particular $y_2=c$, $y_4^Q=d$, $y_6=e$ in each corresponding quadrant.

Put
$$
       R_l=y_l^E-y_l^Q\quad(l=2\bmod4),\qquad
       D_l=y_l^Q\quad(l=0\bmod4).
$$
For $l=6,10,\ldots$ include also the row $T_{l+4}$ at grade $l$. This is the polynomial trace obstruction (E4) in scaled $u$, using (F.1), actual free exterior data through $l$ in the just defined convention and current graph jets. For a provisional calculation when a lower obstruction is nonzero, omit the logarithmic addition in computing subsequent polynomials as in C3, always setting each free sine coefficient to the actual $y_j^E$. This defines smooth differential polynomials even at intermediate geometries. When the previous exterior rows vanish, these are the actual obstructions by E. At grades through six the four rows are just the four equations of J.

Write $\mathcal F_n$ for all rows through even grade $n$. If all these rows vanish, then in the two quadrants the actual weighted field polynomials through degree $n+1$ agree by
$$
                           W_Q(p,q)=-W_E(-p,q)                     \tag{K.1}
$$
at the level of these polynomials. Indeed there is no exterior log at these orders by the included trace equations and the fixed automatic low rows. The reflected exterior polynomials satisfy the chamber equations and traces degree by degree by the single smooth graph through the seam. The indicated negation and reflection preserve the $\sin(l\varphi)$ coefficient at even $l$, and these are exactly the chamber coefficients. Polynomial solvability rules out an additional logarithm at each resonance by the angular recurrence. The odd equations have no kernel. This proves (K.1) to the asserted finite order, without continuing an actual solution across the open face.

In this convention, with other inputs fixed, the coefficient of $y_l^E$ in $T_{l+4}$ is
$$
                 \beta_l=\frac{b^2l(l-2)(l+6)}{120(l+1)(l+3)}
                       \ne0\qquad(l=6,10,\ldots) .                 \tag{K.2}
$$
Indeed the center amplitude has the extra factor $\sin(l\pi/4)$ multiplying $y_l^E$ plus terms of lower order, and (T3) has the same sign factor. The scaling multiplies the physical coefficient by $b^4$. Higher direct jets $h_{l+1},h_{l+3}$ enter with the exact change
$$
       \Lambda_l(f;c_E)+2c_E g,\qquad
       \Lambda_l(f;c)=\frac{L_0(cf)}{2(l+3)}-\frac{fL_0c}{6},
                 \qquad L_0=b^2+1/4+\partial_\theta^2 .            \tag{K.3}
$$
This is the scaled (T6). Both assertions concern the actual test whenever lower tests vanish. For provisional calculations one can use the same polynomial identities by linearity, since the part affected by the last free harmonic or by those high jets has no lower obstruction of its own.

## K2. A finite system of real graph directions

Fix $n$ throughout this chapter. Work in the actual neighborhood of F5 as enlarged in J4, with graph fixed through order six. Use $s>0$ as in H2. The two independent functions $P,U$ represent the variations
$$
             \dot h(-s)=P+U,\qquad \dot h(s)=-P+U.
$$
Thus $U$ is the displacement called $T_{\rm a}$ in J4. Denote the prescribed moment values by $P_j,U_j$, using $j=0,\dots,n$. For the annular part require
$$
            \int s^{-j}(P,U)\,ds=(P_j,U_j),
       \qquad \int s^{-j}(\log s)^k(P,U)\,ds=0,\quad 1\le k\le k_n .
                                                                    \tag{K.4}
$$
Here $k_n$ is a fixed sufficiently large integer covering all products in the Green procedure below. All moment amplitudes are real, even in $\theta$. All use the same support $\delta<s<2\delta$.

We also implement signed graph-jet changes $v_j u^j$ on both sides of zero, $7\le j\le n+3$, equal to these polynomials near zero. For these controls require **zero** finite parts for all the moments in (K.4), including those at $k=0$. Unless explicitly noted the finite part means the constant term when the integral from a small positive cutoff to infinity is expanded in powers of the cutoff and its logarithm.

All these requirements are compatible. The functions $t^{-j}(\log t)^k$ for $0\le j\le n,\ 0\le k\le k_n$ are independent on $(1,2)$ by putting $x=\log t$ and using independence of the exponential polynomials. For example successively applying the factors $(\partial_x+j)^{k_n+1}$ except one proves this. Thus dual smooth compactly supported functions exist as in H2. After scaling $t=s/\delta$ the log powers transform by an invertible triangular matrix polynomial in $\log\delta$ with polynomial inverse. A single prescribed moment at index $j$ uses profiles of size $O(\delta^{j-1}(1+|\log\delta|)^C)$ times its amplitude. For a jet of degree $j$ start with $u^j\zeta(u/\delta)$ as in J3. Its finite moment at index $l$ is $\delta^{j+1-l}$ times a polynomial in $\log\delta$, by direct integration including $l=j+1$. Correct these moments by the same dual profiles. This uses size $O(\delta^j(1+|\log\delta|)^C)$ times the amplitude and leaves the jet unchanged. In both statements the estimates persist under every fixed number of scaled derivatives $\delta\partial_s$, and the profiles are angularly independent. The constants and fixed log powers can depend on $n$. These are genuine smooth motions, with both arms of $A$ joined at the original circle.

Allow also the basis direction $i\mu B$ and always include the actual four-parameter end correction of F5 for the total graph change. Write $\mathcal V$ for the finite list of angular amplitudes and the real scalar, $\|\mathcal V\|_j$ for the sum of their $C^j$ norms and absolute scalar value, and $\mathcal P_\delta\mathcal V$ for the graph motion. In uses where the scalar is held separate, take zero scalar in $\mathcal P_\delta$.

## K3. The physical derivative and its finite leading expression

For each fixed $n$ there is a finite linear differential expression $\mathcal A_n(\mathcal V)$ giving the derivative of $\mathcal F_n$ under these physical graph and basis directions, up to errors $\mathcal E$ satisfying
$$
          |\widehat{\mathcal E}(l)|\le
               C(1+|l|)^k\delta^{1/3}\|\mathcal V\|_0 .            \tag{K.5}
$$
The expression is independent of $\delta$. It uses the actual paired field data through degree $n+2$, a fixed finite number of graph jets, and a fixed finite number of angular derivatives. We detail its construction to include all effects of moving the jets. At first take $\mu=0$.

For either quadrant and even $m\le n$, take the singular test beginning with $r^{-m}\psi(\theta)\sin(m\varphi)$, for a smooth periodic $\psi$. Use the actual operator of (F.1) and graph, continue to degree two by the recurrence of P3 and G3 and lift the final separate face errors with an angular interpolation. Use fixed linear inversion conventions for the regular angular parts at resonances, setting the free sine to zero. For the first negative corrections one may use the Laurent convention of J5 whenever the displayed recursions below give such polynomials. Choose the conventions to commute with exchange of the two sides whenever there is symmetry, by taking the symmetric or antisymmetric component. In particular use exactly G3, H3 and J5 at the first three grades. The test, cut off in a fixed subcollar, has zero face traces and $L^2$ residual. All computations use only finite expansions. The resulting actual derivative is independent of the intermediate conventions.

Write $Y$ for the Eulerian field variation at fixed coordinates, including the end restoration. It has zero incoming data in the exterior. It obeys the homogeneous equation in the unchanged interior of each quadrant and its traces are obtained by differentiating the Dirichlet condition. In the singular Green pairing $K\partial_\nu Y-Y\partial_\nu K$, each arm therefore contributes the increasing-coordinate derivative product of $W$ with $K$, times the conormal graph factor of J5, integrated against the following signed velocities:
$$
             E:\ (P-U,P-U),\qquad
             Q:\ (-P-U,-P+U) \quad (I,\Sigma) .                    \tag{K.6}
$$
All motion, including the jet profiles, is included in these velocities. In the graph $q=f(p,\theta)$ the conormal factor is $1+f_s^2+R_c^{-2} f_\theta^2$, and likewise on the other graph. Retain the products through $s^0$ including all log powers. There is no power below $s^{-m}$ because the regular field starts at degree two. Use (K.4), including its finite-part prescription for the jets, for the resulting integrals with a cutoff in the arm variable $s$. For a jet there may be an additional constant for the actual cylinder cutoff $r=\epsilon$. **Include** the constant term of the integral from $s=s_i(\epsilon)$ to $s=\epsilon$ of each such product times its velocity jet, where $s_i$ solves
$$
                 s_i^2+f(s_i,\theta)^2=\epsilon^2 .
$$
This is a finite local expression by $s_i=\epsilon+O(\epsilon^5)$. For a jet of order $m-1$ or higher it vanishes even with log factors.

Add the constant of the inner cylinder integral as in J5, using the two actual angular endpoints expanded at fixed $r=\epsilon$. Use the expansion for $Y$ through degree $m$ by formally differentiating the expansion of the actual field in **fixed** $p,q$ coordinates. This includes the differentiated graph jets and the differentiated free data at lower orders. In computing this constant set $\dot y_m=0$. To justify the differentiated expansion, for each fixed positive $\delta$ first use the exact moving quadrant chart as in F1, with local analytic dependence of the pulled-back field and finite expansions by E. The derivative at fixed coordinates subtracts the chart velocity dotted with the field gradient. The velocity vanishes to order at least seven at the seam. Thus the differentiated remainder still suffices for the constant extraction, and the result on the angular functions of the expansion is precisely the formal derivative at fixed coordinates. Equivalently differentiate the composed finite expansion in the exact chart and cancel its derivative from the coordinate change. Removing the free $\dot y_m$ term omits exactly $-(m\pi/2)\int\psi\dot y_m$ in this pairing.

The rest of the cylinder pairing uses lower responses, computed inductively by the same rules. Divergent terms do not enter the resulting equality of constants. Indeed the exact Green identity holds at every positive cutoff and the bulk integral has a finite limit. Transfer all derivatives of $\psi$ by integration by parts and multiply the total retained constant by $2/(m\pi)$. This specifies the individual response of $y_m$ with the claimed error. Restore the basis velocity by adding $i\mu y_m^Q$ to each individual chamber response. Form differences and differentiate the formal exterior trace polynomials with the corresponding actual graph-jet labels. This is $\mathcal A_n$.

Here are the error bounds. The total arm speed has size bounded by $C\delta^{-1}(1+|\log\delta|)^C\|\mathcal V\|_0$, supported in $0\le s<2\delta$. Consequently G2 gives an $L^2$ bound for $Y$ on the local subcollar of size $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$. This use of G2 allows the jets to reach the edge. For each fixed $\delta$ the proof by approximation is direct: delete the velocity inside $s<\epsilon$ by a scaled cutoff, then let $\epsilon\downarrow0$. The speeds converge in $C^1$ since all new jets start at order seven. The retuning derivatives, pulled-back solutions in energy and Eulerian derivatives in $L^2$ converge by F5, so the same G2 bound holds. The constants of the cutoff-velocity estimates depend only on the velocity size, support and G2 geometry bounds. This proves the bound for the omitted bulk term. On the arms the discarded product is $O(s^{1/2})$ using E through order $m+2$ and the singular construction with its two further orders. Its integral costs at most $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$ times a fixed finite norm of $\psi$. The same weak bounds apply in the induction over the inner lower responses, by taking the finite differential adjoints on the test. Absorbing the fixed logarithms into the small power and using Fourier characters proves (K.5).

We note a strong version on a bounded smooth baseline for the restricted high-grade motions specified below, with a fixed finite loss for each chosen output index $j$:
$$
               \|\mathcal E\|_{C^j}\le C\delta^{1/3}
                                                \|\mathcal V\|_{K_j}. \tag{K.7}
$$
For the later use of (K.7) it suffices to consider indices of moments at least $m-5$ at a top grade $m\ge14$, jets of order at least $m-1$, and zero basis variation. In this version a simpler proof gives the strong bulk estimate. The largest profile and first derivatives in the physical scaled chart cost $C\delta^{m-7}(1+|\log\delta|)^C$ times the corresponding amplitude norm, and their fixed angular derivatives have the same bound with a finite angular loss. The proof of F5 applied to the derivative gives this bound in local energy for the material variation, as the differentiated form uses only first derivatives. Angular difference quotients on nested collars give it with any prescribed finite number of angular derivatives. Indeed the forcing is a form derivative on the baseline field, and the angular derivatives of both factors have these bounds in the coefficient and energy norms, respectively, by the same induction as (E10). Taking the Eulerian variation gives at least the same $L^2$ bounds. In the integrated bulk term pull back to the fixed quadrant and transfer all angular derivatives of the test to the residual coefficients and the varied field. The coefficients, with these derivatives, have the same $L^2$ estimates by the finite construction. Cauchy–Schwarz in transverse variables and Sobolev embedding in the angle give the required strong bounds. The arm remainders also have strong estimates by the differentiated E estimates and integration by parts as in P3. Induct through the lower responses to give (K.7) in this version. No general strong estimate for unbounded-speed variations is needed below.

## K4. Dependence on finite regularity bounds

The preceding estimates are uniform on the compact starting families in bounded fixed graph norms as in J8. We record an extension for one already fixed physical pair, with $b,\eta$ fixed and with a possibly large upper bound $D\ge2$ for the required high graph norms. Work inside a common small $C^2$ neighborhood in the central graph and frame, so the two physical solution inverses, the complete cluster retuning and the $H^2$ estimate in G2 stay bounded. The support stays inside the original fixed central collar. For each fixed truncation order and finite set of required angular derivatives one can use bounds polynomial in $D$ for the following:

* the field coefficients, the necessary finite derivatives of the trace polynomials, the analytic bounds for the nonlinear quadratic error, and the constants of the weak estimate (K.5),
* the strip bounds from F6 for all these coefficient data on trigonometric inputs, with the same inverse-bandwidth strip width up to a fixed constant.

For (K.5) in this statement take the support scale $\delta<c D^{-C}$ with suitable fixed $c,C>0$. We provide the details since constants depending arbitrarily on a thin annulus would not serve in the higher-order step.

Use first the true local energy estimates in F5. On the fixed scaled collar the quadrant coefficients have finite derivatives bounded by powers of $D$ by the graph substitutions, with the Jacobian bounded away from zero. In the estimates by angular difference quotients as in (E10), the constants are sums of products of those bounds, the fixed local coercivity constants and the norms for earlier angular derivatives on slightly larger collars. This is polynomial at each fixed finite order. Real solutions and their pulled-back complexified families near admissible graphs obey the same estimates. Shrink the transverse radius to $r_0=c D^{-C}$, taking for instance $C\ge2$ large enough. In the coordinates divided by $r_0$, the graph $f(r_0 s,\theta)/r_0$ is uniformly bounded in every required fixed derivative norm, since the zeroth and first graph jets are zero and all high derivatives were included in $D$. For zero and first radial derivatives use Taylor with two radial derivatives, also after tangential differentiation. The angular part of the differential operator is now suppressed by $r_0^2$. Use the scaled version of the E argument exactly as in (P.7), with angular energy estimates already supplied. Transverse gradient energy in two dimensions is scale invariant, and the scaled $L^2$ bound follows by Poincaré since the material fields have zero traces. The strip recurrence uses only upper bounds on the suppressed angular coefficients. It gives bounds by powers of $D$ on the scaled coefficients and remainders. Returning to the original units at finite orders costs powers of $1/r_0$ and $1+|\log r_0|$, also polynomial. This works for the separate quadrant walls and all required remainder derivatives. The coefficients through degree $n+2$ therefore have the asserted bounds. The singular tests on the same small radius have bounds polynomial in $D$ as well, by their finite recurrence, the exact lift and the scaled cutoff costs. Their bulk residual norms and the constants on the two arms obey the same rule. This proves the polynomial claim for (K.5).

For the nonlinear remainder, use the field and graph-jet estimates on a common small complex ball in the requisite high norm about the graph in question. The form inverses require small perturbations only in Lipschitz norm and the scaled regularity reasoning just given applies to the pulled-back expansions as in E. The analytic estimates on the ball are therefore polynomial, and Cauchy's estimate gives the same for the first two derivatives. Alternatively a radius bounded below by a fixed inverse power of $D$ suffices. For a graph of angular bandwidth $M$, the smallness in the low norm and the bound $D$ in the high norm both persist with fixed factors on the complex rotations in F6 by the polynomial maximum estimate. The high derivative argument applies to the rotated solutions there. This gives the asserted strip statement, in which smallness of the central perturbation in the fixed low norm suffices, independently of $D$. The end changes are treated exactly as in F6, with the moments rotated together with the physical solution data. The rotation identity need only be applied to coefficients evaluated at real angles in fixed charts and then analytically continued in the shift.
