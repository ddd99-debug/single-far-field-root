# NJR31-2. Exact division of the exterior axial translation generator

Let $D=-i\partial_z$ and $\mathscr X_C$ be the vector space of axial outgoing Helmholtz fields of wavenumber $k>0$ on the exterior of one of the genuine bodies $C=A,B$, smooth to the complete wall. This concerns the true full exterior, including all regular axis intervals. In a match coaxial symmetry is as in NJR31-1. Division will not assume continuation across the inner wall. We retain the material-outward normal and use the bilinear boundary form
\[
       \Lambda_{\phi,C}(G)=\int_{\partial C}
                         (\phi\partial_\nu G-G\partial_\nu\phi)\,dS.
\]
Write $\mathscr R_C(\zeta)$ for the radial solutions
\[
        R''+\rho^{-1}R'+(k^2-\zeta^2)R=0
\]
regular throughout the material. If the body meets the axis, take just the regular solution $R_0(\rho,\zeta)=J_0(\rho\sqrt{k^2-\zeta^2})$ up to scale. Otherwise take both independent solutions. The second one may be chosen by initial values at any positive radius to depend holomorphically on $\zeta$ locally, including at $\pm k$.

## Range and exact codimension

For all $\zeta\in\mathbb C$,
\[
 (D-\zeta)\mathscr X_C
   =\{G\in\mathscr X_C:\Lambda_{e^{-i\zeta z}R,C}(G)=0
                   \text{ for all }R\in\mathscr R_C(\zeta)\}.       \tag{1}
\]
The codimension is exactly one for a body meeting the axis and two for a torus. There is a unique outgoing quotient. For a power $(D-\zeta)^j$, the right side uses derivatives through order $j-1$ at $\zeta$ of the corresponding holomorphic functions of the parameter, using a local holomorphic basis. For distinct factors impose all the respective conditions. Thus the codimension is the total degree multiplied by the single-step codimension.

To prove necessity, set $G=(D-\zeta)F$, $U=e^{-i\zeta z}F$, $w=e^{-i\zeta z}G$. Then
\[
 U_z=iw,\qquad U_{\rho\rho}+\rho^{-1}U_\rho+(k^2-\zeta^2)U
                                              =2\zeta w-iw_z.
\]
The quantities $W_R=\rho(R U_\rho-R'U)$ obey
\[
 dW_R=\rho R(2\zeta w-iw_z)\,d\rho
                   +i\rho(Rw_\rho-R'w)\,dz .                        \tag{2}
\]
The right hand side is closed for any $G$ solving Helmholtz. On the wall, oriented by $(\nu_z,-\nu_\rho)$, it is $-i/(2\pi)$ times the corresponding meridian integrand of $\Lambda$. On a disk-type wall both poles have zero $W_{R_0}$ by axis regularity. On a torus both integrals are over a closed meridian. This proves necessity. Also $(D-\zeta)F=0$ implies $F=0$, for instance by the far-field equation $(kc-\zeta)a_F(c)=0$ and Rellich.

## Construction outside a ball

For sufficiency, first construct an outgoing quotient outside a sufficiently large ball using only the regular test. Choose an axial smooth cut-off equal to one outside a large ball, zero on a neighborhood of the material. For $G_0$ the cut-off field, $\mu=(\Delta+k^2)G_0$ is smooth and compactly supported. Green's formula and the regular condition give
\[
 0=\int_{\mathbb R^3} e^{-i\zeta z}R_0(\rho,\zeta)\mu\,dx,
 \qquad  \mu_\zeta(\rho)=\int_{\mathbb R}e^{-i\zeta z}\mu(\rho,z)\,dz .
\]
There is a smooth compactly supported radial $h$ in the transverse plane with
$(\Delta_\perp+k^2-\zeta^2)h=\mu_\zeta$. Indeed integrate inwards from zero data beyond the support. Its Wronskian with $R_0$, multiplied by $\rho$, has zero limit at the origin by this moment condition. To see regularity directly, where $R_0\ne0$ near zero,
\[
 (h/R_0)'(\rho)=\frac{\int_0^\rho t R_0(t,\zeta)\mu_\zeta(t)\,dt}
                       {\rho R_0(\rho,\zeta)^2}.
\]
This is smooth odd there. Choose a compactly supported smooth $\psi(z)$ with $\int e^{-i\zeta z}\psi(z)\,dz=1$. Then
$\mu'=\mu-(\Delta+k^2)(h\psi)$ has vanishing weighted vertical integral on each transverse fiber. Consequently
\[
          \nu(\rho,z)=i e^{i\zeta z}
                        \int_{-\infty}^z e^{-i\zeta t}\mu'(\rho,t)\,dt
\]
is smooth and compactly supported with $(D-\zeta)\nu=\mu'$. The outgoing free-space solution of $(\Delta+k^2)F=\nu$ satisfies $(D-\zeta)F=G_0-h\psi$ by uniqueness of an entire outgoing field. This gives the claimed quotient on the far region.

## Return to the entire physical exterior

Use two independent radial solutions on $\rho>0$, even if only the regular one was required in (1). Continue their $W_R$ from the far quotient by (2) in the positive meridian. A smooth connected axial body and connected wall in this problem have either one simple rim meeting the axis at two poles, or one closed meridian rim away from it. Indeed the quotient of the connected smooth wall by rotations is a compact connected one-manifold, with endpoints precisely the fixed points, by the ordinary axis graph charts. The planar Jordan separation and bounded material give the stated two forms. The positive exterior is simply connected in the first case, and in the second has one period generator, the rim, on which both forms have zero period by (1). No singular radial period is required around an axis pole.

Solve the two linear equations $W_R=\rho(RV-R'U)$ for $U,V$, using their constant nonzero weighted Wronskian. Differentiating them in $z$ gives $U_z=iw$ and $V_z=iw_\rho$. Differentiation in $\rho$ and the radial equations give $U_\rho=V$ and $V_\rho+V/\rho+(k^2-\zeta^2)U=2\zeta w-iw_z$. Thus $F=e^{i\zeta z}U$ is the desired Helmholtz quotient, smooth to the positive-radius wall. On every free axis interval $W_{R_0}$ tends to zero, since it does so at the far end and (2) has vanishing tangential derivative there. One can check regularity through the poles without a logarithmic estimate. Near any axial interval, up to the end where it meets a pole, integrate $U_z=iw$ from a fixed height in that interval. The starting height may be taken in a far regular part, and the integration performed in a thin axial tube, using the smooth graph at the pole to include the one-sided closure. For a torus there is an unobstructed tube along the entire axis. The resulting $U$ is smooth and even in the transverse radius, with the same one-sided smoothness as $G$. This finishes the construction.

The conditions are independent: if $\Lambda_{\phi,C}$ vanishes on every outgoing $G$, the bilinear symmetry of the outgoing Dirichlet-to-Neumann operator implies that the outgoing solution with boundary value $\phi$ has normal derivative $\partial_\nu\phi$ as well. This argument uses only axial boundary tests since both sides are axial. Patching with the regular material field $\phi$ gives a global outgoing solution, hence zero. The radial functions were linearly independent on an interval. Finally, applying necessity at variable parameter $\xi$ gives
\[
 \Lambda_{e^{-i\xi z} R(\rho,\xi),C}((D-\zeta)F)
                =(\xi-\zeta)\Lambda_{e^{-i\xi z} R(\rho,\xi),C}(F).
\]
Induction yields the asserted multiple factors. Exact codimension also follows inductively by injectivity.

## Consequence and obstruction for the actual plane

On every enclosing sphere the regular functional is minus $4\pi$ times the outgoing amplitude of $G$ at $c=\zeta/k$ with convention $G=e^{ikr}a_G(c)/r+O(r^{-2})$, first on the real band by averaging the direction over its azimuth and then by entire continuation. Equivalently apply the cut-off source formula above. For the actual pure scattered $s=u-p$, Green's identity on the material for $p$ gives
\[
          \Lambda_{e^{-i\zeta z}R,C}(s)
             =\int_{\partial C}e^{-i\zeta z}R(\rho,\zeta)q_C\,dS.       \tag{3}
\]
At the regular pole $\zeta=k$ this is nonzero: the forward optical identity in this convention reads $4\pi\,\Im a_s(1)=k\int_{S^2}|a_s|^2>0$. Nonzero scattering follows from the true Dirichlet trace. Thus division of $s$ by $D-k$ fails. Multiplying by $D-k$ to generate an outgoing jet and then dividing again cannot give an additional outgoing primitive. On a mixed illumination $u-p$ has a genuine incoming tail and is not in the outgoing space; the scattered field alone does not have trace $-p$, so (3) need not hold for that choice.

There is a direct limitation in comparing the two real walls. For every radial label regular on **both** materials the functional in (3) is identical at $A$ and $B$ by shell Green, even if the pressure pair comes from an arbitrary shell eigenfunction rather than from the pure experiment. The same holds for every parameter derivative. If $A$ avoids the axis and $B$ meets it, the logarithmic condition belongs to $A$ alone, since that label is singular in the larger material. If both have the same axis type, any division possible in the outer outgoing space for an outgoing field already coming from $A$ is possible on all of the inner exterior, with the same quotient by uniqueness. In neither case does division move the nonzero regular forward obstruction to a zero. This exact result leaves the general match unresolved.