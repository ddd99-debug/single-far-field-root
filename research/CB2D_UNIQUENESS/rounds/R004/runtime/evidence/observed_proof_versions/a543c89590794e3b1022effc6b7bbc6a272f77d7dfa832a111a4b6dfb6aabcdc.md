# R004 B: mixed Cauchy decomposition and the unpaid continuation step

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is a source-preserving method
screen plus an abstract scalar-kernel falsification, not a physical
counterexample and not a new illumination or density optimization.

## 1. Actual source identity on one mixed collar

Use the exact notation and source kernels of MIXED_ACTION_FULL_SOURCE_001.
Now z varies on the genuine exterior collar and w=phi(z) stays in a
compact subset of G*. The actual integer sheet is fixed on this collar.

Put t_a=(z-a)(w-conjugate(a)), and let L_a(z,w) denote the full actual
source logarithm. Define the entire function
  B(t)=(J(t)-1)/t, B(0)=J'(0)=-k^2/4.
For the actual q set
  C_q(z)=integral_Gamma q(a)/(z-a) ds_a,
  R_q(z,w)=integral_Gamma (w-conjugate(a))
       [-E'(t_a)+J'(t_a)L_a/(4pi)+B(t_a)/(4pi)]q(a)ds_a,
  T_q(z,w)=integral_Gamma
       {(z-a)[-E'(t_a)+J'(t_a)L_a/(4pi)]
                    +J(t_a)/(4pi(w-conjugate(a)))}q(a)ds_a.
Differentiating the original complete source formula gives exactly
  U_z=lambda p+C_q/(4pi)+R_q,
  U_w=mu p+T_q.                                              (1)

There is no missing derivative of a source-chart normalization:
partial_z L_a=1/(z-a) and partial_w L_a=1/(w-conjugate(a))
on every actual fixed local branch. The identity
J(t_a)/(z-a)=1/(z-a)+(w-conjugate(a))B(t_a)
isolates precisely the displayed Cauchy term.

The companion phase uses the same L_a, E^c in place of E and
conjugate(q) in place of q:
  U#_z=-lambda p^(-1)+C_barq/(4pi)+R_barq^c,
  U#_w=-mu p^(-1)+T_barq^c.                                  (2)

Since the same actual graph is a common zero graph, its tangential
derivatives give
  C_q(z)=-4pi{(lambda+mu phi'(z))p(z,phi(z))
                       +R_q(z,phi(z))+phi'(z)T_q(z,phi(z))},   (3)
  C_barq(z)=-4pi{-(lambda+mu phi'(z))p(z,phi(z))^(-1)
                +R_barq^c(z,phi(z))+phi'(z)T_barq^c(z,phi(z))}.(4)

These are exact full original-source identities. They preserve the
unit plane coefficient, both phases and the actual sheet. Their
right sides contain phi and the complete logarithmic remainders.
They do not assert q is a freely chosen unknown.

## 2. What the calculation does and does not pay

Equations (3)-(4) exhibit the same universal Cauchy singularity for q
and conjugate(q); at mixed points the w-derivative carries no
w-source Cauchy singularity because w stays in G*.
This identifies a legitimate candidate boundary-system input.

It does not show that the right sides extend holomorphically through
Gamma. The graph phi is only proved holomorphic on the exterior and
smooth up to Gamma. Moreover R contains an actual logarithmic term;
T contains a logarithmic term with a vanishing factor (z-a), which
improves ordinary regularity but does not give analytic continuation.

Thus the first unpaid line in the attempted regularity route is:
  "The full right sides of (3)-(4) are holomorphic in a two-sided
   neighborhood of the original source arc."
That line is not supplied by the mixed collar theorem, the source
jump formulas, or the retrieved reflection theorems. Even if a
separate theorem made one arc analytic, continuation through all
source points and a global same-S exclusion would still be needed.

The elementary algebra in (1)-(4) is a method screen, not principal
terminal progress and not a substitute for the old mixed trace
system.

## 3. Exact abstract test of a disappearing-log inference

The following scalar construction concerns only a generic local
kernel lemma. Its rho is not the physical density q, and no obstacle
or scattering experiment is constructed.

Take a real C-infinity compactly supported function rho on (-1,1)
which equals 0 for s<=0 near 0 and equals exp(-1/s^2) for 0<s<epsilon.
It is flat but not real analytic at 0. On the upper half-plane set
  Q(z)=integral_{-1}^{1}(z-s)log(z-s)rho(s)ds,
with the logarithm of argument in (0,pi). On any upper-half-plane
compact set ordinary differentiation gives
  Q''(z)=C(z):=integral_{-1}^{1}rho(s)/(z-s)ds.                  (5)

Claim: Q has no holomorphic continuation across any neighborhood
of z=0, despite its factor (z-s) and smooth one-sided traces.

The smooth traces are paid directly: compact support permits repeated
integration by parts, giving C^(m)(z)=integral rho^(m)(s)/(z-s)ds.
For each m, subtracting rho^(m)(t) near a boundary point t leaves
a continuous principal-value trace; the constant part is explicit.
Thus every derivative has the smooth one-sided trace obtained from
the corresponding Cauchy transform. Integrating twice gives the
same regularity for Q, without any analytic extension.

Proof. If Q continued, then C would continue. Let C_plus denote that
continuation from above. Since rho is real, the actual lower
half-plane Cauchy transform satisfies
  C_lower(z)=conjugate(C_upper(conjugate(z))).
Hence continuation of C_upper across 0 would also give continuation
of C_lower across 0. The difference between these two continuations
has a holomorphic restriction to a real interval about 0. Its trace is
  C_lower(t)-C_upper(t)=2pi i rho(t).                           (6)

For completeness (6) follows directly by decomposing rho(s) as
rho(t)+(rho(s)-rho(t)) near t. The latter numerator removes the
singularity and has equal upper/lower limiting principal values.
The constant part has upper limit PV integral - i pi rho(t)
and lower limit PV integral + i pi rho(t), obtained by integrating
1/(t+i epsilon-s) explicitly. Therefore rho would be real analytic
near 0. It vanishes on a left interval, so the real analytic identity
theorem would make it zero on a full neighborhood, contradicting
rho(t)=exp(-1/t^2)>0 for small positive t. This proves the claim.

The test refutes only the universal inference that a vanishing
factor times a logarithm produces two-sided holomorphy. It does not
prove that the original actual q has such a nonanalyticity, nor
refute any original uniqueness claim.

## 4. Search and proof-migration boundary

The native query in runtime/search_001_request.json returned:
- a harmonic free-boundary proposition requiring positive harmonic
  functions and an analytic boundary ratio;
- continuation statements with analytic, straight or special geometry;
- an edge-of-the-wedge statement requiring already matching
  holomorphic functions on both sides.

None supplies the missing two-sided holomorphy in (3)-(4). Web
reflection searches likewise require a non-singular analytic source
curve or a straight/spherical geometry. No retrieved statement is
imported into this proof; exact returns are retained.

## 5. Reproduction and lane boundary

Check (1) by differentiating the original E-Jlog/(4pi) source kernel,
then substitute w=phi(z) before writing its tangential derivative.
Repeat with E^c and conjugate(q), preserving both exponentials.
For the abstract obstruction, differentiate twice in the open upper
half-plane and establish (6) by the constant-density split.

First open arrow for this lane: the full actual source conditions
exclude positive angular-mu mass of same-S mixed arrivals.
The preceding decomposition does not pay it.

Terminal verdict: CHECKPOINT.
