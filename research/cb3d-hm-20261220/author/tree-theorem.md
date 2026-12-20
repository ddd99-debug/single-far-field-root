Take the single incident plane $p(X)=e^{iz}$ with coefficient one in three dimensions at wavenumber one, $X=(x,y,z)$, $M(x,y,z)=(-x,y,z)$. Use the homogeneous Dirichlet condition on the complete physical wall, with the true outgoing scattered field and convention $e^{i|X|}F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$.

**Theorem (testing both the disconnected and the reconnected positive chamber).** There are sequences of finite smooth mirror pairs $A,B=MA$ with the following properties. They have a fixed central housing with two crossing rims and one hidden chamber. A tree in $A$ connects $N\asymp R$ satellite balls at distances between $R$ and $2R$ on the negative side to this housing. The ball radius $a>0$ is fixed first. There is also a version with a thin bore in the central material, for which we take $a<\pi$. The ball description refers to the construction before arbitrarily small final smooth perturbations. The materials are distinct bounded nonempty path-connected open sets, with compact connected embedded one-sided smooth boundaries and connected individual exteriors. The walls can have no open rotational patch. Their genus is zero before boring and one after boring. In each case there is exactly one bounded common-fluid component, in addition to the unbounded one $E$. No second reflection symmetry is required.

Write $O=\mathbb R^3\setminus\overline E$, $Q=O\cap G_A$, $Q_\pm=Q\cap\{\pm x>0\}$, $I=Q\cap\{x=0\}$, $G_D=\mathbb R^3\setminus\overline D$. The open disk $I$ lies in hidden fluid. Let $\Sigma_\pm$ be the portions of the exposed $B$ wall in $G_A$ on the two respective sides. Write $\beta_\pm=\partial_n Z$ there for the pressure of the actual filled-envelope Dirichlet total $Z$ in $E$, for the same plane, using the normal $n$ pointing into $E$ for both traces.

1. Before drilling, $Q_+$ contains a separate satellite room $S$ with exposed wall $\Sigma_+$. For every sufficiently large member the distance in $L^2(\Sigma_+)$ of $\beta_+$ to the normal traces of the **entire complex** Dirichlet eigenspace of $S$ at one is at least $c\sqrt N$. The zero space is allowed. This works also for any fixed $a$ resonant on the isolated ball. In either version the actual fields satisfy
$$
  N^{-1}\int_{S^2}\psi|F_A-F_B|^2\longrightarrow
             2\int_{S^2}\psi|F_a|^2
$$
for each fixed smooth weight $\psi$, with the true unit-plane amplitude $F_a$ of a single ball centered at zero.

2. Drill from the real positive cap to the satellite room. At each fixed assembly the bore radius $\epsilon$ can be taken arbitrarily small, leaving $E,I,Q_-,\Sigma_\pm,\beta_\pm$ unchanged. Both rooms are now connected. For $b\in L^2(I)$ let $w_\pm[b]$ solve Helmholtz in the corresponding room, zero off $I$ on its boundary, $(\partial_{\nu_\pm}-i)w_\pm=b$ on $I$, with the room outward normal. Put $C_\pm b=b+2iw_\pm[b]|_I$ and $T_\pm b=\partial_n w_\pm[b]|_{\Sigma_\pm}$. At each fixed assembly
$$
  \|C_{+,\epsilon}-C_{+,0}\|\le C\epsilon^3,\qquad
  \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}\le C e^{-c/\epsilon}.
$$
Here $C_{+,0}$ is the pre-bore connected cap operator. Use the $L^2(I)$ operator norm for the first estimate.

The three exact conditions for equality of the far fields are
$$
 T_-u=\beta_-,\qquad T_+(-C_-u)=\beta_+,\qquad C_+C_-u=u
 \quad(u\in L^2(I)).
$$
The middle condition has residual at least $c_1\sqrt N$ on a ball covering the actual aperture input of any possible match, from a forward estimate independent of sufficiently small $\epsilon$ at fixed assembly. The sum of the three $L^2$ residual norms has a positive lower bound even with no bound on $u$, uniform for small $\epsilon$ at fixed assembly.

3. In both versions let $U_A$ be the true total for the unit plane and $V_h$ the true outgoing shape derivative for any smooth real normal speed $h$. Suppose $\Re(\eta\partial_x(U_A+V_h))=0$ on any nonempty open visible plane patch in $E$, with a constant $|\eta|=1$. For each fixed positive integer $D$, with $R$ sufficiently large, this requires
$$
 \inf_{B'\cdot\nu=h}\|B'\|_{W^{1,\infty}(\mathbb R^3)}>R^D
$$
over smooth real ambient velocities, $\nu$ pointing from material to fluid. This is a necessary cost for an exact affine correction, without any claim of solvability.

All three tests use the same scale order. First take the geometry of the central housing, fixed ball radius and separation cone, then the cloud sequence satisfying (DC1) below. At each sufficiently large finite scale take thin connections, small smooth perturbations and finally, in the second version, a sufficiently thin bore. Select errors tending to zero as specified below. The thresholds for the affine estimate may depend on $D$ and admit diagonal choice. The statements persist for sufficiently small central controls in the reserved inner collar described in the proof. For the no-rotation property choose the final small perturbations appropriately. No uniformity as the chosen radius, the housing or the cloud-design constants vary is asserted. This excludes matches in these families only.
