# Paired annular controls for the true two-phase pressure

## G1. The first new row and its physical feedback

Use the normalized pair, the actual spectral retuning and the scaled coordinates of F. The graph perturbation is always made on the smooth wall of $A$ and reflected to obtain its mirror mate. We write $B$ for the adjustable matrix on the chamber basis as in F5.

Put
$$
       R=c_E-c_Q,\qquad c=(c_E+c_Q)/2,\qquad
                       L_0=b^2+1/4+\partial_\theta^2.
$$
Choose real $\chi_0,\chi_1\in C^\infty_c(1,2)$ with
$$
 \left(\int s^{-2}\chi_0,\ \int\chi_0\right)=(1,0),\qquad
 \left(\int s^{-2}\chi_1,\ \int\chi_1\right)=(0,1).
$$
Two separated radial bumps suffice. For real even functions $X_1,Y_1$ put
$$
    F(s,\theta)=\delta\chi_0(s/\delta)X_1(\theta)
                    +\delta^{-1}\chi_1(s/\delta)Y_1(\theta).
$$
Consider the following derivative in the **physical** scaled graph variable:
$$
              \dot h(-s,\theta)=F(s,\theta),\qquad
              \dot h(s,\theta)=-F(s,\theta),\qquad s>0 .            \tag{G.1}
$$
Thus the chamber is shrunk on *both* sides by the displacement $F$ in its respective graph coordinates, and the common exterior is expanded on both sides. In addition use the actual end correction derivative of F5, keeping the entire triple at one. Allow the real infinitesimal basis displacement $\dot B=i\mu B$, $\mu\in\mathbb R$, where $i$ has the real-pair meaning in F1.

**Lemma G.** In the uniform small neighborhood of F5,
$$
  \dot R=\frac{16}{\pi}
         \left[cX_1+\frac{L_0(cY_1)}4-\frac{Y_1 L_0 c}{12}\right]
                          -i\mu c_Q+\mathcal E .                    \tag{G.2}
$$
There are fixed finite constants $C_0,k_0$ independent of the small $b$ and subsequently small $\eta$ of F such that each Fourier coefficient of the error satisfies
$$
       |\widehat{\mathcal E}(l)|
            \le C_0(1+|l|)^{k_0}\delta^{1/2}
                                      (\|X_1\|_\infty+\|Y_1\|_\infty).
                                                                    \tag{G.3}
$$
All derivatives here act on true outgoing or true spectral solutions. In particular the unknown non-mirrored fourth harmonic of the actual chamber field will cancel between its two faces.

## G2. Bulk bound for a large derivative on a thin annulus

Write $M_0=\|X_1\|_\infty+\|Y_1\|_\infty$. We first take $\mu=0$. The Eulerian derivative of either pair, written in scaled coordinates and multiplied by $\sqrt{R_c}$, will be denoted by $Y$. It solves (F.1) on the unperturbed open collar. On the face represented by a graph $q=f(p,\theta)$ its data are
$$
               Y=\epsilon F\,W_q,\qquad
             \epsilon=+1\ \text{for }E,\quad -1\ \text{for }Q,     \tag{G.4}
$$
and on the other face use the $p$ derivative. These identities follow by differentiating the exact zero traces, using the straight graph displacements. The additional end corrections have disjoint support. The field derivatives exist by analyticity of the pulled-back states in F5 and ordinary interior regularity. At the seam the graph is unchanged on a smaller neighborhood for each fixed $\delta$, so the derivative of the extracted coefficients equals the extraction of the Eulerian derivative there. In the chamber the interior moment constraints on the derivative are zero by F5, with support away from every motion. The derivative is homogeneous in the full chamber since the complete cluster remains exactly at one. The exterior has no additional incident wave.

We claim on a fixed scaled subcollar
$$
                         \|Y\|_{L^2}\le C\delta^{1/2}M_0 .          \tag{G.5}
$$
First bound the end feedback. The unit-test chamber solutions $P_i$ of F5 after retuning have physical $H^1$ norm on the central region at most $C(b)e^{-\alpha L_b^*/\eta}$ by (F.5) and their bounded global mass. By E in its quadrant version their scaled normal derivatives near the seam are bounded by $C(b)e^{-\alpha L_b^*/\eta}s$ on either arm. Formula (F.8), applied on the open arms supporting the pulse, is the Hadamard integral of the two conormals times the normal speed, with a minus sign for outward speed as in O8. The identity on these smooth supports follows by the same differentiation, since the solutions have common eigenvalue one. The physical conversion factors can be absorbed into $C(b)$. The support length is $O(\delta)$, speed bounded by $C\delta^{-1}M_0$ in scaled units and both derivatives have a factor $s$. The inverse four-control derivative is uniformly bounded. Therefore
$$
                   |\dot r|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                    \delta^2 M_0.  \tag{G.6}
$$

This end motion contributes at most $C\delta^2M_0$ to (G.5). For the exterior, the response from the end is bounded by $C(b)|\dot r|$ by F3–F5 and smooth open-face estimates there. For the chamber the normalized global field has energy bounded by $C(b)e^{\beta L_b^*/\eta}$ by F4–F5, with corresponding open-face derivative bounds on the fixed smooth end control patches. Use a lifting of the differentiated boundary data there and (F.7) with zero prescribed interior moments. The resulting central bound is at most $C(b)e^{\beta L_b^*/\eta}|\dot r|$. The equations used to split the central and end data are the bordered equations (F.7), with the extra unknown $t$ allowed in each part. The sum has $t=0$ by the true differentiated equation. The positivity of $2\alpha-\beta$ in (F.4) permits the asserted bound by taking $\eta$ sufficiently small depending on $b$, with no dependence on $\delta$.

For the remaining central data, (G.4) has $L^2$ face norm at most $C\sqrt\delta M_0$ in scaled units by $W_q=O(s)$ and its companion on the other wall. To obtain (G.5) from this estimate use the adjoint of the local inverse. We detail the norm and regularity argument since the $H^1$ norm of the varied field need not have a small bound. Test the scaled field on the collar against any $L^2$ function of norm one with support there. The adjoint zero-wall solution for this test has $H^1$ norm bounded in a larger scaled collar by the transposed local inverse bound in F5. In scaled weak units this means that the test enters the physical form as $b$ times its local pairing, with the resulting physical Green identity divided by $b$. The same factor arises on the central boundary term by the gradient and surface scaling. In the chamber use the adjoint bordered inverse with zero interior moments. Its multipliers are supported on the fixed interior test region, outside the collar. In the exterior the real pair adjoint uses the transpose of the full truncated radiation form. The local inverse estimate applies by duality since the primal bound holds for arbitrary dual-energy data supported in the collar, including the larger collar. In particular the bound is for the transformed operator itself, with no further factor of $\|T_b\|$. The local differential operator on the collar is the same diagonal scalar operator on both components.

This adjoint solution has a uniform local $H^2$ bound up to the two faces. To recall the estimate, in the fixed scaled quadrant multiply by a cutoff inside the larger collar. An angular difference quotient energy test as in (E10) gives one angular derivative in $H^1$ for $L^2$ right sides. For the forcing term the backward quotient on the test is bounded by its angular derivative, so no derivative of the $L^2$ forcing is required. Coefficients of the flattened equation have bounded first derivatives. Thus mixed and pure angular terms may be placed on the right of a transverse Dirichlet equation in $L^2$. On a sufficiently small collar the transverse second-derivative matrix is uniformly close to identity since the angle is fixed and the graph slopes vanish at zero. The shifted flat negative Laplacian on the quadrant maps $L^2$ to zero-trace $H^2$ with a shift-independent Hessian bound by odd reflections on both axes and the Fourier multiplier. The gradient and mass bounds there are $O(\lambda^{-1/2})$ and $O(\lambda^{-1})$ at shift $\lambda$. Extend the coefficient error by cutoff, absorb the small Hessian perturbation and take the shift large for the bounded lower terms. Weak uniqueness of this shifted transverse equation identifies the constructed $H^2$ solution. Integrate the estimate in $\theta$, treating the added shifted multiple of the original field on the right. All constants are uniform in the fixed scaled charts. In particular the scaled conormals are bounded in $L^2$ on the supporting faces of (G.4).

Testing the solution with the adjoint now pairs its inhomogeneous Dirichlet data with these conormals. Formally this is Green's identity. Rigorously lift the central data in the collar, subtract that lifting and use the adjoint variational equation for the zero-trace remainder. The lifting avoids the interior moment tests and the truncation sphere, so the only remaining term is the stated boundary pairing. This proves (G.5) including the end bound.

## G3. The degree-two singular test and the cancellation

In either quadrant let $\varphi=\arg(p+iq)$, $r^2=p^2+q^2$. Both faces have the same cubic graph coefficient $h_*$. It is $1/4$ for the exterior, $-1/4$ for the chamber since the graphs in the latter case are $q=h(-p)$ and $p=-h(q)$. Abbreviate the corresponding leading coefficient by $c_*$ for this paragraph. The actual field has no cubic term and has expansion
$$
 W=c_* r^2\sin(2\varphi)
    +r^4\left(-\frac{L_0c_*}{12}\sin(2\varphi)
               -2h_*c_*\cos(4\varphi)+d_*\sin(4\varphi)\right)
                  +O_{\rm ann}(r^{4+1/2}).                       \tag{G.7}
$$
Indeed the leading term is $2c_*pq$, the walls have no quadratic error and degree three is nonresonant. At degree four the displayed particular solution cancels the leading lower operator, and the two trace errors are both $2h_*c_*$, cancelled by the cosine term. Thus there is no logarithm at this order. One may take the remainder through one further order, giving $O_{\rm ann}(r^5)$ since degree five is nonresonant. In the exterior $d_*=0$ by interchange symmetry, while no such assertion is needed for the chamber. The increasing-coordinate derivatives at the two faces are respectively
$$
     2c_* s+s^3(-L_0c_*/6+4d_*)+O(s^4),\qquad
     2c_* s+s^3(-L_0c_*/6-4d_*)+O(s^4).
                                                                    \tag{G.8}
$$

For a circle test $\psi$ use the singular function
$$
       K=r^{-2}\psi\sin(2\varphi)+
                 L_0\psi\,\sin(2\varphi)/4-2h_*\psi
                  +O_{\rm ann}(r(1+|\log r|)^k) .                  \tag{G.9}
$$
It has zero values on both actual faces and $L^2$ residual for the operator in (F.1). In fact the two terms of degree zero give the correction to the equation and the common trace error from degree $-2$. Continue through degree two with the angular recurrence of P3, now using the full quadrant Dirichlet spectrum and separate endpoint traces. At degree zero the angular operator has no kernel. At degree two use the polynomial-in-log solve if needed. Subtract the remaining exact traces by angular interpolation between the two actual angular endpoints at each $(r,\theta)$, and multiply by a fixed collar cutoff. The lift is $O_{\rm ann}(r^3(1+|\log r|)^k)$ and its residual is integrable in $L^2$. The residual norm and all required bounds of (G.9) are controlled by a uniform constant times a fixed finite $C^{k_0}$ norm of $\psi$, increasing the fixed collar norm in F1 if necessary.

Write $K_{\rm in}$ for the increasing-coordinate derivative on either arm at the point of face parameter $s$. We have
$$
 K_{\rm in}=2s^{-3}\psi+\tfrac12 s^{-1} L_0\psi
                          +O((1+|\log s|)^k\|\psi\|_{C^{k_0}}).
$$
The leading term is odd across each straight face, so evaluating its derivative on the cubic graph costs only relative order four. Each conormal has the graph factor $1+O(s^4)$ as in P3, with the appropriate sign from the outward normal.

In Green's formula on the punctured collar the inner cylinder constant for $K\partial_\nu Y-Y\partial_\nu K$ is $-\pi\int\psi\,\dot c_*$. Indeed the coefficient is $-4\int_0^{\pi/2}\sin^2(2\varphi)\,d\varphi=-\pi$. There are no lower amplitudes at this degree. Moving it to the other side and using (G.5), we obtain
$$
 \int\psi\,\dot c_*=
  \frac1\pi\sum_{\text{two faces}}\int
       Y|_{\rm face}\ K_{\rm in} (1+O(s^4))\,ds\,d\theta
       +O(\|\psi\|_{C^{k_0}}\delta^{1/2}M_0).
$$
Substitute (G.4) and (G.8). The $\pm4d_*$ terms cancel between the two faces due to the same signed graph motion in this quadrant. The moment $s^{-2}$ selects $X_1$ with coefficient $8\epsilon c_*/\pi$. The constant moment selects $Y_1$ with the pairing
$$
        \frac{8\epsilon}{\pi}\int
                Y_1\left(\frac{c_* L_0\psi}{4}
                                      -\frac{\psi L_0 c_*}{12}\right)d\theta .
$$
All higher terms cost at most $C\|\psi\|_{C^{k_0}}\delta(1+|\log\delta|)^k M_0$, absorbed into the displayed error. Integrate $L_0$ by parts and take the exterior derivative minus the chamber derivative, giving the factor $16/\pi$ and the average $c$. Finally the chamber basis motion contributes $-i\mu c_Q$. Testing against the Fourier characters proves (G.2)–(G.3).

