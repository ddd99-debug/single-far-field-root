# M010: transferring the local actual-source Hardy bound to the original circle — the paid estimate and its exact limit

R005 AUTHOR_RESEARCH / quantitative globalization screen. This is main's calculation using A007, not a claim of global H2 or of the required source-action moment. It always uses the ORIGINAL disk cover and its normalized angular measure.

## 1. A descending harmonic majorant on a coordinate-bounded region

On the original disk write F=eta w, L=log Q, Q=1+R-2log rho, Re Q>1. Thus |Im L|<pi/2. The full source estimate, valid at interior points with |z|<B, can be kept with its explicit B dependence:

  |Re F| <= C sqrt(1+B) sqrt(1+|F|)+C(1+B)+Re L.      (1)

Here C depends only on the fixed original source and geometry, not B or the actual deck. This follows from T<=(B+A0)(|w|+A0), the original reciprocal plane equations, |lambda z|<=CB, and log(1+|R|)<=C+log|Q|. The logarithmic coordinate terms are absorbed into the square-root term. This is the A007 full-source estimate, with constants displayed for the present calculation.

Squaring (1), using |F|^2=2(Re F)^2-Re(F^2), and applying Young's inequality to C(1+B)|F| gives

  |F|^2 <= C1(1+B)^2+C2 Re(L^2)-2Re(F^2)=:h_B.       (2)

Increase C1 to absorb the bounded (Im L)^2. All constants are fixed independent of B>=B0. The right side is a single-valued harmonic function on the original S: L is its principal global logarithm and F its actual coordinate. It is nonnegative on {|z|<B}, by (2). Thus the local majorant itself DESCENDS; there is no need to identify a local cover's boundary probability with global mu to construct it. At the fixed base point,

  h_B(0)<=C3(1+B)^2+C4|L(0)|^2+2|F(0)|^2.            (3)

This recovers A007's local H2 estimate. It does not make h_B a positive majorant on the portion |z|>=B.

## 2. A legal comparison on the original disk

Let g(z) be the positive original exterior Green function, zero on Gamma, normalized with a logarithmic pole at infinity. Its already read bounded Dirichlet representation gives g(z)=log|z-a0|-b(z), with b bounded. Thus

  m_B:=min_(|z|=B)g(z)>=log(B-|a0|)-C>0               (4)

for sufficiently large B. g(z(zeta)) is positive harmonic on the entire actual disk.

Fix r<1 and consider the component containing zero of {|z(zeta)|<B, |zeta|<r}. For generic B,r its compact boundary is piecewise regular: the critical points of z on a fixed compact disk are discrete and finite, and the chosen levels can avoid their finitely many values. Approximation handles other levels; no source wall is crossed.

Let u_r be the Poisson extension in the disk of radius r of the indicator of {|w|>T} on that circle. Then 0<=u_r<=1. On the artificial boundary |z|=B the harmonic function g(z)/m_B is at least one. On the circle portion lying in |z|<B, (2) gives h_B/(|eta|^2 T^2)>=1 wherever |w|>T, and both terms are nonnegative elsewhere. Applying the harmonic maximum principle (or first continuous approximations of the indicator) on that component gives

  mean_(|zeta|=r) 1_{|w|>T}
     <= h_B(0)/(|eta|^2 T^2)+g(z(0))/m_B.             (5)

The two terms on the right are harmonic on this component; only their boundary domination is used. Points of the original circle outside the component are already accounted for by the artificial-boundary term through u_r. They are not silently dropped.

The actual angular limits exist almost everywhere. Apply Fatou with a threshold T'<T and then let T' increase to T. The same bound holds for the ORIGINAL angular probability:

  mu{|w_b|>T} <= C (1+B)^2/T^2+C'/log B.              (6)

The reflected bound holds for z. The proof actually gives this for all finite arrival types, not just Mixed. It has not changed mu to an exhaustion measure or assumed any joint product density.

## 3. What the transfer buys, and what it does not

Taking B=sqrt(T), for example, yields

  mu{|w_b|>T} <= C/T+C'/log T.                        (7)

This only recovers a logarithmic tail of the kind already implied by the positive coordinate Green function. It does NOT prove a half-coordinate moment: the contribution of 1/log T to the layer-cake integral for sqrt(|w_b|) diverges. Consequently (6)-(7) are a paid globalization screen, not a new source estimate sufficient for M or even the global action Fubini interface.

The remaining term is exactly the probability of leaving the coordinate-bounded region, bounded in this argument by g(z(0))/m_B. To improve it on arrivals for which the OTHER coordinate is large would require an additional actual joint excursion/source constraint. Multiplying two marginal bounds is not justified. Nor can the fact that an eventual z-source arrival has bounded z_b prevent its interior disk path from crossing every previously chosen artificial level before returning.

The explicit descending majorant removes one possible ambiguity about local cover functions, but it leaves the substantive global-measure debt intact. This is consistent with A007's warning. Even a stronger global log W estimate would still need a new sign or correlation in the full mixed action; C010 and A008 retain those separate terms.

## Reproduction and dependency scope

Read A/ACTUAL_SOURCE_COLLAR_HARDY_007.md in full; use both original phases and the actual log. Reproduce the pointwise harmonic majorant using (Im L)^2<pi^2/4, the bounded-Dirichlet Green representation from the fully read R003 frozen A_BOUNDARY_MEASURE_001, and the elementary Poisson/max-principle comparison on finite radius r. No stochastic stopping theorem, implicit boundary-measure equivalence, or new external result is imported. The limits are the original circle limits.

This is a complete failed sufficient-estimate attempt. It is not a proof that the source cannot supply a stronger estimate by another method. General M, N2, X2 and CB2D remain unresolved; exact C retains its independent frozen proof.

