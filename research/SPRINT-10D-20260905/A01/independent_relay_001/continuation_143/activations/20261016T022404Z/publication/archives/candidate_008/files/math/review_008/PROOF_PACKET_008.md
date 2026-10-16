# Complete proof of packet008

COORDINATOR_AUTHOR_RESEARCH; all constants below are exact finite rationals, not floating-point certificates. No earlier packet theorem or review verdict is a premise.

## 1. Geometry and real/imaginary equations
The real Hessian of P is diag(12x_i^2+2), hence positive definite. K is a bounded strictly convex open set containing zero. On its boundary grad P is nonzero, since each component is 2x_i(1+2x_i^2), and simultaneous vanishing on real space forces x=0 where P=-1. Thus K and D=lambda K have smooth connected boundaries, connected materials and connected exteriors. Since 0<lambda<1 and the summands x_i^2+x_i^4 are positive, closure D is strictly contained in K. They are distinct admissible CB obstacles; no scattering equality is assumed.

Write y=x+i eta with x,eta real, t=|eta|. The exact real and imaginary parts of P(y)=0 are
 P(x)=sum_i(6x_i^2+1)eta_i^2-sum_i eta_i^4,                 (1)
 grad P(x).eta=4 sum_i x_i eta_i^3.                         (2)
For 0<=t<=r0 these imply
 t^2-t^4 <= P(x) <= (6|x|^2+1)t^2.                         (3)
Put rho^2=(sqrt5-1)/2. Since sum x_i^4<=|x|^4, P(x)>=0 implies
 |x|^4+|x|^2-1>=0, hence |x|>=rho.                         (4)
Also sum x_i^4>=|x|^4/3. If u=|x|^2>=1, (3) would imply
 u^2/3+(1-6r0^2)u-(1+r0^2)<=0.
The left side is strictly positive at u=1 and strictly increasing for u>=1, a contradiction. Consequently |x|<1 whenever t<=r0.

## 2. The entire imaginary-radius slice is incident
Take any y in Q with t=r0. Set g=grad P(x), nu=g/|g|, eta_hat=eta/r0.
Each component of g is 2x_i+4x_i^3, so |g|>=2|x|>=2rho.
Equation(2) and Cauchy--Schwarz give
 |g.eta|<=4|x| r0^3, hence |nu.eta_hat|<=2r0^2.            (5)
The projection of nu to eta perpendicular is nonzero. Let e be its unit normalization. Then
 g.e=|g| sqrt(1-(nu.eta_hat)^2)
     >=2rho sqrt(1-4r0^4)>3/2.                            (6)
For the final elementary inequality, rho>77/100 (since sqrt5>11/5) and sqrt(1-4r0^4)>99/100, whose product with 2 exceeds3/2.

The two real points v_minus=x-r0 e and v_plus=x+r0 e lie on
 C_y={v in R3:(v-x).eta=0, |v-x|=r0},                      (7)
a nonempty connected real circle. Equation(3) gives P(x)<=7r0^2.
On the line segment from x to v_minus, |v|<101/100, so
 ||Hess P(v)||<=12(101/100)^2+2<15.
Taylor's formula with integral remainder, (6), and (3) yield
 P(v_minus)<7r0^2-(3/2)r0+(15/2)r0^2
            =(29/2)r0^2-(3/2)r0=-0.01355<-0.0135.        (8)
We must place it in D, not merely in K. The displacement from v_minus to v_minus/lambda is less than1.02r0^2, and that whole segment lies in |v|<1.011, because
 |v_minus|<1.01 and 1.01/0.9999<1.011.
On that segment |grad P(v)|<=2|v|+4|v|^3<7. Therefore
 P(v_minus/lambda)<-0.0135+8r0^2=-0.0127<0.                (9)
Thus v_minus lies in D. Convexity of P and (6) give
 P(v_plus)>=P(x)+r0 g.e>0.                                (10)
Hence v_plus is outside closure K and outside closure D. The connected circle(7), containing both an interior and an exterior point of D, meets Gamma_D by continuity. For a point v of that intersection,
 q_v(y)=|x-v|^2-r0^2+2i(x-v).eta=0.
We have proved the full slice inclusion
             {y in Q:|Im y|=r0} subset Sigma_D.            (11)
It includes every real part and imaginary direction on that slice; no finite sampling or preferred escape curve was used.

For a continuous path in Q minus Sigma_D starting at a real point, the continuous function |Im y| starts at zero. Inclusion(11) and the intermediate value theorem prevent it from reaching r0. This proves(A).

## 3. Interior sources cannot be crossed secretly
For any complex y=x+i eta define the real incidence set
 C_y={v in R3:q_v(y)=0}.
When eta is nonzero it is the circle centered at x, of radius |eta|, in the plane perpendicular to eta; when eta=0 it is the singleton{x}. In particular it is always nonempty, compact and connected.

Along any continuous target path the sets C_y vary continuously in the Hausdorff metric. Away from eta=0 this follows by continuously rotating the perpendicular plane locally. As eta tends to zero every point of C_y is within |eta| of x, so the same continuity holds at zero independently of the direction of eta.

If the path avoids Sigma_D, then C_y is disjoint from Gamma_D at every parameter. Because C_y is connected, it lies either wholly in D or wholly in R3 minus closure D. This alternative is locally constant along the parameter: a compact C_y disjoint from the closed Gamma_D has a positive distance from it, and Hausdorff-continuous small perturbations cannot change the alternative. Equivalently the signed distance to Gamma_D has a strictly uniform sign on C_y and retains that sign under sufficiently small parameter changes. At the initial real point b in Gamma_K, C_b={b} is outside closure D. Connectedness of the parameter interval therefore shows
                C_y subset R3 minus closure D
throughout the path. It follows directly that q_v(y) never vanishes for ANY v in closure D. This proves(B). The argument does not infer interior nonincidence just from wall nonincidence at an isolated target point; it uses the actual connected path from the physical real start.

## 4. All source winding numbers are zero
Let the path be a closed loop gamma with the stated properties. For fixed v in closure D, q_v composed with gamma is a continuous loop in C minus{0} by(B), so its winding number is defined (using topological degree; for a piecewise C1 loop this is the usual integral dq/(2pi i q)).
For v=0, (A), (3), and (4) give on the whole loop
 Re q_0(y)=|x|^2-|eta|^2>=rho^2-r0^2>0.                   (12)
A loop entirely in the open right half-plane has winding zero.

Since closure D is convex and contains zero, s v belongs to closure D for 0<=s<=1. By(B), the family q_{s v}(gamma(t)) is a continuous nonvanishing homotopy of closed loops. Winding is invariant under this homotopy, so wind(q_v composed with gamma)=wind(q_0 composed with gamma)=0. This holds for every v in closure D and in particular for every source on Gamma_D, proving the theorem.

## 5. Exact consequence and limits
A square root analytically followed around a nonvanishing scalar loop changes sign precisely when its winding is odd. Thus the claimed fixed-original-real-source odd loop in Q cannot exist for this explicit admissible nested geometry, whatever curve, return connector or detours are chosen. The conclusion is stronger than failure of the specific Y-legs; it does not assert that the component is simply connected or that all possible analytic continuations fail.

The argument is purely about the original real source wall and the same exact quartic. It supplies no equal-data realization for D=lambda K. Moving source cycles, crossing incidence with a paid full actual germ, anti-invariant periods, and physical far-branch identification are outside this statement. The physical uniqueness target remains open; no geometry or incident field in that target has been replaced. This method obstruction says that a universal proof relying solely on an original-source-avoiding odd loop in Q needs an additional mechanism. All actual Cauchy traces would still be required for any moved-cycle or physical application.

