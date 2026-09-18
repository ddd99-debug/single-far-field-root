# Exact original-plane complex-growth and source-support test (phase049)

Fix k>0 and d in S2. For a bounded smooth sound-soft obstacle D with connected exterior, let U_D(x)=exp(ik x dot d)+s_D(x), with U_D=0 on the whole boundary and s_D outgoing. Normalize the far field by s_D(r theta)=exp(ikr) A_D(theta,d)/r+O(r^-2). No extra incident direction or frequency is measured below.

**A. Actual ball field and characteristic complex continuation.** For every a>0, the original-admissible ball D=B_a(0) has

 A_D(z,d)=f_a(z dot d),
 f_a(w)=(i/k) sum_(l=0)^infinity (2l+1) j_l(ka)/h_l^(1)(ka) P_l(w).

Here z is on the complex unit quadric z dot z=1, and f_a is entire. This is the complete actual coefficient-one-plane scattering field, not a finite multipole surrogate. The actual signed surface source is retained, and its density is not identically zero on any open boundary patch. Every sufficiently high spherical degree of f_a is nonzero.

**B. Exact growth and failure of a proposed physical support indicator.** For any real e perpendicular to d with |e|=1, put z_t=t d+i sqrt(t^2-1)e, t>=1. Then

 lim_(t->infinity) log|f_a(t)|/sqrt(t)=sqrt(2) k a,
 lim_(t->infinity) log|f_a(t)|/(k t)=0.

The entire function f_a has order 1/2 and type sqrt(2)ka, where its order/type are defined using M(R)=max_(|w|<=R)|f_a(w)|. Consequently the proposed universal identity limsup log|A_D(z_t,d)|/(k t)=h_D(e) is false even for one actual original-plane ball: its support function is a, while the displayed limit is zero.

For B_a(c), the same incident plane has A_(B_a(c))(z,d)=exp(ik c dot(d-z)) f_a(z dot d). Therefore

 lim log|A_(B_a(c))(z_t,d)|/(k t)=c dot e,
 lim [log|A_(B_a(c))(z_t,d)|-k sqrt(t^2-1)c dot e]/sqrt(t)=sqrt(2)ka.

Thus the subleading scale distinguishes radii in this ball class; the leading support indicator misses the radius. No theorem about recovery of arbitrary obstacles or convex hulls from this subleading scale is claimed.

**C. Explicit all-mode bound and reproducible full-tail computation.** When k=a=1,c=0, for every t>=1,

 (1/12) cosh(sqrt(2(t-1))) <= -Re f_1(t) <= |f_1(t)|
 <= 2[cosh(sqrt(2t+1))+sqrt(2t+1)sinh(sqrt(2t+1))].

The complete certificate appended to the proof encloses the actual full complex values at t=2,8,32,128,512 by rational arithmetic, outward decimal rounding and an explicit bound on every omitted mode. The printed scaled logarithms are diagnostics only, not a proof of the limit. The source, output and all-mode inequalities are included in the proof.

**D. Downstream physical support test.** The actual scattered field of B_a(0) continues as an outgoing homogeneous field on R3 minus {0}. For every epsilon>0 its SAME far field can be represented by a smooth active volume source supported in 0<|x|<epsilon. It cannot be represented by a finite-order distribution supported just at 0. None of those active-source representations makes a smaller obstacle: the continued TOTAL original-plane field has a nonzero whole trace on every concentric sphere of radius b>0, b!=a. No conclusion is asserted about an arbitrary nonconcentric whole zero wall. The sources just described are auxiliary representations, not counterpairs or replacements of the actual normal source in A.

**Scope.** These statements test and refute a proposed global lower-bound step using an actual admissible obstacle and its original unit-plane field. They do not construct a second obstacle with the same data, prove full-class uniqueness, delete the normal source, characterize all possible growth functions, or import any enclosure theorem from a different dimension/boundary condition. The original terminal alternative remains unresolved.
