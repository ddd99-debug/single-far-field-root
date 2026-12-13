# Proposition 309. A unitary spectral coordinate on the whole true exterior with the incident direction as time gauge

## statement

Fix any original body \(D\), set \(G=G_D\), and use \(\mathcal E_D=\dot H^1_0(G)\), the completion of compactly supported smooth functions for the gradient norm, identified by zero extension with a subspace of \(\mathcal E=\dot H^1(\mathbb R^3)\). Inner products are linear in the second entry. Put \(P_D\) for the energy projection and \(T=i(-\Delta)^{-1}\partial_d\) on the full space with maximal Fourier multiplier domain. The compression \(P_D T\) on \(C^\infty_c(G)\) is essentially selfadjoint. Write \(T_D\) for its closure.

Use signed real auxiliary wavenumbers \(t\ne0\), with the outgoing sign \(e^{itr}\) for both signs of \(t\). Set \(U_D^+(x;a,t)=e^{ita\cdot x}+s_D^+(x;a,t)\), and let \(U_D^-\) use the opposite radiation sign with the same incident. Then
\[
 (W_D u)(t,\theta)=\int_G e^{itd\cdot x}U_D^+(x;-\theta,t)(-\Delta u)(x)\,dx
\]
on test functions extends to a unitary map onto
\[
 \mathcal L=L^2(\mathbb R\times S^2,dt\,d\theta/(16\pi^3)),\qquad
 W_D T_D W_D^{-1}=M,\quad M(t)=1/(2t).
\]
The same holds for \(V_D\) obtained by replacing \(+\) by \(-\). In particular its test at \(k,d\) pairs the gradient with the **actual outgoing** retimed total. These transforms are mathematical representations using the direct problem, not additional observations.

## proof

The full multiplier is the real function \(-d\cdot\xi/|\xi|^2\) on the Fourier energy space. Tests belong to its domain. A deficiency vector \(u\in\mathcal E_D\) for a nonreal \(\lambda\) satisfies
\[
                 (-\lambda\Delta-i\partial_d)u=0\quad\text{in }G.
\]
The distribution \((-\lambda\Delta-i\partial_d)u\) on the full space is compactly supported on the wall and belongs to \(\mathcal E^*\). Indeed it is locally \(H^{-1}\), and a compact cutoff is bounded from \(\mathcal E\) to \(H^1\) by the \(L^6\) Sobolev inequality. Hence \(\partial_d u\in\mathcal E^*\), exactly the multiplier domain condition. Pair the distribution with \(u\) by density of the exterior tests. Taking the imaginary part gives \((\Im\lambda)\|u\|^2=0\). Vanishing of both deficiency spaces proves essential selfadjointness. The same test argument places every member of \(\mathcal E_D\cap\operatorname{Dom} T\) in the closure with action \(P_D T\). Zero is not an eigenvalue, since the derivative in direction \(d\) would vanish in the exterior and also in the extension, which is in \(L^6\).

For \(\Im z>0,\ \lambda=1/(2z)\), and \(u\) a test, the resolvent is
\[
 (\lambda-T_D)^{-1}u=2z e^{-izd\cdot x}
 (-\Delta_{G,\mathrm{Dir}}-z^2)^{-1}\big(e^{izd\cdot x}(-\Delta u)\big).
\]
In fact the right side has zero trace and finite energy. Outside a fixed ball the retimed outgoing expansion and one derivative are bounded respectively by \(C e^{-r(\Im z)b}/r\) and \(C e^{-r(\Im z)b}(\sqrt b+1/r)/r\), \(b=1-\widehat x\cdot d\), just as in reference 171. The derivative estimate is square integrable since the sphere measure reduces to \(2\pi\,db\). Cutoffs and the zero trace give membership in \(\mathcal E_D\). Testing the conjugated equation now proves the resolvent formula by selfadjointness.

In the pairing with \(u\) only compact restrictions of the ordinary resolvent occur. They extend continuously to every nonzero real \(t\) from the indicated side, locally uniformly, by outgoing uniqueness and the truncated-ball Dirichlet problem with the sphere radiation map as in Proposition 65, with conjugation for \(t<0\). At the limit, the ordinary source is \(g=e^{itd\cdot x}(-\Delta u)\). Its FF4 is \(\int U_D^+(x;-\theta,t)g(x)\,dx\) by Green's formula with the reciprocal plane solution, the two outgoing terms having zero limiting bilinear Wronskian. The imaginary part of the pairing of \(g\) with its outgoing solution is \(t\|W_Du(t,\cdot)\|_2^2/(16\pi^2)\), by integration on a large ball. Thus the imaginary part of the energy resolvent pairing at the lower bank of \(\lambda\) is \(2t^2\|W_Du(t,\cdot)\|_2^2/(16\pi^2)\). The spectral theorem writes that imaginary part off the axis as the spectral measure convolved with the Poisson kernel times \(\pi\). Taking the locally uniform limit and using \(|d\lambda|=dt/(2t^2)\) in absolute measure gives precisely the measure asserted. There is no remaining mass at zero. The upper bank gives the identical assertion with the incoming solutions, with both signs in the imaginary part reversed.

Polarization and density give an isometry intertwining spectral projections. Indeed, compression of a multiplier projection to the isometry range is a projection by the spectral formula, so the range reduces it, by the Pythagorean identity. To see surjectivity, take an orthogonal vector and multiply by all spectral interval indicators. Its angular section at almost every \(t\) annihilates the transform of every test, first using a countable test family dense on compact exhaustions, then continuity. Thus a superposition \(H\) of the indicated true solutions with an \(L^2\) angular density has \(e^{itd\cdot x}H\) harmonic in \(G\) and hence independent of \(d\cdot x\) by its gauged equation. It tends to zero at infinity. This follows for the incident by smooth approximation in \(L^1(S^2)\) and decay for smooth densities, and for the scattered term by the far expansion. Independence along the axis makes it zero on an exterior open set, and continuation makes \(H=0\) throughout \(G\). Its entire incident must then be radiating with one sign, so is zero by entire radiation uniqueness. Fourier injectivity forces the angular density to vanish. This proves both onto assertions. Since \(\overline{U_D^+(x;d,k)}=U_D^-(x;-d,k)\), the stated evaluation follows by integration by parts. This exterior construction complements the bounded condenser and frozen-source calculations in native 35-design and 51-V1.

# Proposition 310. The actual family of scattered fields in energy coordinates

## statement

Let \(h_D\) be the Newtonian equilibrium potential, equal to one on the material and harmonic in \(G_D\), with finite energy and vanishing at infinity. For \(\Im z>0\) let \(\eta_D(z)=e^{-izd\cdot x}s_D^+(x;d,z)\) on the true fluid, extended by \(-1\) on the material. Write \(F_D(t)=F_D(\cdot;d,t)\) for the physical column with the signed convention of Proposition 309. Then
\[
 \eta_D(z)+h_D\in\mathcal E_D,\qquad
 W_D(\eta_D(z)+h_D)(t,\theta)=\frac z{t-z}F_D(t,\theta).
\]
With \(q_D(z)=\partial_{\nu_D}U_D^+(\cdot;d,z)\), the free transform, defined by the same formula without an obstacle, satisfies
\[
 W_0\eta_D(z)(t,\theta)=\frac{t}{t-z}B_D(z,t,\theta),\qquad
 B_D(z,t,\theta)=-\int_{\partial D} e^{it(d-\theta)\cdot y}e^{-izd\cdot y}q_D(z,y)\,dS_y.
\]
In particular \(B_D(z,z,\theta)=F_D(z,\theta)\). The first formula uses the varying direct response at \(t\), the second uses the frozen physical pressure at \(z\).

## proof

For a compact smooth \(h=1\) near \(\bar D\), \(h_D=(1-P_D)h\) by the Dirichlet principle. The actual \(\eta_D(z)\) belongs to \(\mathcal E\) by the estimates in Proposition 309 and has zero jump in value. It is in \(\operatorname{Dom}T\) since
\[
 (-\Delta-2iz\partial_d)\eta_D(z)=-e^{-izd\cdot y}q_D(z)\,dS_y
\]
and the compact layer is in \(\mathcal E^*\). Hence \(P_D(\lambda-T)\eta_D(z)=0,\ \lambda=1/(2z)\), with \(\eta_D(z)+h\in\mathcal E_D\). For \(\lambda_t=1/(2t)\), applying Proposition 309 to the equation for \(\eta_D+h\) and subtracting \(W_D P_Dh\) gives
\[
 W_D(\eta_D+h_D)(t,\theta)
   =\frac{[W_D P_D(\lambda_t-T)h](t,\theta)}{\lambda-\lambda_t}.
\]
Here the numerator denotes the linear combination evaluated at \(t\), with \(\lambda_t\) as scalar coefficient.

In the transform formula one may replace \(-\Delta u\) by any smooth compact source \(g\) in \(G_D\) and \(u\) by its zero-trace energy potential. Indeed the resolvent proof of Proposition 309 applies unchanged with that right hand side, and polarization with tests shows equality of the transform by density. The numerator thus integrates \(e^{itd\cdot x}U_D^+(x;-\theta,t)\) against \(\lambda_t(-\Delta h)-i\partial_d h\) in \(G_D\). The gauged source after multiplication by the plane is \(\lambda_t(-\Delta-t^2)(e^{itd\cdot x}h)\). Integrating by parts leaves \(-\lambda_t\int_{\partial D} e^{itd\cdot y}\partial_\nu U_D^+(y;-\theta,t)\,dS_y=\lambda_t F_D(t,\theta)\). The last reciprocity equality follows by Green's bilinear identity on the two scattered fields, whose outgoing term at infinity cancels, and on the two incident planes inside \(D\). Since \(\lambda_t/(\lambda-\lambda_t)=z/(t-z)\), this proves the first assertion.

The free coordinate is \(W_0 u=|\xi|^2\widehat u(\xi)\) at \(\xi=t(\theta-d)\), with \(\widehat u(\xi)=\int e^{-i\xi\cdot x}u(x)\,dx\). This is unitary by change of variables, as the Jacobian is \(t^2(1-d\cdot\theta)=|\xi|^2/2\), and the map is one-to-one off null sets. The full-space layer equation above has Fourier multiplier \(|\xi|^2+2z d\cdot\xi=|\xi|^2(t-z)/t\). This proves the second formula. No equality of the bodies at variable wavenumber is required.

# Proposition 311. Exact removal of the incoming plane's infinite energy from the two spectral descriptions

## statement

For a single true body define
\[
 a_D(\theta)=\min_{\bar D}(d-\theta)\cdot y,\qquad
 b_D(\theta)=\max_{\bar D}(d-\theta)\cdot y.
\]
Use a bounded continuous \(a\le a_D\). In spectral coordinates use the time transform
\(\check g(s,\theta)=(2\pi)^{-1}\int e^{-its}g(t,\theta)\,dt\), with norm measure \(ds\,d\theta/(8\pi^2)\).
For the prescribed real \(k\) define the explicit function
\[
 L_a F(x)=\frac{ik}{8\pi^2}\int_{(d-\theta)\cdot x<a(\theta)}
                 e^{-ik(d-\theta)\cdot x}F(\theta)\,d\theta.
\]
Use almost-everywhere spatial values. Let \(\eta_D(k)=e^{-ikd\cdot x}U_D^+(x;d,k)-1\), with the total extended by zero on the material. Then
\[
 R_D=\eta_D(k)-L_a F_D(k)\in\mathcal E,\qquad R_D+h_D\in\mathcal E_D.
\]
The exact coordinates, with removable divisions, are
\[
 \begin{split}
 Z_D=W_0 R_D
 &=\frac{t B_D(k,t)-k e^{i(t-k)a}F_D(k)}{t-k},\\
 Y_D=W_D(R_D+h_D)
 &=\frac{k(F_D(t)-e^{i(t-k)a}F_D(k))}{t-k}.
 \end{split}
\]
Here \(\check Z_D\) is supported on \(a(\theta)\le s\le b_D(\theta)\), and \(\check Y_D\) on \(s\ge a(\theta)\). In particular
\[
                 \|Z_D\|_{\mathcal L}^2=\mathrm{cap}(D)+\|Y_D\|_{\mathcal L}^2,
           \qquad \mathrm{cap}(D)=\|h_D\|^2_{\mathcal E}.
\]
The subtracted function vanishes on the interior of \(\operatorname{conv}\bar D+\mathbb R_+d\). For a common threshold it is the very same function on both banks of a match.

## proof

First \(W_D^{-1}g=W_0^{-1}g\) after extension whenever \(\check g\) is supported in \(s<a_D(\theta)\). To see this, for an exterior test \(u\) the transform difference \(W_Du-W_0u\) has no time support there. It is the difference of the two far responses of the retarded wave source
\[
                     (-\Delta u)(x)\delta(s-d\cdot x)
\]
with and without the body, by the reciprocal source formula of Proposition 309. At any wall point \(y\), the free signal from \(x\) arrives no earlier than \(d\cdot x+|x-y|\ge d\cdot y\). The resulting scattered signal from \(y\) reaches the radiation parameter in direction \(\theta\) no earlier than \(d\cdot y-\theta\cdot y\). This uses finite propagation, without any assertion about absence of trailing rays.

For details, smooth the temporal impulse by a causal compact approximate identity. The retarded exterior solution with zero data before the source has bounded energy after the source, also for all temporal derivatives, by the wave energy identity. Local Sobolev estimates up to the smooth boundary give distributional temporal growth bounds for its conormal. The difference from the free solution is the retarded single layer of the negative total conormal, by extending the total by zero in the material. Its radiation signal is the surface integral of that density at \(s+\theta\cdot y\), by the free retarded kernel \(\delta(s-|x|)/(4\pi |x|)\). Taking the upper-half-plane Fourier transform gives the outgoing direct problem by the energy bound, and the real-axis limit agrees on every compact interval away from zero with the indicated smoothed spectral difference. There is no zero-frequency contribution supported at a point. Indeed the compactly restricted outgoing Dirichlet solution is regular at zero by static uniqueness and the sphere radiation map (or the Newtonian single layer with its invertible energy pairing). Thus the time-distribution identity holds globally. Passing to the \(L^2\) limit uses Proposition 309 and the bounded approximate-identity multipliers. This proves the support assertion as in native 49-MT8, now with the test-dependent volume source. Pairing with \(g\) gives \(W_D^{-1}g=P_DW_0^{-1}g\), which implies equality by unitarity and equality of norms.

For \(\Im z>0\) put
\[
               E_a(z,t)=\frac{z}{t-z} e^{i(t-z)a}F_D(z).
\]
Its inverse in time is \(iz e^{-izs}F_D(z){\bf1}_{s<a}\). This equals the early part of \(W_0\eta_D(z)\). In fact \(B_D(z,t)\) is the transform of the negative gauged conormal pushed onto the interval \([a_D,b_D]\). Use \(t/(t-z)=1+z/(t-z)\) and convolve with \(i e^{-izs}{\bf1}_{s<0}\) for the inverse of \(1/(t-z)\). The same computation gives zero above \(b_D\). Also \(W_0h_D\) is the transform of the static wall charge under the same push-forward, since \(-\Delta h_D\) is that charge. By the early inverse equality just proved, the projections of \(W_D(\eta_D(z)+h_D)\) and \(W_0(\eta_D(z)+h_D)\) onto the early space agree. Thus subtracting \(E_a\) removes precisely the stated early part from both descriptions.

As \(z=k+i\epsilon\to k\), the exterior residual \(z(F_D(t)-e^{i(t-z)a}F_D(z))/(t-z)\) converges strongly in \(\mathcal L\). Locally near \(k\) this follows from the analytic divided difference with bounded \(a\). Away from there use \(\int\|F_D(t)\|_2^2(1+t^2)^{-1}dt<\infty\), which follows from Proposition 310 at \(z=i\). Hence in full energy \(\eta_D(z)-W_0^{-1}E_a(z)\) has a strong limit. Inverting the free Fourier change of variables gives
\[
 W_0^{-1}g(x)=\frac1{8\pi^2}\int_{S^2}\check g((d-\theta)\cdot x,\theta)\,d\theta .
\]
This follows first for smooth packets by ordinary inversion, then locally in \(L^2_x\) by Cauchy–Schwarz and the bound on any fixed ball \(\int|\check g((d-\theta)\cdot x,\theta)|^2dx\le C |d-\theta|^{-1}\|\check g(\cdot,\theta)\|_2^2\), using \(\int_{S^2}|d-\theta|^{-1}d\theta<\infty\) in the integrated Minkowski estimate. For \(E_a\) dominated convergence on compact spatial sets now gives precisely \(L_a F_D(k)\). Local physical convergence identifies the energy limit with \(R_D\). The free formula follows by taking the almost-everywhere limit along a strongly converging subsequence. The time supports pass by closedness. Orthogonality to the equilibrium potential gives the norm identity. Finally \((d-\theta)\cdot d\ge0\), so the early integration set is empty throughout the indicated downstream region.

# Proposition 312. The paired energy decomposition including every hidden bank

## statement

At a match put \(E\) equal to the unbounded common fluid and \(K=\mathbb R^3\setminus E\). Use \(a=a_K\) in Proposition 311, computed on this compact set. Write \(h_K=(1-P_E)h\) for a compact smooth \(h=1\) near \(K\), \(P_E\) the projection to \(\mathcal E_E=\dot H^1_0(E)\), and \(C_K=\|h_K\|^2\). Let \(R_E\) use the common total \(U_E\) on \(E\), extended by zero on \(K\), in the formula for \(R_D\). For either \(j=A,B\) put
\[
 W_j^{\rm cell}=G_j\setminus\overline E,\qquad
 v_j={\bf1}_{W_j^{\rm cell}}U_j,\qquad w_j=e^{-ikd\cdot x}v_j.
\]
Let \(I_j=W_j|_{\mathcal E_E}\), where \(W_j\) without superscript is the exterior transform of Proposition 309. Then \(I_j\) is an isometry from the **same** space for both banks and
\[
 \begin{split}
 I_j^*Y_j&=R_E+h_K,\\
 (1-I_jI_j^*)Y_j&= W_j(w_j+h_j-h_K),\\
 \|(1-I_jI_j^*)Y_j\|^2&=2k^2\|v_j\|_2^2+C_K-\mathrm{cap}(j),\\
 \|Z_j\|^2&=\|R_E\|^2+2k^2\|v_j\|_2^2 .
 \end{split}
\]
In particular at a nested match \(A\subset B\) put \(J=W_A W_B^{-1}\) with zero extension understood. This is an isometry on \(\mathcal L\) and
\[
 J^*Y_A=Y_B,\quad
 (1-J^*)Y_A=\frac{k(F_A(t)-F_B(t))}{t-k},\qquad
 \|(1-JJ^*)Y_A\|^2=2k^2\|v_A\|_2^2+\mathrm{cap}(B)-\mathrm{cap}(A).
\]

## proof

The two extended totals are continuous separately and zero on their own material. Their common restriction to \(E\) vanishes on \(\partial E\), which is contained in the union of the true walls. Locally the zero extensions of the actual totals are Lipschitz. On any bounded part of \(E\) the common field is bounded by a constant times distance to its boundary near that boundary. Distance cutoffs therefore put local compact truncations of the common restriction into \(H^1_0(E)\). The same argument on the other sides shows \(v_j\in H^1_0(W_j^{\rm cell})\) with the specified extension. In particular no identification in a hidden common component is used. The bounded variational Dirichlet equation gives \(\|\nabla v_j\|^2=k^2\|v_j\|_2^2\) and \(\int \Im(\bar v_j\nabla v_j)=0\), the latter by testing with the three coordinate multiples of \(v_j\). Thus \(\|w_j\|^2_{\mathcal E}=2k^2\|v_j\|_2^2\).

The filled set lies in the convex hull of the two bodies since points outside it escape to infinity. The early function is zero almost everywhere on \(K\) by Proposition 311. Moreover it has locally finite energy and belongs locally after cutoff to \(H^1_0(E)\). For the latter assertion one can approximate its real and imaginary parts by signed truncations away from zero once continuity near \(K\) with zero boundary values is known. At a point of \(K\) equality \((d-\theta)\cdot x=a_K(\theta)\) can hold off \(\theta=d\) only for a supporting plane at \(x\). Such a point is on one of the two smooth bodies, with the supporting normal fixed by that body, or lies in the interior of \(K\). The first case gives a null set of \(\theta\), since the direction of \(d-\theta\) determines \(\theta\ne d\), and the second gives none. Dominated convergence gives the required decay to zero at every boundary point, uniformly there by compactness. These facts give \(R_E+h_K\in\mathcal E_E\), using \(R_E=R_j-w_j\) and cutting off at infinity by the \(L^6\) Sobolev estimate.

We have the orthogonal decomposition
\[
 R_j+h_j=(R_E+h_K)+w_j+(h_j-h_K)
\]
in \(\mathcal E_j\). Indeed \(h_j-h_K=P_E h-P_j h\) is orthogonal to \(\mathcal E_E\), and \(w_j\) has zero pairing with \(h_K\) by disjoint gradient supports and with \(h_j\) by exterior Dirichlet orthogonality. Its pairing with \(\mathcal E_E\) is also zero. Nested projections give \(\|h_j-h_K\|^2=C_K-\mathrm{cap}(j)\). Apply the unitary maps and take norms. The common threshold cancels exactly in the difference of the exterior formulas in Proposition 311. For nested bodies \(E=G_B\) and \(K=\bar B\), proving the final identities.

# Proposition 313. Angularly coupled Radon loss for the one physical plane and arbitrary comparison components

## statement

Use the hypotheses of Proposition 312 and one \(j\) with \(v_j\ne0\). The test direction \(e\in S^2\) below changes only a multiplier. Always use the **one** incident \(p=e^{ikd\cdot x}\). For any compact \(H^1\) field \(v\) put
\[
 N_e(v)(n,u)=-\partial_u^2\int_{n\cdot x=u}e^{-ike\cdot x}v(x)\,dA_x,\qquad
 l_j(n)=\min_{\bar j} n\cdot x,\quad r_j(n)=\max_{\bar j} n\cdot x .
\]
Use \(l_K,r_K\) on the filled set. Define
\[
 B_e(t,n)=-\langle (\Delta+k^2)U_E^0,\ e^{itc n\cdot x-ike\cdot x}\rangle,\qquad
 c=2e\cdot n>0,\quad \theta=e-cn ,
\]
where \(U_E^0\) is the common total extended by zero. The compact distribution acts bilinearly. In particular \(B_e(k,n)=F(\theta;d,k)\). Define the two exterior plane intervals \(\mathcal P_j(n)=[l_K,l_j)\cup(r_j,r_K]\), with arguments \(n\) understood. On them \(N_e(v_j)\) is given by
\[
 D_e(n,u)=c\left[
     ik{\bf1}_{u<l_j}e^{-ikcu}F(\theta;d,k)
       -\left(\frac{t B_e(t,n)}{t-k-i0}\right)^{\!\vee}(cu)\right],
\]
where the inverse is in \(t\) with the convention of Proposition 311. Extend to \(e\cdot n<0\) by simultaneous reversal of \(n,u\). Then for almost every \(e\),
\[
 \frac1{8\pi^2}\int_{S^2}\int_{\mathcal P_j(n)} |D_e(n,u)|^2du\,dn
                         < 2k^2\|v_j\|_2^2.
\]
The strict deficit has positive infimum on each collection of directions of fixed positive area **after integrating over the collection**, for each fixed nonzero \(v_j\). The entire missing middle interval on even a positive-area collection of directions, if supplied, would distinguish any two compact \(H^1\) fields having the same exterior plane values.

## proof

For compact \(H^1\) fields the one-dimensional Fourier transform of \(N_e(v)\) in \(u\), with negative sign in the forward exponential, is \(\rho^2\widehat{(e^{-ike\cdot x}v)}(\rho n)\). Polar coordinates with both signs and Plancherel therefore give
\[
       \int |N_e(v)|^2du\,dn=8\pi^2\|\nabla(e^{-ike\cdot x}v)\|_2^2 .
\]
For \(v_j\) the energy on the right divided by \(8\pi^2\) is \(2k^2\|v_j\|_2^2\) independently of \(e\), by the coordinate tests in Proposition 312.

Let \(B_{j,e}\) use \(U_j^0\) in place of \(U_E^0\). These sources are compact, and their difference is \((\Delta+k^2)v_j\) before inserting the minus sign. Hence \(B_{j,e}(k,n)=B_e(k,n)=F(\theta;d,k)\) by the true layer identity. At arbitrary \(t\) one has exactly
\[
 B_{j,e}(t,n)-B_e(t,n)=t(t-k)c^2\widehat{(e^{-ike\cdot x}v_j)}(-tc n).
\]
After multiplication by \(t/(t-k-i0)\) and inverse transformation the result is \(N_e(v_j)(n,s/c)/c\). The inverse of \(B_{j,e}\) is supported on \([c l_j,c r_j]\), and that of \(1/(t-k-i0)\) is \(i e^{-iks}{\bf1}_{s<0}\). Convolving proves the stated exterior formula including the factor \(c\). The difference is in the indicated \(L^2\) after the change of variables even if the separate terms are defined distributionally. Also \(N_e(v_j)\) vanishes off \([l_K,r_K]\).

Here is the strictness argument. Suppose the middle restriction of \(N_e(v)\) is zero for a positive-area set of \(e\). This restriction depends real analytically on \(e\) with values in the fixed \(L^2(dn\,du)\), by compact spatial support, boundedness of the map at \(e=0\) from \(H^1\), and multiplication by an entire exponential. Scalar pairing and the zero-set property of real analytic functions imply vanishing for all \(e\). Choose a ball \(B(x_0,b)\subset j\). For almost every \(n\), vanishing holds distributionally on \(|u-n\cdot x_0|<b\) simultaneously for all \(e\), by a countable dense subset and continuity against each smooth test using compact support. In the plane coordinates \(x=un+y,\ y\perp n\), put \(H(\xi,u)=\int e^{-i\xi\cdot y}v(un+y)\,dy\). Each \(|\xi|<k\) occurs in the two multipliers with \(ke=\xi\pm\alpha n,\ \alpha=\sqrt{k^2-|\xi|^2}\). Therefore
\[
                     (\partial_u\mp i\alpha)^2 H(\xi,u)=0
\]
for both signs on that interval. Subtracting then adding gives \(H=0\) there. Analyticity in the transverse frequency against each \(u\)-test gives \(v=0\) on the full slab. Almost every \(n\) supplies such a slab. Every \(x\) belongs to a positive-area set of these slabs, so Fubini gives \(v=0\). This applies also to a difference of two compact fields. For nonzero \(v_j\) the nonnegative deficit thus vanishes only on a null set. Its sublevel measures tend to zero, giving the integrated uniform assertion.

The positive-area qualification for recovering a general compact field matters. For one chosen \(e\), take \(j\) a ball about zero and \(v=e^{ike\cdot x}f(|x|)\) with nonzero smooth \(f\) supported in an annulus outside it. The central plane integrals after modulation are constant \(2\pi\int r f(r)\,dr\), so their second derivatives vanish. This is a test of the information lost by the middle restriction, not a physical second wall.
