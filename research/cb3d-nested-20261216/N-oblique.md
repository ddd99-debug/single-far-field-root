# N73. A real boundary system for all outgoing first-order angular modes

Use positive-radius meridian coordinates, $\tau=(\nu_z,-\nu_\rho)$ and surface weight $dS=2\pi\rho\,ds$ on the full closed wall. Fields called order one below stand for $Y\cos\varphi$ (or $Y\sin\varphi$) as smooth physical fields with the regular axis condition. The scalar operator is $L_1+k^2$ of N29. The load $q$ is a smooth axial scalar, with no division by a component of $\nu$. The outward normal is always material-outward.

Consider the real boundary system
\[
   Y=\nu_\rho q,\qquad
   \partial_\nu Y=\partial_\tau(\nu_z q)-(\nu_\rho/\rho)Y .         \tag{1}
\]

**One wall.** The vector space of pairs $(Y,q)$ satisfying (1) with $Y$ outgoing in the full connected exterior has complex dimension exactly two. It consists precisely of $(\partial_\rho U,\partial_\nu U)$ of the actual exterior solutions for the illuminations $P=c_+e^{ikz}+c_-e^{-ikz}$. The load recovers the two coefficients uniquely.

In fact the zero extension $Y^0\cos\varphi$ has distributional source
\[
    (\Delta+k^2)(Y^0\cos\varphi)=\partial_1(q\,dS).
\]
For a compact smooth test $\psi$ the left side pairs to $\int_\Gamma\cos\varphi(-Y\partial_\nu\psi+\partial_\nu Y\,\psi)dS$ by the fluid orientation. On the right the normal derivative part is $-\int_\Gamma q\nu_\rho\cos\varphi\,\partial_\nu\psi\,dS$. The remaining part on the right follows from integrating $-q\nu_z\cos\varphi\,\partial_\tau\psi+q\sin\varphi\,\partial_\varphi\psi/\rho$ by parts with the surface weight, giving $(\partial_\tau(\nu_z q)-\nu_\rho^2 q/\rho)\cos\varphi$. Axial endpoints have no term. Thus by whole-space outgoing uniqueness $Y^0\cos\varphi=-\partial_1 S_D^+q$. In the material both horizontal derivatives vanish by rotation. Hence $S_D^+q=P$ in $D$: this is first true locally by Helmholtz and then globally by connectedness. It follows from continuity and the normal jump that $P-S_D^+q$ is the physical total with pressure $q$. Conversely differentiating the actual zero extension gives the source equality and (1). The zero input gives zero load. This proves the dimension statement. Even a nonzero purely axial standing input cannot vanish on the complete wall, since its height range contains an interval, hence its radial derivative of the scattered field cannot vanish identically by outgoingness.

**Two walls.** Let $\Omega$ be a true strict shell, $E_0$ its full axial Dirichlet eigenspace at $k^2$, $m=\dim_\mathbb C E_0$. Put
\[
 r=\operatorname{rank}_{\mathbb C}\left(P\longmapsto
   \left[\phi\mapsto\int_{\Gamma_A}P\,\partial_{\nu_A}\bar\phi\,dS\right]\right)
\]
on the above two-dimensional axial input space. The space of shell triples $(Y,q_A,q_B)$ satisfying (1) at both walls has dimension $m+2-r$. Indeed extend $Y$ by zero outside the shell. Its source is the horizontal derivative of $q_A dS_A-q_B dS_B$, giving $Y^0=\partial_\rho V$ with $V=S_B^+q_B-S_A^+q_A$. Thus $V$ is zero outside $B$ (radially constant and outgoing there) and equals some $P$ inside $A$. Its intermediate scalar restriction has zero trace at B, trace $P$ at A. Conversely any solution of this scalar Dirichlet problem extends by those fields, giving $(\Delta+k^2)V=q_A dS_A-q_B dS_B$ with $q_A=\partial_{\nu_A}V|_\Omega-\partial_{\nu_A}P$, $q_B=\partial_{\nu_B}V|_\Omega$. Differentiation supplies the triple and recovers $V$ by whole-space uniqueness. There is no null freedom of this construction if the triple vanishes. The ordinary Fredholm alternative after a smooth lifting gives exactly the displayed $r$ independent constraints and the $m$ homogeneous dimensions. The other azimuthal orders impose no condition by orthogonality. In particular mere existence of an order-one shell solution of (1) need not come from a Dirichlet eigenmode.

**The transpose and matching.** Set $T Z=Z_\rho+Z/\rho$ for any regular order-one Helmholtz solution, so $TZ$ is a regular axial Helmholtz solution. The integrated boundary form on each bank is exactly
\[
 \int_\Gamma (Y\partial_\nu Z-Z\partial_\nu Y)\,dS
       =\int_\Gamma q\,T Z\,dS .
\]
Use (1), the weighted tangential derivative, and $\nu_\rho\partial_\nu+\nu_z\partial_\tau=\partial_\rho$. Thus the formal adjoint wall condition is $TZ=0$. The identity includes actual turning points. It shows specifically the two axial plane components lost by the derivative, whose primitive periods were tracked in NIT-06 and NIT-07.

A shared outgoing solution of (1) on the full inner exterior with the two wall loads supplies a pair of illuminations $P_A,P_B$. Their scattered fields are identical outside B by the radial derivative equality and radiation. In the shell correspondence above $P=P_B-P_A$, so this difference belongs to the displayed kernel. If $r=2$ they necessarily agree, with neither orientation yet selected. If a shell eigenmode has a radial derivative extending as an outgoing order-one solution with the physical load on A, then it equals the actual total in the shell for one of the two-component inputs: the difference has no radial derivative and vanishes on A, hence is zero. For any smooth added Herglotz density the radial derivative of the incident term has incoming coefficient proportional to $\sin\theta$ times the antipodal density. A nonzero smooth density cannot satisfy this outgoing test. The same test cannot remove the opposite atom. No argument here forces the order-one exterior and shell systems to be disjoint for the prescribed coefficient pair $(1,0)$.
