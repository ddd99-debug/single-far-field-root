# What a winding pair of seam coefficients must pay in the physical exterior

Author-side countertest. This concerns the actual fixed plane and the two-room comparison in core.md. It assumes no physical matching when computing the tests from the chamber. The mixed pressure flux method has precedents in the axial-nested rotation work. The point here is that a genuine half-turn pair requires a strictly positive **axial** rotation flux on each of the two separate faces, and that all the real differential tests below have the same three scalar unknowns. The proof includes their rank and the exceptional nonradiating case.

## 1. Setting and first obstruction

Use $d=e_Z$, arbitrary fixed $k>0$, $p=e^{ikZ}$, and denote the half-turn by $T$. In the two-seam template take $B=TA$, $O=A\cup B$, $E$ the exterior of $\bar O$, $Q=B\setminus\bar A$. Let $\Sigma=\partial B\cap G_A$ be the outer face of $Q$ and $H=\partial A\cap B$ its inner face. Use $n$ pointing from material through the indicated face towards the exterior of that material. Thus $n$ on $\Sigma$ points out of $Q$, while on $H$ it points into $Q$. Put $\Gamma=\partial O$ with its open faces $\Sigma,T\Sigma$ and the two meeting circles. The argument applies with genuine pairing and exposure as in core.md. No passage through a hidden common fluid is used.

Let $\psi_1,\psi_2$ be a real independent chamber pair, with smooth one-sided jets up to the edges, zero Dirichlet traces and the required paired jets. Suppose they span the whole two-dimensional surviving space under consideration. If there are additional surviving modes, the test applies separately to **every candidate plane** in that larger space. Failure for one plane does not suffice to discard the others. Write
\[
         \alpha_i=\partial_n\psi_i,\qquad
         J_\alpha=\alpha_1\nabla_{\rm face}\alpha_2-
                   \alpha_2\nabla_{\rm face}\alpha_1
\]
on each of the two faces with the above conventions. On $T\Sigma$ use the rotated copies of the outer data, so that $\alpha_i$ are also defined on $\Gamma$ up to a null set. Assume the leading transverse pair on a full circular seam in an orthogonal crossing is $A=(a_1,a_2)$, of common degree $m$, times the same real angular harmonic, and $\det(A,A')$ never vanishes in a regular circle coordinate $\theta$.

The direction $A/|A|$ has nonzero degree, because its angular derivative in a local phase lift is $\det(A,A')/|A|^2$ and has one strict sign. The same degree holds on each nearby parallel loop of either face, parametrized in the corresponding direction. Indeed after division by a real power of the distance to the edge the pressure vector converges there in $C^1$ to a nonzero real multiple of $A$ pointwise, with multiplier of constant sign. This follows by differentiating the leading homogeneous harmonic on the transverse wall ray, whose angular zero is simple. Higher terms and changes of the normal have higher degree. This degree does **not** require a pressure zero in the annular face. The meridian circles are noncontractible there, and the two paired torus seam circles use the same $\theta$ direction under $T$. For example the nonvanishing direction $(\cos\theta,\sin\theta)$ extends across the whole annulus. This example is a topological check, not an eigenfunction or a physical claim.

By contrast a circle carried to itself with reversed orientation by the half-turn, as at the two fixed poles of the one-circle template, cannot have this property. On its leading jet the two coefficients transform by the same nonzero real scalar, since the allowed first harmonic in a transverse plane with the specified wall rays is one-dimensional and the jets of each function are paired without changing the function. The unit directions at paired points then agree up to a fixed sign. Their degrees must be opposite by orientation reversal and equal by this phase relation, hence zero. This argument does not impose the fixed-pole restriction on two exchanged circles.

### A pressure test on either room face alone

Let $X(x)=e_Z\times x$ be the rotation vector about $e_Z$. We use $X$ also for differentiation in that direction. Set
\[
           I_F=\int_F (X\cdot n)(X\cdot J_\alpha)\,dS,
                         \qquad F=\Sigma,\ H .                    \tag{D1}
\]
The notation $X\cdot J_\alpha$ uses the tangential projection of the vector, even on a sloping face. Purely from the chamber equations,
\[
                                  I_\Sigma=I_H .                   \tag{D2}
\]
If the pair realizes a true half-turn match with $A\ne TA$, both are **nonzero**. Thus a single face on which $(X\cdot n)(X\cdot J_\alpha)$ has zero integral excludes that realization. This permits perfect pairing of all seam jets, a nonvanishing leading determinant, and arbitrary changes on the other face preserving these chamber data. In particular, wherever $\alpha\ne0$, the phase of $\alpha_1+i\alpha_2$ cannot be simply transported along all projected rotation lines with no drift on that face. The formula itself includes pressure zeros without dividing by them.

**Proof.** For any real Euclidean rotation or translation field $Y_0$, write $L=Y_0\cdot\nabla$. It commutes with $\Delta+k^2$. If $u$ is a true or chamber total with $u=0$ on the smooth face, $q=\partial_n u$, then
\[
    Lu=(Y_0\cdot n)q,\qquad
    \partial_n Lu=Y_{0,\rm tan}\cdot\nabla_{\rm face}q-
                        (\operatorname{div}_{\rm face} n)(Y_0\cdot n)q .
\]
Indeed $(\partial_nY_0)\cdot n=0$, the mixed Hessian is the tangential derivative of $q$, and the normal second derivative is given by the equation on a zero wall. Thus
\[
      \Im(\overline{Lu}\,\partial_n Lu)
                 =(Y_0\cdot n)\Im(\bar q\,Y_{0,\rm tan}\cdot\nabla_{\rm face}q).
\]
Apply the imaginary Green identity to $X(\psi_1+i\psi_2)$ in $Q$. The two faces have opposite signs in the chamber divergence formula, proving (D2).

For a match the actual $U_A$ on $Q$ is $c_1\psi_1+c_2\psi_2$ for complex numbers $c_i$. Necessarily
\[
                   \Delta_c=\Im(\bar c_1 c_2)\ne0 .
\]
Otherwise an overall rotation of phase makes $U_A$ real on $Q$ and then throughout its connected exterior by continuation of the real equation. This contradicts the fixed plane plus decaying outgoing correction, for instance on rays in the incident direction. On $\Sigma$ the field is the same as the true exterior total on the other side. Its rotated copy gives the data on $T\Sigma$ by half-turn invariance in $E$. Hence on both outer faces the pressure is $q=c_1\alpha_1+c_2\alpha_2$. There the current of this pressure is $\Delta_c J_\alpha$.

Most importantly $Xp=0$ exactly. Thus $XU_A$ on $E$ is outgoing with far coefficient $X_\omega F_A$, where $X_\omega$ rotates observation directions about $e_Z$. There is no extra incident field for this generator. Green's identity on $E$ truncated at a large sphere, remembering that its inner normal is $-n$, gives
\[
                2\Delta_c I_\Sigma
                    =\frac{k}{16\pi^2}\int_{S^2}|X_\omega F_A|^2\,d\omega.
                                                                    \tag{D3}
\]
The equal contributions use the same rotation sense on the two outer faces. The edge causes no contribution. At a physical match the field in $E$ is the restriction of a smooth own solution up to the seam from its side. The derivatives used are bounded there on compact sets. Equivalently excise shrinking tubes, whose artificial surface areas go to zero. The same argument applies with the assumed smooth jets on the bounded chamber side.

If the right side were zero, Rellich and continuation in $G_A$ give $XU_A=0$ on the own fluid. At the wall $(X\cdot n)q_A=0$. A nonempty open patch with $X\cdot n\ne0$ would give both zero Cauchy data on the patch, forcing the solution to vanish by zero extension and continuation, contrary to the incident plane. Thus $X$ is tangent everywhere and rotation preserves $A$, impossible. This proves (D1)–(D3).

### What this tests beyond the winding

On a torus face $s=f(\theta,\phi)$ write $\rho=L+f\cos\theta$, $\phi\in(0,\pi)$, and define
\[
  W^2=1+f_\theta^2/f^2+f_\phi^2/\rho^2,\qquad
     b_i=\partial_s\psi_i\big|_{s=f},\qquad
     j_\lambda=b_1\partial_\lambda b_2-b_2\partial_\lambda b_1
       \quad(\lambda=\theta,\phi).
\]
Here derivatives of $b_i$ are in the surface parameters. The normal is material-outward, so $\alpha_i=W b_i$. Its area factor is $\rho f W$ and $X\cdot n=-f_\phi/W$. The projected vector $X_{\rm tan}$ in the two coordinate tangent vectors has coefficients $-f_\theta f_\phi/(f^2 W^2)$ and $(1+f_\theta^2/f^2)/W^2$ respectively, by solving the two metric equations. Substitution gives the exact formula
\[
 I_F=-\int_0^\pi\int_0^{2\pi}
   \rho f f_\phi
   \left[\left(1+\frac{f_\theta^2}{f^2}\right)j_\phi
                 -\frac{f_\theta f_\phi}{f^2}j_\theta\right]
                                                     d\theta\,d\phi. \tag{D4}
\]
Thus fixing phase on curves of constant $\theta$ is not itself a no-drift condition when $f_\theta\ne0$. The metric correction is needed even if the angular seam coefficient is exactly $(\cos\theta,\sin\theta)$.

For an explicit excluded set of face data compatible with the shape of the circular seams, assume on just one face that $f$ is even in $\theta$, $j_\phi=0$ and $j_\theta$ is even in $\theta$. Then the whole integral vanishes by oddness of $f_\theta$. This includes $b=G(\theta,\phi)A(\theta)$ with $G$ real even in $\theta$ and $\det(A,A')$ even and nowhere zero, for example $A=(\cos\theta,\sin\theta)$. Such a face geometry is allowed. For example the outer radius on $(0,\pi)$ can be $a+(L+a\cos\theta)\sin\phi/(1+M\sin^2\phi)$ for $L>a>0$ and sufficiently large finite $M$, with the opposite initial branch on the inner side. The endpoint slopes give the orthogonal seam. One may alter the inner side and its paired copy away from the endpoints without requiring a global reflection. An actual chamber pair must of course be tested on its **own** traces. No existence of eigenfunctions with a prescribed pressure is being inferred.

A different zero-integral mechanism allows asymmetry in $\theta$. If the square bracket in (D4) is $B(\theta,f(\theta,\phi))$ for a continuous function $B$ and the endpoint radii agree at corresponding angles, then for each $\theta$ the integrand is a $\phi$ derivative of a primitive in $f$. In particular a pressure direction transported along $X_{\rm tan}$ makes the bracket zero. To check the geometry of this last option, the transport curves satisfy
\[
                 \frac{d\theta}{d\phi}
                       =-\frac{f_\theta f_\phi}{f^2+f_\theta^2}.
\]
If $f(\theta,\pi-\phi)=f(\theta,\phi)$, the second half of this flow reverses the first. Its initial label returns to itself at the other seam. One can therefore transport a nowhere stationary meridian phase with the required paired endpoint directions in this model, even when $f$ is not even in $\theta$. Nevertheless such transport on either actual face is impossible by (D3). This detects a missing physical drift even when the winding and return of labels look consistent.

## 2. Rotation moments at the actual seams

For any real differential operator $D$ obtained by real linear combinations and compositions of Euclidean translation and rotation derivatives, require $Dp=0$ identically. In particular this holds for every positive power of $X$ or every polynomial operator with a rightmost transverse translation. Individual tilted rotations do **not** generally kill $p$. On $\Sigma$ use the complete interior-side jets of $\psi_i$ to form $D\psi_i$ and $\partial_n D\psi_i$. On $T\Sigma$ use the rotated function jets first, then apply $D$ in the ambient frame. This convention matters for non-invariant operators. For another such operator $E_0$ form
\[
 \mathcal H(D,E_0)=\tfrac12\int_\Gamma
 \left[D\psi_1\,\partial_n E_0\psi_2-D\psi_2\,\partial_n E_0\psi_1
      +E_0\psi_1\,\partial_n D\psi_2-E_0\psi_2\,\partial_n D\psi_1\right]\,dS .
\]
All these numbers are determined by the room and its two real modes. On the open face one can also compute the jets recursively from zero trace and $\alpha_i$ using the Helmholtz equation in normal coordinates.

In the observation variable let $\mathscr D$ replace a translation along $v$ by multiplication by $ikv\cdot\omega$ and a rotation about the origin by the corresponding angular derivative, preserving the order of composition. This is its action on the far coefficient of an outgoing solution by direct differentiation of the outgoing expansion, or by differentiating the compact-source representation away from the source. For a physical match $DU_A$ is outgoing and on each open face its jets agree with those used in the definition. Applying Green's formula and real polarization gives
\[
 \Delta_c\mathcal H(D,E_0)
      =\frac{k}{16\pi^2}\Re\int_{S^2}
                \overline{\mathscr D F_A}\,\mathscr E_0 F_A\,d\omega.   \tag{D5}
\]
In particular for $H_j=\mathcal H(X^j,X^j)$, $j\ge1$, we have
\[
    \Delta_c H_j=\frac{k}{16\pi^2}
                      \sum_{m\in2\mathbb Z} m^{2j}\|(F_A)_m\|_2^2,
                   \qquad H_1=2 I_\Sigma .                       \tag{D6}
\]
Here $(F_A)_m$ denotes the full orthogonal projection in azimuth. The support in $|m|$ is unbounded. Indeed finite azimuthal support of an attained column satisfies (S1)–(S2) of roots-separate.md by the ordinary compact source bound, hence forces full axial symmetry by its §1. Only this strictness refinement uses that theorem. Without it the squared-moment inequalities below still hold weakly by half-turn parity alone.

It follows that all $H_j$ have the same strict sign and $|H_{j+1}|>4|H_j|$ for this nontrivial experiment. More generally for every $q\ge1$ and $N\ge0$ both matrices
\[
 \operatorname{sign}(H_1)(H_{q+i+j})_{0\le i,j\le N},\qquad
 \operatorname{sign}(H_1)(H_{q+i+j+1}-4H_{q+i+j})_{0\le i,j\le N}
\]
are strictly positive definite. Test with the corresponding real polynomial at the infinitely many distinct $m^2$ of positive weight. This uses unrestricted derivatives of the **same** chamber modes on the faces and the full outgoing spectrum of a single field, without invoking incoming terms from a rotated plane.

## 3. Elimination of the physical mixing coefficients

Define from the real room data
\[
       \Phi_i(\omega)=-\int_\Gamma e^{-ik\omega\cdot x}\alpha_i(x)\,dS_x.
\]
At a physical match $F_A=c_1\Phi_1+c_2\Phi_2$. Indeed use Green's representation on the exterior of $O$ with the actual zero trace and the conormal of the matched field on both open faces. Equivalently, extend that exterior total by zero into $O$ and subtract the incident plane. Its Helmholtz source is $q\,dS$ with the chosen material-outward sign, so its outgoing part is minus the outgoing single layer. The same shrinking-tube argument avoids an extra edge source. Since the two input traces are real, $\Phi_i(-\omega)=\overline{\Phi_i(\omega)}$. The same relation holds for every $\mathscr D\Phi_i$, as one sees on the generating translations and rotations.

Let $K_D$ be the symmetric real matrix
\[
               (K_D)_{ij}=\frac{k}{16\pi^2}
                    \int_{S^2}\overline{\mathscr D\Phi_i}\,\mathscr D\Phi_j\,d\omega ,
 \qquad K(D,E_0)=\tfrac12(K_{D+E_0}-K_D-K_{E_0}).
\]
The integrals are real by the antipodal relation. There must be a **single** symmetric definite matrix $P$ of determinant one such that
\[
                    \mathcal H(D,E_0)=\operatorname{tr}(P K(D,E_0))
                      \qquad\text{for every such } D,E_0 .         \tag{D7}
\]
Indeed take $G_{ij}=\Re(\bar c_i c_j)$, with $\det G=\Delta_c^2$, and $P=G/\Delta_c$ in (D5). Its sign is $\operatorname{sign}(H_1)$. In particular
\[
                  |\mathcal H(D,D)|\ge2\sqrt{\det K_D}.            \tag{D8}
\]
This follows from the arithmetic-geometric mean inequality on the positive semidefinite matrix obtained by conjugating $K_D$ with the positive square root of $\operatorname{sign}(H_1)P$. In the rotation test this gives the concrete pressure price on **both** faces
\[
 \int_F |(X\cdot n)(X\cdot J_\alpha)|\,dS
                 \ge |I_F|\ge \sqrt{\det K_X}\quad(F=\Sigma,H) .
\]
If the last determinant vanishes, the separate strict test $I_F\ne0$ still holds. For transverse translations $D=a\cdot\nabla$ with $a\perp e_Z$, $\mathcal H(D,D)$ is the integral of $(a\cdot n)(a\cdot J_\alpha)$ over $\Gamma$. As a quadratic form of $a$ on the horizontal plane it must be strictly definite with the same sign as $H_1$, since $(a\cdot\omega)F_A$ cannot vanish identically for nonzero $a$ and a nonzero continuous column.

### The rank of the test family

The real span of the $K(D,E_0)$ is all of $\operatorname{Sym}_2$ if and only if no nonzero **real** combination of $\Phi_1,\Phi_2$ vanishes identically. This is a statement about the computed transforms, without a matching assumption. One implication is immediate from a common null vector. To prove the other suppose the transforms are real-linearly independent. For $D_*= \partial_{x_1}$ the matrix $K_{D_*}$ is positive definite since multiplication by $\omega_1$ cannot kill a nonzero analytic function on the sphere. If the span is proper, a nonzero real symmetric matrix in its trace orthogonal complement must then be indefinite. By decomposing it as $u u^{\mathsf T}-v v^{\mathsf T}$ with independent real vectors, one obtains two real-linear combinations $\Phi,\Psi$ of the original columns satisfying
\[
 \Re\int\overline{\mathscr D\Phi}\,\mathscr E_0\Phi
   =\Re\int\overline{\mathscr D\Psi}\,\mathscr E_0\Psi
                        \qquad\text{for all the indicated operators}.
\]

Put $f=ik\omega_1\Phi$ and $g=ik\omega_1\Psi$. Using $D=D_*$ and $E_0=B(\nabla)D_*$ with real constant-coefficient polynomials of even total degrees gives
\[
                                  |f|^2=|g|^2
\]
pointwise. Indeed their difference is even and continuous, and the multipliers include every real even polynomial in $\omega$ since $k>0$. These tests are dense among even continuous functions by polynomial approximation and parity. For any rotation field $Y$ about the origin use instead
\[
             E_0=B(\nabla)\partial_{x_j} Y D_*,
                        \qquad j=1,2,3 .
\]
The rightmost operator kills the plane. The angular generator $\mathscr Y$ differentiates $f$ and $g$, including the multiplier in $f,g$. Taking real parts and testing against the same polynomials gives equality of
\[
                  \omega_j\Im(\bar f\,\mathscr Y f),
                  \qquad \omega_j\Im(\bar g\,\mathscr Y g).
\]
Each expression is even because the rotation derivative preserves the antipodal-conjugate relation. Hence their scalar currents agree after removing the three coordinate factors. On any small connected open patch where $f\ne0$, the ratio $g/f$ has modulus one. Its phase derivative is zero in every rotation direction by these current identities. Rotations span the sphere tangent plane, so the ratio is constant there. Analytic continuation gives $\Psi=\lambda\Phi$ globally with $|\lambda|=1$, and the antipodal relation forces $\lambda=\bar\lambda$, contradicting independence. This proves the rank assertion. It does not assume positivity of any individual projected determinant such as $\det K_X$.

In the independent case three selected linearly independent matrix rows determine $P$ uniquely. This is an exact finite determination for that pair of computed transforms, without a universal derivative-order cutoff. If the resulting matrix fails definiteness, the sign, determinant, or any further equation of (D7), the chamber plane fails the physical test. The full physical complex mixing vector then has only one complex scalar left in the surviving case. Indeed put $s_0=\operatorname{sign}(H_1)$, choose real two-vectors $u,v$ with $uu^{\mathsf T}+vv^{\mathsf T}=s_0P$ and $\det[u\ v]=s_0$, and set $c_*=u+i v$. The real matrix of any actual $c$ has Gram $|\Delta_c|s_0P$ and the prescribed orientation, hence $c=\gamma c_*$ for a single $\gamma\in\mathbb C^*$. At any one point $y$ in $O$ the zero extension formula requires
\[
        e^{ik e_Z\cdot y}
        =\gamma\int_\Gamma \frac{e^{ik|y-x|}}{4\pi |y-x|}
                                   (c_*\cdot\alpha(x))\,dS_x .    \tag{D9}
\]
A zero integral rejects the plane. Otherwise that point fixes the last scalar. Further checks must use the same scalar and the coefficient-one plane. In particular a successful test at one point does not imply equality on the whole interior or a true wall match.

If the two transforms are real-linearly dependent, the full rank conclusion is lost. Independence can be tested directly from $K_{D_*}$. A null vector represents a nonradiating copied outer pressure, not necessarily a zero chamber mode. In fact its outgoing single layer vanishes in the exterior by Rellich, so its interior restriction has zero boundary trace and may be a genuine interior Dirichlet eigenfunction. Both transforms zero is impossible for a physical match. The sign, drift and moment obstructions above remain valid in the rank-one case, with the indicated limitations on (D8).

## Scope

The nonzero determinant of the leading coefficient and its tangential derivative does not by itself yield the pressure integrals (D1) or their sign. It controls local winding in a different direction. The actual half-turn, the one incident direction, and outgoing flux force a weighted phase drift on each individual chamber face and impose the common matrix test on all derivatives. In particular a paired room plane with perfectly transported meridian phase or failed signed flux is excluded even before solving a physical exterior boundary-value problem. No proof here forces such failure for every winding chamber plane. The chamber can have longitudinal drift, different higher jets, additional surviving modes, and a nontrivial radiation kernel. None of these necessary tests is a proof of (T) or its negation in general.
