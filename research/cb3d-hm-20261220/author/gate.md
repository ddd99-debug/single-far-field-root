# An overhanging resonator and the full affine real observation

HM author theorem (unit wavenumber). This is one test of both (4) and (8)–(10) on the **same** family. We let a full three-dimensional resonator approach triple resonance. The outer sheets are free of rotational patches and analytic all the way from the top to arbitrarily near the small rim. In the limit they approach a sphere. The movement of the true closing wall can be much larger in norm than the movement allowed on any macroscopic outer patch. No restriction to finitely many control modes is used.

## 1. The test and bounds

Write $a$ for a small positive parameter, $M$ for reflection across $x=0$, $p=e^{iz}$, $U=U_{A_a}[p]$, $q_A=\partial_\nu U$ on the whole physical wall, with normal from the material. For any smooth real normal velocity $h$ let $V_h$ be the outgoing solution with trace $-h q_A$. It is exactly the Eulerian shape derivative, by differentiating the Dirichlet equation in a smooth compactly supported deformation and using invertibility of the exterior problem. Use the true observation
$$
 \mathcal R_\eta(W)=\|\Re(\eta W_x(0,\cdot))\|_{L^2(P)},\qquad
 \mathcal F(W)=\|F_W(\omega)-F_W(M\omega)\|_{L^2(S^2)}
$$
on any fixed nonempty bounded planar open patch $P$ with closure away from zero, $|\eta|=1$. The far field is for the outgoing part. Thus at $W=U+V_h$ the real test includes the unmodified right-hand side of (8). One may restrict $P$ to any smaller disk.

Use the geometry of §2. All bounds hold for sufficiently small $a$, with constants allowed to depend on the patch and the fixed parameters. The observation phase can even vary with the member.

* **Nonlinear gap.** For the actual field
$$
        \min(\mathcal R_\eta(U),\mathcal F(U))\ge c>0.             \tag{G1}
$$
Actual controls and variations can also be made by selecting a different member within the geometric class in §2. There is no assumption that a shape path preserving equality exists.
* **Uniform affine gap allowing polynomial amplification in the entire neck and reservoir.** Fix any integer $s\ge0$, $P_0\ge0$ and constant $C_0>0$. Suppose
$$
        \|h q_A\|_{H^{-s}(\partial A_a)}\le C_0 a^{-P_0}.           \tag{G2}
$$
Sobolev spaces on each smooth boundary use covariant derivatives through the indicated integer order for the positive norm, with surface measure for duality. In addition suppose the trace $-h q_A$ on the part of the external disk outside $B_{4\sqrt a}$ agrees there with the restriction of a distribution of norm at most $C_0$ in $H^{-s}$ on the smooth completed outer surface of §2. Then
$$
      \min(\mathcal R_\eta(U+V_h),\mathcal F(U+V_h))\ge c>0 .    \tag{G3}
$$
* **One global polynomial budget with no extra bound on the outer face.** Under (G2) alone, for every fixed $\gamma>0$,
$$
 \min(\mathcal R_\eta(U+V_h),\mathcal F(U+V_h))
              \ge \exp[-\exp(a^{-\gamma})] .                    \tag{G4}
$$
The estimate is deliberately weak. Its content is an all-frequency exclusion of exact erasure at polynomial cost as the opening closes. A fixed negative order permits unbounded oscillation. It does not assert a unique asymptotic scale of the best residual. It also holds, with changed fixed exponents in the proof, under a bound of the same form on $h$ alone, since $q_A$ has polynomial bounds for every fixed number of wall derivatives by gate-power.md.

In particular exact affine erasure in this family would require costs exceeding every fixed power along any sequence $a\to0$. This is a statement about the real linear correction. It is (G1), proved separately or by setting $h=0$ in (G3), that rules out a sequence of nonlinear physical matches. By ports.md the joint pressure and return cannot be exact, including for a true aperture carrying both phases. We do not conclude from this alone that the pressure equation by itself has no solution. Neither (G3) nor (G4) requires a bound on the manually chosen number of hidden resonances or any assumed detuning.

## 2. A concrete geometry

Use throat-geometry.md at $\epsilon=a$, with the same lower annulus, neck, chamber and unit frequency. Take the limiting chamber radius $R$ solving $\tan R=R$ there and the reference outer radius $b$ in $(10R,11R)$. In the exterior disk (J1) take $B=b$, replace the perturbation factor by $1+a z/(100b)$ and take
$$
 L=\exp[-1/(e^\sigma-1)],\qquad
 x=a S e^{-\sigma L}+[b(1+t)+a]L(1+a z/(100b)).
 \tag{G5}
$$
Thus $S=(r^2-a^2)/(2a^2)$, $v_e=\sqrt{1-a^2/b^2}$, $\sigma=b^2v_e(t+v_e)/a^2$, $t^2+r^2/b^2=1$ and $t>-v_e$. The radius may first be chosen as in ball-law.md, independently of all budgets, so the proof does not rely on removal of its exceptional set. We retain only the mirror and $J$ symmetries of the experiment as required, $JA_a=A_a$ and $B_a=MA_a$.

The verification in throat-geometry.md applies with the following checks. For $\sigma\ge1$ we have $L>1/2$, so $\sigma e^{-\sigma L}\le1$ there and also for $0<\sigma<1$. At zero $L$ is flat. At large $\sigma$ the difference $1-L$ and every fixed derivative are $O(e^{-\sigma})$. These bounds preserve all height and fold inequalities for small $a$, including on $r\le4a$. The exposure, overlap, single hidden component, two transverse rims, sphere topology, genuine opening and clearances then follow by the same ordering. The macroscopic chamber can use the specified triaxial version of that file. A circular short neck may be retained inside this hidden component. Any axisymmetric subpatch on that neck is buried, and none of the conclusions uses an exposed rotational obstruction. The outer disk is analytic in its interior, has the same parabolic jet and permits no rotational patch by the analytic tangency argument there. Its factor depending on $z$ is nonconstant for every member. The asymmetry and hidden volume have uniform positive lower bounds, while the area of the aperture is $\pi a^2/4$.

The completed reference body $D_a$ is obtained from the full smooth image of the sphere
$$
            x=[b(1+t)+a](1+a z/(100b))
$$
by inserting the difference to (G5) only on its lower branch, with a smooth cutoff in $r/\sqrt a$, zero up to $1/2$ and one from 1 onward. Include the actual difference also everywhere else away from the lower pole, using the same signed parameter on the fold and top. The difference on the support is smaller than any power of $a$ in each fixed smooth norm. The completed bodies are in $x>0$, converge smoothly to $D=B_b(b e_x)$, and agree with the outer wall off $B_{2\sqrt a}$, in the sense that the genuine lower outer disk with $r\le\sqrt a$ is within that ball. The full exterior of $D_a$ off this ball is genuine own fluid. All fixed exterior Dirichlet solution bounds for these completed bodies are uniform by a smooth pullback on a truncated exterior with the exact spherical outgoing condition and continuity of the inverse at $D$.

Arbitrary changes in the interior reservoir are allowed in the following sense. Keep the outer face and collar. In gate-power.md keep the geometric convergence hypotheses of that proof, including the two limiting fluid regions, the throat paths, regularity and the polynomial local chart bounds. For example one may perturb the triaxial chamber on a compact patch by smooth displacements tending to zero in each fixed derivative, small enough to retain the strict ordering. Its limiting frequency one has multiplicity at least three. No assertion of exact multiplicity on a finite member is necessary.
