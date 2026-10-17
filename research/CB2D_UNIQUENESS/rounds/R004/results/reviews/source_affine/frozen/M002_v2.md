# R004/M002 v2 — No affine complex common-source component for the original plane source

Status: AUTHOR_RESEARCH. Main derivation of the nonphysical-line cases, joined to A/NO_REAL_LINE_002 (physical-line case), which main read and reconstructed in full. This is a genuine restriction on the actual source for arbitrary legal smooth Jordan D. It does NOT assert that all common components are affine, or exclude curved common components, mixed arrivals, N2, X2 or CB2D.

## Statement

For the original fixed k>0, coefficient-one p, legal nonempty connected Jordan material D, actual q and far field F, let
 H(z,w)=(2pi)^(-1) integral F(t) exp[(ik/2)(e^(-it)z+e^(it)w)]dt,
 H#(z,w)=conjugate(H(conjugate(w),conjugate(z))).
There is no affine complex line L in C^2 on which BOTH H and H# vanish identically. Consequently no one-dimensional common component {H=H#=0}, and hence none of {H=H#=K=0}, is an affine complex line. No assumption on K is needed.

The statement treats actual H from the original source; an abstract entire Helmholtz pair can have such a line. A supplies the actual-boundary argument that excludes the remaining physical line, while the other cases below use the actual smooth angular representation.

## Dependencies and elementary facts

The actual Herglotz representation and F!=0 were reconstructed in the fully read R002/M004: F=0 would force s=0 by outgoing uniqueness, contradicting p nonzero on Gamma. Herglotz injectivity for continuous angular densities follows directly by the pure z and pure w Taylor coefficients, which recover every signed Fourier coefficient. H solves H_zw=-(k^2/4)H. It is entire in independent z,w. Reflection # exchanges coordinates and conjugates coefficients.

Exterior Rellich uniqueness and analytic unique continuation are the same original scattering interfaces used in R002/M004. For the physical gluing step, complete actual Dirichlet trace and connected Jordan geometry are essential. No reflection solution to an additional obstacle problem is constructed.

## 1. Characteristic affine lines

Suppose L={w=b}. Since H# is zero there, H is zero on the reflected line {z=bar(b)} as well. Expand H in a bidisk about (bar(b),b):
 H=sum c_jl (z-bar(b))^j(w-b)^l.
Both axis traces vanish, so c_j0=c_0l=0. The equation implies
 (j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl.
Induction annihilates every coefficient, and entire continuation gives H=0, contrary to F!=0. The case z=constant is identical. No source-wall continuation is involved.

## 2. Complex reflection in a noncharacteristic line

Write L={w=a z+b}, a!=0. Define its affine complex Euclidean reflection
 sigma(z,w)=((w-b)/a, a z+b).
It is an involution, fixes L pointwise, and preserves 4 partial_z partial_w. If an entire Helmholtz f vanishes on L, then f+f composed with sigma has zero value and zero transverse normal derivative on L. To verify this without importing a reflection theorem, use centered linear coordinates u=w-a z-b and v=w+a z (with an irrelevant constant shift). Reflection sends u to -u and fixes v. The PDE is a nondegenerate constant multiple of f_vv-f_uu plus k^2 f=0. Zero u^0 and u^1 coefficients force every u Taylor coefficient to vanish recursively. Thus
 f composed with sigma=-f.                              (2.1)

Apply this to H and H#. Conjugating the second identity gives H composed with sigma#=-H, where
 sigma#(z,w)=(bar(a)w+bar(b),(z-bar(b))/bar(a)).
Therefore H is invariant under rho=sigma# composed with sigma:
 rho(z,w)=(|a|^2 z+bar(a)b+bar(b),
           |a|^(-2)w-(b+a bar(b))/|a|^2).               (2.2)

## 3. |a|!=1: hyperbolic affine scaling is impossible

Put lambda=|a|^2>0, lambda!=1. The affine map rho has a unique fixed point c. The relation sigma rho sigma=rho^(-1) implies sigma(c)=c: sigma(c) is another fixed point of rho^(-1). In centered coordinates Z=z-c_z, W=w-c_w, rho is (lambda Z,lambda^(-1)W).

Write the entire Taylor series H(c+(Z,W))=sum d_jl Z^j W^l. Invariance under rho gives
 (lambda^(j-l)-1)d_jl=0.
Because lambda is positive and not one, only j=l survive. Hence H is a function of ZW in a neighborhood of c and, by its entire series, throughout C^2. The centered reflection sigma sends (Z,W) to (W/a,aZ) and preserves ZW. Consequently H composed with sigma=H, contradicting its oddness (2.1), unless H=0. This excludes every such line.

This step does not assume a coordinate projection of the actual S is proper or that its common component is a graph globally: it only classifies the hypothetical affine line itself.

## 4. |a|=1 but the line is not physical: imaginary translation is impossible

Let A=bar(a)b+bar(b). For |a|=1, (2.2) becomes
 rho(z,w)=(z+A,w-bar(A)).
If A!=0, this is a nonzero purely imaginary translation in complexified physical coordinates:
 x -> x+i Im(A), y -> y-i Re(A).
Write the associated nonzero real vector v=(Im A,-Re A). Invariance of the actual angular representation gives
 integral [exp(-k theta_t.v)-1]F(t)exp(ik theta_t.x)dt=0
for every real x, and hence every complexified x. By Herglotz injectivity,
 [exp(-k theta_t.v)-1]F(t)=0 for every t.
The real factor vanishes only where theta_t.v=0, two directions. A continuous angular density supported at two points must be identically zero. This contradicts the original F!=0.

This uses the original actual F, whose angular regularity follows from its compact smooth source. It does not assert such a conclusion for arbitrary exponentially growing entire Helmholtz solutions.

If A=0, then b+a bar(b)=0. With |a|=1 this is exactly the condition that L is the complexification of an affine physical line (its fixed real slice is a real line). Thus only that case remains.

## 5. Physical affine lines: the original unit plane excludes them

This is A/NO_REAL_LINE_002, with the topology and radiation phase explicitly retained.

Let sigma_real(x)=R x+t be reflection in the physical line, so R t=-t. Vanishing of H on that line and the Taylor recurrence above make H(sigma_real x)=-H(x). Changing variables in the actual angular integral and using injectivity gives
 F(theta)+exp(-ik theta.t)F(R theta)=0.                  (5.1)
The far field of the SAME original s(sigma_real x) is exp(-ik theta.t)F(R theta): expand |r R theta+t|=r+(R theta).t+O(1/r) and retain the project's fixed outgoing constant. Thus s+s composed with sigma_real has zero far field and is zero near infinity by Rellich.

On the line, s=0 on its two sufficiently distant rays. If cl(D) meets the line, choose its last intersection along one oriented ray. The open ray after that point lies in G. Analyticity of s restricted to that ray extends the zero value from infinity to the whole ray. Its continuous physical boundary trace then gives s=0 at the last intersection, while U=p+s=0 on Gamma and |p|=1. This is impossible. Therefore cl(D) is disjoint from the line.

Since D is connected, its compact closure is in one open half-plane. It has positive distance from the line, so cl(D) and its reflected image are disjoint. The complement of two disjoint closed Jordan materials is connected. For two given exterior endpoints choose disjoint slightly larger smooth Jordan collar neighborhoods that avoid those endpoints. Start with any continuous polygonal connecting path. For the first enlarged closed material, if the path enters its interior, replace the whole portion from its first outer-boundary contact to its last such contact by one of the two outer-boundary arcs. Compactness supplies the first and last contacts; no finite intersection or transverse assumption is needed. The new path avoids the first original material. Repeat for the second enlarged material. Its boundary is disjoint from the first enlarged material, so this detour does not undo the first one. The resulting path stays outside both original closed materials. Thus the two open exterior domains have a connected overlap.

On that overlap, s and -s composed with sigma_real agree by analytic unique continuation from infinity. Their domains cover R^2 because the two closed materials are disjoint. They glue to an entire-plane Helmholtz field equal to the original outgoing s near infinity. An entire outgoing field is zero: integrate the imaginary part of Green's identity on a large disk, whose interior has no source; the outgoing far-field flux is a positive constant times its far-field L2 norm, so that norm vanishes, and Rellich plus unique continuation conclude zero. Equivalently the regular J_m and outgoing H1_m radial coefficients cannot both occur nontrivially. Finally s=0 contradicts the original boundary p nonzero.

Only the original p's nowhere-vanishing trace, the original s, and original F entered this argument. Reflected fields are mathematical compositions of that one s, not another physical illumination or matching experiment.

## 6. Scope, remaining obligations and reproduction

The classification of affine common lines is complete: characteristic lines, |a|!=1, unit-slope nonphysical translations, and physical lines are separately excluded. The last case is genuinely source-specific; C's abstract balanced-mode diagnostic has a physical-line common factor and is therefore excluded from the original source class by this proposition.

This does not classify curved analytic common components or establish that any same-S high-sheet cluster lies on an affine one. The new formula for K is not used to invent such a classification. Curved zero-K components and their actual access remain open, as do positive-mass mixed arrivals. No general uniqueness theorem follows.

Reproduce (2.1) by Taylor recurrence; compute the composition (2.2); compare its entire Taylor coefficients for lambda!=1; apply actual Herglotz injectivity for the imaginary translation; then use the original nonzero p trace before any global reflected-field gluing. A legitimate failure point for extending this proof to curved components is that their local analytic reflection need not be an affine Euclidean isometry, so neither global angular covariance nor outgoing Rellich composition follows.

## 7. Elementary radiation interfaces and version/provenance record

Here the needed Rellich statement is only for a smooth Helmholtz solution
outside a circle, outgoing with the uniform original far-field expansion.
Project on each signed angular Fourier mode m. The radial coefficient
solves v''+v'/r+(k^2-m^2/r^2)v=0. The outgoing condition removes H_m^(2)
by its fixed-order incoming asymptotic; the remaining H_m^(1) coefficient
is fixed by that Fourier coefficient of the far field. If the far field
is zero, every radial mode is zero. Fourier completeness on each physical
circle gives zero on the exterior, and analyticity propagates zero on
each connected domain used above. No infinite-mode asymptotic exchange
is involved. This also proves F!=0 from the original nonzero boundary p.

For an entire-plane outgoing solution, its angular coefficient extends
regularly at r=0 and hence is a multiple of J_m (use signed integer parity
for m<0). It is also a multiple of H_m^(1) at large r. The independent
incoming/outgoing asymptotics of J_m=(H_m^(1)+H_m^(2))/2 force both
coefficients to vanish. Completeness gives zero everywhere. The argument
applies to the glued field because both pieces solve the same PDE on
open domains whose overlap agreement was established, not merely matched
in a weak boundary sense. The special-function series, connections and
fixed-order asymptotics are those explicitly recorded in M001 v2.

The earlier v1 is preserved. V2 replaces a generic transverse-path
description by the first-contact/last-contact Jordan collar detour, so
no finite intersection assumption is suggested. It also supplies the
specific radiation uniqueness proof used here. Supervisor MATH_006 and
MATH_007 were read after the initial main/A calculations and give
overlapping author candidates. This manuscript reconstructs the proof;
it claims no priority, accepted historical status, or independent audit.
