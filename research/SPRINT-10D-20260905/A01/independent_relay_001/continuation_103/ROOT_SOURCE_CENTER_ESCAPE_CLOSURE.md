# Full-source countertest: close the real source-center escape in the mirror route

2026-10-03. AUTHOR_RESEARCH / candidate for native reconstruction. No independent
acceptance or original CB/SC resolution is claimed. This is an actual complete
source-family calculation; no floating scattering or parameter scan is used.

## Proposed exact scoped theorem

Use the fixed seed a,b=a+2*pi of C095 and k=1,d=e3. Fix compact intervals
0<u_min<=u<=u_max and 0<v_min<=v<=v_max, with finite upper bounds (the old
u interval and any bounded positive v interval containing 1/10 are examples).
Let chi be any real phase modulo 2*pi and z ANY real source center. Put

 H_z(x)=exp(i chi-iz)[-i H0(a)j0(|x+ze3|)
          -i(u+iv)H3(a)j3(|x+ze3|)P3((x3+z)/|x+ze3|)],
 g=(1-t)H_z+t exp(ix3), 0<t<=1.

The apparent origin singularities of the j modes are removed by their regular
solid-mode power series. Thus H_z is entire. For each smooth axisymmetric
material A with connected exterior define the ACTUAL total field

 U=g+P_A[-g|boundary A],

with the complete outgoing Dirichlet solver. There should exist delta>0
depending on the prescribed parameter bounds and seed, such that no complete
second zero wall occurs when A,B are smooth equatorially reflection-invariant
radial graphs over the seed balls and

 ||rho_A||C2+||rho_B||C2 < delta.

The small graphs are embedded nested balls, positively separated, with
connected exteriors. No bound on z and no finite angular cutoff is assumed.
This excludes ONLY this mirror-preserving near-seed source route, not arbitrary
axisymmetric walls, not a general topology class, and not all original pairs.
All intermediate t<1 illumination is auxiliary. At t=1 it is exactly the
original coefficient-one plane. Original fixed k,d are restored by x=Oy/k.

## Full ingredients and source-center closure

1. The seed shell's COMPLETE axisymmetric frequency-one eigenspace consists
of phi0 and phi3 P3, one even and one odd. ROOT_SEED_SPECTRAL_ENUMERATION.md
and its exact Fraction computation give degrees 1,2,4,5,6 nonresonant and
all l>=7 excluded by l(l+1)/b^2>1. The full nonaxisymmetric space is eight
dimensional; only the stated axisymmetric class is used here.

2. The actual outgoing solver for A is continuous in a small C2 graph family
near the seed, uniformly for bounded incident traces and derivatives on the
fixed central neighborhood. One can pull a combined-field Dirichlet operator
back to the seed sphere: its invertible seed operator and operator-norm small
perturbation give a uniform inverse. Interior elliptic estimates then give
continuity of its complete response at the positively separated moving B.
Only these real forward estimates are needed, not an old projected inverse,
finite normal modal solve, or a complex parameter iteration. A full carrying
proof must supply this familiar forward interface in its stated norms.

3. Assume a contradicting sequence of complete zero pairs with graph size
delta_n->0. Write zeta_n=u_n+i v_n, epsilon_n=1-t_n. First exclude |z_n|->infinity.

Set R=|z|, sigma=sign(z). Directly from the exact fixed-order spherical Bessel
formulas (not from a truncated scattering field), uniformly in C^m on each
fixed central compact for every fixed m,

 H_z(x) = sigma exp(i chi)/R [A_+ p_+(x)
                        + A_- exp(-2iz) p_-(x)] + O(R^-2),
 A_+=-(H0(a)+i zeta H3(a))/2,
 A_-=(H0(a)-i zeta H3(a))/2,
 p_+=exp(ix3), p_-=exp(-ix3).

For z>0 this follows from r=R+x3+O(R^-1), P3((x3+z)/r)=1+O(R^-2),
j0(r)=sin(r)/r and j3(r)=cos(r)/r+O(r^-2). For z<0, r=R-x3+O(R^-1),
P3=-1+O(R^-2) gives the same formula with sigma=-1. Derivatives are controlled
by the finite exact sine/cosine-over-power formulas; all remaining terms have
uniform O(R^-2) bounds because the spatial compact and zeta interval are fixed.
This uses the actual entire H_z, including every translated angular order.

The backward coefficient has a uniform nonzero lower bound. Indeed write
C=15-6a^2>0 and D=a^3-15a. The exact outgoing formulas give

 H0(a)=-i exp(ia)/a,
 H3(a)=(D-i C)exp(ia)/a^4.

The only zero of A_- as a function of zeta is

 zeta_*=-i H0(a)/H3(a)=-i a^3/(C+iD),
 Im zeta_*=-a^3 C/(C^2+D^2)<0.

Hence |A_-|=(|H3(a)|/2)|zeta-zeta_*| >= (|H3(a)|/2) v_min >0
on the actual authorized positive-v family. This is a source identity, not a
freely chosen backward load. A_+ is bounded by compactness.

Define the POSITIVE normalization L_n=max(t_n,epsilon_n/R_n),
tau_n=t_n/L_n and eta_n=(epsilon_n/R_n)/L_n. Both lie in [0,1] with
max(tau_n,eta_n)=1. After subsequences, all bounded source coefficients,
exp(i chi_n), exp(-2iz_n), sigma_n, tau_n and eta_n converge. Thus

 g_n/L_n -> f=c_+ p_++c_- p_-

on the fixed central neighborhood in every fixed derivative norm. If eta_*>0,
the preceding bound ensures c_-!=0. If eta_*=0, then tau_*=1, c_+=1.
The limit is therefore NONZERO. No inference is made from the small unnormalized
local field; division by L_n has retained the leading actual illumination.

Linearity of the actual P_(A_n) and the complete forward interface in step2
give convergence of the normalized total fields and their entire B traces.
Their exact zeros imply M0 f=0 on the seed outer sphere. The degree-one and
degree-two coefficients of that FULL seed mismatch are respectively nonzero
constants times c_+-c_- and c_++c_-. Their radial determinants are phi1(b)
and phi2(b), both nonzero by the exact enumeration. Consequently c_+=c_-=0,
a contradiction. This argument uses two coefficients as necessary tests of
an exact whole-wall zero, not as an approximation of the wall equation.
It closes the previously unbounded real-z escape along pairs approaching
the seed; it does not yield a bound on arbitrary geometries or their path cost.

4. Thus the source centers in the contradicting sequence have a bounded
subsequence. Pass to t_n->t_*, z_n->z_*, u_n->u_*, v_n->v_* and chi_n->chi_*.
The full seed mismatch of the limiting entire incident vanishes. A regular
axisymmetric incident on the seed whose mismatch is zero can have only
degrees zero and three: its degree-l mismatch is its regular radial
coefficient times i phi_l(b)/H_l(a), nonzero in every other degree.

H_z has the smooth zonal Herglotz density

 d_z(mu)=exp(i chi-iz)exp(iz mu)
               [-iH0(a)+zeta H3(a)P3(mu)]/(4*pi).

The plane contributes t_* times an atom at e3; it is NOT an L2 element.
All but the degree-zero and degree-three moments vanish. Polynomial density
in C([-1,1]) then identifies the corresponding finite complex measure with
a polynomial density supported on those two degrees. Its atom must vanish,
so t_*=0. The remaining density exp(iz_* mu) times a nonzero cubic polynomial
must itself be a polynomial of degree at most three. If z_*!=0, applying
partial_mu^4 gives exp(iz_* mu)(partial_mu+iz_*)^4 P, which is nonzero because
partial_mu+iz_* is invertible on degree<=3 polynomials. Contradiction.
Thus z_*=0, with the entire angular response retained.

## Complete mirror phase contradiction

5. For sufficiently small reflection-symmetric axisymmetric C2 graphs,
each parity frequency-one eigenspace has dimension at most one. A direct
proof pulls the Dirichlet forms back to the seed by an equivariant radial
diffeomorphism. If two orthonormal eigenfunctions in one parity survived
as the graphs approached the seed, uniform H1 bounds and compact L2
convergence would give two independent seed eigenfunctions in that parity,
contradicting step1. No persistence of eigenvalue one on arbitrary graphs
is asserted; existence of U with both zero walls would itself supply it.

6. The two parity parts of a hypothetical full U belong to these real
eigenspaces complexified and hence have constant phases on the shell.
Unique continuation propagates each reality-after-rephasing property only
in the actual connected exterior of A, where both U(x) and U(Sx) are defined.
There is no continuation through either solid. For each fixed finite z,
H_z and the scattered field are O(1/r) at infinity, so t>0 implies

 U_even(x)=t cos(x3)+O(1/r),
 U_odd(x)=i t sin(x3)+O(1/r).

Along (R,0,0) and (R,0,pi/2), respectively, the limits are t and i t.
Both parity fields are nonzero; their constant phases force U_even to be
real and U_odd purely imaginary throughout the actual exterior. This uses
the inhomogeneous total-field plane input, not total-field outgoingness.

7. Step4 gives t_*=z_*=0. The complete forward limit on the shell is the
ACTUAL seed U0=exp(i chi_*)[phi0+(u_*+iv_*)phi3 P3]. Its even and odd parts
inherit the stated reality properties. Therefore sin(chi_*)=0 and
Re(exp(i chi_*)(u_*+iv_*))=0. The latter equals +u_* or -u_*, impossible
because u_*>=u_min>0. This proves the proposed neighborhood exclusion if
each carrying interface is fully reconstructed as above.

## Contribution and remaining gap

This test should remove the unnecessary small-z assumption from the nearby
mirror-route obstruction and cover a whole prescribed bounded positive-v
interval without extending the old fixed-v projected-inverse certificate.
It is more than parameter counting: the actual full source asymptotic,
nonzero backward coefficient, normalized complete forward response and two
necessary whole-wall coefficients supply the real-z compactness step.

It supplies no attained positive-t fold or new zero-control state tube beyond
the old section. Reflection-breaking selected states remain possible and
their full infinite-tail/core and cumulative geometry budgets are unclosed.
Source-family obstruction and full CB/SC uniqueness must remain separate.
No public novelty claim, independent review, fresh result or Lean result is
asserted by this author input. The native lead must reject or reconstruct it
before freezing any mature statement.
