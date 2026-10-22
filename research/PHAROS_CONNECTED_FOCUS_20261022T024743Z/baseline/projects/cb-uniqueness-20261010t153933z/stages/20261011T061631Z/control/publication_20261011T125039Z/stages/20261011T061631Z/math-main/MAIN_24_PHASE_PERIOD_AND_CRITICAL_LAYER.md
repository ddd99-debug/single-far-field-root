# Phase exactness and a simple-divisor imaginary-energy probe

Main, same stage, UNVERIFIED exposed synthesis. No new fact or physical
example. Native fact_search/gm_search for global phase/winding/current
found the existing ccec/0432 controls and N12 gauge, not an accepted
version of this probe. The following uses the actual original fields;
neither additional hypotheses below nor a generic polynomial is asserted
to be a physical matching pair.

## 1. A genuine fixed-pair necessary condition, with its unpaid topology

Let U be the actual common total field on the bounded original N shell,
U=0 on BOTH walls, and J=Im(bar U grad U), S=|U|^2. Then div J=0.
In inward Fermi coordinates at either complete smooth wall,
U=n a-(H_in/2)n²a+O(n³) uniformly, even where a vanishes. It follows
that J.normal_in=O(n³), uniformly on the compact walls. This sharper
bound retains the real curvature coefficient; |U||grad U| alone would
give only a weaker estimate.

Suppose, as an ADDITIONAL condition to be tested, that a smooth real
theta on the entire open shell satisfies J=S grad theta. It need not
be bounded near the walls. Take a boundary-distance cutoff chi_sigma
equal to1 away from both width2sigma collars and0 in widthsigma collars.
Testing div J=0 with chi_sigma arctan(theta) gives

 integral chi_sigma S|grad theta|²/(1+theta²)
          =-integral arctan(theta) J.grad chi_sigma.       (1)

The right side is O(sigma³): arctan is bounded, the normal J is
O(sigma³), grad chi is O(1/sigma), and collar volume is O(sigma).
Fatou's lemma gives S|grad theta|²=0 throughout the interior. Hence
J=0, and on any nonempty U!=0 patch U has constant complex phase.
Analytic continuation of the corresponding real phase projection in
the connected actual G_- makes that phase constant everywhere. This
contradicts U=exp(ik d.x)+O(1/|x|) at infinity: along x=t_j d with
k t_j-theta0=pi/2 modulo2pi the imaginary part cannot tend to zero.

Thus an actual matching shell cannot admit such a globally exact
smooth phase potential. This is an elementary CURRENT necessity, not
automatic lifting or a general N exclusion.

For example, if U is nowhere zero in the open shell, the smooth closed
one-form Im(dU/U) has periods in2pi Z. If those periods are all zero,
path integration supplies the prohibited theta. Simple connectedness
of the SHELL would suffice for that exactness. General CB does not
supply it, and no SC-to-shell topology theorem is silently inserted.
If U=a V with a globally smooth real factor and V globally nonvanishing,
then the same conclusion follows when Im(dV/V) has zero periods. A
collection of local primitive divisors does NOT supply that global
factorization or phase exactness. This is the unpaid interface with
the original-pair topology, not an assertion that all nodal zeros are
regular rank-two curves.

## 2. Where the imaginary-wall improvement becomes singular

MAIN23 gives finite weighted imaginary-quotient energy at noncritical
wall patches. Inspect instead an ACTUAL simple regular divisor of r,
using inward normal n and an analytic wall coordinate t transverse
to the divisor. Write the inward derivative a_wall=e(s,t)t r0(s,t),
where e is real nonzero and r0 complex nonzero. From the actual PDE,

 U=n a_wall-(H_in/2)n² a_wall
    +(n³/6)[(H_in²-partial_n H_in-k²)a_wall
                                      -Delta_Gamma a_wall]+O(n4).

Consequently at t=0, after division by n e r0, the first imaginary
root displacement coefficient is

 a_crit(s)=-(1/3) grad_Gamma(arg r0).grad_Gamma t.         (2)

There are also real root shifts, curvature terms and higher analytic
units. If a_crit is nonzero on a compact interval, complex implicit
division should give the exact local form

 U=n b(s,t,n)[t-zeta(s,n)],
 b(s,0,0)=e(s,0)r0(s,0),
 Im zeta(s,n)=-a_crit(s)n²+O(n³),                       (3)

with the real center shift O(n²) retained. In particular this condition
pushes the simple transverse root off the real fluid slice for n>0.
Equation(3) is to be justified on the ACTUAL analytic outer chart;
it is not a freely chosen local Helmholtz polynomial.

For the actual response w=r0 c_h on the wall, let c0=c_h(s,0) be real.
The leading critical profile, after shifting the real center, is

 U~n e r0(t+i a_crit n²),  v_h~r0 c0,
 B=Im(v_h/U)~-(c0/e) a_crit n/(t²+a_crit² n4).          (4)

All lower-order v terms are still the actual full qP source, especially
the unknown normal trace. The scaling t=n²xi makes the leading normal-
to-divisor derivative of B order n^-5. Formally, integrating the full
weighted tangential energy in t gives

 integral_t S g^{tt}|partial_t B|² J dt
   ~ [pi J(s,0) g^{tt}(s,0)|r0(s,0)|²/(2|a_crit(s)|)]
                                                   c0(s)²/n². (5)

Indeed the required elementary integral is
integral_R xi²/(xi²+a²)^3 dxi=pi/(8|a|³); substituting xi=|a|tan u
checks it directly. Normal and s derivatives are lower in this scaling.
The natural full smooth regularizer has transverse scales n~tau^(1/3),
t~tau^(2/3), suggesting an energy of order tau^(-1/3) when c0!=0.
That latter full two-variable limit and its constant are NOT proved here.

Crucially, the same critical profile already predicts a SIGNED
cancellation. Its leading actual current is
J_t~-|e r0|² a_crit n4. The term2B J.grad Re(v/U) has exactly the
same integrated n^-2 coefficient as(5):

 2a² integral_R (a²-xi²)/(xi²+a²)^3 dxi=pi/(2|a|).

Thus even if the full asymptotic is proved, the imaginary identity
alone may repeat the real moment on both sides. The harmless-looking
curvature and unit terms cannot be removed from a proof merely because
this leading calculation closes. Actual translations have c0=0, but
they still test all remaining normal-source contributions.

## 3. Concrete next test and limits

Derive (3)--(5), or correct them, from the actual field and COMPLETE
qP source with uniform errors on the stated compact simple-divisor
patch. Then insert the same scalings in the entire imaginary signed
identity, including regularizer residual/current/metric and both original
walls. Determine whether an actual-source estimate adds information,
or identify the exact surviving functional instead of assuming its
smallness. Do not assert a_crit!=0 at every divisor or delete the
a_crit=0, higher-multiplicity, singular or interior-zero sectors.

The fixed-pair phase-period necessity in section1 is independent of
this local critical hypothesis. Neither criterion alone excludes the
original pair. No new generic spectral lemma, physical counterpair,
equal-data path, arithmetic seed or fact submission is requested.
