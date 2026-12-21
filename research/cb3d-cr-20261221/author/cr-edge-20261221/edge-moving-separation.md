# Uniform separation on the active annulus

## HI1. Finite density and removal of its upper tail

Continue HD. Use the actual chamber or exterior cylinder list after (HD.8) and the finite expression of (HS.18) through $2N$, at the scale $d$ of (HD.3). Denote its sum over $n$ by $F(t,\theta)$. We claim a uniform separation
$$
          \|F(e^{iv},\theta)\|_{L^2([0,2\pi(I+4)]\times S^1)}
                                           \ge M^{-20}
                                                               \tag{HI.1}
$$
for some fixed $I$, independent of the choice of small $\lambda$ below a fixed threshold.

We first discard the indices $n<J/2$. They contribute $O(e^{-cJ})$ on these circles by the last assertion of (HD.8), the proof of (HD.6) linear in the strip input, and $Cd/h<1/2$. All polynomial factors are harmless since $K=o(J)$. For $n\ge J/2$ and $i\ge J/4$ relative order the estimate (HD.6) gives the same exponentially small bound on summing this part on the contour. For $i<J/4$ and $n\ge J/2$ the singular coefficient and Jacobian are exactly the ones computed with the initial graph jets using the **current** $\psi_n$, since $i\le n$. In particular the global correction to the test contributes nothing here. Replace the regular factor by the initial one at these indices. The error is again exponentially small, by the regular difference estimate of HD3 and its proof for the product, with $K=o(J)$. This replacement is useful because the current chamber field need not have zero grade-four sine.

We give the remaining tail estimate on real $\theta$. For $i<J/4$ the product just retained has bound
$$
 \|A_{n,i}\| \le M^{C_0} C^{i+1}
                \big(\sqrt M+K/\sqrt J\big)^i
                                                               \tag{HI.2}
$$
in the log polynomial norm, with the real angular $L^2$ norm.
 Here and in HI2 the notation $A$ at the retained orders refers to the initial regular field with the current test. To prove (HI.2) take the angular strip width $c(i+1)/(K+n)$ in the singular recurrence with $c$ sufficiently small. The initial bound of (HD.8) costs at most $M^C e^{C i}$ in supremum on half this strip. The derivative cost over the steps through $i$ is $C(K+n)$ apiece. The singular value and ray estimates of (HS.8), (HS.17) now use the factor $C(K+n)/\sqrt n$ per degree, as in HW4, with $n\ge J/2$. The regular factor is the original one, bounded by $C^{i+1}(1+i)^{i/2}$. This gives (HI.2) with an absolute power $C_0$ independent of $I$.

By (HD.5) the total on $I<i<J/4$ is at most $M^{-50}$ on the fixed number of turns by choosing $I$ sufficiently large. Use the divided polynomial norm as in HW4 and increase $M$ depending on this $I$. Thus up to error $O(M^{-50})$ the contour uses only $n\ge J/2,\ 0\le i\le I$. All constants in this argument apply to the two lists, with the fixed exterior factor removed.

## HI2. The two phases

For this retained part use $P_n,B_n,\rho_n,D_n,X_n,Y_n$ of HJ1 with $c$ from the initial member. In this paragraph write $D_n$ only for the frequency weight of (HJ.1). The estimate (HJ.2) holds by (HD.8). In particular (HJ.3)–(HJ.4) and the **first** estimate of (HJ.5) hold without change at the fixed orders $i\le I$, including all log coefficients used for interpolation. In invoking the latter proof no use of the extra log saving in its second estimate is necessary. 

If (HI.1) fails use (HJ.8) with $d$ replacing $r_0$, for the retained terms only. Put
$$
        \epsilon=d^2(\sqrt M+2 K^2/J)\le C M^{-2\gamma}
$$
by (HD.5). This bounds $d^2\rho_n$ on all retained grades. In the combined norm of HJ3 we have
$$
 \begin{split}
     \|P\|&\le C_I d^2 Y+M^{-18},\\
     \|\rho_n P_n\|_{\ell^2 L^2}+\|B\|
                      &\le C_I\epsilon Y+M^{-14}.
 \end{split}                                                     \tag{HI.3}
$$
Here $\|P\|,\|B\|,Y$ denote the combined norms, with all grades outside the retained list set to zero. Indeed in (HJ.8) for the ordinary term at $k=n$ the first term is $2P_n$, and those of order $i\ge2$ have combined bound $C_I d^2 Y+O_I(e^{-\tau K/2})$ by the first estimate of (HJ.5). For the chamber use $k=n-3$. The relative-one term is zero, the order three term is $d^3(\sqrt2 B_n+b_n P_n)$, and later terms start at five. Divide by $d^3$ and use the same estimate, now with bound $C_I\epsilon Y+O_I(e^{-\tau K/2})$. For the exterior use $k=n-2$ with the first term $d^2 B_n$ and the next at order six or later. These calculations use only grades at least $J/2$, so there is no issue with the low endpoint identities. The losses on the coefficient errors of (HJ.8) are bounded by $M^3$ since $d^{-1}\le M$.

The essential improvement is coercivity at every retained grade. For $a=(n+2)/6$, integration by parts on the circle gives the identity
$$
 \begin{split}
  \|\omega v'+a\omega'v\|^2
       &=\|\omega v'\|^2+(a^2-2a)\|\omega'v\|^2\\
       &\quad+a\int ((\omega')^2-\omega\omega'') |v|^2\,d\theta .
 \end{split}
$$
Since $a\to\infty$ uniformly and (HD.1) holds, this and the first-order identity of HS6 yield
$$
             X_n\le C(\|B_n\|+\rho_n\|P_n\|)+C e^{-\tau K}.
$$
The parallel contribution to $B_n$ uses only (HJ.2). By (HI.3) we conclude $Y\le C_I\epsilon Y+M^{-13}$. Thus the whole real cylinder vector tends to zero, since the retained $\ell^2 L^2$ norm is at most $C\sqrt M Y$ and the omitted portion is exponentially small. This contradicts (HD.8) and proves (HI.1).

The use of (HD.1) here avoids paying an extra factor $n$ in $n d^2\rho_n$ as in the general log subtraction. Only $d^2\rho_n$ is needed. This is why the contour can stay at the active radius despite $K d$ tending to infinity.

## HI3. Real controls and their true cost

The following constants are independent of $\lambda$ once $\lambda$ is sufficiently small. All estimates of the form $e^{C N}$ on any fixed sector, rectangle or real interval are to be understood with base fixed **before** the final small choice of $\lambda$.

Use the profile spaces of HE5 and HS7 at radius $d$ with $M$ in their definitions replaced by $N$. For the buried chart use the cutoff polynomials in the scaled physical $p/d$ as in HQ2. For the positive chart use (HE.7) with argument $\xi/d$, degrees $L_1N$ and exponent $H N$. Use the smooth extension to the negative side in physical $u$ of HQ3. With these choices the power of vanishing exceeds $N+6$. The signed graph agrees with the current jets through those orders for every real movement in this chart. In particular the linear conversion (HD.8) applies to the cylinder formula for the actual shape derivative, as in HE7. Changes on the buried chart do not act on the exterior readings.

Consider any fixed rectangle in $z=\log t$ enclosing the contour in (HI.1) and the real intervals of HS7 and HE6 with room for their analytic substitutions. By (HD.6) the finite density has upper bound $e^{C N}$ on it and a fixed smaller angular strip. Indeed $C(d/h)e^{\Re z}<1/2$ by taking $\lambda$ sufficiently small. The log norm and $t^{-n}$ have acceptable costs since $K=o(J)$, $\log M=o(J)$ and $N\ge2J$. The same two-constants argument as in HS7 therefore gives lower bound $e^{-C_I N}$ on a fixed sufficiently small real interval about one in the combined $L^2$ norm. For the real changes of parameter use the initial identities $p=s+O(s^4)$, $\xi=s+O(s^3)$ on the working disk with uniform constants, and the speed multiplier and Jacobian of HE6. These are bounded on the stated larger approximation disks, and bounded away from zero on the real ones.

The exact remainder on the real compact intervals in the interpolation has $L^1$ norm at most $e^{-C' N}$ for any fixed desired $C'$, by (HD.6) and a final sufficiently small $\lambda$. For the buried controls HS7 now gives a transpose lower bound $e^{-C N}$ by taking the two polynomial degrees $L N$ with $L$ sufficiently large. In detail the uniform approximation error is $e^{C N-c L N}$, the coefficient cost at most $e^{C(1+L)N}$, and the cutoff test integral is bounded below by the square of the real lower bound up to these errors and the remainder times $e^{C N}$.

For the positive controls the correction factor in HE6 has angular algebra error $O(L_1 N d^2)=o(1)$ by (HD.5). The near-interval approximation and coefficient bounds are the same as in (HE.8) except that the last error can now be made $e^{-C' N}$ with $C'$ sufficiently large. On the complement the analogue of (HE.9) is uniform. To verify it the singular terms on their support cost
$$
                            e^{C N(1+|\log t|)}
$$
after normalization, by the proof of (HD.7) and the scaled estimates inside that cutoff, with $s/d$ comparable to $t=\xi/d$. For the actual regular correction the normal derivative in $L^2$ of the full face costs at most (HD.7) with increased constant by the uniform $H^2$ estimate of FC2 as in HE6. After multiplying by $d^{n-1}$ this is at most $e^{C N}$. The base pressure on the full face has bounded $L^2$ norm by FC2 and the fixed real smooth charts elsewhere. This alone suffices by Cauchy–Schwarz for the product of the regular correction with that pressure. It also suffices for the singular terms, using their displayed growth with the fixed extra powers of $d^{-1},t^{-1}$ from the expression in physical surface measure absorbed there. Thus outside $J_1$ the contribution costs at most
$$
                  \exp[C_5(1+L_1)N-c_5 H N]
$$
for $H\ge C_6(1+L_1)$. Use a fixed fraction of the decay of $w^{H N}$ off $J_1$ to absorb all the $|\log t|$ growth.

Choose $H=B_0 L_1$ as in HE6, then the smaller real interval for the lower bound sufficiently short, $L_1$ sufficiently large, and finally $\lambda$ sufficiently small. These choices give a real right inverse of cost at most $e^{C N}$ by (HE.8)–(HE.9) with the error bounds just checked. This includes the coefficient cost and uses the exact full positive variation. The two-face and sign constants and $\nu_n$ can be undone with the same type of bound.

## HI4. Uniform nonlinear control

On the actual coupled graph chart just used the row vector, with the stated normalization $d^{n-1}/n$, is holomorphic on the complex coefficient ball of radius $c M^{-C}$ and bounded by $e^{C N}$. We give details of uniformity and the extra estimate that will be used for the next block.

As in HQ3 the formula on the signed negative side at fixed physical $u$ uses only a disk $|u|\le c d$ and costs $C^N\|\mathbf t\| (|u|/d)^{H N}$ there, where $\mathbf t$ is the parameter vector. It vanishes off the slightly larger cutoff in that arm. The estimate follows from the same analytic inverse by contraction since $d\ll h$ and the input signed germ is uniformly cubic on its larger disk. The deformation on the positive face is given at the actual current $X$ and transverse vector.
 The simultaneous real chart has polynomial smooth costs at every fixed order, including the cutoff terms on the negative side. The real fields of the perturbed exterior and retuned chamber extend holomorphically in these coefficients as pulled-back energy solutions, with bounded energy on the indicated ball. This is the uniform application of HE7, since the actual real maps on the positive face use a polynomial number of real bounded basis functions with polynomial costs through the needed derivatives, and the two-sector extensions there again lose only a first power of the inverse radius on terms vanishing through degree $HN-1$. Both true outgoing loads and the current frame normalization are used.

For each row test use (HD.8) for the conversion to the cylinders on the current chart. The finite conversions for the pulled-back fields are valid on the real ball since the chart is the identity to the required orders and every perturbed wall has the same jets through $N+6$. As in (HE.11) pair the weak form on an inner disk of radius $c d$ with the raw singular terms and cut off there. The effective additional norm for the perturbation term is at most
$$
                        C^N d^{-1-n}.
$$
Indeed the perturbation has bound $C^N d^{-1}(r/d)^{H N-1}$ and we use the singular annular bound in the proof of (HD.7), now also valid on $r<c d$. The dyadic sum converges geometrically with a uniform gap, and $K=o(N)$. The commutator of the outer cutoff costs at most $M^C C^N d^{-n}$, and the residual is bounded by (HD.7). The inner boundary terms vanish as in HE7 and the volume expression supplies the holomorphic extension of the real readings. Normalization gives the asserted $e^{C N}$ estimate. The same calculation applies to all ordinary exterior pressure coefficients in the $d_n$ rows before taking the difference. The possibly nonsymmetric test needed for this upper bound uses only the local pencil argument of HP2.

Thus the cross action of the positive controls on the chamber difference rows has derivative bounded by $e^{C N}$. Apply the two real inverses of HI3 successively, the exterior first and the buried one second. This gives a joint right inverse costing at most $e^{C N}$.
 By the quantitative inverse argument of HN3, for each sufficiently large fixed $L_*>0$ the image of the normalized increments contains the ball
$$
                \|b\|_{\ell^2}\le e^{-C_*'N}
                                                               \tag{HI.4}
$$
with movements of size at most $e^{-L_* N}$ in the analytic and real norms specified next. Here $C_*'$ depends on $L_*$, but neither constant requires a positive lower bound on $d/h$.

On a uniform small sector of half-angle greater than $\pi/2$ and on the signed disk $|u|<c_3d$ the graph change divided by $u^3$ has a bound $e^{-L_*N}$ in a fixed angular strip. On the whole real collar on both sides the first eight derivatives of the change obey this bound in a fixed angular strip, and on fixed compact real analytic positive patches the analytic change has the same bound. In fixed real order $a$ one has $C_a e^{-L_* N}$. There is also the corresponding estimate for the retuning and for the change of the fields in translated energy on a smaller strip. These follow by paying the exponential chart costs of HE8 and HQ3, which are now at most $e^{C N}$ times fixed polynomial factors in $M$, and by taking the coefficient decay large enough in HN3.

We specify how these neighborhoods can remain fixed without repeated losses on successive steps. Use $X$ as graph parameter on the exposed collar for the positive changes. Every multiplication leaves $X$ and the real angle unchanged. Write $\xi=\sqrt2 X$. Choose once a smaller positive sector in $\xi$ still of half-angle greater than $\pi/2$ and a fixed angular strip available on the initial signed member. At every step the current transverse radius is near one there and the complex squared denominator in (HE.7) is bounded away from zero. The estimate of HE8 uses $|1+\xi/d|\ge c(1+|\xi|/d)$ on this fixed sector. It bounds the change in height at fixed $\xi$, divided by $\xi^3$, by $e^{C N}$ times the coefficient size. Thus these changes can be summed on the initial smaller sector without reparametrizing between steps.
 Convert to $u$ using a single fixed smaller sector and strip when needed. In the signed disk this same conversion can be used afresh from the positive formula at each step. The disk used for the negative analytic extension then has radius a fixed multiple of $d$, independent of the number of steps. On the rest of the buried collar add the analytic-extension difference and the compact buried profile at fixed physical $u$. The raw differences are bounded on the initial smaller angular strip, using the implicit inverse with $\theta$ as a parameter, not changing its argument. Thus passage to fixed-order derivative bounds there or to shifted energies uses smaller strips only when estimating the sum. On positive compact subpatches away from the edge retain the initial analytic surface coordinates and control the compositions of the multiplications, using uniform nonvanishing of the denominators and $\Re X>0$ on smaller initial complex patches. These estimates require only that the sum of the stated small increments stay below fixed margins. They do not require a common disk in $u$ of radius independent of the grade.

If a subsequent step uses $h_{\rm next}=c_4 d$, choose $c_4>0$ sufficiently small that the signed disk just obtained contains $|u|\le C_* h_{\rm next}$. Take $c_4$ small enough also for (HD.4) and for all the disk constants required for the analytic charts. On this next disk and at any smaller admissible scale the hypotheses of HD2 on smallness relative to the initial member follow by summing the changes from it. The uniform spectral and physical conditions remain available by the same arguments as in HE8. This proves the uniform nonlinear assertions.
