# HM author cross-check of the three-ray comparison

Scope: author-side cross-check of diamond.md and diamond-weight.md,
read in hm-20261220. This is not the terminal service review. The
passages in ports, rim-moments, critical, critical-shift, turn-transfer
and radius used below were also compared.

* Matching the same-direction conormal on the interior of the exposed
  face glues the two local solutions weakly. The edge lies on the true
  boundary. In its neighborhood separate zero-trace extensions
  give local $H^1$ up to that boundary. Smooth Dirichlet regularity
  applies. Neither a positive return nor equality on the hidden
  component is needed. Independence follows by propagation of any real
  dependence to infinity. A real projection of the single plane cannot
  decay. The two germs have common parity in the symmetric experiment.
* In the reflected model sector the angle is $3\pi/2$. The two
  outward normals are not opposite. The harmonic lift and Kelvin
  transformation in radius §5 make both local face Hessians positive
  on the tangent hyperplanes. The boundary term in $sD'$ is positive
  with the outward normal. This excludes flatness of the whole
  germ. In the pullback for angular and logarithmic translations
  one Dirichlet ray suffices for angular Poincaré. In the metric
  scaled by $(r,r,1)$ the angle displacement and its first scaled
  derivatives are uniformly small on a narrow complex strip. Cutoff
  derivatives are on a fixed annulus. The finite difference argument
  at radius zero recovers analytic Taylor coefficients on a common
  angle strip by halving the Fourier decay exponent. Two constants
  uses arbitrarily large Taylor degree with a fixed box shrink.
* For $z=-t+i\xi,\ b=-t-i\xi$ the interchange sends $(z,b)$ to
  $(-ib,iz)$. The product of the sectors $(-\delta,3\pi/2+\delta)$
  and $(-3\pi/2-\delta,\delta)$ is invariant using argument shifts
  $3\pi/2$ and $-3\pi/2$. At $\xi=0,\ t>0$ the arguments are
  $\pi,-\pi$, so this trace uses $|\arg t|<\pi/2+\delta$.
  At $t=0,\xi=ir$ the arguments $\pi,0$ map to $3\pi/2,-\pi/2$.
  At $t=0,\xi=-ir$ the arguments $0,-\pi$ map to $\pi/2,-3\pi/2$.
  Both imaginary traces therefore come from the positive germ.
  The differential in turn-transfer §1 is closed since the two
  mixed second derivatives satisfy the same scalar equation.
  Its endpoint derivative in the antiholomorphic variable vanishes by
  the constant characteristic value. Radial paths suffice also in
  this nonconvex sector. Taylor estimates on each signed axis agree
  via the common Cartesian jets. Interchange concerns the continued
  local solution, without identifying two physical fluids.
* Integration by parts for $S_q$ gives endpoint coefficients
  $2(d/dx)K(x,\pm x)$ and the interior $K_{xx}-K_{yy}$.
  Reversed limits produce $K(r,y)-K(-r,y)$. The coefficient after
  rescaling is $r^2q(0)/2$. The two potentials at zero are $\pm P/2$.
  Their contribution to $G$ is $-r^2\mathcal I_m P(AZ)/2$.
  The degree-$m+3$ correction of critical-shift §1 has the opposite
  relative sign for positive $t$, agreeing with (D4).
  Since $m=2\bmod4$, the imaginary arguments give multipliers
  $-i,i$ before the Taylor shifts. The cubic term has coefficient
  $-b_+-b_--a$. The negative identity has $G_i=h(-r)L_i$.
  The $B_*,C_*$ terms after subtraction are $-2 B_* Z$ and
  $r C_* Y$ after division by $r^2$.
* For (D1), analytic independence and the isolated zeros of a
  nontrivial $A$ permit choosing all evaluation points where the
  pressure leading coefficient is nonzero. On each complex ray the
  flat root in $|\xi|\le |t|^{m+2}$ is unique by the uniform Taylor
  estimates. Inverting this finite matrix continues the amplitudes
  to the desired sector. The finite analytic angular span assumption
  must be retained when discussing arbitrary radial oscillation.
* On $M r\le1$, after normalizing by $r^{m-1}$, the full kernels
  cost $C/(n+m)$ on the subinterval closed under dilation, and
  the extra factor $r$ on a differentiated unknown changes the
  denominator only to $n+m-1$. The $r^3$ kernel error costs a
  polynomial in $M$ over $n$ times the exponential angular bound.
  On $M r>1$ each fixed derivative of the final expression has
  unconditional $C r^{-C}e^{-c/r}$ tail. Summing separately at
  each radius avoids spurious jumps from differentiating a moving
  cut. The relative estimates rely on the fixed angular span.
* In (DW), the growth proof only needs a fixed interior slit in
  the scaled annular sector. Its harmonic measure is positive on the
  compact target arc. The bounds on $\gamma$ are compatible and
  imply uniform faster-than-exponential decay in a right half-plane.
  The derivative estimate uses an interior polynomial derivative
  bound linear in degree. Its cost with the extra $r$ is
  $O(nR\log n)$. The Mellin relation is
  $\partial_\theta G=(in-\tau)G+iR^{-n-i\tau}H(Re^{i\theta})$.
  For $n=3\bmod4$, on input $B$ at zero the homogeneous triple is
  $(ie^{\alpha\tau},1,-ie^{-\alpha\tau})B$. The two scalar
  multipliers in (DW) dominate this triple uniformly. Solving
  towards the decreasing exponential bounds the endpoint errors
  by $CR^{-n}/(1+|\tau|)$.
* The activation argument uses injectivity on a fixed
  finite-dimensional space with a uniform positive lower bound.
  It gives some real nonzero $D$ annihilating (D8). Common parity
  forces $D^2W=0$, hence proportional angular coefficients by
  analyticity. Leading cancellation gives a new nontrivial pair by
  finite order. At different degrees (D7) then forces $PA=0$, and
  projection against $A$ kills both integral terms before division
  by $r$. The resulting condition $\int A^2D=0$ is existential,
  possibly for a different $D$. It excludes a one-profile weak-sign
  amplitude and need not exclude a higher-dimensional span.

No structural defect was found in these two comparison proofs.
The realization in §7 was not a new check of the entire spectral
construction in critical-body. The calculation in diamond-gauge.md
addresses different degrees without (D1) under additional conditions
on the actual leading pressure functions.
