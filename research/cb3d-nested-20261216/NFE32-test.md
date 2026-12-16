# NFE32-06. Exact countertest to closure by the transport equations and all their absolute costs

This is **not a scattering counterexample**. It separates the system used in NFE32-01 through 05 from the full Helmholtz problem. For every prescribed $k,d$ we will have

* legal strictly nested smooth analytic axial solid tori, a real nonzero shell Dirichlet mode, and a genuine Helmholtz continuation of that mode through the entire outer wall to a thin collar,
* the resulting actual shell pressure moduli on both walls,
* one analytic complex angular function $a$ from a true unit-plane scattering experiment with that $k,d$, including the full forward optical identity,
* exterior fields $E,\mathcal R,S$ satisfying the divergence, curl and exact pointwise quadratic equality in NFE32-03, agreeing with the shell fields up to the outer collar and having the correct leading pure angular intensity at infinity.

For both walls all the identities (1) of NFE32-01 and (2) of NFE32-03 hold simultaneously for these quantities and this **same** $a$. The strict irreducible loss on each open patch also holds. The angular function is not claimed to be the pressure layer of either shell trace. The exterior fields need not be derivatives of an actual total wave. Thus this example does not test the additional pressure-layer and phase requirements on a physical pair.

## 1. A real shell with genuine positive forward drag

Use meridian $x=\rho-100,\ z=d\cdot X$, rotating about the $z$ axis. For a large integer $m$ let the outer disk be
\[
 x^{2m}+(z/4)^{2m}<1
\]
and let the inner disk be
\[
 (x/(1-1/m))^{2m}+(2(z-t))^{2m}<1,\qquad 0\le t\le 5/2 .
\]
Strict inclusion holds since $(1-1/m)^{2m}+(3/4)^{2m}<1$ for large $m$. The boundaries are analytic planar ovals, with radii bounded away from zero. The rotational solids have connected materials, connected complete smooth boundaries and connected exteriors, and the shell is connected. Its ground state is positive, simple, and axial by invariance and simplicity. With multiplication by $\sqrt\rho$, the axial Dirichlet problem on the meridian becomes
$-\Delta_2-1/(4\rho^2)$.

Let $\lambda_m(t)$ denote the ground eigenvalue. At $t=0$,
\[
 \liminf_m \lambda_m(0)
 \ \ge\ \pi^2/4+\pi^2/(7/2)^2-1/(4\cdot99^2).
\]
Indeed normalized ground states extended by zero in the fixed outer rectangle are bounded in $H^1_0$ by a test supported strictly in the lower chamber. A strongly $L^2$ converging subsequence has limit zero on the full inner rectangle $|x|<1,\ |z|<1/2$, since each compact subset is eventually in the inner material. The restrictions are in $H^1_0$ of the two limiting rectangles by the trace theorem. The estimate follows by lower semicontinuity. At $t=5/2$ there is a chamber containing each fixed compact subset of $(-1,1)\times(-4,2)$ for all sufficiently large $m$. Smooth compact tests approximating its first Dirichlet mode give
\[
 \limsup_m\lambda_m(5/2)\le \pi^2/4+\pi^2/6^2.
\]
Thus some fixed large $m$ has an interior $t$ at which $\lambda_m'(t)<0$.

For clarity the simple derivative here follows by translating the inner wall with a smooth vector field equal to $d$ in a neighborhood of that wall and zero near the outer one. Pullback to the fixed shell gives differentiable elliptic forms and, by the implicit function theorem on the orthogonal complement of the simple ground state, a differentiable normalized branch. Its Eulerian derivative solves the differentiated equation with boundary value $-d\cdot\nabla u$ at the inner wall and zero at the outer one. Green's formula, with outward shell normal $-\nu_A$ at the inner boundary, gives
\[
 \lambda_m'(t)\|u\|^2
    =\int_{\partial A}\nu_d |q_A|^2dS
    =\int_{\partial B}\nu_d |q_B|^2dS .
\]
The second identity is the zero translation variation of the entire shell. Rescale all lengths by $\sqrt{\lambda_m(t)}/k$ to obtain the specified wavenumber. The negative signs persist. On the closed tori and the intervening shell $2k\rho>1$ by a wide margin, since the unscaled eigenvalue is bounded below by $\pi^2/4-1/(4\cdot99^2)$ using just the width. All $q$ in this construction are material-outward derivatives. Analytic boundary regularity for the elliptic Dirichlet problem on analytic surfaces followed by the local Cauchy–Kowalevski theorem gives a genuine continuation through the outer wall on a sufficiently small collar. Only this local continuation is used.

## 2. The exterior interpolation

Solve the actual unit-plane physical problem on the outer torus $B$ alone, and denote its data by subscript $0$, including $a_0$ and its wall pressure $q_0$. By NFE32-01 its drag $-\int_{\partial B}\nu_d |q_0|^2\,dS$ is positive. Multiply the real shell ground state by a positive constant to make this number equal to $-\int_{\partial B}\nu_d |q_B|^2\,dS$.

Denote by $dH_1$ the genuine form of NFE32-03 for the continued shell mode and by $dH_0$ that of the exterior solution. On a small outer annular collar the difference is exact. Indeed the periods on the meridian wall agree by drag equality and $H_\tau=-\rho\nu_d |q|^2$ for $\tau=(\nu_d,-\nu_\rho)$. Fix a real analytic single-valued primitive $h$ there for $dH_1-dH_0$. In distance $t'$ to the wall within this collar choose $0<t_1<t_2$ very small, and a smooth function $\chi$ equal to one below $t_1$, zero above $t_2$, real analytic on $(t_1,t_2)$ and flat at the two junctions. Such cutoffs follow by normalizing the two functions $\exp(-1/s)$ on positive arguments. Define
\[
 dH=dH_0+d(\chi h),\qquad \mathcal R=J_0\nabla H,\qquad
 T=\Delta H/(2k),\qquad \delta=1/(2k\rho).
\]
On the collar where $\delta<1$ put
\[
 E=\frac{\delta T+\sqrt{T^2+(1-\delta^2)|\mathcal R|^2}}{1-\delta^2},
 \qquad S=T+\delta E.
\]
These are the unique nonnegative-energy values solving $E^2=|\mathcal R|^2+S^2$, $T=S-\delta E$. Outside the collar use the original $E_0,S_0$. On the inner side these quantities therefore agree exactly with the actual continued shell fields, and on the remote side they agree with the actual pure fields of the reference body. All required derivatives of $H$ are smooth and the other fields are locally bounded, with the original axial regularity. This constructs the prescribed stream system on $G_A$ using the shell itself between $A$ and $B$.

## 3. The one absolute angular constant

For the $B$ exterior define the number
\[
 C_* = C(a_0) + 2\pi\int_{G_B^{\rm mer}}(E-E_0)\,d\rho dz
                +\int_{\partial B}x_{\rm phys}\cdot\nu\,
                                      (|q_B|^2-|q_0|^2)\,dS ,
\]
where $x_{\rm phys}$ is the full Cartesian position vector. All differences are compactly supported. In (2) of NFE32-03 the change of the interior integral relative to subscript $0$ is exactly
\[
 2\pi\int(E-E_0)
     -\int_{\partial B}(\Phi\nu_d+\psi\nu_\rho)(|q_B|^2-|q_0|^2)dS
\]
by integration by parts. Thus the desired identity holds with $C_*$ and the original positive measure $\eta_0$. The same calculation without $\psi$ gives NFE32-01, also for nonaxial phases by angular averaging. The shell Pohozaev identity and the two wall fluxes give exactly the same formulas for $A$.

Now the genuine pure scattered amplitude of the translated reference body $B+Ld$ is
$a_L(\omega)=e^{ikL(1-c)}a_0(\omega)$. The incident wave remains the same prescribed coefficient-one plane since its translation factor has been included. Hence $\eta_L=\eta_0$ and
\[
 C(a_L)=C(a_0)-2k^2 L\int_{S^2}(1-c^2)|a_0|^2d\omega .
\]
The integral is strictly positive. Select $L$ to obtain $C(a_L)=C_*$ and take $a=a_L$. This step gives a genuine complex angular function with all the scalar and intensity identities used here. It imposes no equality of the actual layer emitted by the shell with that angular function.

## 4. The open-set test does not repair this system

In the exterior region beyond the transition the open-set loss follows directly from NFE32-05 for the reference solution. In the transition one must avoid assuming analyticity of the square root defining $E$ at simultaneous zeros of $T$ and $\mathcal R$. One way around this is the following elimination. On the collar write
\[
    D=E-\delta S=\sqrt{T^2+(1-\delta^2)|\mathcal R|^2},\qquad
    \frac{S}{D}=\frac{T/D+\delta}{1-\delta^2}.
\]
Thus $\mathscr C$ has the form $U/D^5+V$, with $U$ analytic and
$V=-(2k)^{-1}\Delta(\delta/(1-\delta^2))$ analytic. The analytic function
$U^2-V^2(D^2)^5$ must vanish on the connected transition if any open subset with $D>0$ has zero curl obstruction. The same would hold by continuation on the true exterior side of the outer seam: all jets across that seam agree since $\chi$ is flat, and the reference field is analytic on the seam. Vanishing on the transition of $D^2$ itself is excluded by the same argument. On the connected positive-radius region of the reference exterior with $\rho>1/(2k)$ the asserted squared identity is impossible. This region is connected for the chosen outer oval. At the remote angle of NFE32-04, either $\mathscr C=0$ or $\mathscr C=2V$ would be required by the squared identity. The first is excluded there. For the second take the angle sufficiently small and fixed first. The leading coefficient of $2V$ is $-1/(k^2 r^3\sin^3\theta)$ from its displayed expression, while that of $\mathscr C$ is $(-2/\theta+O(\theta))/(k^2r^3)$. They are different. Thus a chart with $D>0,\ \mathscr C\ne0$ exists in every open part of the transition.

On the real shell and its continued collar it suffices to evaluate the same curl at the outermost meridian point of $B$ with $z=0$. There the tangent is vertical, its curvature is zero since $m>1$, and the real eigenmode has $u=0,\ u_\rho=q\ne0,\ u_z=u_{zz}=0,\ u_{\rho\rho}=-q/\rho$ by the Hopf lemma and the equation. In this real case $\sigma=-2ku u_\rho/(|\nabla u|^2+k^2 u^2)$. Hence $\sigma=0$, $\nabla\sigma=(-2k,0)$, $\Delta\sigma=-2k/\rho$, $n=(0,1)$, $\operatorname{curl}n=0$ at this point. Substitution gives $\mathscr C=-2/\rho\ne0$. Analyticity gives the desired charts throughout this piece. Since the seams have empty interior, NFE32-05's local compactness argument now proves positive loss on every open portion. The inequality $e>|P|$ holds densely as well: the continued real mode has $S=-2k\rho u u_\rho$ not identically zero, and on the transition $S=0$ on an open patch would imply the analytic identity $T^2=\delta^2|\mathcal R|^2$ there. By the same continuation through the seam this would force the reference fields to satisfy $S=0$ or $S=2\delta E/(1+\delta^2)$ at all remote angles. The expansion $\sigma=(2/\theta+O(\theta))/(kr)+O(r^{-2})$ near the forward direction in NFE32-04 precludes both options for small fixed positive angle.

The construction deliberately uses a real first mode, which cannot transmit the genuine prescribed plane. For instance the imaginary part of a true total with these real Cauchy data would vanish throughout the exterior by unique continuation, incompatible with the incident plane plus a decaying outgoing field. The construction demonstrates insufficiency of the listed energy and stream constraints, not failure of the conjecture.
