# Outgoing boundary and the exact spherical Green test

AUTHOR RESEARCH after req3; outside all submitted statements. This develops the next test in GAUGE rather than treating its elementary exponential factor as the actual Green function.

## The actual outer boundary condition

Use s=log r, z=sqrt(M)u and y=exp(s/2)z as in GAUGE. At the real outer circle r=1, the physical outward normal derivative equals J^(-1/2)partial_s because conformality makes the radial direction orthogonal to the curve. Let T_Phi be the ACTUAL exterior outgoing Helmholtz Dirichlet-to-Neumann map for the obstacle bounded by that outer wall, pulled back by theta. Restriction of the outgoing field from the inner obstacle to the exterior of the outer obstacle has exactly this DtN, by outgoing uniqueness; no equality in a buried component is used. For the homogeneous outgoing propagation problem the precise boundary operator for y is

y_s = B_Phi y,
B_Phi = (1/2+M_s/(2M)) + sqrt(M)sqrt(J) T_Phi M^(-1/2),   at s=0.     (B)

This follows by differentiating u=exp(-s/2)M^(-1/2)y. At a general fixed r the second term gains the factor r. All square roots are the physical positive branches, continued only on the fixed analytic margins. At the sphere B_0 P_l=[1/2+kb H_l'(kb)/H_l(kb)]P_l. Thus the noncoercive low modes and the outgoing complex phase remain in the actual boundary condition. Replacing B_Phi by -(N+1/2) is not justified at fixed nonzero k.

## Exact spherical outgoing Green operator

For clarity set k=1, a=bQ, s0=log Q. Define
phi_l(R)=j_l(R)y_l(a)-y_l(R)j_l(a),
A_l(s)=exp(s/2)phi_l(b exp(s)), C_l(s)=exp(s/2)H_l(b exp(s)).
Both solve y_ss-[(l+1/2)^2-b^2 exp(2s)]y=0. A_l(s0)=0 and C_l satisfies the exact outgoing boundary condition at s=0. The Wronskian convention is W(f,g)=f g'-f' g. Since W_R(j_l,y_l)=1/R^2,
W_R(phi_l,H_l)=H_l(a)/R^2,
W_s(A_l,C_l)=H_l(a)/b.
For positive real a, H_l(a)!=0: otherwise both real j_l,y_l vanish, contradicting their Wronskian. Consequently

G_l(s,s')= b A_l(min(s,s')) C_l(max(s,s'))/H_l(a)                 (O)

has derivative jump +1, inner zero trace, and the exact outer outgoing condition. It is the radial inverse kernel for every mode, including l0,l3. No shell Dirichlet eigenvalue inverse is being inserted.

On any fixed finite real s interval [s0,S], the complete spherical radial series give, uniformly there as l->infinity,
j_l(R)=R^l/(2l+1)!! [1+O(1/l)],
y_l(R)=-(2l-1)!! R^(-l-1)[1+O(1/l)].
These follow by bounding successive terms of the entire j series and the finite H polynomial on a compact positive radial interval; the same carrying series were used explicitly in P2. Substitution in (O), estimating the two products in phi separately rather than dividing by their cancelling difference, yields a constant C with

|G_l(s,s')| <= C/(l+1) exp(-(l+1/2)|s-s'|).                    (W)

For the finitely many modes below the asymptotic threshold, continuity on the compact square and nonzero H_l(a) enlarge C. The reflected product contains exp(-(l+1/2)(s+s'-2s0)), which is no larger than the displayed factor. This is an all-mode bound, not a numerical cutoff argument. It concerns the EXACT spherical outgoing operator; it is not yet the deformed one.

The growing weight exp((s-s0)l) on s in [s0,0] therefore satisfies
exp((s-s0)l)|G_l(s,s')|exp(-(s'-s0)l)<=C/(l+1).
The cancellation of one exponential can cost one radial-integral gain: it does not automatically give two derivatives at the critical weight. For the zeroth-order scalar potential produced by GAUGE this loss is favorable, because the perturbation contains no second angular derivative. It would not justify a general principal-coefficient perturbation in this norm.

## Actual downstream boundary of the argument

For the real actual conformal trial family, the interior perturbation relative to (O) is multiplication by V_Phi of GAUGE, small on a fixed angular ellipse wider than log(1/Q). Formula (B) supplies an additional boundary perturbation B_Phi-B_0. To obtain an exact-width propagation construction from (O), one must control this ACTUAL outgoing boundary operator after conjugation by exp(log(1/Q)N), in a specified order-one spherical Sobolev/Jacobi norm, and close the corresponding trace estimate. The existing L2 inverse does not supply it. The same-width flat harmonic theorem inspected in LIT2 supplies a technique but not that hypothesis.

This test is more precise than declaring that an unspecified bounded-shell inverse is missing: it retains the true radiation condition, gives its exact conjugation, and proves the favorable all-mode bound for the actual spherical outgoing Green kernel. It still does not prove the actual deformed DtN bound or solve the real-wall compatibility operator. No arbitrary-load counterexample or actual-source nonexistence follows.
