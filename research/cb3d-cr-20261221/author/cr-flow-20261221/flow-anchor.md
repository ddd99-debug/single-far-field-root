# How a hypothetical exact wall responds to shrinking perturbations

Author calculation for CR Section VI. The question tested here is whether the localized real profiles necessarily generated from an exact physical solution contradict the motion budget. Under the explicit hypotheses below these perturbations have controlled nonlinear costs, including for angular oscillations with wavelengths of the order of their distance to the edge. No uniform high derivative bounds are assumed for the perturbed walls. The theorem starts at a hypothetical exact match and therefore cannot supply the missing first example.

## E1. The local assertion

Use the one-room physical geometry at \(k=1\) with its fixed envelope, true prescribed pressure and a fixed symmetric coercive-imaginary Robin operator \(C=R+iH\) as in (R1). Suppose that at a reference wall the objective is zero. Then the two initial room fields are the real phases of the true \(U_A\), by the physical equivalence. The true total is smooth up to its own wall, vanishes also on \(\Sigma\), and equals \(Z\) on the common exterior. In particular its gradient vanishes at the transverse edge. Denote by \(G(\theta)\in\mathbb R^2\) the linear coefficient of the pressure on \(\Sigma\), using edge arclength \(\theta\) and distance \(s\) into \(\Sigma\).

Use the coordinates of D2 in the physical profile proof, recalled here to set signs. Take the normal coordinate \(y\) to the extended face \(\Sigma\), positive into the room, with surface coordinates \(x,\theta\) on that face. Subtract the physical wall graph \(x=B(y,\theta)\) by writing \(s=x-B(y,\theta)\). The identities \(B=B_y=0\) at \(y=0\) follow by orthogonality. The true fluid is \(s>0\), the room locally \(s,y>0\), the buried wall \(s=0,y>0\), the interface \(y=0,s>0\). The metric is the identity on the edge and the \(y\)-direction is orthogonal to \(\Sigma\) with unit length there. Thus the outward room derivative on \(\Sigma\) is \(-\partial_y\). The real vector of outward room derivatives on \(I\) satisfies
\[
                        b(y,\theta)=y G(\theta)+O(y^2).                  \tag{E1}
\]
Indeed its value at zero vanishes. Its derivative at zero is \(-\partial_y\partial_sU_A\) in real components, since derivatives of the normal multiply the zero gradient. This is the derivative of the interface pressure. The expansion and all finite smooth bounds used at the base wall are consequences of regularity on the true smooth exterior.

Fix \(b_*>0\), finite \(K_*>0\) and \(\mu>0\). At scale \(0<r\ll1\) take a smooth real profile \(P_r(Y,\theta)\) compactly supported in \(0<Y<b_*\) and periodic in \(\theta\), satisfying
\[
  \|P_r\|_\infty+\|\partial_Y P_r\|_\infty+
           r\|\partial_\theta P_r\|_\infty\le K_*,
  \qquad \|Y G(\theta)P_r(Y,\theta)\|_{L^2(dY\,d\theta)}\ge\mu .          \tag{E2}
\]
The supports need not have a common positive clearance from \(Y=0\). Use the true reference height \(w=\epsilon h_r\), \(h_r=r P_r(y/r,\theta)\), positive out of the room, extended by zero elsewhere. Write \(t_r(\epsilon)\) for the two actual auxiliary traces on this graph and \(\Phi_r(\epsilon)\) for the same fixed objective. The actual physical trace on \(\Sigma\) is denoted by \(\chi_r(\epsilon)\) in real components.

There are constants \(r_0,\epsilon_0,c_0,K_0>0\) depending on the base configuration, operator and the fixed bounds in (E2) such that for \(0<r<r_0,\ |\epsilon|\le\epsilon_0\),
\[
 \begin{split}
 c_0 r^{5/2}\le\|t_r'(0)\|_2&\le K_0 r^{5/2},\\
 \|t_r''(\epsilon)\|_2+\|\chi_r''(\epsilon)\|_2
                                  &\le K_0 r^{5/2},\\
 \Phi_r(\epsilon)&=\epsilon^2 A_r+O(|\epsilon|^3r^5),\\
 \Phi_r'(\epsilon)&=2\epsilon A_r+O(\epsilon^2r^5),\qquad
                 c_1r^5\le A_r=\langle t_r'(0),Ht_r'(0)\rangle\le K_1r^5 .
 \end{split}                                                           \tag{E3}
\]
These estimates use only the scaled first derivatives in (E2) for the perturbations. For each fixed smooth perturbation the full motion towards \(\epsilon=0\) is legitimate. It has infinitely many successive halvings of the positive objective after reducing \(\epsilon_0\) if necessary. For each integer \(m\ge0\), the sum of the \(C^m\) norms of the reference increments along those halvings equals \(|\epsilon_{\rm start}|\|h_r\|_{C^m}\), finite for that fixed perturbation. This direction of the construction presupposes knowledge of the exact reference wall.

## E2. Uniform dual energy near the edge

Write \(d=(s^2+y^2)^{1/2}\) and use the fixed reference geometry. We need two test problems with \(L^2(\Sigma)\) datum \(f\). One is the room Robin problem for \(z\), zero on the buried face and datum \(f\) on \(\Sigma\). The other is the outgoing physical Dirichlet problem in \(G_A\) with volume distribution \(f\delta_\Sigma\) and zero physical wall trace. In a working ball containing the collar, each \(H^1\) norm is bounded by \(K\|f\|_2\) by the corresponding weak inverse and trace theorem, as in G2. For both tests we claim the stronger estimate
\[
              \|z\|_{H^1(d<r)}\le K r^{1/2}\|f\|_2 .                     \tag{E4}
\]
The actual integration regions here are the quadrant in the room and the half-plane section \(s>0\) in the physical problem.

Use polar angle measured from the positive \(s\) axis, hence the intervals \((0,\pi/2)\) or \((-\pi/2,\pi/2)\). The Dirichlet end at \(\pi/2\) in the first case and both Dirichlet ends in the second give angular Poincaré constant 1 in norm. For the first interval this also follows by even reflection at zero. Let \(I(r)\) be the integral of the flat energy \(|\partial_s z|^2+|\partial_y z|^2+|\partial_\theta z|^2\) over \(d<r\) using \(ds\,dy\,d\theta\). The volume norm of \(z\) is bounded by \(Kr\sqrt{I(r)}\). Its interface norm on \(0<s<r\) is at most \(K\sqrt r\sqrt{I(r)}\), by integrating the angular derivative from the zero end and then using \(d\le r\) in the radial integral.

Test with \(z\) times a radial cutoff approximating the indicator \(d<r\) and take real parts. The transverse metric errors including the density in the volume are bounded by \(Kr I(r)\), and in the radial flux by \(Kr^2 I'(r)\), since at the edge the metric is the identity. The main flux is bounded by \(rI'(r)/2\) by angular Poincaré and the product inequality between radial and angular energies. The interface source has \(L^2\) norm at most \(K\|f\|_2\), using \(f-C\gamma z\) in the room and \(f\) in the physical problem. For almost every small \(r\) this gives
\[
    (1-Kr-Kr^2)I(r)
       \le (r/2+Kr^2)I'(r)+K\|f\|_2\sqrt{r I(r)} .
\]
Where \(J=\sqrt I>0\) it follows that
\[
                J'(r)\ge(1/r-K)J(r)-K r^{-1/2}\|f\|_2 .
\]
Integrate after multiplication by \(e^{Kr}/r\) from \(r\) to a fixed small radius. The forcing costs at most \(K\|f\|_2 r^{-1/2}\) in that integral. The resulting estimate \(J(r)\le K r^{1/2}\|f\|_2\) is also valid on a possible initial interval where \(I=0\). This proves (E4).

## E3. Nonlinear terms in the actual graph chart

The reference taper of the Robin proof extends \(h_r\) times the wall normal with ambient derivative bounded by a constant depending on (E2), and with support inside \(d<K r\). Indeed \(|h_r|\le K y\) and the tube thickness is proportional to the edge distance there. The extension is zero near the interface for each fixed \(r\) because each profile has compact support in the open interval. Choose a uniform \(\epsilon_0\) giving a safe chart for the entire motion. The maps are ambient diffeomorphisms of the true exterior and leave \(\Sigma,E\) fixed. The partition, connectedness and room volume margins follow by this fixed chart.

For either the room problem or the true exterior problem pulled back to the base geometry let \(\mathcal A_\epsilon\) be the variational operator and \(v(\epsilon)\) the pulled field, subtracting a fixed incident lift if necessary to use a linear test space. For the physical total one can impose the fixed inhomogeneous sphere condition directly, so that the unknown has zero physical trace. For the room the load is fixed by the envelope. The only coefficient changes are in the bulk. Their sup norms for the first two parameter derivatives are bounded uniformly by the determinant and inverse formulas, and all are supported in \(d<Kr\). The starting inverses and the small operator norm change give uniformly bounded inverses on the whole parameter interval. These arguments only use uniform first derivatives of the ambient extensions.

By the vanishing value and gradient at the edge, the base solution has \(H^1\) norm \(O(r^2)\) on \(d<Kr\), since its gradient is \(O(r)\) and the tube volume is \(O(r^2)\). Subtraction of the variational identities yields a global \(H^1\) difference \(O(|\epsilon|r^2)\), using the working ball in the physical problem. Thus \(\|v(\epsilon)\|_{H^1(d<Kr)}\le K r^2\). Differentiating the inverse equation gives
\[
       \mathcal A_\epsilon v'=-\mathcal A_\epsilon'v,\qquad
       \mathcal A_\epsilon v''=-2\mathcal A_\epsilon'v'
                                         -\mathcal A_\epsilon''v ,
\]
whence the global \(H^1\) norms of \(v',v''\) are bounded by \(Kr^2\).

To estimate their traces, move \((\mathcal A_\epsilon-\mathcal A_0)v'\) or \((\mathcal A_\epsilon-\mathcal A_0)v''\) to the right. Every resulting functional is bounded on a test \(z\) by \(Kr^2\|z\|_{H^1(d<Kr)}\). Use the bilinear symmetry of the fixed base room form or physical truncated outgoing form, and use the corresponding tests in (E4). This bounds the trace pairings against arbitrary \(f\) by \(Kr^{5/2}\|f\|_2\). It proves the upper bounds in (E3), also for first derivatives throughout the interval. In particular the quadratic Taylor remainder in either trace is at most \(K\epsilon^2 r^{5/2}\), including when the profiles have large high derivatives.

## E4. Lower bound by rescaling one small angular patch

Suppose the first lower bound in (E3) fails along \(r\to0\). Let \(V_r\) be the room Eulerian derivative at the base in direction \(h_r\). It is obtained from the pulled derivative by subtracting the ambient velocity dotted with the gradient of the base fields. This gives \(\|V_r\|_{H^1(Q)}\le Kr^2\), since on the tube the velocity is \(O(r)\) with bounded first derivative and the initial fields have \(O(r)\) gradients and bounded second derivatives. The derivative solves
\[
    (-\Delta-1)V_r=0,\qquad V_r|_I=-h_r b,\qquad
    \partial_n V_r|_\Sigma=-C\gamma V_r,\qquad \gamma V_r=t_r'(0).
\]
Indeed differentiate on each compact interior set, use the material derivative of the zero wall value, and differentiate the unchanged interface variational condition where the ambient velocity vanishes. In particular these equations hold on all interior patches of the open faces. The hypothetical failure gives
\[
                 \|\gamma V_r\|_2=o(r^{5/2}),\qquad
                 \|\partial_n V_r|_\Sigma\|_2=o(r^{5/2}).
\]

For an edge center \(\theta_0\) define the scaled box field
\[
     \widehat V_r(S,Y,T)=r^{-2}V_r(r S,rY,\theta_0+rT),\qquad
     0<S,Y<b_*+1,\quad |T|<1 .
\]
The average in \(\theta_0\) of its squared gradient norm in this fixed box is bounded. Indeed the change of variables costs \(r^{-5}\) for the gradient integral, and each original angle is counted over an interval of centers of length \(2r\), which gives \(K r^{-4}\|\nabla V_r\|_2^2\le K\). The average squared trace norm on \(Y=0\) is \(o(1)\), by the factor \(K r^{-5}\|\gamma V_r\|_2^2\) after the same averaging. The outward normal derivative in the scaled metric on \(Y=0\) is \(r^{-1}\partial_n V_r\) in original coordinates. Its squared norm is at most \(K r^{-4}\|\partial_n V_r|_\Sigma\|_2^2=o(1)\), even without averaging.

By (E2) there is a set of centers of measure bounded below on which
\(\int_0^{b_*}|Y G(\theta_0) P_r(Y,\theta_0)|^2dY\)
is bounded below by a fixed positive constant. This follows by using the uniform upper bound on the integrand and the total lower bound. Choose centers from this set with bounded scaled gradient norm and vanishing scaled trace norm on \(Y=0\), using the average estimates and Chebyshev's inequality. Pass to a subsequence with the centers converging to \(\theta_*\). The functions \(P_r(Y,\theta_0+rT)\) have uniform Lipschitz bounds in the fixed box by (E2), so converge along a further subsequence uniformly on its closure to a continuous \(P_\infty(Y,T)\). On \(S=0\), (E1) gives uniform convergence of the scaled boundary data to
\[
                    -Y G(\theta_*)P_\infty(Y,T).
\]
This limit is nonzero as a function on the face by the center condition at \(T=0\) and continuity.

The bounded gradient and bounded \(S=0\) trace give a uniform full \(H^1\) bound on \(\widehat V_r\) by normal integration. Take a weak limit. The metrics converge smoothly in the scaled box to the Euclidean one, and the mass term has a factor \(r^2\). The limit is harmonic, with zero value and zero conormal on the open \(Y=0\) face, using the trace and normal derivative bounds in the weak equation on test patches meeting only that face. Extension by zero and interior analyticity imply that it vanishes in the entire box. This contradicts the nonzero trace on \(S=0\). The argument proves the uniform lower bound for the two-component norm, with no restriction on the angular pattern other than (E2).

## E5. Actual cost and compatibility with the profile test

Since \(t_r(0)=0\), the first two derivative estimates of (E3), positivity of \(H\), and the quadratic norm formula yield the two expansions in (E3), with the indicated uniform coefficient bounds. Shrinking \(\epsilon_0\) once more makes \(\Phi_r\) strictly increasing with \(|\epsilon|\) on each side of zero. Every positive level there has a unique halved level between it and zero. Repetition gives a sequence converging to zero by the uniform quadratic comparison at that fixed \(r\). The asserted height cost follows by telescoping the monotone scalar amplitudes times the fixed smooth function \(h_r\).

For a fixed profile \(P\) independent of \(r\) satisfying (E2), one can identify the leading shape explicitly. Take the same rescaling \(\mathcal D_r\) as in D1, and \(K_P\) as in (D1). Then
\[
 \frac{\mathcal D_r\chi_r'(0)}{r^{5/2}}\to-K_P,\qquad
 \frac{\mathcal D_r t_r'(0)}{r^{5/2}}\to-2K_P                              \tag{E5}
\]
strongly in \(L^2\), with the unscaled trace norms outside the collar \(o(r^{5/2})\).

Here is the computation for (E5). In the transverse half-plane \(S>0\) extend \(-P(Y,\theta)b(rY,\theta)/r\) at \(S=0\) harmonically by the Poisson kernel \(S/(\pi(S^2+(Y-z)^2))\), integrating in \(z\). For the physical derivative extend the datum by zero to \(Y<0\). For the room derivative extend it evenly to \(Y<0\), making the normal derivative at \(Y=0\) zero. Denote the resulting profiles by \(B_r\) in the respective problems. The smooth fixed support away from \(Y=0\) and (E1) give uniform smooth bounds, and each transverse derivative of order \(l\) decays as \(O((1+(S^2+Y^2)^{1/2})^{-1-l})\) by the half-plane formula. Use the approximation
\[
                     r^2\zeta(d)B_r(s/r,y/r,\theta)
\]
with \(\zeta=1\) near zero supported in the coordinate tube. It has precisely the Dirichlet data of the corresponding Eulerian derivative on the physical wall or the buried face. Its bulk Helmholtz residual is bounded by
\(K r\big((1+d/r)^{-2}+r(1+d/r)^{-1}\big)\)
by transverse harmonicity and the \(O(d)\) transverse metric errors. After multiplication by \(s\) its \(L^2\) norm is \(O(r^3\sqrt{1+|\log r|})\) by radial integration. Hardy's inequality along \(s\) therefore bounds the residual in the zero-wall or zero-buried-face test dual by this same quantity, since the tests vanish at \(s=0\) in the corresponding collar. The correction this induces in the trace is \(o(r^{5/2})\) by the bounded inverses.

On \(y=0\) the two approximate traces equal the one-sided and doubled Poisson integrals, respectively. The rescaled limits after division by \(r^{5/2}\) are \(-K_P,-2K_P\) by (E1) and dominated convergence with squared majorant \(K(1+S)^{-2}\). Hence these two approximate traces divided by \(r^{5/2}\) are weakly null in the *unscaled* \(L^2(\Sigma)\) by concentration. In the room the true normal derivative of the approximation on \(y=0\) is zero, because the coordinate derivative is the true normal there up to sign and the profile and cutoff are even. Its remaining Robin datum is \(C\) applied to its trace. After division by \(r^{5/2}\) this is bounded and weakly null. The fixed room Robin inverse followed by trace into \(L^2(\Sigma)\) is compact, so the added trace correction tends to zero in the same normalization. This proves (E5). All fixed-domain derivative computations concern the actual reference fields at zero.

In particular for \(C=i\,\mathrm{Id}+J_c\) with \(J_c\) compact, (E3) and (E5) give, as \(r\to0,\ \epsilon\to0\) through positive \(\epsilon\),
\[
           \frac{\Phi_r(\epsilon)}{\epsilon^2 r^5}\longrightarrow
                        4\|K_P\|^2,\qquad
           \mathcal D_r\chi_r(\epsilon)/\sqrt{\Phi_r(\epsilon)}
                      \longrightarrow-\frac{K_P}{2\|K_P\|}.
\]
The limit norm is nonzero by (E3) and (E5). Every such fixed profile saturates the \(a=1/2\) threshold in (D2). To also meet \(r=\tau^{o(1)}\) in that theorem one can take \(\epsilon=\exp(-1/r)\), in which case the actual graph changes tend to zero smoothly at all fixed orders. If \(G\) is nonzero on some arc, nonempty choices satisfying (E2) with suitable constants exist by taking a nonzero bump there. The density in D6 gives a dense set of normalized parallel responses by varying the profiles.

Thus the tested local profile mechanism is compatible with a hypothetical exact solution. This is a conditional check, with the compactness-free perturbation bounds referring to the fixed smooth base and (E2). It neither proves such a base exists nor reconstructs it from small error at an arbitrary unrelated starting shape.
