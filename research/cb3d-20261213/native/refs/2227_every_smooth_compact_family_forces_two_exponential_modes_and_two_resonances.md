# Two exponentially large real modes and two resonances for any compact smooth family

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a compact family of original solids for the \(C^\infty\) normal graph topology and a ball \(H\) containing them with positive clearance. For a member \(C\), let \(s_1(C)\ge s_2(C)\) be the two singular values of the real map
\[
    \mathbb R^2\longrightarrow L^2(H\cap G_C;\mathbb R),\qquad
    (a,b)\longmapsto a\Re U_C+b\Im U_C
\]
at the actual experiment. There are constants \(c>0,\ k_0\) such that at any \(k\ge k_0\), \(d\in S^2\), if two **different** members have identical complete complex columns, then:

1. At least two entries in the combined list of four singular values are at least \(e^{ck}\).
2. At least two entries in their combined list of actual outgoing Dirichlet **wavenumber resonances**, counted with multiplicity, lie within \(e^{-ck}\) of \(k\).

More precisely each member contributes at least as many such resonances (possibly at a smaller exponential rate) as its number of exponentially large modes with the uniform rate in part 1. In particular on a high-frequency matching sequence if one member has subexponential true total norm, the other must have an exponentially large **minimum over all real quadratures** and itself supply both resonances. This applies, for example, when one is weakly star-shaped about a point of its closed material. No good transverse normal, analytic chart, curvature or nontrapping hypothesis is needed for parts 1–2. These conclusions leave general prescribed-frequency uniqueness open.

## Proof

### 1. Reduction to a single real projection of one rival

Suppose part 1 fails. Pass to a sequence \(k_j\to\infty,\ d_j\to d\) with second largest of the four entries subexponential, meaning that the logarithm of two plus that entry is \(o(k_j)\). Pass to smoothly converging pairs \(X_j\to X,\ Y_j\to Y\) and label them so \(U_{X_j}\) has subexponential norm in \(H\), and for some phases \(\gamma_j\), \(V_j=P_j U_{Y_j}\) has subexponential norm there, with \(P_j z=\Re(e^{-i\gamma_j}z)\). Indeed choose \(Y_j\) to supply a largest entry. Put \(h=1/k_j\).

We use the attached smooth-family argument (Appendix A) and specify how to work with just this much control. Fix **any** unit \(n_0\perp d\) and write \(z_0=H_X(n_0)\), where \(H_C(n)=\max_{\bar C} n\cdot x\). The outer annulus proof there for \(U_{X_j}\) supplies uniform volume bounds in sufficiently remote annuli and absence of incoming wavefront of its scattered part there. On every fixed larger ball the subexponential volume bounds on \(U_{X_j},V_j\) both hold by the free outgoing representation for \(X_j\) and exact exterior equality. Apply (E3) of Appendix A separately to these two fields, for \(V_j\) using the same zero-trace identities for a real solution with its outer bounds inherited from \(X_j\). Thus in the respective regions
\[
                      n_0\cdot x> H_C(n_0)-\eta,\qquad C=X,Y,         \tag{R2}
\]
for some \(\eta>0\), all the local polynomial bounds in Appendix A hold for \(U_{X_j}\) and \(V_j\). All tests below are in bounded tubes through a fixed distant ring, strictly within the relevant regions. Expansions in limiting ray geometry always use the actual sampled charts, directions and frequencies.

### 2. The reversed direction along a supporting plane

For any fixed horizontal line parallel to \(d\) at height \(z_0\), the incoming part of \(V_j\) in a sufficiently small phase neighborhood of its incoming end with momentum \(d\) is the incident plane times \(e^{-i\gamma_j}/2\) modulo microlocal \(O(h^\infty)\). Indeed in the outer ring \(V_j=P_j U_{X_j}\). The incident conjugate has momentum \(-d\), and the original scattered wave has no incoming wavefront. The remaining issue is the possible conjugation of outgoing radiation of momentum \(-d\) back along this line. We show that this momentum is absent for the original complex solution of \(X_j\) on that end.

We use the smooth scalar Dirichlet propagation theorem through the **whole** glancing set in its usual local form (Melrose and Sjöstrand, [Singularities of boundary value problems I](https://doi.org/10.1002/cpa.3160310504), Hörmander, *Analysis of Linear Partial Differential Operators III*, Definition 24.3.7 and Theorem 24.5.3). We need only that a boundary wavefront point on homogeneous tubes lies on a maximally continued generalized bicharacteristic in the wavefront there. No global uniqueness of a glancing flow is used. For the geometric description see also [Burq, Dehman and Le Rousseau, Definitions 2.7–2.9](https://arxiv.org/pdf/2407.02259). The time-lift and parameter-plateau proof of Appendix A applies without change to the local scalar theorem: near the nonzero time covectors the boundary is noncharacteristic, the normal form is a scalar second normal derivative plus a real tangential principal symbol with nonzero time-frequency derivative, and the added parameter has no differentiations. All arguments are microlocal where \(|\tau|\) is comparable to full frequency. The slice \(s=\sigma=0\) of that proof is invariant also at gliding points since the metric has vanishing parameter derivatives there, the boundary is fixed and the gliding correction is in the normal momentum. Thus the physical paths for the limiting Euclidean exterior are the ones to test. As in Appendix A use a spatial cutoff one near the whole line segment through the ring, supported in (R2) for \(X\), and plateau-supported parameter bumps for the actual \(X_j\) waves. Polynomial spatial bounds there suffice. The assertion about a fixed operator is used only in that neighborhood.

In fact a generalized ray from the free end traveling **along this supporting plane** cannot leave its straight line. Here is the argument allowing accumulation of reflections and infinite order contact. On the upper region of the limiting wall \(n_0\cdot\nu>1/2\), possibly decreasing \(\eta\). Parametrize by physical arclength in the tracing direction. At every ordinary reflection the jump of velocity is a positive multiple of \(\nu\). Away from these isolated hyperbolic hits the velocity derivative is zero for a free or diffractive ray, and for gliding it is the acceleration
\[
                     -\mathrm{II}(v,v)\nu,\qquad \mathrm{II}=D\nu ,
\]
where \(v\) is the current unit velocity and \(\mathrm{II}(v,v)<0\) at a strictly gliding point (the tangent line would enter the material). The corresponding correction is zero at higher order contacts. These are the generalized ray equations, reversible with arclength. They imply convexity of \(r=n_0\cdot x\) while the ray stays high. For precision, the right-continuous height velocity has only upward jumps, has left limits, and at every other time has nonnegative derivative. At an accumulation of hits use the differentiability of the phase path at non-hyperbolic points on the complement of the discrete hit times: the first order expansion of velocity there persists for one-sided limits at intervening hits by approximation with non-hit times. The height velocity is therefore nondecreasing. For example add a small positive linear function of time and use the first possible downward crossing of a level, impossible by the strict right derivative or a positive jump followed by a free segment. Positions integrate the velocity, being locally Lipschitz. Equivalently the height has nonnegative second-order expansion at non-hits and upward derivative jumps at the hits.

The initial height is \(z_0\) and the initial height velocity is zero. The height cannot increase: wherever above \(z_0\) the motion is free and linear, and entry into such an interval from a constant height would require a transverse jump from a tangent velocity or a discontinuity at a non-hit. Thus height stays equal to \(z_0\). No hyperbolic hit is possible, and the acceleration correction vanishes everywhere because it is normal with strictly positive height factor. This proves straight continuation even along a flat face. In particular the trajectory traced backwards from the alleged outgoing \(-d\) goes to the other free ring, still at momentum \(-d\) in the forward convention, where it is not the incident direction. Hence no wavefront path is possible. The fixed-operator propagation and individual time-mode isolation of Appendix A yield the claimed open microlocal absence. This proves the incoming assertion for \(V_j\), including use along converging lines.

### 3. Tilted supports and the case with the real-projection body higher

Choose normals \(N_i\to n_0\) good for both limits, \(a_i=-d\cdot N_i>0\), with strict height ordering or equality on a neighborhood, as in Appendix A. Put \(e_i=d+2a_iN_i\). Here \(i\) is a geometric index on the limits, held fixed as \(j\to\infty\).

Suppose first there are infinitely many \(i\) with \(H_Y(N_i)>H_X(N_i)\). Then the **complex** exposed expansion of Appendix A is available at the higher \(Y\) support \(b_i=x_Y(N_i)\), even though we only estimated one real projection inside the \(Y_j\) fluid. Indeed fix such a large \(i\). Use the convex completion of \(Y_j\) agreeing on a smaller patch. All backwards paths from \(b_i\) for the limiting completion stay in the half-space \(N_i\cdot x\ge H_Y(N_i)\), hence strictly above the \(X\) support, and in (R2) for \(X\) up to the fixed ring, since \(N_i\to n_0\). Shrink the receiving neighborhood so the compact paths retain both strict margins and avoid all remote boundary contacts. On the exterior of the moving completion within these tubes the complex \(Y_j\) solution equals the controlled \(X_j\) solution. Indeed these exterior points stay strictly above the support of \(X_j\) in direction \(N_i\), and can escape in that open half-space outside the convex completion, for instance by horizontal rays in its convex plane sections. The assertion up to the agreeing wall follows from the exterior, with the smooth estimates there. This gives the required polynomial bounds for the complex comparison on just those tubes. The localized plateau proof therefore gives the full exposed expansion.

The entire strict-height contradiction in Appendix A now applies with the names interchanged. In detail the higher expansion gives outgoing momentum \(e_i\) on the upper side, and the lower complex field \(U_{X_j}\) has the polynomial bounds in its own upper region. Absence of a backwards horizontal hit in the limit would exclude that momentum from the lower field by free propagation. Thus limiting heights coincide at \(n_0\) and every shortest foot approaches the upper height. At fixed sufficiently late \(i\) the same higher expansion works in a neighborhood of \(N_i\) by strict separation. The incoming plane on the lower side there is the genuine complex one on the free clear segments. The minimum, Hessian and amplitude comparison in Appendix A give its contradiction. No other control of the complex \(Y_j\) solution is used.

### 4. A common limiting positive cap

Suppose for one sufficiently large fixed \(i\) the support functions agree on a neighborhood, so that the two inverse Gauss maps agree there with a common positive patch. Denote its central point by \(x\), normal \(N=N_i\), and reflected velocity \(e=e_i\). We may restrict to the case \(H_Y(n_0)=z_0\) here: otherwise by continuity all sufficiently late choices have strict ordering. Thus both bands in (R2) cover \(x\) and its relevant backward paths, taking \(i\) large. In particular \(0<-d\cdot N<1\).

Let \(D_j\) be the convex completion of \(Y_j\) on this good patch as in the appendix, with \(U_{D_j}\) its complex plane solution. We claim that
\[
                   V_j-P_j U_{D_j}=O(h^\infty)
                   \quad\text{in all fixed smooth norms}              \tag{R3}
\]
near \(x\) up to the agreeing wall on the exterior side. This claim needs an incoming check for a **real** solution. The difference is real, has zero Dirichlet trace here, and is polynomial on the required exterior tubes for \(D_j\). Every limiting backwards path from \(x\) to the ring departs along an outward or tangent line of this supporting plane. Such a line is also clear of \(X\) and of the limiting completion of \(X\) except for \(x\). In the ring the difference equals \(P_j(U_{X_j}-U_{D_j})\). The original complex difference has no incoming component. For the conjugate term, consider the outgoing momentum of either complex solution on this departing line. Back at \(x\) the exposed-support WKB proof below gives only the incident and reflected velocities \(d,e\) for both solutions. Among outward and tangent departures only \(e\) is possible. For any other departure a short positive distance along the ray is in the free exterior of both limits (also for a tangent by strict support). Absence propagates to the ring in an open neighborhood by free propagation. Therefore all incoming ends for the real difference are clear **except possibly** the reverse of the ray \(e\).

At the central wall the exceptional incoming momentum is \(-e\), reflecting to \(-d\). The incoming \(d\) and its reflection \(e\) are clear for the difference by the preceding argument since \(d\ne-e\). Reality then gives microlocal rapid decrease also at the opposite pair \(-d,-e\). More explicitly, apply the localized fixed-operator proof in the appendix to the nonexceptional incoming ends and propagate up to and through the reflections including the strictly diffractive tangencies; it gives rapid decrease in open spatial momentum charts for the individual sampled modes. The shell of characteristic momenta over the point is compact. The missing transverse chart has the opposite tangential covector to the clear transverse chart, and complex conjugation for the individual real modes supplies its estimates up to the wall, including the normal derivative. Ellipticity handles the other covectors. This yields (R3), shrinking the spatial neighborhood. No absence at \(-e\) for a complex scattered wave taken alone has been assumed.

Use a fixed small disk of common horizontal coordinates with axis \(N\) for the two moving upper graphs there. The \(X_j\)-graph must be strictly higher throughout the disk. A higher \(Y_j\) point would contradict complex nonvanishing for \(X_j\) by the transverse exposed patch result, since both graphs tend to the same cap. An equal point would give local tangency by the ordering and hence equality of bodies by the exposed contact result. All upper rays here reach the joint exterior, as in the common patch argument below.

On the upper \(X_j\)-graph there is a point where \(e^{-i\gamma_j}p_j=1\) for each large \(j\), with \(p_j\) the incident wave. Indeed \(d\) is not normal at \(x\), so the directional coordinate has an interval of uniformly positive length on a smaller disk. At that point set \(s_j=U_{D_j}-p_j\). We have \(1+P_j s_j\ge1-|s_j|\ge c\,\Delta_j\), where \(\Delta_j>0\) is the vertical difference of heights there. The last inequality follows from the strictly negative derivative of the scattered modulus along the transverse reflected rays in (3) of the appendix, and uniform local graph coordinates giving ray length comparable with the gap. The error in (R3) is \(O(h^\infty)\Delta_j\) since it is exactly zero on the lower wall. Thus \(V_j\) is nonzero at the selected point, contrary to the actual complex zero required by the \(X_j\) trace. This excludes the common patch even for arbitrarily small positive gaps.

### 5. Strictly higher supports of the controlled body

Passing to a subsequence of supports, we are left with \(x_i=x_X(N_i)\to x_0\) for a supporting point \(x_0\) at \(n_0\) and \(H_X(N_i)>H_Y(N_i)\). The reflected momentum \(e_i\) occurs at \(x_i+\rho e_i\) for small fixed \(\rho>0\) also for \(V_j\), by the actual exterior equality. Indeed taking \(P_j\) of the exposed expansion for \(X_j\) gives four distinct momenta \(d,e_i,-d,-e_i\) at the foot, with nonzero amplitude modulus on the corresponding nearby branches. If the backwards horizontal ray from \(x_0\) in direction \(-d\) misses \(\bar Y\), the same lines traced backwards with \(-e_i\) from \(x_i\) are clear to the ring for large \(i\), in the band (R2) of \(Y\). In the incoming ring the first local fact in Section 2 excludes momentum \(e_i\ne d\) for the real field: the reversing scattered radiation is absent on an open phase neighborhood of the limiting line. This is impossible by free propagation. Hence the ray meets \(\bar Y\) and \(H_Y(n_0)=z_0\).

Use now the shortest reflected paths in the appendix. At \(x_i\) every minimizing foot for \(d\cdot y+|x_i-y|\) on \(\bar Y\) approaches the compact part of that horizontal ray lying in \(\bar Y\), so its height tends to \(z_0\), its normal tends to \(n_0\), and its incoming line from the ring lies in the open phase neighborhoods of Section 2. The latter follows also by subsequence compactness since the limiting oriented line is the same for all such feet. These properties with fixed small tolerances persist at every \(x=x_X(N)\) on a small connected patch about a sufficiently late fixed \(N_i\). Keep \(a=-d\cdot N>0,\ e=d+2aN\). All paths are in the required bands. The strict supporting inequality puts the outgoing direction \(w=(x-y)/|x-y|\) in \(N\cdot w>0\), and every minimizer gives an unobstructed transverse reflection, as proved in the appendix. It is not required to be a global support of \(Y\).

The single-reflection argument in the appendix applies to \(V_j\) with incident branch \(e^{-i\gamma_j}p_j/2\) at the selected incoming momentum, by Section 2 and free propagation. Only this local incoming momentum is needed. Consequently \(w\) is present at \(x+\rho w\) for small fixed \(\rho>0\), which is in the unbounded joint exterior for all large \(j\). The four momenta of the known real projection there, followed by \(\rho\downarrow0\), allow only \(e\) or \(-d\) with positive \(N\)-component. But \(w=d-2(d\cdot\nu_Y(y))\nu_Y(y)\) is close to \(d\) since all these normals are close to \(n_0\perp d\). Therefore \(w=e\) on this open patch.

The uniqueness of the minimum, constant offset formula \(t=c_1/a^2,\ c_1>0\), and constrained Hessian proof at the end of the appendix now give positive curvature of the minimizing patch of \(Y\). Compare the leading reflected amplitudes at \(x+\rho e\). At this momentum both moduli are one half of the respective moduli from (3) there. The factor on \(Y\) follows by single transverse propagation of the specified incoming branch, and the factor on \(X\) by taking its real projection; the opposite momentum does not enter the comparison. The contradiction as \(\rho\downarrow0\) is identical: one tends to \(1/2\) and the other to strictly less than \(1/2\). Thus part 1 is proved.


### 6. Uniform control at the far end even for two trapped bodies

We now allow both full totals to be large. We give details ensuring the quasimodes below have exponentially small residual for **moving** bodies. All constants are uniform in the compact family. Let \(V\) be one total at \(k\ge1\). Use a smooth cutoff of the scattered field in the clearance annulus of \(H\) as in Appendix A, with resulting source supported inside radius \(R\) and \(L^1\) norm at most \(C k^2 M\), where \(M=2+\|V\|_{L^2(H)}\) using zero extension. We first show \(M\le e^{Ck}\) (with enlarged constants).

Take a fixed annulus \(\mathcal A\) beyond \(10R+1\) enclosing \(H\) and of fixed positive width. By Appendix B, applied with \(H_1\) extending to its outer sphere and \(\mathcal A\) its free outer annulus,
\[
                   M\le 2+C e^{C_0 k}\|V\|_{L^2(\mathcal A)} .
\]
Taylor truncation as in Appendix A gives a bound \(C k^2 M e^{C_R k}2^{-L}\) on the \(L^2\) angular tails above integral degree \(L\) for both \(s(r\omega)\) there and \(F\); the far-field tail in supremum norm costs at most an additional \(C(1+L)\). First use \(L=\lceil C_1(k+\log M)\rceil\) with \(C_1\) sufficiently large to bound the latter by one. The optical theorem and the low-degree addition estimate then imply \(\|F\|_2\le C(1+\log M)\).

Next use \(L=\lceil C_2 k\rceil\), \(C_2\) fixed sufficiently large in terms of \(C_0,C_R\), to bound the scattered high part on \(\mathcal A\) by \(C M e^{-(C_0+2)k}\). The low part on this same annulus costs at most \(C e^{C_3 k}\|F\|_2\), with \(C_3\) allowed to depend on \(C_2\). Indeed start on a larger fixed sphere of radius \(>2C_2+10R+5\) where the radial energy estimate in Appendix A controls the radial modes \(g,g'\) of degrees \(\le L\) in variable \(t=kr\) by their respective far coefficients. Propagate back to \(\mathcal A\) by the two-dimensional first order ODE for \(g,g'\); its coefficients are uniformly bounded on this radial interval in \(t\) and the interval has length \(O(k)\). Sum the squared bounds. Consequently, absorbing the high tail for large \(k\),
\[
                           M\le C e^{C_4 k}(1+\log M),
\]
which gives the claimed exponential bound. The finitely bounded frequency range is immaterial here. On all sufficiently distant fixed annuli the Taylor estimate with a further fixed cutoff multiple of \(k\) now gives an exponentially small tail with this \(M\). The low part is uniformly bounded there by the addition/optical theorem and radial energy argument of Appendix A. Thus for both members the total and its scaled gradient are uniformly bounded in volume in the transition region of a single sufficiently large cutoff. The gradient bound follows by interior estimates in a slightly larger annulus.

### 7. Resonance multiplicity

For each member with \(m\in\{1,2\}\) singular values at least \(e^{c k}\) from part 1, take the corresponding real right singular subspace of dimension \(m\). Multiply the two real quadratures by a common real cutoff equal to one through \(H\) and transitioning to zero in the preceding distant annulus. The map on the selected subspace to the cut-off fields in the true Dirichlet exterior still has minimum singular value at least \(e^{ck}\). An orthonormal real basis of its image consists of compactly supported functions with coefficient vectors of length at most \(e^{-ck}\). By the annular bounds and commutation of the cutoff these form \(m\) orthonormal quasimodes for \(-h^2\Delta\) at energy one with errors \(\le e^{-c_2/h}\) for fixed \(c_2>0\).

Apply [Stefanov, The complex absorbing potential method and its application to the resonance calculation, Theorem 3 and the following remark (journal p. 1855)](https://www.math.purdue.edu/~stefanop/publications/cap.pdf) on the discrete sequence of \(h\)'s. To see these are one semiclassical black box family, along any purported violating subsequence take strictly decreasing \(h\)'s and pull the exteriors back unitarily to the limiting exterior by the smoothly converging normal graph diffeomorphisms, using half densities and the identity off a fixed ball. The operators are self-adjoint with a common Dirichlet domain \(H^2\cap H^1_0\), exactly free outside the ball, with compact localized resolvents by local ellipticity and Rellich compactness, and uniform smooth coefficients there and on the compact part. The compact reference on a sufficiently large flat torus has the uniform polynomial counting bound with dimension exponent three by zero extension and min-max in the actual moving domain. The pulled-back quasimodes retain norm, residuals and common compact support. In the cited theorem take the \(m\) states, \(a(h)=b(h)=1\), and for the robust independence condition (40) one may take \(N=3\) and fixed \(M>1\) there by orthonormality. The errors satisfy its smallness condition. The width in (41) is exponentially small even with the polynomial and logarithmic factors and the exponential floor there (take a fixed positive floor exponent). This yields at least \(m\) energy resonances counted with multiplicity in an exponentially small neighborhood of one. Taking the positive square root branch and dividing by \(h\) gives the asserted wavenumber count after reducing the exponent. The black box is used only for this last deduction.


Any failure of uniformity of a reduced positive rate and threshold would give a violating smooth convergent subsequence with fixed \(m\) (for example by taking successively smaller rates and larger thresholds), so this proves the uniform resonance conclusion. Taking a common smaller exponent gives parts 1 and 2 simultaneously. The weakly star-shaped case follows by the radial multiplier of Appendix A.

## Appendix A. Smooth-family proof and its supporting estimates



# Exponential necessity for high frequency collisions in every smooth compact family

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A_j\to A,\ B_j\to B\) smoothly as \(C^\infty\) normal graphs of original solids. Assume \(A_j\ne B_j\), with exactly the same full complex far fields at the individual experiments \(k_j\to\infty,\ d_j\in S^2\). Then for any fixed ball \(H\) enclosing the two limits with positive clearance, for some \(c>0\) and all sufficiently large \(j\),
\[
           \max_{D=A_j,B_j}\|U_D(k_j,d_j)\|_{L^2(H\cap G_D)}
                         \ \ge\ \exp(c k_j).                           \tag{1}
\]
The two limits may coincide. Neither wall needs to be convex, strictly curved or real analytic, even on its outline. Hence on every compact family of original smooth solids there is a uniform high frequency threshold for uniqueness within the family if the true local total norms on a common housing with clearance have a uniform subexponential upper bound (logarithm of two plus the norm is \(o(k)\), uniformly also in direction). This includes any compact family whose members are weakly star-shaped about their own centers in their closed materials. The theorem does not exclude individual collisions in the original problem.

## Proof

Suppose (1) fails. Pass to a subsequence with both norms subexponential and \(d_j\to d\). Put \(h=1/k_j\), and extend all totals by zero in their materials. All ray and support choices for the limiting bodies below are fixed before passing to high frequency. A tilted normal may be chosen arbitrarily close to grazing without a uniform asymptotic expansion at grazing.

### An outer ring and a transverse band

We verify a uniform volume bound in sufficiently distant fixed annuli. Use coordinates centered on \(H\). The cutoff of the outgoing scattered field to zero near the bodies, transitioning inside a free annulus in \(H\), is an outgoing free potential of a source \(f\) supported in \(|x|\le R\) with subexponential \(L^1\) norm. This follows by commuting the cutoff through Helmholtz, using the elementary interior gradient estimate there. Take the sign of \(f\) to use the outgoing kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). Here \(k=k_j\). We have \(F(\omega)=\int e^{-ik\omega\cdot y}f(y)\,dy\).

The orthogonal projections onto spherical harmonics of degrees \(\le M k\) and higher degrees split both \(F\) and \(s(r\omega)\) for all \(r\ge 10R+1\). For fixed sufficiently large \(M\) the high parts are exponentially small in \(L^2(S^2)\) and for \(F\) also in supremum norm. Indeed in the complex variable \(z=\omega\cdot y/|y|\) both kernels are analytic for \(|z|\le2\) with bound \(C e^{C_R k}\), uniformly in such \(r\): use the positive branch at zero of \(\sqrt{r^2+|y|^2-2r|y|z}\) which differs from \(r\) by \(O(R)\). Taylor truncation gives uniform error \(C e^{C_R k}2^{-\lfloor Mk\rfloor}\) before integration. Projection onto low degrees costs \(O(1+Mk)\) from \(L^2\) to supremum norm by the addition theorem. This proves the claims.

By the optical theorem with this normalization, \(\|F\|_2^2=(16\pi^2/k)\Im F(d_j)\). This is the usual flux identity obtained by integrating \(\Im(\bar U\partial_r U)\) on a sphere, taking the radius to infinity with the two plane stationary points (the backwards term cancels). Thus the same addition bound on the low part implies \(\|F\|_2=O(1)\). For each outgoing radial coefficient of \(r s(r\omega)\) of degree \(m\le Mk\), write \(g(t)\) for that coefficient with \(t=kr\). Then
\[
 \big(|g'|^2+(1-m(m+1)/t^2)|g|^2\big)'=2m(m+1)|g|^2/t^3 .
\]
The quantity in parentheses tends to twice the squared modulus of the corresponding coefficient of \(F/(4\pi)\). For \(r> 2M+10R+3\) the coefficient of \(|g|^2\) is at least \(1/2\) for large \(j\). Summation and the high part bound prove the asserted uniform annular bound. Fixed separated exterior derivatives cost only powers of \(k\) by local elliptic estimates. In particular the scattering part has no incoming semiclassical wavefront in a still further ring, by the free outgoing representation with a cutoff in this bounded annulus.

Fix any unit \(n_0\perp d\). For a body \(C\) put \(H_C(n)=\max_{\bar C} n\cdot x\). On the whole wall of \(C_j=A_j,B_j\) lying sufficiently close in height to its own support in direction \(n_0\), the normal has dot product at least \(1/2\) with \(n_0\), uniformly in \(j\). Otherwise compactness gives a limiting supporting point with the wrong normal. Use the local estimate (E3) proved in Appendix I with this direction, separately on each body. Subexponential bounds extend from \(H\) to every fixed ball by the cutoff representation. In (E3) take the effective housing to be a sufficiently large ball so all the outer annular bounds just proved hold. There is an \(\eta>0\) such that on every fixed ball we have uniform volume bounds for each total and its scaled gradient in
\[
                        n_0\cdot x>H_C(n_0)-\eta,\qquad C=A,B.          \tag{2}
\]
Indeed choose the levels within the fixed normal margin and then \(\eta\) smaller than the final depth, using convergence of the supports. Polynomial estimates in all fixed Sobolev norms on closed subregions of (2) up to the corresponding smooth wall follow by local boundary elliptic regularity in the converging charts.

### Two local facts used in these bands

We recall the specific propagation and flux arguments needed here. Wavefront statements mean semiclassical wavefront at finite spatial momenta. We use ordinary free propagation of microlocal \(O(h^\infty)\) along straight lines for the real principal type equation, in compact tubes with polynomial bounds. For outgoing waves in an incoming direction in the distant ring, the assertion above also follows directly by nonstationary phase after a local momentum cutoff. The smooth localization of any test oscillating with unit phase gradient in a small fixed momentum neighborhood there consequently pairs to \(O(h^\infty)\) with the scattered wave, provided its phase gradient selects the incoming direction. The same conclusion holds along the free incoming segment. Parameters converging smoothly in the test phases with uniformly bounded amplitude derivatives are allowed, by nonstationary phase away from that momentum neighborhood.

**Exposed support.** At a unique supporting point \(x\) of \(C\) with positive principal curvatures, outward normal \(N\) sufficiently close to \(n_0\) and \(a=-d\cdot N>0\), consider the local exterior of \(C_j\). Here and below choose such points close in \(n_0\)-height to \(H_C(n_0)\), automatic as \(N\to n_0\). There is an open receiving patch up to the wall where its total is the incident wave plus a smooth reflected WKB branch, modulo \(O(h^\infty)\) in all fixed smooth norms. The reflected phase on the wall is \(d_j\cdot z\); rays have velocity \(d_j-2(d_j\cdot\nu)\nu\). The leading wall amplitude is \(-1\). At distance \(t\) along a ray its modulus is
\[
       \det(I+2t a_j P_j^{-1/2}\mathrm{II}_j P_j^{-1/2})^{-1/2},
       \quad a_j=-d_j\cdot\nu,\qquad P_j=I-d_{j,T}\otimes d_{j,T},      \tag{3}
\]
where \(\mathrm{II}_j=D\nu\) on the tangent plane, with positive sign for convex walls. Indeed projection onto the original tangent plane along the reflected velocity sends its derivative to \(2a_j P_j^{-1}\mathrm{II}_j\), so this is just the transport Jacobian. In particular the scattered modulus strictly decreases from one for a uniform short interval along each of these rays. The amplitude error after removal of phase is \(O(h)\) in \(C^1\), and the wall value of the actual modulus is exactly one. Thus the true total is nonzero throughout a smaller exterior neighborhood strictly off the wall. The reflected momentum occurs at all nearby points of these rays at positive distance from the wall.

We justify applicability carefully. A small fixed patch of good normals has smoothly convergent support charts for \(C_j\), by the inverse Gauss theorem and the strict gap outside the chart. Form smooth positively curved convex enclosures \(K_j\) converging smoothly, agreeing with these bodies on a smaller such patch. Average each support over rotations by the same narrow smooth kernel, add a small positive constant exceeding the uniform approximation errors and interpolate by a fixed cutoff to the exact support on the patch, transitioning inside the original chart. The smoothed homogeneous support is convex, the constant gives positive spherical curvature-radius matrix and the perturbation in the transition is small in \(C^2\) there by smooth convergence. These majorants give the required enclosures, all within a fixed larger ball independent of the size of the chosen chart (use constants \(\le1\)). Take a distant incoming ring once for all, also beyond these enclosures.

Compare the physical wave to the convex one outside \(K_j\). At \(x\) every backwards exterior ray for the limiting enclosure leaves with \(N\)-component nonnegative, including tangency, with no further contact. Up to the distant ring it stays strictly inside (2), since the length is uniformly bounded and \(|N-n_0|\) can be made arbitrarily small. This persists on a small receiving neighborhood avoiding all remote wall contacts, with positive margin. Indeed a first hit from points tending to \(x\) must tend to \(x\), since an exterior segment cannot join distinct points of a strictly convex wall. The limiting departing direction after a hit has nonnegative \(N\)-component, as also happens on a segment without a hit. Thus compactness suffices. In the receiving region the difference of the two waves is rapidly decreasing by the propagation argument of Appendix II, with the following localization for moving walls.

In the pulled-back charts of Appendix II use its fast subsequence, plateaus, lacunary sum and operator with no parameter derivatives. For the difference use only the actual \(j\)-th pulled-back function on its plateau multiplied by a smooth parameter bump supported strictly in that plateau and equal to one on its middle half, zero elsewhere. Use a fixed spatial cutoff supported in the polynomially bounded region and one near the compact backward paths, through their incoming ends. Derivatives of the bumps of fixed order cost \(h_j^{-o(1)}\). The wave equation with homogeneous Dirichlet data holds on the required tubes because the operator has no parameter derivatives and the metric is exactly the sampled one throughout the bump. The incoming wavefront vanishes there by the annular representation for both outgoing parts. No equation is required at a spatial cutoff error away from these tubes, and no bound on remote boundary data is used. The propagation, time isolation and low parameter frequency averaging in Appendix II now apply verbatim with the averaging support in the middle half. For the convex field itself the ordinary argument of that appendix gives the reflected expansion: the incoming and transversely reflected rays are isolated on this patch by the supporting inequalities, and other backward rays have no incident wavefront. In detail an arbitrary such ray limiting to the central point is either a straight free escape, a diffractive tangent or a transverse reflection at that point. The only incoming plane direction is \(d\); its tangent case is excluded by \(a>0\). Smooth transverse ray coordinates give the two branches throughout a smaller neighborhood. This proves the stated exposed-support facts.

**A single unobstructed reflection.** We also need a weaker fact at an arbitrary, possibly concave, point \(y\) of the other limiting body. Suppose an incoming segment in direction \(d\) from the ring hits \(y\) transversely with no earlier contact, and a segment with direction \(w=d-2(d\cdot\nu(y))\nu(y)\) from there to an interior fluid receiver is clear. Require that these compact paths stay in the open band (2) of this body with margin. Then the physical total has wavefront at the receiver with momentum \(w\), even if the ray family has a focal point. Indeed the incoming wave microlocally is the plane by free propagation from the ring. The incoming momentum is present on a free section just before reflection. The transverse Dirichlet propagation theorem in both directions implies the reflected momentum is present just after reflection. Free propagation carries it to the receiver. For clarity, the implication used is that microlocal rapid decrease on an open outgoing phase neighborhood would imply it on an incoming one, contrary to the plane. One can use directly the fixed-operator proof of Appendix II: pull back by smooth boundary charts of the actual converging solids, use the plateau bumps just described and a spatial cutoff one on the paths. Only local real principal type and a simple hyperbolic Dirichlet reflection occur. Smoothness of the lacunary sum at the putatively absent outgoing covector over \(s=\sigma=0\) follows by the same time-window localization as for the incoming end in that proof. Propagate it backwards through the transverse hit, isolate the time modes and average in the middle half to contradict the nonzero incoming plane. This works along any subsequence with the purported microlocal absence. There is no glancing claim here for general smooth walls.

When the reflecting patch at \(y\) has positive principal curvatures, the local reflected wave is given **microlocally** along the clear outgoing segment by the same WKB formula (3), on a sufficiently small neighborhood in phase space. Indeed (3) gives a nonsingular ray chart all along that finite segment. The incoming solution is the plane microlocally. Subtract its local transverse reflected construction with zero combined wall data to arbitrarily high orders. Propagate absence of the residual wavefront across the transverse hit and then freely, using precisely the same plateau proof. The construction is smooth in the moving charts and may be asymptotically summed there, as in Appendix II. This assertion concerns just the selected outgoing covector, irrespective of waves in other directions. The leading modulus along the limiting ray is consequently determined by (3). One rigorous way to compare two such microlocal formulae at an interior point is to use a smooth momentum cutoff equal to one near the common limiting velocity with support in the microlocal comparison neighborhood, and a spatial cutoff one on a smaller ball. On that ball each selected smooth branch is retained to \(O(h^\infty)\) by nonstationary phase off its phase gradient, after shrinking and using convergence. The moduli of the leading amplitudes must therefore agree in the limit if the physical waves agree.

### Tilting a transverse support

Call a normal good for a body if it has a unique supporting point there with positive principal curvatures. This is an open full-measure condition: differentiability of the support gives uniqueness almost everywhere and Sard's theorem for the Gauss map gives nondegeneracy almost everywhere; at a support both curvatures are nonnegative. Choose normals \(N_i\to n_0\) good for both limits, with \(a_i=-d\cdot N_i>0\). We can and do require that either the limiting supports are strictly ordered in height there or the two support functions coincide on a neighborhood. Indeed the boundary of the closed equality set has empty interior. In the latter case both inverse Gauss maps coincide on that neighborhood, since \(x=H_C N+\nabla_{S^2}H_C\).

Such a common patch is impossible for any sufficiently large fixed \(i\). Near its center both moving walls are upper graphs in the direction \(N_i\), converging smoothly to the same strictly curved graph. The vertical half-lines strictly above the higher graph reach the unbounded joint exterior: shrink the chart so the rays first pass through its upper fluid, then above the global support heights, by the strict gap away from the chart. At unequal heights the upper point would be a zero of the lower body's total by the physical trace and equality from the end. This contradicts its exposed-support nonvanishing in the common neighborhood. Equal heights throughout a disk would give an exposed common patch and equality of the two original solids by Appendix III, also impossible.

After passage in \(i\) name the higher limit \(X\), the other \(Y\), consistently, with corresponding moving bodies \(X_j,Y_j\). Write
\[
         x_i=x_X(N_i),\qquad e_i=d+2a_i N_i,\qquad
         N_i\cdot x_i>H_Y(N_i).
\]
Take \(x_i\to x_0\). Then \(n_0\cdot x_0=H_X(n_0)\ge H_Y(n_0)\). For each sufficiently large fixed \(i\), the reflected momentum \(e_i\) at \(x_i+t e_i\) for small fixed \(t>0\) is present also for \(Y_j\). Indeed these points are in the unbounded joint exterior for large \(j\), with a free neighborhood, by strict support at positive distance and \(N_i\cdot e_i=a_i>0\). Equality from the end applies, and the exposed-support expansion holds there.

The backward ray \(x_0-[0,\infty)d\) must meet \(\bar Y\). Otherwise by compact separation, for large \(i\) the ray from \(x_i+t e_i\) backwards with velocity \(-e_i\) is clear of \(\bar Y\) up to the distant ring. It stays inside (2) for \(Y\) by \(e_i\to d\) and the height inequality. Free propagation from the ring excludes that momentum for its scattered field and it is not the incident momentum for fixed \(i\). This contradiction proves the meeting assertion. In particular \(H_X(n_0)=H_Y(n_0)\).

### Shortest reflected paths force a positively curved lower patch

Minimize
\[
                 m(x)=\min_{z\in\bar Y}\{d\cdot z+|x-z|\}
\]
at receivers \(x=x_i\). By the meeting assertion \(m(x_i)-d\cdot x_i\to0\). Every cluster point of minimizers lies on the just established backward ray, by equality in the elementary length inequality. Thus all minimizing feet have \(n_0\)-height tending to \(H_Y(n_0)\). The straight segments from the ring along \(d\) to such feet and from the feet to \(x_i\) are within (2) for \(Y\), with a common margin for large \(i\). Fix one such large \(i\). These height margins persist for all minimizers at all \(x=x_X(N)\) for \(N\) in a small connected neighborhood of \(N_i\), by compactness. Keep strict support separation, \(a=-d\cdot N>0\), and the exposed patch throughout.

For any such \(x\) and any minimizer \(y\), put \(t=|x-y|>0,\ w=(x-y)/t\). We have \(N\cdot w>0\) and \(w\ne d\). The first derivative condition on the closed material gives \(y\in\partial Y\) and \(w-d\) a strictly positive multiple of \(\nu_Y(y)\), hence a genuine transverse reflection. Any earlier contact on the incoming half-line would give a strictly smaller value by the strict triangle inequality since \(w\ne d\). Any contact on the open outgoing segment would also improve the value by the positive factor \(1-d\cdot w\). These statements include grazing contacts. Continue the outgoing ray slightly beyond \(x\) to \(x+\rho w\). This short extension stays in the band and it is in the unbounded joint exterior of the moving pair for large \(j\), by the strict supporting half-space. By the single-reflection fact its momentum \(w\) is present there for \(Y_j\). By equality it occurs for \(X_j\), whose exposed patch expansion allows only \(d\) and the smooth local reflected velocity. Letting \(\rho\downarrow0\) gives
\[
                            w=e=d+2aN .
\]
All minimizers are therefore on this same line, and \(d\cdot(x-te)+t=d\cdot x+2a^2t\) is strictly increasing in \(t\). The minimizer is unique.

The minimum is differentiable along the patch with differential \(e\cdot dx\) there: squeeze the two difference quotients using the minimizers at either endpoint, which converge by uniqueness and compactness. Since \(N\cdot dx=0\), we get \(m(x)-d\cdot x=2c\) constant with \(c>0\). Thus
\[
                y=x-\frac{c}{a^2}e,\qquad \nu_Y(y)=N .
\]
In particular \(y\) is smooth and its differential has full rank because the Gauss map composed with it is the identity. On common tangent spaces write \(R_X=dx,\ R_Y=dy\) in normal coordinates. The normal height \(N\cdot y=H_X-c/a\) gives
\[
 R_X=R_Y+2atP^{-1},\qquad
 t=c/a^2,\qquad P=I-d_T\otimes d_T,\quad d_T=d+aN .
\]
Indeed \(\nabla^2 a=-aI\) on the sphere and \(P^{-1}=I+d_T\otimes d_T/a^2\). Both matrices \(R_X,R_Y\) are symmetric and \(R_X>0\).

At the constrained minimum on \(\partial Y\) the Hessian is nonnegative:
\[
                  P/t+2a\,R_Y^{-1}\ \ge\ 0 .
\]
Here the ambient Hessian of the distance restricted to tangent pairs is \(P/t\), the ambient gradient of the objective is \(-2aN\), and the normal second derivative of the surface is minus its second fundamental form. Put \(S=P^{1/2}R_Y P^{1/2}\). We have \(S+2atI>0\), \(S\) invertible and \(I+2atS^{-1}\ge0\). A negative eigenvalue is impossible. Hence \(Y\) too is positively curved at the minimizing foot, even though no convexity was assumed there.

Compare now along \(x+\rho e\) for any sufficiently small fixed \(\rho>0\). Both selected reflected branches have limiting velocity \(e\), and their leading moduli must agree by the local facts and equality in the joint exterior. For \(X\) the modulus tends to one as \(\rho\downarrow0\). For \(Y\) it tends by (3) to
\[
             \det(I+2t a P^{-1/2} R_Y^{-1} P^{-1/2})^{-1/2}<1 .
\]
This is impossible. The limits here are taken first at fixed positive \(\rho\) as \(j\to\infty\), then as \(\rho\downarrow0\). This proves (1).

Compactness gives the indicated uniform separation under a subexponential bound. For weakly star-shaped solids the local bound follows from the elementary radial multiplier in Appendix IV, whose sign uses only nonnegative dot product with the radius about the chosen center, and whose bulk constants require only a common enclosing radius. This completes the proof.


## Appendix I. Local estimate on a band

Use the following elementary estimate. For one body in a common fixed ball called the housing, \(V\) is its zero-extended total, \(r=N\cdot(x-y)\) with \(y\) any support point in direction \(N\). Condition (E1) is \(N\cdot\nu\ge b>0\) everywhere on the wall with \(r>-\tau\). Take \(-\tau<u<v<0\), and let \(L\) enclose the housing with positive clearance. The needed outer bounds are assumed in this estimate and were proved above.
 We claim on every fixed larger ball \(L'\)
\[
 \int_{L'\cap\{r\ge v\}} (|V|^2+|h\nabla V|^2)
    + \int_{\text{wall}\cap\{r\ge v\}}|h\partial_\nu V|^2\,dS
       \ \le\ C\left(1+e^{-a/h}\int_{L\cap\{u<r<v\}} |V|^2\right)=:CE
                                                               \tag{E3}
\]
for some \(C,a>0\) and all sufficiently small \(h\). We may take the annuli and enlarged \(L'\) concentric with \(L\).

Use the zero-extension identities from the zero trace (differentiate on the fluid side and keep the normal stress at the wall),
\[
 \frac{h^2}{2}\Delta|V|^2=|h\nabla V|^2-|V|^2,\qquad
 {\rm div}\left(\Re(h\nabla V\otimes h\nabla\bar V)-
           \frac{h^2}{4}\Delta|V|^2 I\right)=\tfrac12\nu|h\partial_\nu V|^2\,dS .
\]
In particular on smaller fixed strips or annuli the gradient energy is controlled by the volume mass on slightly larger ones, by testing the scalar identity with smooth cutoffs.

Let \(l=(v-u)/6\). Take \(\chi\) a product of a cutoff zero for \(r\le u+l\), one for \(r\ge u+2l\), and a radial cutoff one on \(L'\), zero outside a fixed larger ball. Both take values in \([0,1]\). On this larger ball use
\[
 s=r+\epsilon|x-y|^2,\quad n=\nabla s,\quad A_0=|n|^2,\quad s_0=u+4l,
\]
where \(\epsilon>0\) is fixed so small that \(0\le s-r<l\) there and \(n\cdot\nu\ge b/2\) on the wall there with \(r\ge u\). Write
\[
       p(s)=\exp[-(\lambda/h)(s_0-s)_+^4],\qquad
       g(s)=\int_{-\infty}^s p(t)\,dt,\qquad F'=g ,
\]
where \(0<h\le\lambda\le 1\) and \(\lambda\) will be fixed last. On the bounded range in question
\[
       p/g\le C_1(1+\lambda/h)
\]
by integrating over the preceding interval of length \((1+\lambda/h)^{-1}\), on which \(p(t)/p(s)\) is bounded below uniformly. Here \(C_1\) is independent of \(\lambda,h\). On this range \(g,p,h p',h^2p''\) are uniformly bounded. They are \(O(e^{-a/h})\) on the strip of derivatives of the first cutoff, since \(s\le s_0-l\) there (use half the exponent to integrate the far tail). The exponent \(a>0\) may be decreased.

Test the stress against \(\chi g(s)n\), integrating the Laplacian of \(|V|^2\) twice by parts onto the divergence of this vector field. Terms where derivatives hit \(\chi\) cost \(O(E)\). Indeed the outer transition is in a bounded-energy annulus and factors differentiated from \(g\) in the scalar term have the prefactor \(h^2\). The low transition has exponential smallness and the gradient there is estimated on a slightly larger strip within \(u<r<v\), using an outer annulus overlapping into the clearance of \(L\) for contributions near and outside its edge. We obtain
\[
 \tfrac12\int_{\text{wall}}\chi g(n\cdot\nu)|h\partial_\nu V|^2\,dS+
 \int\chi\left\{p|h n\cdot\nabla V|^2+2\epsilon g |h\nabla V|^2-
                       \tfrac{h^2}4\Delta^2 F(s)|V|^2\right\}\le CE .
\]
Expansion gives
\[
 \Delta^2 F(s)= p''A_0^2+2p'{\rm div}(A_0 n)+pR,\qquad
 R=\Delta A_0+2n\cdot\nabla\Delta s+(\Delta s)^2,
\]
since \(\Delta^2s=0\). Replace the first volume term by the square \(|h n\cdot\nabla(\sqrt p\,V)|^2\). The integral of the old term minus that of the square with weight \(\chi\) is
\[
 \frac{h^2}4\int\chi\big[(2p''-(p')^2/p)A_0^2+
                   2p'{\rm div}(A_0 n)\big]|V|^2
       +\frac{h^2}2\int p' A_0(n\cdot\nabla\chi)|V|^2 .
\]
This uses integration by parts on \(\nabla |V|^2\) with no wall cost. Hence the only remaining potential in the braces is
\[
 \frac{h^2}4 p\big[(\log p)'' A_0^2-R\big]|V|^2 .
\]
Its absolute coefficient is at most \(C_2(\lambda^2+h\lambda+h^2)g\), as \((\log p)''=-12(\lambda/h)(s_0-s)_+^2\). Finally testing the scalar identity by \(\chi g\) gives
\[
          \int\chi g|V|^2\le\int\chi g |h\nabla V|^2+O(E)
\]
because \(\Delta g(s)=p'A_0+p\Delta s\ge0\), with the same cutoff estimates. Fix \(\lambda\) small in terms of the test geometry and \(\epsilon\), then take \(h\) small. Absorb the potential using at most \(\epsilon\) of the gradient coefficient. The remaining terms have favorable signs, and \(g\ge v-s_0>0\) on \(r\ge v\). This proves (E3).



## Appendix II. Fixed operator propagation proof

# Uniform receiving estimates for smoothly moving strictly convex Dirichlet obstacles

### Propagation statement

Consider a sequence of smooth uniformly positively curved convex obstacles \(K_j\to K\) in \(C^\infty\), in a common ball with an exterior collar, and \(h_j=1/k_j\downarrow0\). Pull boundary and exterior charts back by diffeomorphisms equal to identity outside a fixed ball and converging smoothly to identity. Let \(w_j\) be outgoing homogeneous Helmholtz solutions with prescribed Dirichlet data, polynomially bounded in all fixed local Sobolev norms including at the wall. Suppose the data are supported on a remote fixed closed boundary patch in these charts. In an open receiving set, assume all backwards generalized rays of the *limiting* exterior, including strictly diffractive tangencies, reach an incoming Euclidean end without meeting that patch, with a fixed separation on smaller receiving sets. Then \(w_j=O(h_j^\infty)\) there in all fixed spatial \(C^m\) norms up to a homogeneous smooth wall.

The same propagation applies microlocally to the genuine plane solution after subtracting its incident wave and its isolated transverse reflected WKB branch in an illuminated receiving tube where these are the only incident or reflected incoming rays. The reflected branch has the ordinary smooth transport expansion with \(C^1\) amplitude error \(O(h_j)\) uniformly down to the wall on any fixed receiving tube with a transverse angle margin and nonsingular ray Jacobian. The claim is local in the receiving tube. Here directions \(d_j\to d\) may vary. The estimates concern the sequences in the hypotheses, and prove the uniformity needed in the two moving-wall collision arguments.

### Propagation proof

We reduce to a propagation theorem for **one fixed differential operator**. This avoids any assertion about continuous dependence of constants in a family of glancing parametrices. If a claimed superalgebraic remainder estimate failed, retain a violating subsequence with a fixed target power. Then take a further subsequence such that the differences of the first \(j\) seminorms of the chart diffeomorphisms from identity and \(|d_j-d|\) are \(\le2^{-j^2}\), and \(h_j\le2^{-j^2}\), with the frequencies increasing at least geometrically. Define \(s_j=2^{-j}\), \(\delta_j=2^{-j-4}\). On a fixed interval in a new parameter \(s\), interpolate to a smooth family of charts equal to the \(j\)-th ones for \(|s-s_j|<\delta_j\), and equal to the limiting charts outside the disjoint intervals \(|s-s_j|<2\delta_j\). Use a smooth cutoff times the chart displacement in fixed Euclidean coordinates. Its \(p\)-th parameter derivatives cost \(C_p\delta_j^{-p}2^{-j^2}\) in each fixed spatial norm. The resulting diffeomorphisms are smooth and flat relative to identity at \(s=0\), and yield positively curved bodies for all \(s\) after dropping finitely many indices. Extend constantly near the ends of the interval. The directions can be interpolated in one local spherical chart with the same plateaus.

In fixed physical exterior coordinates let \(\Delta_{g_s}\) be the Euclidean Laplacian pulled back by these charts. For **every** \(s\) and each fixed \(h_j\), solve the exterior Dirichlet problem on this geometry with the \(j\)-th prescribed boundary data pulled back and kept fixed in \(s\). The data remain supported on the fixed remote patch for the whole family. In the case of the plane experiment use incident direction \(d(s)\). The solutions, denoted \(u_j(s,x)\) in the fixed charts, satisfy a common polynomial bound on each compact set in \(L^2_s H^m_x\) for every fixed \(m\); this step uses only star-shaped **energy** estimates. All the \(K_s\) contain a common interior ball, with a uniform positive star constant about its center and a common diameter bound. The explicit exterior Dirichlet multiplier estimates for star-shaped obstacles give a polynomial bound for each forced outgoing Dirichlet solution for smooth boundary data, uniformly here. Equivalently lift the data through a fixed-width collar with polynomial Sobolev norms, then apply the star-shaped compact-source resolvent estimate to the equation with homogeneous boundary. Elliptic boundary estimates in the smooth fixed charts cost only fixed powers for each extra derivative. A cutoff of the plane in a free ring gives the same bounds for the physical solution. No high-frequency resolvent estimate for any nonconvex original obstacle is used for \(s\) away from the plateaus. Only its given, polynomially bounded remote boundary data at the discrete indices are used. Solutions depend smoothly on \(s\) at each fixed frequency by ordinary exterior elliptic perturbation, although the estimates below need only the stated \(L^2_s\) bounds. On the \(j\)-th plateau \(u_j\) agrees identically with the desired \(j\)-th solution in the same charts. [Chandler-Wilde and Monk, explicit star-shaped estimates](https://doi.org/10.1137/060662575)

Lift to time by \(e^{-it/h_j}\). The fixed operator on \((t,s,x)\) is
\[
                 P=\partial_t^2-\Delta_{g_s,x},\qquad
                 p=-\tau^2+|\xi|^2_{g_s}.
\]
There are no differentiations in \(s\). This is a real-principal-type boundary problem microlocally where \(|\tau|>0\) and the new dual variable \(\sigma\) stays close to zero relative to \(|\tau|\). The derivative \(\partial_\tau p\ne0\), and the boundary is noncharacteristic in its spatial normal. In boundary-normal charts it has the usual second-order scalar normal part and a tangential real symbol with nonzero time derivative. Its second normal-contact test \(H_p^2 x_{\mathrm n}\) at a grazing ray has the same strictly diffractive sign as for the ordinary positively curved exterior. These are the local hypotheses for the fixed-operator interior, transverse, and strictly diffractive Dirichlet propagation theorems. No assertion is made at the unrelated directions with only \(\sigma\) nonzero. On \(s=0,\sigma=0\), Hamilton flow preserves both equalities: \(H_p s=\partial_\sigma p=0\), \(H_p\sigma=-\partial_s p=0\) by flatness there. The generalized boundary continuation preserves them as well, since the fixed boundary normal reflection changes only the physical normal covector. Thus the backward rays through this slice are exactly the stipulated fixed exterior rays. The argument uses only conic neighborhoods of these rays. [Melrose, ICM lecture on singularities of boundary problems, diffractive Dirichlet theorem](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1978.2/ICM1978.2.ocr.pdf#page=285) [Melrose and Sjöstrand, *Singularities of boundary value problems I*](https://doi.org/10.1002/cpa.3160310504)

For clarity the fixed homogeneous theorem can be used directly, without a parameter-dependent semiclassical counterpart. Sum \(e^{-ik_jt}u_j(s,x)\) over the lacunary sequence, as a distribution on bounded time intervals; the polynomial \(L^2_sH^m_x\) bounds permit this by integrating time tests by parts. If the boundary propagation theorem is formulated for locally finite-energy solutions, first multiply the \(j\)-th mode by \(k_j^{-M_0}\) with one sufficiently large fixed \(M_0\). The requisite finite number of \(s\)-derivatives are polynomially bounded by differentiating the pulled-back equation: each derivative solves the same fixed-\(s\) outgoing Dirichlet problem with compactly supported commutator forcing from derivatives of the chart coefficients, plus derivatives of the free incident lift if present. The same star-shaped estimate and the spatial estimates give induction at every fixed finite order. The fixed weight is recovered at the end at a polynomial cost. In the homogeneous patches \(P\) of this sum is zero and the Dirichlet data vanish. In an incoming Euclidean cone well outside the fixed housing the outgoing representation of each solution by a smooth cutoff commutator has empty incoming wavefront: its phase is \(|x-y|\) with sources inside a smaller ball, with polynomial source norm and hence arbitrary-order nonstationary decay after an incoming microlocal cutoff. This holds in \(L^2_s\) by uniformity of the free kernel; adding a cutoff in \(\sigma\) needs no parameter derivatives of the input. Summing after time localization retains microlocal smoothness there at negative time frequency and \(\sigma/|\tau|\) near zero. One way to see the summation is to Fourier transform the smooth time window. Terms with \(k_i\) outside a fixed factor of the frequency decay to arbitrary order by the time-window transform, and comparably large terms have the arbitrary-order incoming bound. Polynomial data suffice. The same argument applies to microlocal forcing or trace errors of arbitrary inverse power in an inhomogeneous parametrix calculation.

Classical propagation along the fixed backward rays now gives microlocal smoothness of the sum at the receiving compact set over \(s=0,\sigma/|\tau|=0\). Ellipticity treats spatial covectors off the characteristic energy surface, including large physical tangential frequency; use the homogeneous Dirichlet elliptic estimate there. At a boundary point one obtains tangential microlocal regularity and regularity of the conormal data; the differential equation supplies higher normal derivatives. These fixed microlocal conclusions imply the same \(O(h_j^\infty)\) bounds for the individual time modes after localizing near \(s=0\) and \(\sigma/|\tau|=0\). More explicitly form a smooth compact time average at time frequency \(-k_j\) with nonzero integral. For \(i\ne j\) its Fourier weight is \(O_M((1+|k_i-k_j|)^{-M})\), so the sum of their polynomial spatial norms is \(O(k_j^{-L})\) for every \(L\), using lacunarity and choosing \(M\) large. The surviving \(j\)-term is localized to the fixed conic receiving set by spatial/parameter cutoffs at frequency \(k_j\); frequency localization of the smooth time window costs only tails of arbitrary inverse power. A finite cover of the compact physical characteristic cosphere, plus the elliptic pieces, gives the receiving estimate in \(L^2_sH^m_x\) after applying \(\chi(h_jD_s)\) for a small fixed cutoff equal to one at zero, and spatial and base \(s\) cutoffs. Ordinary derivatives cost only fixed powers. This follows also by writing the cutoffs as homogeneous tangential symbols of \((\xi',\sigma)/|\tau|\) in those same conic neighborhoods and then taking the time average.

It remains to recover precisely the sampled geometry, which cannot be inferred just by evaluating an \(L^2_s\) estimate at a point. Average instead with \(\eta_j(s)=\delta_j^{-1}\eta((s-s_j)/\delta_j)\), where \(\eta\in C^\infty_c(-1,1)\) has integral one. On its support the geometry, data and solution are exactly the \(j\)-th ones. For any fixed parameter Sobolev order,
\[
             \|(1-\chi(h_jD_s))^*\eta_j\|_{H^m_s}=O_L(h_j^L)
                        \quad\text{for every }L.
\]
This follows by rapid decay of \(\widehat\eta(\delta_j\xi_s)\) on \(|\xi_s|\gtrsim1/h_j\), using \(\delta_j^{-1}=h_j^{-o(1)}\). Fixed cutoffs in \(s\) equal to one near zero have the same property on these averages. The high-\(\sigma\) discarded part is therefore negligible paired with the polynomial \(L^2_sH^m_x\) bound. For the low-\(\sigma\) part the preceding microlocal estimate absorbs \(\|\eta_j\|_2=O(\delta_j^{-1/2})\). This proves the desired \(O(h_j^\infty)\) in ordinary local spatial Sobolev norms for this exact sampled \(w_j\), hence in \(C^m\) by Sobolev embedding. It contradicts the retained violating subsequence.

For an isolated incident and reflected ray apply the same fixed-operator argument to the solution after subtracting the local incoming and reflected geometric-optics branches in their ray tubes. At a transverse reflection the eikonals and transport amplitudes depend smoothly on \(s\) by ordinary differential equations with smooth initial data, and the nonzero normal velocity and the positive Jacobian give uniform denominators on a smaller compact tube. Extend the transport expansion to arbitrary order by smooth asymptotic summation, differentiating only in \(x\) for the equation. Near the reflection its Dirichlet remainder vanishes to arbitrary order, with leading reflected wall value \(-1\); the incoming plane is known exactly. The residual equation is \(O(h^\infty)\) microlocally on the tracked tubes, and possible cutoff errors outside the tubes avoid the tracked rays or are removed by the same microlocal cutoffs. At all other receiving covectors there is no incoming ray carrying the plane data, and the fixed diffractive propagation just established yields \(O(h^\infty)\). Smooth \(s\)-interpolation keeps the WKB branches constant on the sampled plateaus in the fixed charts, so the averaging step also recovers the actual residual. Expanding two further orders than needed absorbs one physical derivative and the derivative of a removed phase, giving an \(O(h)\) bound in \(C^1\) for the demodulated amplitude error. This uniform deduction invokes a fixed principal-type propagation theorem only at the indicated nonzero-time covectors.





## Appendix III. Exposed patch rigidity

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.





## Appendix IV. Radial multiplier for the weakly star-shaped corollary

In this excerpt the only use of convexity in the proof of (2) is the sign of the inner flux. The center can even be on the wall since the radial coefficient is constant near the origin. We have the common housing directly by smooth convergence.

Put \(h=1/k_j,\ p=e^{id_j\cdot x/h}\); use \(U\) for the true total, extended by zero in the closed material, and \(q=\partial_\nu U\) from the fluid, with normal pointing into the fluid. In estimates we suppress the index \(j\).

On fixed bounded sets
\[
                \|U\|_2+\|h\nabla U\|_2\le C,\qquad
              \int_{\partial D_j}(x-o_j)\cdot\nu\,|h q|^2\le C         \tag{2}
\]
for any \(o_j\in D_j\), with no degeneration in its clearance. Here is the multiplier proof. Cut the plane to zero near a larger fixed ball with a smooth real cutoff \(\chi\) equal to one near infinity, and let \(u=U-\chi p\) in the fluid. This is outgoing, with zero Dirichlet data and forcing \(f=(\Delta+k_j^2)u\) compact in a fixed annulus of \(L^2\) norm \(O(k_j)\). With \(X=x-o_j,\ r=|X|\), choose \(R\) sufficiently large to cover the desired set and annulus. Let \(g(r)=\max(r,R)\), \(Mu=X\cdot\nabla u+u-ik_j g u\). The divergence of
\[
       2\Re(\overline{Mu}\nabla u)+X(k_j^2 |u|^2-|\nabla u|^2)
\]
is
\[
        2\Re(\overline{Mu} f)+|\nabla u|^2+k_j^2|u|^2
                     -2k_j g'\Im(\bar u\,\partial_r u).
\]
The energy part is nonnegative outside \(r=R\) and the full energy inside. The flux at infinity tends to zero by the outgoing expansion with its derivatives (in three dimensions \(Mu=O(r^{-2})\) there). The inner flux is \(-X\cdot\nu\,|q|^2\), nonpositive by convexity. The forcing term is bounded in integral by a constant times \(k_j\) times the interior energy square root. This proves (2), since adding back the cutoff plane has the required local norms. Piecewise differentiation is legitimate since the vector field is continuous at \(R\).



## Appendix B. Uniform continuation from an enclosing annulus for the compact smooth family

Write K=1+k in this estimate.

### 2. Exponential amplification bound from an enclosing annulus

We give the needed coarse estimate with its uniformity. Let \(H_1\) be a larger fixed concentric ball with a free annulus of fixed width inside it near its outer sphere. For a physical total \(V\) of either body let \(b\) denote its \(L^2\) norm in this annulus. With \(V\) extended by zero,
\[
                          \|V\|_{L^2(H_1)}\le C e^{C K} b .           \tag{4}
\]
No assumption on trapping or on a uniform bound of a far resolvent is needed.

Here are details of quantitative continuation used for (4). Lift \(V\) to the harmonic function \(v(x,t)=e^{kt}V(x)\) in the product of its own fluid with the real line. For a four-ball centered at an interior point, contained in the fluid or intersecting a smooth Dirichlet wall on which the radius vector has nonnegative dot product with the **fluid-outward** normal, the ordinary three-ball inequality holds for the volume \(L^2\) norm of \(v\) extended by zero. To verify it translate the center to zero and let \(J(s)=\int_{\partial B_s}|v|^2,\ I(s)=\int_{B_s}|\nabla v|^2\) using the extension. Green's identity and the zero trace give \(J'=3J/s+2I\) and \(I=\Re\int_{\partial B_s}\bar v v_s\). Integration of the divergence of \(X|\nabla v|^2-2\Re((X\cdot\nabla\bar v)\nabla v)\) gives
\[
         s I'(s)\ge2 I(s)+2s\int_{\partial B_s}|v_s|^2 .
\]
The wall flux is minus the normal radius times the squared normal derivative. These identities hold for almost all radii by slicing, with locally absolutely continuous energies. Hence \(sI/J\) is nondecreasing by Cauchy-Schwarz, and \(J(s)/s^3\) is log convex in \(\log s\). The same holds for the volume mass divided by \(s^4\) by integrating the sphere means at scaled radii and using Hölder. This proves the assertion, with positivity from the nonzero interior solution.

For uniformity it suffices to argue along any converging sequence of bodies and use the geometry of its limit. Fixed small boundary charts can be covered up to the wall by intermediate balls of triples with their smallest balls strictly in the fluid. Indeed take center \(y+\delta\nu(y)\), time zero, for a limit wall point \(y\), and radii \(\delta/3,2\delta,4\delta\). The outward radius test at all product wall points in the large ball is \(\ge\delta-O(\delta^2)>0\) by smoothness and the chosen fluid-side offset, persisting for nearby walls. Take finitely many charts and finitely many interior balls for the remaining compact portion up to the free annulus. Each small ball can be connected by finitely many overlapping interior triples to this annulus since the limit own fluid is connected. Paths inside the housing suffice: any excursion can be rejoined along the free annulus. Take a small common step size along each compact path with quadruple-radius balls inside the fluid and \(H_1\), successive small balls contained in previous doubled balls, using finitely many concentric enlargements at the endpoint if needed. These choices persist along the sequence. Large balls are within \(H_1\) spatially, and their lifted norms are at most \(C e^{C k}\|V\|_{L^2(H_1)}\). At the annulus the starting norm is at most \(C e^{C k} b\). Iterating the three-ball inequalities bounds the final intermediate norms by \(C e^{C k} b^\theta\|V\|_{L^2(H_1)}^{1-\theta}\) for some fixed \(\theta>0\) (take the minimum among the finite chains). Pass to slightly smaller spatial balls by integration over a fixed time interval about zero in each intermediate ball. The remaining outer region is the annulus itself. Summation and division give (4). This argument along every convergent sequence supplies uniform constants by compactness.

