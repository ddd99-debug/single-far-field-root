--- END COMPLETE N23 SOURCE BODY ---

## 9. Checked full amplitude consumer and its phase-average realization

This section rederives the exposed operator1921 and MAIN13 advice.
Those notes are not premises. The result concerns the fixed smooth U
and physical q,r only. It contains no variation in a shape, source or
field parameter.

### 9.1 Direct positive regularization on the complete closed shell

Write S_U=|U|^2, rho=|U|, J=Im(conjugate(U)grad U).
For epsilon>0 put rho_epsilon=sqrt(S_U+epsilon^2)-epsilon on Omega
and zero elsewhere. Both its value and its first derivatives are zero
on each wall: U=0 there and grad S_U=2Re(conjugate(U)grad U)=0.
The smooth interior formula therefore extends distributionally without
a wall delta at positive epsilon.

Since Delta S_U=2|grad U|^2-2k^2 S_U, differentiation gives
  Delta rho_epsilon
   =1_Omega (|grad U|^2/sqrt(S_U+epsilon^2)
       -|Re(conjugate(U)grad U)|^2/(S_U+epsilon^2)^(3/2)
       -k^2 S_U/sqrt(S_U+epsilon^2)).
For each coordinate derivative z of U, the identity
|U|^2|z|^2-|Re(conjugate(U)z)|^2=|Im(conjugate(U)z)|^2
holds by multiplying the two complex numbers in real coordinates.
Summing coordinates gives
  Delta rho_epsilon=lambda_epsilon
                         -k^2 1_Omega S_U/sqrt(S_U+epsilon^2) dx,
  lambda_epsilon=1_Omega
    (|J|^2+epsilon^2|grad U|^2)/(S_U+epsilon^2)^(3/2) dx>=0. (9.1)
A smooth compact test equal to one near closure(Omega) yields
  lambda_epsilon(R^3)
       =k^2 integral_Omega S_U/sqrt(S_U+epsilon^2)
       <=k^2 integral_Omega rho.                           (9.2)

The zero extension rho is Lipschitz. In each smooth physical-wall
chart, |U| is bounded by a constant times the inward distance, and its
weak gradient in the shell is bounded by |grad U|; the zero trace
causes no first-derivative surface distribution. A finite chart cover,
together with interior smoothness, proves the assertion globally.
Also |rho_epsilon-rho|<=epsilon in the shell. Its gradient is
Re(conjugate(U)grad U)/sqrt(S_U+epsilon^2), bounded by |grad U|.
Off Z it tends to the gradient of rho. The accepted INTERIOR geometry
in fact184062570f94c998 gives zero volume of Z. Dominated convergence
therefore proves convergence of the zero extensions in H^1 and uniformly.
The negative term in (9.1) converges in L^1 to -k^2 rho.
Section 0.2 now applies, using (9.2), and proves the FULL-limit measure
  nu=Delta rho+k^2 rho dx>=0,
  nu(R^3)=k^2 integral_Omega rho.                          (9.3)
Boundary mass may appear in this limit although none occurred at
positive epsilon. The argument never cuts away a wall.

### 9.2 Exceptional interior sets and all regular interior sheets

On Omega minus Z, differentiation of rho gives
  Delta rho+k^2 rho=|J|^2/rho^3.                           (9.4)
This density is nonnegative and integrable on the entire open nonzero
set, since it is the restriction of the finite measure nu. Local
arguments theta of U give |J|^2/rho^3=rho|grad theta|^2.
No choice of theta on an entire component is required.

To control the leftover sets choose a nonnegative smooth cutoff eta_r
equal to one on B_r(x), supported in B_(2r)(x), with
|grad eta_r|<=C/r. The distribution formula (9.3) and positivity give
  nu(B_r(x))
    <=C ||grad rho||_(L-infinity(B_2r(x))) r^2
          +C k^2 ||rho||_(L-infinity(B_2r(x))) r^3.         (9.5)
The derivatives here belong to the zero extension. A uniform bound
C_0 r^2 holds for 0<r<=1. If a set has H^2 measure zero, covers by balls
with arbitrarily small sum of squared radii show that nu gives it zero
mass, by countable subadditivity and (9.5).

Set Z_bad=Z minus R. Fact184062570f94c998 gives H^2(Z_bad)=0 on every
compact interior exhaustion. Thus nu(Z_bad)=0. This is the only geometric
input imported from that fact. In particular its compact source-ball
bounds are not passed to the walls.

On an oriented sufficiently small R patch use smooth signed normal
distance t and surface coordinates s. U(s,0)=0 and
a_R(s)=partial_t U(s,0)!=0. The integral identity
  U(s,t)=t A(s,t), A(s,t)=integral_0^1 partial_t U(s,u t)du
gives a smooth nonvanishing A after shrinking the patch. Hence
rho=|t||A(s,t)|. Its derivatives on the two sides have normal limits
+|a_R| and -|a_R|. In a test integration by parts on t>delta and
t<-delta, the function-value terms cancel in the limit because rho=0
at t=0, and the normal-derivative terms add to 2|a_R| times the surface
test integral. The smooth collar Jacobian tends to the surface
Jacobian at t=0; no additional delta comes from its derivatives.
The remaining volume terms are exactly (9.4). This proves
  nu restricted to R=2|a_R| H^2 restricted to R.          (9.6)
The sign of the chosen normal changes a_R to -a_R and not its modulus.
A countable patch cover makes (9.6) global. Its weighted total area
is finite by (9.3). No bound on total unweighted area near a wall is
used, and R is allowed to be empty.

### 9.3 Both physical walls and a direct proof at wall-critical points

On a physical-wall patch with nonzero conormal, take inward shell
distance t>=0. The same integral identity gives U=t A(s,t) with
A(s,0) the inward derivative. Now rho=t|A| for t>=0 and zero for t<0.
The normal derivative has a ONE-sided jump |A(s,0)|. Integration
by parts as in 9.2 gives density |q| on Gamma_- and |r| on Gamma_+.
This uses absolute values, so the opposite shell normal at Gamma_-
has been respected rather than dropped.

It remains to exclude measure on the wall-critical set
  K_crit={x in Gamma_- union Gamma_+:grad U(x)=0}.
The tangential derivatives vanish on either wall, so this is precisely
the zero-conormal part of the two walls. K_crit is compact. Fix delta>0.
Uniform continuity of grad U on closure(Omega) gives a neighborhood
of K_crit in the closed shell with |grad U|<=delta. In sufficiently
small balls meeting K_crit the zero extension of rho consequently has
weak gradient bounded by delta. Such a ball is convex, and the
Lipschitz representative obeys rho(x)<=delta|x-x_0| if x_0 is a
critical wall point in the ball and the ball is slightly enlarged
within that neighborhood.

The two compact smooth walls have finitely many Lipschitz graph charts.
Partition their bounded coordinate regions into squares of side h;
there are at most C h^-2 squares. Keep only squares that meet K_crit
and center a ball of radius C_1 h at a critical point in each retained
square. These balls cover K_crit; their twice-enlarged balls remain in
the preceding small-gradient neighborhood when h is small enough.
For each ball, (9.5) and rho(x_0)=0 give
  nu(B_(C_1 h)(x_0))<=C_2 delta h^2+C_3 k^2 delta h^4.
Summing at most C h^-2 terms gives nu(K_crit)<=C_4 delta.
The constants depend only on the fixed wall charts, not delta.
Let delta tend to zero. This proves nu(K_crit)=0 directly.

There is no source-response parameter in this proof and no appeal to
a physical-wall exhaustion of fact1840. Together with 9.2 and the zero
measure outside closure(Omega), it yields the complete decomposition
  nu=1_(Omega minus Z)|J|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+. (9.7)

### 9.4 Phase projections use the fixed physical field only

Let phi be any real number. The real and imaginary parts of
exp(-i phi)W satisfy the same demodulated system as f,b and vanish
on BOTH walls. Section 2's convex regularization and critical-gradient
cutoff therefore apply verbatim to f_phi,b_phi, with mu_phi exactly
as stated in assertion 1. For its regularization the mass is bounded
uniformly in phi:
  mu_(epsilon,phi)(R^3)<=2k integral_Omega |DW|,
  mu_phi(R^3)<=2k integral_Omega |DW|.                     (9.8)
The wall-normal calculation is
-partial_n f_phi=Re(exp(-i phi)partial_n U/p).
On Gamma_- one has partial_n U=-q; on Gamma_+ it is r. These give
the two signed densities in the theorem, including their critical sets.

For completeness, the loop from the independent clause of e1a has
unchanged phase period after multiplication by p^-1, since the phase
form changes by -k d.dx, an exact form. Multiplication by the constant
exp(-i phi) also leaves its period unchanged. A continuous loop in
C minus {0} with nonzero winding cannot omit the negative real ray:
on that ray's complement a continuous principal argument exists,
which would make the loop's total argument change zero.
Thus f_phi>0 at some point, and continuity gives T_phi!=0 and
|E_phi|>0. No positivity of a PARTICULAR mu_phi's total mass is
inferred from this alone.

The outgoing full layers in Section 1 have far-source columns
integral_Gamma± exp(-ik theta.y)(q or r)(y)dS_y.
The physical scattered fields are their negatives, and the complete
physical far fields agree. Evaluate at the SAME given theta=d:
  integral_Gamma- q/p=integral_Gamma+ r/p.                 (9.9)
For a real scalar t, (-t)_+=(|t|-t)/2 and t_+=(|t|+t)/2.
Apply these to the two wall densities after multiplying (9.9) by
exp(-i phi) and taking real parts. The signed wall integrals cancel,
giving
  mu_phi(walls)
   =(||Re(exp(-i phi)q/p)||_1
                      +||Re(exp(-i phi)r/p)||_1)/2.       (9.10)
This equality would be lost if r were arbitrary or a wall were deleted.

### 9.5 The phase-average measure, with its singular part identified

For a smooth test v, the identity
  integral v dmu_phi=integral T_phi Delta v
                   -2k integral_Ephi v Db_phi
shows that the pairing is measurable in phi: the functions of (x,phi)
on the right are measurable and bounded on the compact shell.
The uniform mass bound (9.8) and uniform approximation extend this
to continuous test pairings. Averaging these positive functionals
and applying Section 0.2 constructs the finite positive measure
bar_mu, defined by
  integral v dbar_mu=(2pi)^-1 integral_0^(2pi) integral v dmu_phi dphi.

Elementary scalar circle integration gives
  average_phi T_phi=rho/pi.
At a nonzero point write LOCALLY W=rho exp(i psi), and put
theta_phi=psi-phi. Then E_phi is cos theta_phi<0 and
  Db_phi=-D rho sin theta_phi-rho D psi cos theta_phi.
The average of its first term over that half circle is zero,
and the integral of cos theta over the negative-cosine half circle
is -2. Therefore
  average_phi(1_Ephi Db_phi)
     =rho Dpsi/pi=Im(conjugate(W)DW)/(pi rho).             (9.11)
At W=0 every E_phi indicator is zero; define the quotient on the right
as zero there. Its modulus is bounded by |DW|. Fubini is justified by
this bound and by (9.8), without choosing a global phase. Averaging
the full-space distribution equation and multiplying by pi yields
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu. (9.12)
Compare (9.12) with (9.3). Their difference is a globally integrable
volume density, because |Im(conjugate(W)DW)|/rho<=|DW|.
Consequently the singular restrictions of pi bar_mu and nu coincide
on Z and both physical walls, with (9.7) already proved independently.

Away from Z, direct demodulation or J=j_0+k d rho^2 gives
  |J|^2/rho^3
     =|j_0|^2/rho^3
        +2k Im(conjugate(W)DW)/rho+k^2 rho.
Inserting this into the difference of (9.3) and (9.12) identifies
  pi bar_mu=1_(Omega minus Z)|j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R+|q|dS_Gamma-+|r|dS_Gamma+.
In particular the demodulated phase energy is integrable as well.
The wall restrictions also follow directly from (9.10):
the circle average of |Re(exp(-i phi)z)| is 2|z|/pi.
One can justify restriction to each closed wall using continuous
distance cutoffs and bounded convergence, with (9.8) as domination.
Both constructions therefore agree even on wall-critical points.

### 9.6 Full balance, period-induced strictness, and source scope

Take total masses in (9.7) and use (9.3). This gives
  k^2 integral_Omega |U|
    =integral_(Omega minus Z) |J|^2/rho^3
       +2 integral_R |a_R|dH^2+||q||_1+||r||_1.           (9.13)
Every term is finite and nonnegative. To see strict positivity of the
first term, choose any nonzero component and the nonzero-period loop
provided by e1a. If J vanished at every point of that loop, the phase
one-form J/rho^2 would have zero integral, a contradiction. Hence J
is nonzero at a point in Omega minus Z. Continuity gives a small ball
where |J|^2/rho^3>0, so its integral is strictly positive. This proves
the claimed strict inequality without a global argument of U.
The wall contribution is itself positive: ccec states that {r!=0}
is dense on Gamma_+, so continuity and its nonempty smooth wall give
||r||_1>0. This establishes positivity for the phase average (and some
phases), not automatically for the original phase-zero mu.

Every term still involves the original complete source. Explicitly
  U=p-L_-,
  grad U=ik d p-integral_Gamma- q(y)grad_x Phi_k(x-y)dS_y,
  r(x)=ik(d.nu_+(x))p(x)
         -integral_Gamma- q(y)partial_nu+(x)Phi_k(x-y)dS_y.
The full incident term MUST be retained inside |r|. Its zero real
part after division by p only simplified the phase-zero real
projection in Section 2; it cannot be deleted from the amplitude.
The current and rho in (9.13) use these exact complex formulas.
The sheet coefficient uses the corresponding actual normal derivative.

Equation (9.13) is a necessary identity for this fixed field, and the
period supplies strictness. It is not a reverse outgoing estimate.
A contradiction would require independent information forcing the
opposite inequality, or an independently incompatible bound on the
same source load in Sections 4–6. No such information has been proved.
Nothing here permits varying q, r, U, a wall, k or d; differentiating
an unregularized measure in a field parameter; deleting a resonance;
or replacing a whole component by a cap. The general uniqueness
problem remains open.
