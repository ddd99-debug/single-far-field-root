# NEX36-1. Exponential cost of completing the actual R970 latitude construction

This addresses an attempted exact counterexample for the prescribed single plane. No modification of the material or of the illumination is made in a candidate match. The point is to test the finite-control path of R970 before trying to pass to infinitely many controls.

Use its unit-frequency coordinates $d=e_z$, $p=e^{iz}$ and choose $\lambda=0$. Write $H$ for its Herglotz operator, $s_q=\Phi^+*q$ for the outgoing potential of a real zonal smooth source supported in its fixed solid torus $K$, and $h=\widehat q|_{S^2}$. Put
\[
 U=p+iM s_q,\qquad W=\Re U=\cos z-\frac{cM}{2}Hh,
       \qquad F=iM h,\qquad c=1/(8\pi^2).
\]
The measured scattered normalization is $e^{ir}F/(4\pi r)$. In particular $W$ has a global entire realization. Here $M>0$ is the fixed R970 constant. We impose only the finite angular density bound $\|h\|_2\le C_h$, available in that construction independently of the chosen finite sets, and the original small real quadrature approximation. We do not assume that $h$ tends to a specified density or that a supplemental directional value is pinned.

Fix the large finite ring radius $R$ used there. In the meridian coordinates $u=\rho-R,z$, the local $V_{f,R}$ used before the Runge step is the exact real solution of
\[
          (\partial_u^2+\partial_z^2+(R+u)^{-1}\partial_u+1)V_{f,R}=0
\]
on the chosen disk about $(0,0)$ with boundary data $V_f$. It is **even in $z$**. In fact the disk, the operator and the data are symmetric under $z\mapsto-z$ and the chosen Dirichlet problem is invertible. The parameter $f\in[0,F_*]$ is compact. The three reference meridians are its three simple zero curves, and $D_f^0$ denotes the torus enclosed by the third one. Choose the local disk and all compact comparison sets as in R970, with room on both sides of that third curve. Take the approximation tolerances in R970 sufficiently small for this fixed family.

For any choice retaining its actual compact geometry, let $A$ and $B$ denote the first and third real quadrature bodies of $W$. If $U$ vanishes at $N$ distinct meridian points anywhere on the third wall, then for some constants $b>0,N_0$ independent of how these points are placed,
\[
             \int_{B\setminus\bar A}(|\nabla U|^2-|U|^2)\,dx
                          \ge e^{bN},\qquad N\ge N_0.                \tag{1}
\]
The same conclusion holds for $N$ such points on the third *pinned reference graph* used in (3) of R970, since the pinning makes them points of the actual third wall. In particular the whole-field completion in this small-tolerance construction fails already at the outer wall. The signed estimate retains all harmonics. No bound on the number or size of interior loads is assumed. It includes the choices with the optical identity and at least two genuine shell modes, although these two properties will not be needed in the proof.

## 1. A gap for the prescribed pure exterior response

For any smooth torus $D$ in this discussion let $U_D[p]$ be its actual exterior outgoing Dirichlet total. Choose a small fixed open meridian patch $P_f$ beyond the third zero, near its uppermost part, together with its reflected patch $P_f^*$. Their closures lie inside the comparison disk, outside $D_f^0$, at a fixed positive distance from the walls after reducing the parameter interval locally. For a compact parameter path finitely many choices of such patches suffice. Lift the patches by rotation when using the three-dimensional solutions.

At $D=D_f^0$,
\[
       \Re U_D[p](\rho,z)-\Re U_D[p](\rho,-z)
                         =-2\Im s_D[\sin z](\rho,z),                \tag{2}
\]
by reflection, uniqueness and linearity, where $s_D$ denotes only the outgoing scattered part for the indicated argument. This is a calculation of the difference of two values of the original solution. It does not impose a second illumination on a hypothetical pair. The right side cannot vanish on a nonempty open patch. Otherwise unique continuation makes the outgoing scattered field $s_D[\sin z]$ real throughout the connected exterior. A real-valued outgoing field at positive frequency is zero by comparing its incoming and outgoing conditions and applying exterior radiation uniqueness. This would give $\sin z=0$ on the complete boundary, impossible since the torus has a nontrivial interval of $z$ values.

The supremum norm of (2) on the closed patch is strictly positive and depends continuously on $f$ by ordinary smooth-wall exterior stability. For instance a fixed combined potential representation on a smooth boundary parametrization gives operator norm continuity and a locally bounded inverse, and evaluation on a separated compact is continuous. A finite parameter cover therefore supplies a lower bound $\eta>0$ for these patch differences, retained up to a factor of two for all sufficiently close smooth outer walls $B$, even without reflection symmetry. The actual Runge errors control the needed wall norms by interior elliptic estimates on slightly larger compacts and the normal graph theorem at the three regular levels. In contrast the actual $W$ is uniformly close to the even local $V_{f,R}$ on the two patches. Decrease the fixed approximation tolerance so that its difference there is less than $\eta/4$. This is an allowed tolerance in R970, since all prior stable conditions there are open and the approximation can be made arbitrarily accurate before the finite constraints.

Consequently
\[
       \sup_{P_f\cup P_f^*}\left|U-U_B[p]\right|\ge \eta/8.         \tag{3}
\]
The left hand difference is outgoing in the exterior of $B$, with trace $U$ there. The same exterior stability, or the combined potential on the compact family, bounds the left hand side by a uniform multiple of the supremum norm of that trace. The small perturbation estimate for a smooth surface in the continuous-density norm follows from its weakly singular single- and double-layer kernels, bounded by $C/|x-y|$ in surface coordinates. Removing the near diagonal costs $O(\epsilon)$ in that norm uniformly, and away from it the kernels converge continuously. We have proved the uniform strict bound
\[
                         \|U|_{\partial B}\|_\infty\ge c_*>0.         \tag{4}
\]
The use of a pure plane and an actual outgoing exterior field is essential to (2)–(4). A general angular correction would contribute the reflection difference of its full incident and scattered responses. No such term has been omitted for the prescribed experiment.

## 2. A uniform analytic estimate from the actual shell

The bound on $Hh$ gives uniform bounds with all derivatives on every compact complex set. The three meridian graphs of $W$ therefore have uniform holomorphic strips in their polar angles. To see this, the simple radial derivative has uniform positive lower modulus, and all graph radii lie in a fixed compact annulus. Cauchy estimates on a larger complex compact give uniform second derivatives, so the implicit function theorem gives a uniform disk size at each real angle. The overlapping choices agree by uniqueness and real continuation. These bounds and the positive separation ensure precompactness in the smooth topology, with any limit in the same near-reference region after taking the initial tolerance strictly smaller. The generated geometries remain genuine connected smooth solids with connected exterior and strict containment.

Put $E=\int_{B\setminus\bar A}(|\nabla U|^2-|U|^2)$. In the present compact family,
\[
              \|U\|_{H^1(B\setminus\bar A)}
                             \le C\,(1+\sqrt{E_+}).                 \tag{5}
\]
Here is the argument of NER-2 to check precisely which bound is used. If the estimate failed, divide by the shell norm along a sequence with that norm tending to infinity. Pass to smoothly converging walls and identify the shells by close diffeomorphisms equal to the identity around a fixed intermediate surface in the limiting shell. The normalized fields have a weak $H^1$ and strong $L^2$ subsequential limit there, with smooth convergence on fixed compact interior subsets by elliptic estimates. Their incident part tends to zero. Their outgoing scattered Cauchy data on the intermediate surface thus converge smoothly. The entire exterior outgoing solution beyond that surface converges by Green's formula. The far field tends to zero by the angular bound divided by the diverging norm. Rellich and continuation on the connected shell force the limit to be zero. Strong $L^2$ convergence and unit normalized $H^1$ norm make the normalized signed energy tend to one, whereas failure of (5) makes its positive part tend to zero. This proves (5).

The Cauchy data of the outgoing part on a compactly interior intermediate surface are bounded by the right side of (5), by standard interior estimates. Finitely many choices suffice locally uniformly in the reference path. All third graphs are separated outside these surfaces. The exterior formula with the outgoing fundamental solution therefore gives a holomorphic representative near the third graphs, of size at most $C(1+\sqrt{E_+})$ on a uniform complex neighborhood. Indeed the squared range has uniformly positive real part on a small complex neighborhood of the separated real graphs; use the continuation of the positive square root there, including the differentiated kernel. Composing with the meridian graph and decreasing its uniform strip width if necessary gives
\[
        \sup_{|\Im t|<\sigma}|U(X_B(t))|\le C(1+\sqrt{E_+})           \tag{6}
\]
for some $\sigma>0$. This uses the full field, not a uniform bound on its volume source. All constants in this proof may depend on the fixed angular bound and the fixed ring radius.

## 3. Arbitrarily placed exact tests

A bounded holomorphic function $f$ on $|\Im t|<\sigma$ with $N$ distinct zeros in $[0,2\pi)$ has
\[
             \sup_{[0,2\pi]}|f(t)|\le q_0^N\sup_{|\Im t|<\sigma}|f|,
          \qquad q_0=\tanh(\pi^2/(2\sigma))<1.                      \tag{7}
\]
Indeed the map $\zeta=\tanh(\pi t/(4\sigma))$ takes the strip onto the disk. Remove a disk Blaschke factor at each zero. The quotient remains bounded by the same supremum, by the maximum principle first on concentric subdisks and then taking their limit. For two real arguments in the given interval the Blaschke distance is $\tanh(\pi |t-t'|/(4\sigma))$, bounded by $q_0$. Thus no choice of a nearly uniform mesh or of a lower separation of the tested angles is needed.

Applying (7) to (6) and comparing with (4) proves (1) for all large $N$ by choosing, for instance, $b=-\log q_0$. The signed estimate is a cost in the physical shell. With sources on the fixed separated $K$ it also forces exponentially large source norm by ordinary kernel bounds.

The earlier band-target obstruction NER-2 and the independent-value penalty NER-3 require different assumptions. Neither is used to force a gap here. This argument does not exclude moving to an entirely different non-even ground field or allowing a large Runge error that leaves the near-reference region. It does not answer the general strict nesting question.
