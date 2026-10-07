# Exact seed vortices and the scope of a phase-based uniqueness competitor

AUTHOR_RESEARCH. Auxiliary-field theorem and conditional phase exclusion only. No original-plane endpoint pair or full-class uniqueness is obtained.

## Hypotheses and exact physical seed

Use the prescribed normalization k=1,d=e3; restore the fixed original k,d by `y=k O^T x`, Oe3=d. Let

`T=(-15+sqrt(160 pi²-375))/4`, `a=-pi+sqrt(pi²+T)`, `b=a+2pi`,

`phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a)`, `zeta=u+i/10`,

`U0=e^{i chi}(phi0+zeta phi3 P3(mu))`, `mu=x3/r`.

The materials A=B_a and B=B_b are nonempty, strictly nested balls; their common fluid for the inner problem includes the entire shell Omega={a<r<b}. Both own exteriors are connected. The complete incident and scattered parts are

`q0=e^{i chi}[-iH0(a)j0-i zeta H3(a)j3 P3]`,

`s0=e^{i chi}[i j0(a)H0+i zeta j3(a)H3 P3]`.

Here q0 is entire, s0 outgoing on r>0, and U0=q0+s0. Its singular outgoing sources are inside the inner solid, not in fluid. The seed is AUXILIARY_INCIDENT; q0 is not p. No free replacement of its real or imaginary part is made.

The identity `phi_l=-iH_l(a)j_l+i j_l(a)H_l` follows by expanding H=j+iy. The l=0 zero at both walls follows from b-a=2pi. For l=3 write

`A(r)=15-6r²`, `B(r)=r³-15r`,

`r⁴ j3(r)=A(r)sin r+B(r)cos r`,

`r⁴ y3(r)=-A(r)cos r+B(r)sin r`.

The exact polynomial identity

`A(r)B(a)-B(r)A(a)=-(r-a)[15(a²+r²)-75ar-225-6a²r²]`

shows phi3(b)=0: ab=T and b-a=2pi reduce its bracket to `-3(2T²+15T+75-20pi²)=0`. Thus both whole zero walls are directly reconstructed without a verdict or finite spectral cutoff. The Wronskian `j_l y_l'-j_l' y_l=r^-2` proves H_l(a)!=0. The given q0/s0 are therefore the actual fields by exterior uniqueness; alternatively their complete finite formulas already supply the defining PDE, radiation and all boundary data.

## Complete interior zero set and its degrees

The l=0 expression is exactly `phi0(r)=-sin(r-a)/(a r)`. Its only zero in a<r<b is at c=a+pi, and `phi0'(c)=1/(a c)>0`. The above polynomial identity at a phase shift pi gives

`phi3(c)=pi[15(a²+c²)-75ac-225-6a²c²]/(a⁴c⁴)`.       (V1)

This is strictly negative by a short rational check, not floating evaluation. From 3<pi<22/7 one obtains 17/4<T<5. Since T=a²+2pi a is increasing for a>0, comparison at a=1/2 and a=1 gives 1/2<a<1. Hence 7/2<c<29/7. Dropping the negative quartic term in the bracket bounds it above by

`15[1+(29/7)²]-75(1/2)(7/2)-225=-16425/196<0`.

All square-root comparisons are included in exact_checks.ps1; none of the seed certificate's decimal enclosures is used in this proof.

Write f=Re(e^{-i chi}U0), h=Im(e^{-i chi}U0). Since Im zeta=1/10,

`h=(1/10)phi3 P3`, `f=phi0+u phi3 P3`.

Therefore U0=0 inside the shell if and only if r=c and P3(mu)=0. The zeros are exactly the three disjoint circles

`r=c`, `mu=0, +sqrt(3/5), -sqrt(3/5)`.

They stay off the axis and both walls. At each, the Jacobian of (f,h) in the ordered coordinates (r,mu) is

`det D_(r,mu)(f,h)=phi0'(c)*(1/10)*phi3(c)*P3'(mu)`.

Here `P3'(0)=-3/2`, and `P3'(±sqrt(3/5))=3`. Thus the signs are + at the equatorial circle and - at the other two circles. A positively oriented small transverse circle in these stated coordinates maps under U0 to a loop of winding +1 or -1, respectively. To prove this directly, write U0 near the zero as its invertible real linear map plus O(distance²); on a sufficiently small transverse circle the remainder is smaller than the linear image's distance from zero. The straight homotopy preserves winding, and the real linear map has degree equal to its determinant sign. Multiplication by e^{i chi} has positive real determinant and does not change it.

These meridian sign conventions must not be confused with the opposite orientation obtained from theta instead of mu=cos(theta).

## Persistence, and the actual possible escape events

For a C1-small perturbation of this complete field, each regular zero circle persists in a small tubular neighborhood. A direct proof uses a normal disk at each point of the compact circle: the two-component normal Jacobian is uniformly invertible; the implicit function theorem gives one nearby zero in each normal disk, with consistent overlap, hence a closed deformed curve. Away from these tubes and the boundary collars the original field has a positive minimum modulus, so there are no additional zeros there for a sufficiently small perturbation.

At each original zero wall, the outward material normal derivatives are

`e^{-i chi}q_A=gamma(1+zeta P3)`,

`e^{-i chi}q_B=alpha+beta zeta P3`,

with gamma=-a^-2, alpha=-(ab)^-1 and beta=-(b²E3)^-1 real nonzero. Their nonvanishing follows by taking imaginary parts: a zero would force P3=0, then the nonzero constant term would vanish. These are actual whole-wall normals. Smooth Taylor expansion in a normal collar gives `U=distance*q+O(distance²)`. Thus nonvanishing q, a uniform lower bound for |q|, and uniform collar regularity exclude additional zeros in a sufficiently small open fluid collar.

Consequently along any smooth family of exact states with controlled compact geometry, regular interior nodal set and nonzero whole-wall normals, the three nodal curves cannot simply disappear. On a compact time subinterval with uniform margins the same disk construction transports their components. Changes can occur through failure of interior rank two, approach to a wall where the nonzero-normal collar bound fails, or loss of the geometry/compactness assumptions. No claim that those events are forbidden by the original wall equations has been established.

This is a physical-field invariant with a precise boundary, not a proof that original-plane fields have no such curves. Source singularities are not moved into the shell in the argument.

## Independent real Cauchy datasets and a genuine restricted exclusion

For an actual exact affine state at t>0, q_t=t p+(1-t)q0, the real and imaginary components of U are linearly independent on every nonempty fluid open set. Otherwise some real phase makes U real there. Analytic unique continuation extends the relation throughout the connected exterior. Along x=r e3 at infinity, the finite regular q0 and outgoing scattered field are O(1/r), whereas the imaginary part of the phase-normalized t exp(ir) has infinitely many values of modulus t. This is impossible.

Thus in any exact shell both real components belong to the full real Dirichlet eigenspace at eigenvalue 1 and are independent. At the seed the same follows directly from phi0 and phi3P3. No simple-eigenvalue assumption is permissible. Both actual normal datasets must be retained; spectral multiplicity by itself proves no continuation or uniqueness.

There is a restricted phase-based exclusion. Suppose a bounded simply connected smooth shell carries a nonzero complex Helmholtz field U with zero value on both whole boundary components, U has no interior zero, and both boundary normal factors are nonzero. Then U has constant complex phase. Indeed U/|U| lifts to a single-valued real phase theta in the simply connected open shell. The nonzero-normal collar expansion extends its derivatives smoothly and boundedly to each boundary, up to a fixed additive multiple of 2pi in a connected collar. With U=R exp(i theta), the imaginary part of Helmholtz gives

`div(R² grad theta)=0`.

Integrate this against theta on the shell. The boundary term vanishes since R=0 there and theta and its derivatives are bounded. Therefore `int R² |grad theta|²=0`, so theta is constant. This contradicts the independent-component property for a positive plane-wave amplitude.

This excludes only the explicitly assumed zero-free-shell/nonzero-normal subclass. The actual starting seed violates its zero-free hypothesis at exactly the three circles just computed. Hence simple connectivity of the materials or shell cannot bootstrap this argument into a global uniqueness theorem. The fluid shell with the nodal circles removed is not the same space as the full simply connected shell, and its phase periods are nonzero.

## Dependencies, scope and reproduction

The exact seed formulas, recurrence derivations and original projection definitions were read in the complete C095 infinite_inverse.tex and analytic_foundations.tex, together with central.tex. The nodal proof uses only the displayed seed formulas and elementary local calculus; no N/R/J/K inverse or certificate verdict is a premise. The phase argument explicitly states the extra regularity/nonvanishing assumptions. No C033 or C069 theorem is used, and no old shared-wall argument is repeated.

Reproduce (V1) by the two cubic radial polynomials, verify the rational bound with exact_checks.ps1, and compute the displayed two-by-two Jacobian. For physical k,d the circles and all distances are rotated by O and scaled by 1/k; k and the unit-plane coefficient are not changed.

First open arrow for this uniqueness competitor: exclude the required interior nodal structures or their allowable transitions for an actual original-plane exact pair. No such exclusion is proved here. No original-plane terminal claim or independent acceptance follows.
