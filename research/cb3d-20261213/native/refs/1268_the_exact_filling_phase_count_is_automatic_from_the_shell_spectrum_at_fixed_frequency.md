# The exact fixed-frequency filling count for every positive profile on a nested shell

## Statement

Fix \(k>0\). Let \(A,B\) be any original smooth sound-soft CB solids with \(\bar A\subset B\), \(W=B\setminus\bar A\). Use \(S=I+ic\mathcal F\) with \(c=k/(8\pi^2)\) and the usual surface area on the direction sphere. For \(w\in L^\infty(W;\mathbb R)\) bounded below by a positive constant, add \(t\,w\mathbf 1_W\), \(0<t<\infty\), in the own exterior of \(A\). Denote the resulting angular operator by \(S_t\). For \(0<\alpha<2\pi\), let \(P_w(\alpha)\) count the finite positive strengths with \(e^{-i\alpha}\) in the spectrum of \(S_A^*S_t\), with eigenspace multiplicity. Write the nontrivial eigenvalues of \(S_A^*S_B\) as \(e^{-i\beta_j}\), \(0<\beta_j<2\pi\), listed with multiplicity. Then
\[
 P_w(\alpha)=N^D_W((0,k^2])+\#\{j:\alpha<\beta_j<2\pi\}.                       \tag{1}
\]
The count is finite for each cut and independent of \(w\). This statement needs no equality of data, at any incidence. The trace integrated over strength satisfies
\[
 b_w=c\int_0^\infty \int_{S^2}\int_W w|U_t(x;\omega)|^2\,dx\,d\sigma(\omega)\,dt
 \ \ge\ 2\pi N^D_W((0,k^2])+\sum_j\beta_j
 \ \ge\ 2\pi N^D_W((0,k^2])+c\|\mathcal F_B-\mathcal F_A\|_1 .                \tag{2}
\]
In fact \(b_w<\infty\). The proof requires only the inequality in (2).

Thus, once the shell has the double Dirichlet resonance required by the archived one-plane comparison theorem, each phase count is at least three for every positive filling profile, and its trace budget covers three full turns plus the endpoint trace norm. This happens whether the prescribed column agrees or differs. In particular testing the two-turn bound or adding its trace-norm remainder cannot distinguish such candidates. The signed trajectory of the particular plane contains information which (1) does not involve.

## Proof

**The strength variable.** Let \(G\) send \(f\in L^2(W)\), extended by zero, to the restriction to \(W\) of its outgoing solution of \((-\Delta-k^2)u=f\) with zero wall on \(A\). This is compact by local elliptic estimates, including the smooth Dirichlet wall. Put \(Hh=\int U_A(\cdot;\omega)h(\omega)\,d\sigma(\omega)\) in \(W\), \(G=L+iM\) with \(L,M\) selfadjoint. An outgoing force \(f\) has far coefficient \(S_AH^* f\). Indeed its Green coefficient is \(\int_W U_A(x;-\theta)f(x)\,dx\); the adjoint of this map sends \(\delta_\theta\) to \(\overline{U_A(\cdot;-\theta)}=HS_A^*\delta_\theta\) by reciprocity and time reversal. The outgoing flux of this solution, using \(e^{ikr}F/(4\pi r)\), gives \(M=(c/2)HH^*\), by polarization and unitarity of \(S_A\).

Write \(V=w^{1/2}\) as a multiplication operator on \(L^2(W)\). The physical total restricted to \(W\) and multiplied by \(V\) for incidence \(h\) is \(u=(I+tVGV)^{-1}VHh\). Finite positive strengths are invertible by exterior uniqueness for the compact real potential, local elliptic estimates and Fredholm. Scattering of the extra source \(-tVu\) gives
\[
 S_A^*S_t h=h-ictH^*Vu .
\]
Eliminating \(h\) at \(S_A^*S_t h=e^{-i\alpha}h\) gives
\[
              [I+tV(L-\cot(\alpha/2)M)V]u=0.                                \tag{3}
\]
Indeed \(i/(1-e^{-i\alpha})=(\cot(\alpha/2)+i)/2\). Conversely a nullvector of (3) gives \(h=ictH^*Vu/(1-e^{-i\alpha})\), and \(h=0\) would place \(u\) in the kernel of \(I+tVGV\). This correspondence is bijective at each strength. Every strictly negative eigenvalue of the compact selfadjoint operator in (3) before addition of the identity gives exactly one positive strength with its multiplicity. Its negative index equals that of \(L-\cot(\alpha/2)M\), since multiplication by \(V\) is boundedly invertible. This proves the asserted profile independence.

**The same negative index on the actual shell.** Set \(\Gamma=\partial B\), and write \(\Lambda^+=R+iI\) for the exterior outgoing Dirichlet-to-Neumann operator of \(B\), with normal directed from \(B\) into its exterior. Here \(I=(\Lambda^+-\Lambda^{+*})/(2i)\) is positive definite in boundary duality: its quadratic form is the strictly positive outgoing flux for any nonzero trace. Let
\[
 X=\{v\in H^1(W):\gamma_{\partial A}v=0\},\qquad
 q_\alpha[v]=\int_W(|\nabla v|^2-k^2|v|^2)
 -\langle\gamma_\Gamma v,(R+\cot(\alpha/2) I)\gamma_\Gamma v\rangle .
\]
For \(f\in L^2(W)\) use \(v=Gf\). Green's identity on \(W\) and \(\partial_{\nu_B}v=\Lambda^+\gamma_\Gamma v\) give exactly
\(\langle f,(L-\cot(\alpha/2)M)f\rangle=q_\alpha[v]\), with inner products linear in the second argument. The range of \(G\) is form-dense in \(X\). Approximate by smooth \(v\) on the closed shell with zero inner trace. For each such \(v\), keep its outer trace \(g\) and change its normal derivative to \(\Lambda^+g\). In an inner collar with coordinate distance \(s\ge0\) from \(\Gamma\), add a term \(s\chi(s/\varepsilon)h(y)\) with \(h\) smooth chosen for the required derivative and \(\chi=1\) near zero, compactly supported. Its \(H^1\) norm tends to zero. The corrected interior field glues with equal trace and derivative to the outgoing exterior solution of trace \(g\), so is \(Gf\) for its interior forcing. Density and continuity of the form identify the negative indices by approximating a basis of every finite strictly negative subspace. In particular
\[
                         P_w(\alpha)=n_-(q_\alpha).                           \tag{4}
\]

The forms are closed semibounded on \(X\), with compact resolvent in \(L^2(W)\). For instance \(R\) has negative elliptic principal symbol \(-|\xi|\), bounded above in form by a constant times the boundary \(L^2\) norm. \(I\) is smoothing since the incoming and outgoing principal boundary singularities agree (also it factors by the smooth far map of a boundary trace and its adjoint). Infinitesimal trace bounds give the Gårding estimate with a positive \(H^1\) term. The shell is connected: any point can follow a path in the connected exterior of \(A\) to the interior collar of the connected outer wall before its first exit from \(B\); that collar is connected and disjoint from \(\bar A\).

Put \(n=N_W^D((0,k^2])\). The span of the first \(n\) all-Dirichlet eigenfunctions has \(q_\alpha\le0\), and orthogonal projection of this span to the strictly negative spectral space of \(q_\alpha\) is injective. A vector killed by the projection has both zero form value and no negative spectral part, so lies in the full form operator's kernel. Since it also has zero trace on \(\Gamma\), its natural boundary condition gives zero derivative there. Boundary Cauchy uniqueness forces it to vanish. Hence \(n_-(q_\alpha)\ge n\).

As \(\alpha\uparrow 2\pi\), the added coefficient \(-\cot(\alpha/2)\) tends increasingly to \(+\infty\). The negative index is eventually exactly \(n\). Otherwise along \(\alpha_l\uparrow2\pi\) choose \(n+1\) orthonormal eigenvectors spanning a negative subspace at each \(l\). A common lower Gårding bound for the unpenalized form gives uniform \(H^1\) bounds on these vectors and forces their \(I\)-trace quadratic forms to tend to zero. Compactness in \(L^2(W)\), weak \(H^1\) compactness and positivity of \(I\) yield \(n+1\) orthonormal limits of zero outer trace. For each linear combination lower semicontinuity of the unpenalized closed form, using strong \(L^2(W)\) convergence, makes its limiting all-Dirichlet form nonpositive. This contradicts the definition of \(n\).

**Dependence on the phase cut.** We recall the shell boundary identification used in the archived frequency-crossing proof, keeping \(k\) fixed here. The kernel dimension of \(q_\alpha\) equals the multiplicity of \(e^{-i\alpha}\) for \(S_A^*S_B\). To check orientation put \(\zeta=e^{i\alpha}\), \(a=\zeta/(\zeta-1)\). Given a kernel field of boundary trace \(g\), take the pure outgoing and incoming exterior fields \(v^\pm\) of the same trace. Their combination \(v=a v^++(1-a)v^-\) has derivative \((R+\cot(\alpha/2)I)g\). It glues to the shell, giving the field for \(A\), while \(v-v^+\) satisfies the wall of \(B\). Their incoming data \(h\) agree, and their outgoing coefficients have ratio \(a/(a-1)=\zeta\). Thus \(S_B h=e^{-i\alpha}S_A h\). The incoming far coefficient is smooth, and incoming Rellich plus boundary uniqueness give injectivity. Conversely for such \(h\), let \(v^+\) be the difference of the original \(A\) and \(B\) totals in the exterior of \(B\). It is purely outgoing. Form \(v^-\) from its trace as above. The field \(v-v^+\) then has zero wall on \(B\) and exactly the outgoing coefficient of the \(B\)-total. By unitarity on angular data its incoming coefficient also agrees, so \(v\) agrees with the \(A\)-total on that exterior. The shell supplies the inverse correspondence. Incoming and outgoing coefficients here are in the same Herglotz coordinates for the two obstacles.

As \(\alpha\) increases the forms increase. Their derivative is \(\tfrac12\csc^2(\alpha/2)\langle\gamma v,I\gamma v\rangle\), positive definite on each kernel since zero outer trace of a kernel field forces zero outer derivative. At every crossing the strictly negative index therefore drops exactly by its kernel dimension, already taking the lower value at the crossing. This follows by local analytic reduction to the finite isolated eigenvalue cluster and compression of the derivative to its kernel. A compact cut interval away from \(0,2\pi\) has finitely many crossings since the endpoint scattering operator is identity plus compact. The eventual constant \(n\) near \(2\pi\) excludes crossings there. Counting back from that end proves (1).

**Integrated bound.** The physical angular velocity satisfies \(iS_t^*\dot S_t=cH_t^*H_t\) where \(H_t h=w^{1/2}U_t[h]|_W\), by the same Green flux or by differentiating the factorization. For finite \(T\) and a closed cut interval away from 1, each finite-dimensional spectral cluster has clockwise angle speeds equal to the eigenvalues of the compression of \(cH_t^*H_t\) at each coincident angle. Local selfadjoint logarithms and a finite subdivision of \([0,T]\) give these branches on a slightly enlarged cut interval. Integrate their speeds only for branches inside the interval. The sum is bounded by \(c\,\mathrm{Tr}(H_t^*H_t)\) at each strength. Changing variables on the increasing branches counts all actual passages with multiplicity. Increase \(T\) to infinity and enlarge the cut to \((0,2\pi)\). Monotone convergence and (1) imply \(b_w\ge\int_0^{2\pi}P_w(\alpha)d\alpha=2\pi n+\sum_j\beta_j\). Since \(\beta\ge |1-e^{-i\beta}|\), the second inequality in (2) follows.

For finiteness at large \(t\), use the interior energy
\(E=\|\nabla U_t\|_{W}^2+\int_W(tw-k^2)|U_t|^2\). Writing \(\eta^2=t\,\operatorname{ess\,inf} w-k^2>0\), the trace inequality gives \(\|g\|_{L^2(\Gamma)}^2\le C E/\eta\) for \(\eta\ge1\), \(g=U_t|_\Gamma\). The transmitted exterior derivative is \(\Lambda^+g+\partial_\nu U_B\). Taking real parts in the energy identity, the bound for \(R\) above gives \(E\le C E/\eta+C\|\partial_\nu U_B\|_{L^2(\Gamma)}(E/\eta)^{1/2}\). Absorb the first term to get \(\int_W w|U_t|^2\le C\|\partial_\nu U_B\|^2\eta^{-3}\), uniformly in direction. Lower strengths have bounded fields on compact parameter intervals. This proves finiteness.

Finally, a one-plane equality gives two independent real Dirichlet eigenfunctions at \(k^2\) in \(W\) by the archived comparison lemma: proportional real and imaginary parts on this open shell would propagate a fixed real phase to the entire exterior and contradict the single traveling plane at infinity. The connected shell has simple ground eigenvalue, so \(n\ge3\). The lower bound (2) is already present on any shell passing this spectral prerequisite. Old references 107–110 prove the phase-passage necessity and its at-least-two multiplicity for each chosen chamber. Neither these counts nor (1) specify whether the measured plane itself belongs to the matching space.

