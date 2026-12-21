# Real trace tests on the escape plane, including the incident frequency

The preceding **edge-sharp-escape.md** treats arbitrary finite angular omissions by the operator $D_m$, and permits no knowledge of the low orders of the analytic input. Here we use the actual low modes in the application to **sharp-high.md**. A second, direct test does not assume the high-row representation at all. It applies under a true exposed mirror match. Throughout, a real trace on a plane is distinguished from the full complex radiation problem.

## 1. Two ways of obtaining the physical identity

Use $E,\kappa,r,c,d,M,R_u$ as in **edge-sharp-escape.md**, $d_a d_u\ne0$. Suppose a physical field $U=c e^{i\kappa d\cdot X}+v$ with $v$ outgoing is present in the exterior region and along the open normal ray $a>0,\ u=s=0$. All normal coordinates in this note are scaled when applied to (R22)–(R24). Write $F=\Re U$. We may also use the physical real continuation $F^b$ from (R22) in real neighborhoods of that ray with the same radiation condition at infinity. We require real analyticity in an open neighborhood of each point of the ray, and in the exterior of a ball. The analytic germs must be consistent along the ray.

We will obtain one identity on the plane $u=0$, of the form
$$
       F(a,0,s)=f(a,s)+C(a,0,s)+H_0(a,0,s),                    \tag{J1}
$$
first on an open patch with $a>r$ meeting the positive normal ray. Here $C$ is a real cosine potential of compact real sources in the closed ball of radius $r$, $H_0$ is a finite real regular Herglotz wave with $H_0(0)=0$, and $f(a,s)$ is the prescribed analytic transversal trace. The actual $C,H_0$ depend on which of the following hypotheses is being tested.

**Critical representation.** Assume the regular-ball version of **edge-sharp-escape.md** and the bound (L4). Additionally assume $E^-$ has no azimuthal modes $|j|<m$ on the ball. This is the gap proved for $m=3$ in §3 of **sharp-high.md**: the axis coefficients through transverse degree two of the antisymmetric part vanish on a segment, and the cylindrical Helmholtz recursion determines the remaining coefficients of these modes. In (L8) the untested finite-azimuth kernel is consequently absent, and $E^-=U_*$ throughout the ball. To check this, restrict to each small transverse circle in the ball, on which the multiplier $D_m$ has nonzero eigenvalue at every remaining Fourier mode. If $E=F-V_x$ in the positive half-chart with $V_x$ the compact cosine potential (H20), restriction of $E-E\circ M=2U_*$ gives (J1) with $C=V_x,\ H_0=2U_*$. The trace here is $f(a,s)=E(0,a,s)$, and the patch is taken within the ball but beyond $r$. The value $H_0(0)=0$ follows from antisymmetry. The harmonic density is a finite polynomial, hence this wave is analytic everywhere and decays at infinity with every fixed derivative. This reasoning works even for the actual real return from (R24) before any conclusion about a second physical wall.

**True mirror match.** In this case no source representation for the high rows and no azimuthal gap of $E$ are needed. Suppose $F$ has a specified Helmholtz continuation into a half-box $0<a<b_1,\ |u|,|s|<b_1$, smooth to the plane, with $b_1>r$, and with boundary value $f(u,s)+V_x(0,u,s)$ in a central chart including $r<u<b_1$ near $s=0$. Shrink $b_1$ as necessary subject to $b_1>r$. The continuation can come from (R22). Require equality with the actual exterior on the normal tube and on a visible open common-fluid part in the positive quadrant of the box. A true mirror match gives $F=F\circ M$ on this part by reflection covariance, equality in the unbounded common fluid and $Md=d$. Analyticity of the two continued fields then gives the same identity throughout $0<a,u<b_1,\ |s|<b_1$ by connectedness of this box. Taking $u\downarrow0$ gives (J1) with $C=V_x\circ M$ and $H_0=0$. This argument uses the stated continuation, not an identification of the physical fields in a hidden common component.

In both cases the data $V_x$ need only be compact cosine potentials for (J1), with real signed finite sources and support as specified. In particular in the direct case they need not have a critical weight. The physical graph can change throughout a neighborhood of $P$. Neither case assumes an exposed planar annulus on the final wall.

## 2. General analytic traces with two vanishing axis coefficients

In the sharp construction
$$
                     f(0,s)=\partial_a f(0,s)=0                   \tag{J2}
$$
as germs at $s=0$. Retain this condition but allow an arbitrary analytic $f$.

**Analytic continuation obstruction.** If $f$ has a single real analytic continuation on the entire $(a,s)$-plane, (J1) is impossible. The same conclusion holds under the more local corridor conditions below. There is no growth assumption in complex variables or at infinity.

To prove this for the full plane, take (J1) first along the positive normal with $a>r$ and then in the exterior of a large disk on the plane. The normal and the exterior belong to a common open component of the region of analyticity. On this connected region the identity persists. Since $f$ is analytic on the plane, its two restrictions (J2) vanish for all real $s$. Thus on $a=0$ and $s\to+\infty$, (J1) and its $a$ derivative yield
$$
       0=\Re\{c e^{i\kappa d_s s}\}+O(s^{-1}),\qquad
       0=\Re\{i\kappa d_a c e^{i\kappa d_s s}\}+O(s^{-1}) .        \tag{J3}
$$
Indeed the compact cosine potential, the finite regular Herglotz wave, the outgoing part and their first derivatives all decay as $O(|X|^{-1})$. Squaring the first incident term and the second divided by $\kappa d_a$ and adding gives $|c|^2>0$, a contradiction. This includes $d_s=0$ and phases for which the first identity alone is vacuous.

For the local version it suffices that the following hold on one single-valued continuation of $f$.

1. It includes the full positive $s$-axis on the plane, starting at zero, with open neighborhoods, so that both identities (J2) continue along that axis.
2. From the patch in (J1) to neighborhoods of $(0,s_j)$, $s_j\to+\infty$, there are open connected paths in the plane, outside the source ball, where $F(a,0,s)$ and the same continuation of $f$ are real analytic, using the physical exterior determination at the far ends.

Then both lines of (J3) hold along this sequence and give the same contradiction. An arbitrary local analytic germ need not satisfy these continuation hypotheses. In particular one cannot infer the continuation of its axis restrictions from a path that leaves the axis and returns to a different segment of that line.

These conclusions include every trace with a compactly supported finite spectral measure in $(a,s)$, including the case of the exact projected incident atoms of (L13), provided (J2) holds. They likewise cover an arbitrary entire Herglotz trace, with any smooth density, supplemented by finitely many atoms. Real analyticity of the trace on a bounded chart alone does not justify the global test.

## 3. Quasipolynomials with only local longitudinal coefficients

Assume that the same germ obeying (J2) also supplies the patch in (J1) by the formula
$$
             f(a,s)=\sum_{\sigma\in I}\sum_{j=0}^{q_\sigma}
                     e^{i\sigma a} a^j b_{\sigma j}(s)+h(a,s),     \tag{J4}
$$
where $I$ is a finite set of distinct real frequencies, the $b_{\sigma j}$ are analytic on a short interval about zero, and $h$ is real analytic on the entire real plane and $o(1)$ at $a\to+\infty$ for $s$ in this interval. The whole sum is real on the real strip. For instance $h$ can be the trace of an entire regular Herglotz wave with a smooth density, by latitude integration on the sphere, or the sine potential of a real finite compact source. No regularity of the coefficients $b_{\sigma j}$ far from the interval is stipulated.

For each fixed sufficiently small $s$, (J1) propagates to large $a$ by the strip formula and normal escape. More explicitly, from the patch to any fixed large $a$ on the normal a compact segment has an open tubular neighborhood of positive width, and the remaining part is already in the sphere exterior. Thus one short interval in $s$ suffices. Subtract the incident real plane from the finite sum in (J4). The result tends to zero for each such $s$ because all the other terms on the two sides of (J1) tend to zero. A finite sum of real-frequency exponentials times polynomials with this property must vanish identically. Divide by the highest present power of $a$, multiply by the conjugate exponential of a selected frequency and average over $1<a<L$ as $L\to\infty$ to extract its top coefficient. Descend through the remaining powers. This proves
$$
           f(a,s)=\Re\{c e^{i\kappa(d_a a+d_s s)}\}+h(a,s)
$$
on the strip, even at $a=0$. In particular the germ has the plane continuation required in §2, and the contradiction follows. This is why allowing the precise resonant frequencies in (J4) does not suffice.

For $h=0$ the contradiction already follows from (J2) at the single point $(0,0)$. In particular the direct physical test with $f(a,s)=a^4 b(s)-\delta a^3$ is independent of the compact support or noncompact tail chosen for an auxiliary planar datum outside this chart. It uses (J1) on an actual open patch beyond the radius of its compact correction. It needs no fixed arc reading.
