# Independent controller check of the two-window scaling

2026-09-08. This is an exploratory supporting calculation for the phase
researcher, not a completed physical realization theorem and not a fresh
verifier result. No obstacle-pair counterexample is claimed.

On S_R, the interior Laplace DtN eigenvalue is l/R and the exterior decaying
radial derivative is -(l+1)/R, using the same outward radial normal.
Thus B_0=2 Lambda_int,0+1/R. Its quadratic form is

 q_0(h)= (1/(2pi)) double_integral_(S_R x S_R)
             |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
          +(1/R) integral_(S_R)|h|^2.

The constant is consistent with the l=1 coordinate function: at the north
pole, integral (h(x)-h(y))/|x-y|^3 dS_y=2pi h(x)/R, so the interior DtN
form itself has coefficient 1/(4pi) in the double integral.

Let h be supported in two radius-epsilon windows with centers separated by
a fixed positive distance. For each x in one window, a surface annulus at
distance between comparable constants 2epsilon and 3epsilon lies outside
both windows (constants can be adjusted for a curved/geodesic definition).
Its area is comparable to epsilon^2 and the kernel is comparable to
epsilon^-3. The interaction with this zero region gives

 q_0(h) >= c epsilon^-1 ||h||_L2^2.

Suppose, still as an explicitly required premise, B_k-B_0 is L2-bounded
with norm M at a fixed nonresonant R. For epsilon sufficiently small,
Re <B_k h,h> >= (1-C M epsilon)q_0(h) >= q_0(h)/2.
If B_k h=g on the windows and g is bounded, their area is O(epsilon^2),
so

 |<g,h>| <= C epsilon ||h||_2
           <= C epsilon^(3/2) q_0(h)^(1/2).

Consequently q_0(h)=O(epsilon^3), ||h||_2^2=O(epsilon^4), and
||h||_1=O(epsilon^3). The rescaled functions
psi_i(y)=h(exp_(q_i)(epsilon y))/epsilon have bounded disk H~^(1/2) energy.
Rescaled testing divides the weak equation by epsilon^3. The bounded
B_k-B_0 contribution is O(epsilon), and interaction of the two disjoint
windows is O(epsilon^3). The local limiting operator is 2|D| on the unit
disk with zero extension off the disk. If the chart convergence and density
steps are proved, uniqueness yields psi_i weakly converging to g(q_i)psi,
where 2|D|psi=1 in that variational space.

The constant kappa=integral psi is strictly positive: test that real
coercive equation with psi to get kappa=q_flat(psi)>0, since psi cannot
be zero. A maximum principle is not necessary for this mass conclusion.

For a smooth interior Poisson kernel P_k(x,y) on a fixed compact x-set,
Taylor expansion in y and ||h||_1=O(epsilon^3) give

 epsilon^-3 integral P_k(x,y)h(y)dS_y
   -> kappa sum_i g(q_i)P_k(x,q_i)

in C^1 in x, once the weak rescaled mass convergence is established. The
kernel replacement error is O(epsilon)||h||_1/epsilon^3=O(epsilon).

The exact spectral difference that still needs a proved uniform large-l
estimate is

 beta_l(k)=k j_l'(kR)/j_l(kR)-k h_l^(1)'(kR)/h_l^(1)(kR),
 beta_l(0)=(2l+1)/R.

At any fixed R outside the interior Dirichlet spectrum the anticipated
difference is O(1/l), hence bounded. This document alone does not prove
that remainder, the aperture variational convergence, the resonance
projection, or smooth-obstacle thickening/Mosco convergence. Those steps
must appear in the full candidate. The intended order of choices is:
first a fixed nonresonant radius near the l=1 pole, then a sufficiently
small nonzero aperture, then a sufficiently small positive smooth thickness.
Interchanging these limits without uniform bounds would be unjustified.
