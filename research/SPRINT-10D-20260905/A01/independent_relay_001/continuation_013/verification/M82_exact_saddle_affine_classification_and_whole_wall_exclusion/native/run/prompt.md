Run_id: 20260909T114900Z_75fc142cfc8f. Statement: # A complete saddle-trace kernel in the second transverse annihilator class

Status: independently derived scoped candidate, not native-verifier accepted. This is a new private exploration. No M81 candidate or verdict is a premise. The original fixed-plane inverse obstacle alternatives remain unresolved.

Fix any real k>0. In the original physical coordinates (y1,y2,z), set

    p=y1+y2, q=y1-y2,
    X=p/sqrt(2), Y=q/sqrt(2).

Thus (X,Y,z) are orthonormal physical coordinates, the original saddle is z=y1^2-y2^2=2XY, and the Helmholtz operator is partial_X^2+partial_Y^2+partial_z^2+k^2. Define Q=z-2XY and the entire function of one complex variable

    Phi_k(S)=sum_{n=0}^infinity (-k^2/4)^n S^n/[n!(n+1)!].

For an angular distribution g in D'(S^2), use the bilinear convention

    W_g(x)=g(omega -> exp(ik x dot omega)),

with no conjugation in the pairing. Write omega_X,omega_Y,omega_z in the same orthonormal coordinates.

1. **Complete entire-wave classification in a restricted class.** An entire Helmholtz solution W satisfying partial_Y^2 W=0 and vanishing on any nonempty real open patch of z=2XY has the unique form

       W(X,Y,z)=c (z-2XY) Phi_k(X^2+z^2),  c in C.

   Conversely every such function is entire, solves Helmholtz, satisfies partial_Y^2 W=0 and vanishes at every real and complex point of that saddle. The constant is c=W_z(0). The case c=0 is the zero wave. Equivalently, if the entire quotient in W=Q A is assumed independent of Y, these are all its possible Helmholtz solutions. The independence of that quotient is an additional restriction, not a conclusion for a general saddle-trace wave.

2. **Exact angular-distribution kernel and its support.** Let e_X,e_Y,e_z be the physical orthonormal basis. For |t|<1 set

       omega(theta,t)=sqrt(1-t^2) cos(theta)e_X+t e_Y
                       +sqrt(1-t^2) sin(theta)e_z.

   Define the intrinsic distribution G_{k,c} on S^2 by

       G_{k,c}(psi)=c/(pi k) integral_0^{2pi}
         [-i sin(theta) psi(omega(theta,0))
          +(2/k) cos(theta) partial_t psi(omega(theta,t))|_{t=0}] dtheta.

   Here dtheta is ordinary arclength on the unit great circle, not normalized arclength, and the derivative is the displayed derivative of the test function, not a silently signed delta derivative. The trace kernel in the entire class {g in D'(S^2): omega_Y^2 g=0} is exactly {G_{k,c}: c in C}. For every angular distribution, the multiplication equation omega_Y^2 g=0 is equivalent to partial_Y^2 W_g=0. It is stronger than set support on the great circle.

   For c!=0, G_{k,c} has exactly first angular normal order along the full great circle C={omega_Y=0}, support equal to all of C including both axial poles, and it cannot be represented by a finite complex measure. It is intrinsic on the sphere: its radius-k ambient pushforward has sphere-normal order zero and obeys (k^2-|xi|^2)w=0. For c=0 it is the zero distribution and has empty support.

3. **Strict-cap exclusion in this class, with no other order bound.** If g is any finite-order complex angular distribution, omega_Y^2 g=0, supp g is contained in {omega_z>=a} for some a>0, and W_g has the saddle zero trace above, then g=0. The permitted tangential order along the great circle is otherwise arbitrary. This is not a theorem for all cap-supported distributions without the multiplication equation.

   More explicitly, for c!=0 and every t>0,

       |W(0,0,it)|=|c| t Phi_k(-t^2) >= |c|t.

   Any finite-order strict-cap angular distribution instead gives |W_g(0,0,it)|<=C(1+t)^m exp(-ka t/2), which tends to zero. This supplies a direct independent incompatibility, in addition to the explicit support description.

4. **All real zero points and the complete bounded-wall obstruction.** For c!=0 put Z_k={S>0:Phi_k(S)=0}. Every element of Z_k is a simple zero; Z_k has no finite accumulation. The real zero set of the classified wave is exactly the union of the whole saddle Q=0 and the cylinders X^2+z^2 in Z_k. A real zero is regular (complex gradient nonzero) exactly when it belongs to just one of these two sets. Their intersections are precisely its singular real zeros. In particular the saddle vertex is regular and W_z(0)=c. For c=0 there are no regular zero points.

   More generally, no nonzero entire W with partial_Y^2 W=0 can vanish on the entire boundary of any nonempty bounded open subset of R^3. This conclusion needs neither the saddle condition nor Helmholtz, smooth boundary, connectedness or spectral simplicity. Consequently none of the nonzero waves above has a complete bounded zero wall; pieces of its saddle and cylindrical zeros cannot supply one.

The distributional construction is an exact whole-unbounded-saddle countertest only when the cap restriction is removed. It is not a strict-cap counterexample, finite-measure example, bounded-obstacle construction, physical total field or original fixed-incidence equal-far-field pair. General saddle trace injectivity for arbitrary strict-cap D' remains unproved here. The next explicit unproved class is omega_Y^3 g=0 (an affine-in-Y quotient after division); mere great-circle support permits all higher angular normal orders and is not settled.
. Proof:
# Complete proof of the restricted saddle classification

All pairings are complex bilinear, with positive Fourier sign. All k below are real and strictly positive; c may be any complex number. This proof is independent of an accepted M81 theorem. It does not establish injectivity for an arbitrary strict-cap distribution without the extra annihilator.

## 1. Coordinates, exact quotient equations and the sign

The linear map X=(y1+y2)/sqrt(2), Y=(y1-y2)/sqrt(2) is orthogonal in the transverse plane. Consequently Delta=partial_X^2+partial_Y^2+partial_z^2 and y1^2-y2^2=2XY. The initially suggested p=y1+y2,q=y1-y2 coordinates instead have Delta=2 partial_p^2+2 partial_q^2+partial_z^2; these are not unit physical coordinates.

First suppose W=Q A(X,z), Q=z-2XY. Put L0=partial_X^2+partial_z^2+k^2. Since Delta Q=0 and A_Y=0, direct differentiation gives

    (Delta+k^2)(Q A)=(z-2XY)L0 A+2 A_z-4Y A_X.

Its constant and linear coefficients in Y vanish if and only if

    z L0 A+2 A_z=0,        X L0 A+2 A_X=0.             (1)

Multiplying the first equation by X and subtracting z times the second yields

    X A_z-z A_X=0.                                    (2)

In the unnormalized p coordinates, (1) becomes

    z(2 A_pp+A_zz+k^2 A)+2 A_z=0,
    p(2 A_pp+A_zz+k^2 A)+4 A_p=0,

and (2) becomes p A_z-2z A_p=0. In particular the sign is minus. This is an elliptic rotation invariance in the two quotient variables, not the hyperbolic Dirichlet problem that obstructs applying a definite-graph argument to an unrestricted saddle.

## 2. Why the transverse annihilator gives exactly this quotient class

Let W be entire in three complex variables, with W_YY=0. Its entire Taylor expansion in Y gives

    W(X,Y,z)=B(X,z)+Y C(X,z),                         (3)

where B,C are entire. The composite W(X,Y,2XY) is entire in two complex variables. If it vanishes on a nonempty real open set, take a product of real intervals inside that set and apply the one-variable identity theorem successively in the two variables. It vanishes identically on C^2.

For X!=0 and arbitrary complex z put Y=z/(2X) in that identity. It follows that 2X B+z C=0. By the identity theorem the same entire identity holds everywhere. At z=0, B(X,0)=0 first for X!=0 and then for every X. Thus B=z A for an entire A(X,z); an explicit division is

    A(X,z)=integral_0^1 B_z(X,tz) dt.

The identity then gives z(2X A+C)=0 and hence C=-2X A. Therefore W=Q A with A independent of Y, exactly as required by Section 1. Conversely such a quotient visibly gives W_YY=0.

For comparison, a general entire W with the saddle zero trace also has an entire monic quotient by Q, by the same global composition and integral division argument, but that quotient can depend on Y. No argument here removes that dependence without W_YY=0. This is the exact restriction of the result.

## 3. Complete solution of the quotient equations

For an entire A satisfying (2), let u=X+i z and v=X-i z. The vector field V=X partial_z-z partial_X satisfies V u=i u and V v=-i v. Expand the entire A in the two variables u,v near the origin. Since V(u^a v^b)=i(a-b)u^a v^b, equation VA=0 forces every coefficient with a!=b to vanish. Consequently

    A(X,z)=F(uv)=F(X^2+z^2)                          (4)

locally. The function F is entire: for each R>0, the two-variable Cauchy coefficient bound on |u|,|v|<=R gives |b_n|<=M_R R^(-2n) for its diagonal coefficients b_n, so sum b_n S^n converges for every S. The local equality then holds globally by the entire identity theorem.

Writing S=X^2+z^2, calculation gives

    L0 A=4S F''+4F'+k^2 F,
    A_X=2X F',   A_z=2z F'.

Both equations (1) therefore say X H(S)=z H(S)=0, where

    H(S)=4S F''+8F'+k^2 F.

Set z=0 and X!=0. Then H(X^2)=0; by analyticity H is identically zero. Comparing coefficients in F(S)=sum b_n S^n yields

    4(n+1)(n+2)b_(n+1)+k^2 b_n=0, n>=0.             (5)

Thus b_0=c and b_n=c(-k^2/4)^n/[n!(n+1)!]. The series converges everywhere by its factorial denominators, including c=0. This proves that all possible quotients are c Phi_k(S). Conversely termwise differentiation is valid on every compact complex set; (5) gives H=0, and substitution into the exact calculation of Section 1 proves Helmholtz. It also proves entireness, W_YY=0 and zero on the whole complex saddle. Since Q(0)=0 and Q_z=1, W_z(0)=c. If c=0 both A and W vanish; if c!=0 W is nonzero.

In the original p,z coordinates this is A=c sum(-k^2(p^2+2z^2)/8)^n/[n!(n+1)!], which agrees with the unnormalized equations in Section 1. The equality is a full convergent solution, not a truncated power-series solution.

## 4. A disk transform representation with exact normalization

Use frequency coordinates (xi,eta,s) dual to (X,Y,z), and let B_k={(xi,s):xi^2+s^2<=k^2}. Define

    A(X,z)=c/(pi k^2) integral_Bk exp(i[X xi+z s]) dxi ds.    (6)

The normalization is the ordinary disk area pi k^2. Compact integration makes A entire. To identify it with (4), expand the exponential and integrate term by term. Odd moments vanish. For nonnegative integers a,b, polar coordinates and the elementary even trigonometric integral give

    (pi k^2)^(-1) integral_Bk xi^(2a)s^(2b) dxi ds
      =k^(2a+2b)(2a)!(2b)!/[4^(a+b)a!b!(a+b+1)!].     (7)

For completeness the angular mean of cos^(2a)theta sin^(2b)theta is
(2a)!(2b)!/[4^(a+b)a!b!(a+b)!]. It follows by integration by parts on a quadrant (or the beta integral obtained by t=sin^2 theta); the base integral is 2pi. The radial integral contributes k^(2a+2b)/(a+b+1) after normalized disk area. These give (7). Multiplication by the Taylor coefficient i^(2a+2b)/[(2a)!(2b)!] gives exactly the coefficient of X^(2a)z^(2b) in c Phi_k(X^2+z^2). Absolute compact convergence justifies the expansion for complex X,z.

The disk formula is used only to construct the exact angular distribution. The classification in Sections 1-3 needed no spectral support or Paley-Wiener theorem.

## 5. Explicit intrinsic angular distribution and the Fourier signs

Let a be the compact ambient frequency distribution

    a=c/(pi k^2) 1_Bk(xi,s) delta_0(eta).

Its positive Fourier transform is (6). In the bilinear distribution convention, F_+(partial_j a)=-i x_j F_+(a), so F_+(i partial_j a)=x_j F_+(a). Therefore

    w=(i partial_s+2 partial_xi partial_eta)a          (8)

has Fourier transform (z-2XY)A. There is no assumption that a solves an elliptic moving-domain equation.

Apply (8) to an ambient smooth test function f. The divergence theorem on B_k, whose outward unit normal is (cos theta,sin theta) and whose boundary arclength is k dtheta, gives

    w(f)=c/(pi k) integral_0^(2pi)
       [-i sin theta f(k cos theta,0,k sin theta)
        +2 cos theta partial_eta f(k cos theta,0,k sin theta)] dtheta.   (9)

The signs can also be checked separately. The derivative of the disk indicator is -n_j times boundary arclength measure. Applying delta'_0 in eta to a test function gives -partial_eta f. Thus the two derivatives in the second term yield the positive sign in (9); the i partial_s term gives the negative imaginary sign.

On the radius-k sphere, eta differentiation at eta=0 is tangential to that sphere. More precisely, for the unit-sphere parametrization omega(theta,t) in the statement,

    d/dt f(k omega(theta,t))|_0=k partial_eta f(k cos theta,0,k sin theta).

Thus (9) depends only on f restricted to the radius-k sphere and gives exactly G_{k,c}(psi) in the statement. The derivative in its definition is the derivative of the test function itself; if encoded using a delta derivative in the coordinate t, its coefficient would have the opposite sign. The displayed functional avoids that ambiguity.

Equivalently, with normalized circle arclength d sigma_C=dtheta/(2pi), the functional is

    G_{k,c}(psi)=(2c/k) integral_C
        [-i omega_z psi+(2/k)omega_X partial_t psi] d sigma_C.       (10)

There is no surface-area density with respect to S^2 being tacitly substituted for this circle distribution. The sphere's radius-k ambient pushforward has normal order zero: because both displayed derivatives are tangential, multiplying its test function by k^2-|xi|^2 gives zero. Hence (k^2-|xi|^2)w=0, consistent with Helmholtz. All definitions are intrinsic for an arbitrary smooth angular test function.

The definition uses only the value and first angular derivative of psi on a compact curve. It is therefore a finite-order angular distribution, of order at most one. Substitution of exp(ik x dot omega) into (9), or Fourier transformation of (8), proves W_{G_{k,c}}=c Q Phi_k(X^2+z^2) for every complex x, not only on the saddle. Compact support and termwise differentiation justify all entire evaluations.

## 6. Exact support, order, non-measure character and the annihilator

If c=0, G_{k,c}=0. Suppose c!=0. Its support is contained in C={omega_Y=0}. Around any point of C with cos theta!=0, choose a smooth nonnegative theta bump h supported in a sufficiently small arc where cos theta has constant nonzero sign. A smooth test function supported in the corresponding sphere chart, with psi(theta,t)=t h(theta) near t=0, has

    G_{k,c}(psi)=2c/(pi k^2) integral cos theta h(theta) dtheta !=0.

Thus every such point lies in the support. These points are dense in C, so closedness of support includes the two remaining poles where cos theta=0. Consequently supp G_{k,c}=C, including both omega_z=1 and omega_z=-1. This also shows that the first angular normal derivative cannot be eliminated on the nonpolar arcs.

A stronger global non-measure test is psi_n(omega)=omega_X sin(n omega_Y), n=1,2,... . Its uniform norm on S^2 is at most one. Along C its value is zero and its t derivative is n cos theta. Formula (9) gives exactly

    G_{k,c}(psi_n)=2c n/k^2.                           (11)

This is unbounded in n. A finite complex measure mu would obey |mu(psi_n)|<=||mu||_TV. Hence this distribution is not a finite measure. Its order is exactly one, while its ambient sphere-normal order remains zero; these are different normal directions.

The coordinate omega_Y equals t in the chart. Both the value and first t derivative of t^2 psi vanish at t=0, so omega_Y^2 G_{k,c}=0. For any angular distribution g, differentiating the entire wave twice gives

    partial_Y^2 W_g=-k^2 W_(omega_Y^2 g).             (12)

The angular Fourier map is injective. One direct justification is that an identically zero wave has every derivative at x=0 equal to zero, so g annihilates every restriction of a polynomial in omega. In particular it annihilates every spherical harmonic. Smooth test functions have spherical-harmonic expansions converging in every C^m norm: repeated integration by parts with the spherical Laplacian gives arbitrarily fast coefficient decay, and the finite multiplicities and polynomial derivative bounds for each degree give convergence with all derivatives. A finite-order distribution therefore annihilates every smooth test function. Thus g=0. This is the standard elementary distributional Fourier injectivity argument on the compact sphere, with its required smooth convergence made explicit.

Equation (12), k>0 and injectivity prove both directions of omega_Y^2 g=0 if and only if W_g,YY=0. Set support on C alone is weaker: for example a second derivative in t of a point or curve distribution on C generally does not annihilate t^2 psi. More explicitly, the point functional psi -> partial_t^2 psi(omega(0,t))|_0 has support on C at omega=e_X but gives value 2 on t^2 times a test equal to one near that point. It violates the multiplication equation. No higher angular normal order is silently admitted by (12).

Now if g satisfies the multiplication condition and the saddle trace condition, Sections 1-3 give W_g=c Q Phi_k. Section 5 gives the same wave for G_{k,c}. Injectivity applied to their difference gives g=G_{k,c}. Conversely every G_{k,c} satisfies both conditions. This is the exact one-complex-dimensional kernel within the stated, otherwise arbitrary D' annihilator class.

## 7. Strict-cap exclusion for all finite orders

If g has support in omega_z>=a>0, nonzero support requires a<=1; if a>1 the distribution is already zero. Choose a smooth cutoff chi equal to one near supp g and supported in omega_z>=a/2. A finite-order bound on the compact sphere gives, for some integer m and constant C,

    |g(chi exp(-kt omega_z))|
       <= C(1+t)^m exp(-ka t/2),   t>=0.             (13)

To see the bound without supposing g is a measure, take a finite smooth coordinate cover and differentiate the product through its finite distributional order. Every derivative of the exponential is the same exponential times a polynomial in t with bounded smooth coefficients. The cutoff derivatives have fixed compact support in the stated larger cap. Summing finitely many seminorms proves (13). Since chi=1 near the support, its left side is |W_g(0,0,it)|. The right side tends to zero.

For the classified family, S=-t^2 on that complex axis. Every term of Phi_k(-t^2)=sum(k^2 t^2/4)^n/[n!(n+1)!] is nonnegative and the constant term is one. Hence

    |W(0,0,it)|=|c| t Phi_k(-t^2)>=|c|t, t>0.        (14)

If c!=0, (13) and (14) are incompatible. Therefore c=0 and injectivity gives g=0. This does not require any bound on the otherwise allowed tangential distributional order. The explicit full-circle support in Section 6 independently supplies the same conclusion, without an imaginary-axis estimate.

## 8. All real regular zeros and no complete bounded wall

The entire function Phi_k has Phi_k(0)=1 and real coefficients. Its positive real zeros are isolated and have no finite accumulation by the identity theorem. They are simple: at any S0>0, equation 4S Phi''+8Phi'+k^2 Phi=0 is a regular second-order linear ODE. If both Phi(S0) and Phi'(S0) vanished, uniqueness for this ODE would force Phi to vanish on (0,infinity), contradicting continuity and Phi(0)=1. No asymptotic Bessel formula or claim about the number of positive zeros is needed.

For c!=0 the real zero set is exactly Q=0 or Phi_k(X^2+z^2)=0. If Q=0 but Phi!=0, then

    grad W=c Phi (-2Y,-2X,1) !=0.

If Phi=0 but Q!=0, S=X^2+z^2 is positive and Phi'(S)!=0, so

    grad W=2c Q Phi'(S)(X,0,z) !=0.

If both factors vanish, grad W=0. These alternatives exhaust all real zeros, proving the stated complete regularity classification. The second factor's zero sets are circular cylinders parallel to the Y axis. The vertex has Phi(0)=1 and W_z(0)=c. If c=0 the wave and gradient vanish everywhere.

Finally let W be any nonzero entire function with W_YY=0, and suppose W vanishes on the entire boundary of a nonempty bounded open real set Omega. If W vanished throughout Omega, successive real-to-complex identity theorems as in Section 2 would force W identically zero. Thus choose (X0,Y0,z0) in Omega with W!=0. The section {Y:(X0,Y,z0) in Omega} is a nonempty bounded open subset of R. Its connected component containing Y0 is an interval (alpha,beta) with two distinct finite endpoints. By openness and the definition of the component, both endpoint points lie in partial Omega. On the whole line, W is an affine complex function of Y, and it is nonzero at Y0. An affine nonzero function cannot vanish at two distinct real arguments; yet the boundary assumption forces it to vanish at alpha and beta. This is a contradiction.

The argument uses neither smoothness nor connectedness of Omega, nor Helmholtz nor the saddle trace. In particular, joining saddle and cylindrical zero pieces in the classified family cannot form the entire boundary of any nonempty bounded open set.

## 9. Scope, independent exact checks and a concrete next system

The result closes only the class omega_Y^2 g=0. It does not show that a general strict-cap g with a saddle zero trace satisfies this condition. Full support on the great circle also does not imply it. The explicit nonzero G_{k,c} violates strict-cap support and is not a measure; its exact saddle is unbounded, and Section 8 rules out any other bounded whole zero wall for it. No physical incident field, outgoing exterior solution, second obstacle or equality of far fields is constructed. The original fixed-plane problem remains unresolved.

The accompanying standard-library source verifies the quotient identities and exact finite-truncation Helmholtz residuals, rather than claiming finite truncations solve the PDE. It also checks every angular-moment Taylor coefficient through its stated degree against the independently constructed field. These calculations support signs and constants; the all-order convergent recurrence, intrinsic distribution construction and bounded-wall argument above are the proofs.

A next bounded, unproved class is omega_Y^3 g=0. Then W is quadratic in Y; exact graph division makes its quotient affine in Y. For a general finite polynomial quotient A=sum_(j=0)^m Y^j a_j(X,z), put a_j=0 outside 0<=j<=m and L0=partial_X^2+partial_z^2+k^2. Direct coefficient comparison in

    (Delta+k^2)(Q A)=Q(L0 A+A_YY)+2A_z-4Y A_X-4X A_Y

gives, for every j>=0,

    z L0 a_j+2 partial_z a_j+z(j+2)(j+1)a_(j+2)
      -2X L0 a_(j-1)-4 partial_X a_(j-1)
      -2X(j+1)(j+2)a_(j+1)=0.                       (15)

For m=0 this is exactly (1). For m=1 it is a concrete coupled entire system, not the scalar radial equation proved above. No solution classification, cap contradiction or counterexample for that next system is claimed in this packet. This provides an executable finite next interface without an unsupported passage to arbitrary normal order.


# Complete accompanying file: check_saddle.py

```python
"""Exact finite checks for the separately proved all-order saddle theorem.
Standard library only. Outputs are exclusive; no frozen file is overwritten.
Finite truncations are checked against their NONZERO exact PDE remainder.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb, factorial
import argparse, hashlib, json, sys

def clean(p):return {e:c for e,c in p.items() if c}
def mon(e,c=1):return clean({tuple(e):F(c)})
def add(*ps):
    r={}
    for p in ps:
        for e,c in p.items():r[e]=r.get(e,F(0))+c
    return clean(r)
def scale(p,c):return clean({e:v*c for e,v in p.items()})
def mul(p,q):
    r={}
    for e,c in p.items():
        for f,d in q.items():
            h=tuple(a+b for a,b in zip(e,f));r[h]=r.get(h,F(0))+c*d
    return clean(r)
def deriv(p,j):
    r={}
    for e,c in p.items():
        if e[j]:
            h=list(e);h[j]-=1;r[tuple(h)]=c*e[j]
    return clean(r)
def lap(p):return add(*(deriv(deriv(p,j),j) for j in range(3)))
def helm(p,k):return add(lap(p),scale(p,k*k))
X,Y,Z=mon((1,0,0)),mon((0,1,0)),mon((0,0,1))
Q=add(Z,scale(mul(X,Y),-2))

def radial_power(n):
    return {(2*j,0,2*(n-j)):F(comb(n,j)) for j in range(n+1)}
def coefficient(k,n):return (-k*k/F(4))**n/F(factorial(n)*factorial(n+1))
def amplitude(k,N):return add(*(scale(radial_power(n),coefficient(k,n)) for n in range(N+1)))
def circle_mean(a,b):
    # Ordinary integral is 2*pi times this normalized mean.
    if a%2 or b%2:return F(0)
    u,v=a//2,b//2
    return F(factorial(2*u)*factorial(2*v),4**(u+v)*factorial(u)*factorial(v)*factorial(u+v))
def gaussian_mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def angular_wave_coefficient(a,b,c,k):
    # Intrinsic functional on omega_X^a omega_Y^b omega_z^c, c_amplitude=1.
    if b==0:moment=(F(0),-2*circle_mean(a,c+1)/k)
    elif b==1:moment=(4*circle_mean(a+1,c)/(k*k),F(0))
    else:moment=(F(0),F(0))
    degree=a+b+c;i_power=[(1,0),(0,1),(-1,0),(0,-1)][degree%4]
    factor=k**degree/F(factorial(a)*factorial(b)*factorial(c))
    return gaussian_mul(moment,(i_power[0]*factor,i_power[1]*factor))

def main():
    pa=argparse.ArgumentParser();pa.add_argument('--output',default='CHECKS.json');args=pa.parse_args()
    if Path(args.output).name!=args.output:raise ValueError('Simple new output name required')
    out=Path(__file__).resolve().parent/args.output
    if out.exists():raise FileExistsError(out)
    records=[];counts={'truncation_cases':0,'exact_polynomial_assertions':0,'angular_Taylor_coefficients':0,'disk_moment_coefficients':0,'next_system_cases':0}
    for k in [F(1),F(3,2),F(2)]:
        for N in range(15):
            A=amplitude(k,N);W=mul(Q,A);remainder=scale(radial_power(N),k*k*coefficient(k,N))
            assert helm(W,k)==mul(Q,remainder)
            assert helm(W,k), 'No finite truncation is being promoted to an exact wave'
            assert not deriv(deriv(W,1),1)
            assert not add(mul(X,deriv(A,2)),scale(mul(Z,deriv(A,0)),-1))
            assert add(mul(X,helm(A,k)),scale(deriv(A,0),2))==mul(X,remainder)
            assert add(mul(Z,helm(A,k)),scale(deriv(A,2),2))==mul(Z,remainder)
            counts['truncation_cases']+=1;counts['exact_polynomial_assertions']+=6
        W=mul(Q,amplitude(k,12));matched=0
        for degree in range(25):
            for a in range(degree+1):
                for b in range(degree-a+1):
                    c=degree-a-b;actual=angular_wave_coefficient(a,b,c,k)
                    assert actual==(W.get((a,b,c),F(0)),F(0))
                    matched+=1
        assert matched==comb(27,3)
        counts['angular_Taylor_coefficients']+=matched
        for a in range(13):
            for b in range(13-a):
                n=a+b
                disk_moment=k**(2*n)*F(factorial(2*a)*factorial(2*b),4**n*factorial(a)*factorial(b)*factorial(n+1))
                fourier_coefficient=(-1)**n*disk_moment/F(factorial(2*a)*factorial(2*b))
                assert fourier_coefficient==coefficient(k,n)*comb(n,a)
                counts['disk_moment_coefficients']+=1
        records.append({'k':str(k),'truncation_N_range':[0,14],
            'nonzero_residual_formula':'k^2 a_N (z-2XY)(X^2+z^2)^N',
            'all_angular_coefficients_through_total_degree':24,'angular_coefficients_checked':matched})
    # Independently exercise every coefficient of the proposed next system (15).
    for m in range(5):
        aa=[add(mon((j+1,0,2),F(j+2,3)),mon((2,0,j),F(1-j,5)),mon((0,0,0),F(1,7))) for j in range(m+1)]
        A=add(*(mul(mon((0,j,0)),a) for j,a in enumerate(aa)))
        actual=helm(mul(Q,A),F(3,2));predicted={}
        def a(j):return aa[j] if 0<=j<=m else {}
        for j in range(m+2):
            term=add(mul(Z,helm(a(j),F(3,2))),scale(deriv(a(j),2),2),
                scale(mul(Z,a(j+2)),(j+2)*(j+1)),scale(mul(X,helm(a(j-1),F(3,2))),-2),
                scale(deriv(a(j-1),0),-4),scale(mul(X,a(j+1)),-2*(j+1)*(j+2)))
            predicted=add(predicted,mul(mon((0,j,0)),term))
        assert actual==predicted
        counts['next_system_cases']+=1
    payload={'candidate':'M82_saddle_second_transverse_annihilator_classification',
        'arithmetic':'Python standard-library Fraction, exact integer factorial/binomial and Gaussian rational pairs',
        'all_checks_passed':True,'counts':counts,'records':records,
        'all_order_proof':'Complete convergent recurrence and exact distribution/Green argument in PROOF.md; these finite checks alone do not prove the theorem.',
        'nonzero_complex_amplitude':'c=1 checked numerically only in the exact algebra sense; arbitrary c follows by exact complex linearity in the proof; c=0 separated.',
        'next_system_scope':'Only coefficient formula (15) checked, no solution/injectivity conclusion for omega_Y^3 g=0.',
        'strict_cap_counterexample':False,'general_saddle_injectivity_claimed':False,'original_physical_goal_solved':False,
        'native_verifier_invoked':False,
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    raw=(json.dumps(payload,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    with out.open('xb') as f:f.write(raw)
    sys.stdout.buffer.write(raw)

if __name__=='__main__':main()

```


# Complete accompanying file: CHECKS.json

```text
{
  "candidate": "M82_saddle_second_transverse_annihilator_classification",
  "arithmetic": "Python standard-library Fraction, exact integer factorial/binomial and Gaussian rational pairs",
  "all_checks_passed": true,
  "counts": {
    "truncation_cases": 45,
    "exact_polynomial_assertions": 270,
    "angular_Taylor_coefficients": 8775,
    "disk_moment_coefficients": 273,
    "next_system_cases": 5
  },
  "records": [
    {
      "k": "1",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    },
    {
      "k": "3/2",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    },
    {
      "k": "2",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    }
  ],
  "all_order_proof": "Complete convergent recurrence and exact distribution/Green argument in PROOF.md; these finite checks alone do not prove the theorem.",
  "nonzero_complex_amplitude": "c=1 checked numerically only in the exact algebra sense; arbitrary c follows by exact complex linearity in the proof; c=0 separated.",
  "next_system_scope": "Only coefficient formula (15) checked, no solution/injectivity conclusion for omega_Y^3 g=0.",
  "strict_cap_counterexample": false,
  "general_saddle_injectivity_claimed": false,
  "original_physical_goal_solved": false,
  "native_verifier_invoked": false,
  "source_sha256": "76aaab3e25b291a18a6a7e867fad20125c7f647fdc411a95d8b14b313591b3a0"
}

```


# Complete accompanying file: CHECKS.stderr.txt

```text

```


# Complete accompanying file: CHECKS.stdout.json

```text
{
  "candidate": "M82_saddle_second_transverse_annihilator_classification",
  "arithmetic": "Python standard-library Fraction, exact integer factorial/binomial and Gaussian rational pairs",
  "all_checks_passed": true,
  "counts": {
    "truncation_cases": 45,
    "exact_polynomial_assertions": 270,
    "angular_Taylor_coefficients": 8775,
    "disk_moment_coefficients": 273,
    "next_system_cases": 5
  },
  "records": [
    {
      "k": "1",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    },
    {
      "k": "3/2",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    },
    {
      "k": "2",
      "truncation_N_range": [
        0,
        14
      ],
      "nonzero_residual_formula": "k^2 a_N (z-2XY)(X^2+z^2)^N",
      "all_angular_coefficients_through_total_degree": 24,
      "angular_coefficients_checked": 2925
    }
  ],
  "all_order_proof": "Complete convergent recurrence and exact distribution/Green argument in PROOF.md; these finite checks alone do not prove the theorem.",
  "nonzero_complex_amplitude": "c=1 checked numerically only in the exact algebra sense; arbitrary c follows by exact complex linearity in the proof; c=0 separated.",
  "next_system_scope": "Only coefficient formula (15) checked, no solution/injectivity conclusion for omega_Y^3 g=0.",
  "strict_cap_counterexample": false,
  "general_saddle_injectivity_claimed": false,
  "original_physical_goal_solved": false,
  "native_verifier_invoked": false,
  "source_sha256": "76aaab3e25b291a18a6a7e867fad20125c7f647fdc411a95d8b14b313591b3a0"
}

```


# Complete accompanying file: CHECKSUMS.sha256

```text
76aaab3e25b291a18a6a7e867fad20125c7f647fdc411a95d8b14b313591b3a0  check_saddle.py
858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a  CHECKS.json
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  CHECKS.stderr.txt
858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a  CHECKS.stdout.json
28af9218a6280146a0115c8bbc0517aa3c8448eead2781f105a23a14afe85712  FAILURES_AND_LIMITS.md
3e5094847c96abe864427cd32a7bd52ab8f588de3b809a2090b75f467e81be54  freeze_packet.py
c75dedbecac06714f676b521999ea658eb32c789bf71fc25d12249fc25e2be6d  PROOF.md
abc74d856ed28249e350dd677c9e554d06207f675136971a932b3354de03fb81  RESULT.md
1a4e29f7e13e173710322386265b7ceebe4422623969d3876fdf03b07d3729c3  RESUME.md
70a03eeed956a9ffccfc9c91ae33f2225872bed3a8932058295bc189820b4127  run_checks.py
4e269b6a623f369f4eab64a0941e08f0cb77ebaaa9dec168a9e1a207ddfccbb2  RUN_RECORD.json
1798b3b442e40229befa25abfd1f6ca15316fad724b34ba91ec7b54052fca480  SOURCES_AND_SCOPE.md
75fc142cfc8f8645a643e7fe9dde721abcb738d80e901eda0b4c6d38dbde333f  STATEMENT.md

```


# Complete accompanying file: FAILURES_AND_LIMITS.md

```text
# Actual failures and exact limits

No failed tool execution, failed arithmetic run or rejected mathematical proof occurred in this bounded saddle derivation. The only executed mathematical check completed with exit 0 and empty stderr. No failure file, fictitious rejected certificate or native verdict is fabricated.

The initial parent-proposed quotient combination had an expressly uncertain sign. Direct differentiation settled it as p A_z-2z A_p=0. The unnormalized p,q metric and the physical orthonormal X,Y metric were kept separate. The proof does not assume the suggested sign or claim that correcting the uncertainty was a prior failed execution.

The major restriction is omega_Y^2 g=0, equivalently W_YY=0. It forces a quotient independent of Y, and that scalar system is solved at all orders. Mere spectral support on omega_Y=0 does not impose this equation: a second t derivative of a point distribution provides an explicit countertest to that implication. General normal order along the great circle, general finite-order cap distributions and the affine-in-Y quotient remain unproved. No limit from finite quotient degree to arbitrary distributions is asserted.

The nonzero classified spectrum has both positive and negative z frequencies all the way to the two poles. Its derivative character is real: tests psi_n=omega_X sin(n omega_Y), with sup norm <=1, produce 2cn/k^2. It therefore cannot be recast as a finite-measure strict-cap example. The scalar complex-axis growth excludes a positive cap for all finite orders independently of this support calculation.

Finite series truncations deliberately do NOT solve Helmholtz: their exact residual is k^2 a_N Q(X^2+z^2)^N. The executable checks verify that nonzero formula instead of reporting a small residual or a false exact zero. The convergent recurrence is the full proof. The five next-system checks certify only its coefficient identity, not injectivity or a counterexample in that larger class.

The exact zero saddle is unbounded. Moreover, all nonzero W with W_YY=0 have no complete boundary of a bounded nonempty open set in their zero set; this prevents assembling the displayed saddle and cylinder pieces into a hidden bounded chamber. No outgoing radiation condition, coefficient-one physical incident field, two obstacles or far-field equality has been established. The original problem remains unresolved.

```


# Complete accompanying file: freeze_packet.py

```python
"""One-shot private freeze; --check reads only. Manifest base is HERE."""
from pathlib import Path
import argparse, hashlib, json
HERE=Path(__file__).resolve().parent
MAN=HERE/'CHECKSUMS.sha256'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory():
    files=sorted(p for p in HERE.rglob('*') if p.is_file() and p!=MAN)
    assert all('__pycache__' not in p.parts and p.suffix!='.pyc' for p in files)
    return files
def verify():
    listed={}
    for line in MAN.read_text(encoding='utf-8').splitlines():
        wanted,name=line.split('  ',1);p=(HERE/name).resolve()
        assert p.is_relative_to(HERE.resolve()) and name not in listed and p!=MAN
        assert sha(p)==wanted;listed[name]=wanted
    assert set(listed)=={p.relative_to(HERE).as_posix() for p in inventory()}
    cert=json.loads((HERE/'CHECKS.json').read_bytes());run=json.loads((HERE/'RUN_RECORD.json').read_bytes())
    assert cert['all_checks_passed'] and run['actual_exit_code']==0
    assert (HERE/'CHECKS.json').read_bytes()==(HERE/'CHECKS.stdout.json').read_bytes()
    assert not (HERE/'CHECKS.stderr.txt').read_bytes()
    assert cert['source_sha256']==run['script_sha256']==sha(HERE/'check_saddle.py')
    return {'manifest_base':str(HERE),'files_excluding_manifest':len(listed),'all_hashes_match':True,
        'exact_final_file_set':True,'manifest_sha256':sha(MAN),'check_is_read_only':True,
        'statement_sha256':sha(HERE/'STATEMENT.md'),'proof_sha256':sha(HERE/'PROOF.md'),
        'standard_library_check_exit':0,'native_verifier_invoked':False,'original_goal_solved':False}
def main():
    pa=argparse.ArgumentParser();pa.add_argument('--check',action='store_true');a=pa.parse_args()
    if not a.check:
        assert not MAN.exists(),'Never overwrite a frozen manifest'
        raw=''.join(sha(p)+'  '+p.relative_to(HERE).as_posix()+'\n' for p in inventory()).encode()
        with MAN.open('xb') as f:f.write(raw)
    print(json.dumps(verify()))
if __name__=='__main__':main()

```


# Complete accompanying file: RESULT.md

```text
# Scoped saddle result, ready for complete fresh checking

The quotient restriction has a complete, nonzero one-dimensional kernel. In physical orthonormal coordinates X=(y1+y2)/sqrt(2), Y=(y1-y2)/sqrt(2), every entire Helmholtz wave with W_YY=0 and zero trace on an open patch of z=2XY is

    W=c(z-2XY) sum_{n>=0} (-k^2(X^2+z^2)/4)^n/[n!(n+1)!].

Its angular spectrum is explicitly a first-order intrinsic distribution on the complete great circle omega_Y=0, including both axial poles. For c!=0 it is not a finite measure. The intrinsic multiplication equation omega_Y^2 g=0 is equivalent to W_YY=0; it is stronger than mere great-circle support. Consequently the exact trace kernel within this otherwise arbitrary D' class is classified, and its intersection with every strict positive z cap is zero.

The derivation confirms the initially uncertain sign: p A_z-2z A_p=0. It reduces to rotation invariance and one convergent ODE, without extending the definite-graph elliptic argument to the saddle. The explicit complex-axis lower bound |W(0,0,it)|>=|c|t conflicts with strict-cap exponential decay for every finite distributional order.

All real regular and singular zeros are classified. An additional general line-section argument proves that no nonzero entire function with W_YY=0 can vanish on the entire boundary of any nonempty bounded open set, even without smoothness or connectedness. Thus none of the constructed saddle/cylinder zero pieces forms a complete bounded wall.

The exact standard-library computation ran once and exited 0 on 2026-09-09 at 11:35:29 UTC. It checked 45 finite truncations against their explicit nonzero Helmholtz residuals, 270 polynomial identities, 8775 angular Taylor coefficients, 273 disk moment coefficients and five tests of the next coupled-system coefficient formula. Its 1895-byte stdout is byte-identical to CHECKS.json; stderr is empty. The infinite-order theorem is proved analytically in PROOF.md, not inferred from these finite checks.

Status: complete scoped author candidate for root-owned full fresh M82 verification. No native verifier, helper, extra agent, public export, Git, Device B or Goal operation was invoked. There were no actual failed executions or mathematical proof attempts in this small derivation; limitations and the initially uncertain sign are recorded without fabricating a failure.

Unresolved: arbitrary strict-cap saddle-trace distributions without omega_Y^2 g=0; arbitrary normal order for distributions supported on that great circle; general LG; the original coefficient-one fixed-plane physical inverse problem. The full-saddle example fails strict-cap support and is not a physical obstacle counterexample. A concrete next bounded problem is the affine-in-Y quotient system for omega_Y^3 g=0, given explicitly in PROOF.md Section 9, with no claimed solution.

```


# Complete accompanying file: RESUME.md

```text
# Resume boundary

Current scoped candidate: M82_saddle_second_transverse_annihilator_classification.

Read the complete STATEMENT.md and nine-section PROOF.md. The main theorem is the exact kernel classification within omega_Y^2 g=0, not a theorem for all saddle-trace cap distributions. The sphere frequency derivative is intrinsic and first order normal to the great circle, while sphere-normal order is zero. The nonzero family has full great-circle support, fails every strict positive z cap, is not a measure, and has no complete bounded wall.

The parent/root owns complete fresh verification. Do not invoke a native verifier, duplicate a request, export or mutate this packet without a new explicit task. No existing M81 result is a premise. The original mathematical Goal remains unsolved.

Actual exact check: run_checks.py ran check_saddle.py once with the existing bundled Python standard library; exit 0, stdout exactly CHECKS.json, stderr empty. Preserve CHECKS.json, CHECKS.stdout.json, CHECKS.stderr.txt and RUN_RECORD.json. To reproduce later, copy this whole packet into a newly authorized private replay directory, remove nothing in this original directory, and choose a new simple --output filename; the script refuses to overwrite outputs. No installation or FLINT is needed.

The manifest base is this private directory. CHECKSUMS.sha256 excludes only itself. freeze_packet.py --check is read-only and checks both every listed hash and the exact final file set. Do not add a check log to this frozen directory; capture any future log outside it in an explicitly authorized new namespace.

If a new mathematical task is authorized, one concrete unresolved next step is A=a0(X,z)+Y a1(X,z), where L0=partial_X^2+partial_z^2+k^2 and

    z L0 a0+2 a0,z-4X a1=0,
    z L0 a1+2 a1,z-2X L0 a0-4 a0,X=0,
    X L0 a1+2 a1,X=0.

This corresponds to omega_Y^3 g=0 after exact saddle division. Equation (15) supplies the checked general coefficient formula. Existence/classification, compatible sphere-distribution support and strict-cap exclusion for this coupled system are all unproved here. Do not turn it into an automatic unbounded research loop.

```


# Complete accompanying file: run_checks.py

```python
"""Capture the actual bounded standard-library check, never overwrite."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, sys
root=Path(__file__).resolve().parent
names=['CHECKS.json','CHECKS.stdout.json','CHECKS.stderr.txt','RUN_RECORD.json']
assert all(not (root/n).exists() for n in names)
start=datetime.now(timezone.utc).isoformat()
command=[sys.executable,'-B',str(root/'check_saddle.py')]
proc=subprocess.run(command,cwd=root,capture_output=True)
for n,b in [('CHECKS.stdout.json',proc.stdout),('CHECKS.stderr.txt',proc.stderr)]:
    with (root/n).open('xb') as f:f.write(b)
record={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
    'command':command,'actual_exit_code':proc.returncode,'native_or_helper_invoked':False,
    'stdout_sha256':hashlib.sha256(proc.stdout).hexdigest(),'stdout_bytes':len(proc.stdout),
    'stderr_sha256':hashlib.sha256(proc.stderr).hexdigest(),'stderr_bytes':len(proc.stderr),
    'script_sha256':hashlib.sha256((root/'check_saddle.py').read_bytes()).hexdigest()}
with (root/'RUN_RECORD.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps(record))
if proc.returncode:raise SystemExit(proc.returncode)
assert proc.stdout==(root/'CHECKS.json').read_bytes()
assert json.loads(proc.stdout)['all_checks_passed']

```


# Complete accompanying file: RUN_RECORD.json

```text
{
  "started_at_utc": "2026-09-09T11:35:28.736227+00:00",
  "finished_at_utc": "2026-09-09T11:35:29.005012+00:00",
  "command": [
    "C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\python\\python.exe",
    "-B",
    "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c013_saddle_exploration\\check_saddle.py"
  ],
  "actual_exit_code": 0,
  "native_or_helper_invoked": false,
  "stdout_sha256": "858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a",
  "stdout_bytes": 1895,
  "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "stderr_bytes": 0,
  "script_sha256": "76aaab3e25b291a18a6a7e867fad20125c7f647fdc411a95d8b14b313591b3a0"
}

```


# Complete accompanying file: SOURCES_AND_SCOPE.md

```text
# Sources and read scope

This is a fresh local derivation prompted by root's explicit restricted quotient A(p,z) for the saddle y1^2-y2^2 and its uncertain sign. The surrounding task context includes the still separate M81 graph packet and the original fixed-plane obstacle problem. No M81 candidate or verifier verdict is a mathematical premise of this packet; no private history is misrepresented as unseen.

No literature search, external network request, third-party PDF/HTML/full-text download, Rethlas request, helper request or further agent was used in this bounded task. No public primary theorem is being attributed without reading. There is therefore no third-party text to export or source download to hash.

The elementary foundations used here are: the one-variable holomorphic identity theorem and its successive application to a real product box; convergent entire Taylor expansions and Cauchy coefficient bounds; differentiation of compact distributional Fourier pairings; the ordinary divergence theorem on a disk; elementary circle/disk moments by polar integration and integration by parts; uniqueness for a regular linear ODE away from S=0; and smooth spherical-harmonic completeness/Fourier injectivity for compact-sphere distributions. Their precise roles, signs, normalizations, order assumptions and relevant arguments are given in PROOF.md. No Paley-Wiener converse, moving-boundary Dirichlet theorem, Bessel asymptotic, support-convolution theorem or unproved global common-factor result is imported.

The convergent series Phi_k could be related to a standard special function, but no such name, identity or zero asymptotic is needed as a premise. The disk integral and its normalization are derived directly by moments. The claim about positive real zeros is only simplicity and discreteness, proved by the displayed ODE; the packet makes no unsupported claim about their number or locations.

The complete standard-library source and genuine stdout/stderr are included. The recorded Python executable is the already installed bundled runtime. Counts are exact rational polynomial/moment tests; no claim of independent native or formal proof verification is made. Root may submit the complete statement, full proof and these full supporting records to its separate fresh verifier after reading them.

All new files are original work in .runtime/c013_saddle_exploration/. The freeze script uses this directory as its manifest base, covers every final file except CHECKSUMS.sha256 itself and writes no self-referential receipt. Earlier frozen author or verifier namespaces and public materials remain unchanged.

```


# Fresh complete verification boundary

Perform one complete fresh verification of M82_exact_saddle_affine_classification_and_whole_wall_exclusion. Accept or reject the entire supplied frozen STATEMENT.md with the complete nine-section PROOF.md and all twelve full accompanying files. No M81, M80, author, preparer, helper or previous PASS is an accepted premise. Do not sample the proof, audit only a difference, or replace the author's argument silently. All four numbered statement groups and the precisely limited Section 9 next-system claims are in scope.

The exact frozen author name M82_saddle_second_transverse_annihilator_classification remains unchanged in its CHECKS.json and RESUME.md. The root-selected request identifier is M82_exact_saddle_affine_classification_and_whole_wall_exclusion. This is a disclosed transport/catalog name mapping for the identical mathematical statement and proof, not a mathematical amendment. The author's 13-row checksum and every original byte are preserved. Root has fully read the final statement, proof, both check/run sources, freeze writer and all actual records. This is a report of reading, not a prior fresh acceptance.

Check all k>0 and every complex c, treating c=0 separately. Keep the physical coordinates X=(y1+y2)/sqrt(2), Y=(y1-y2)/sqrt(2), z orthonormal, so the original saddle y1^2-y2^2 is z=2XY and Delta=partial_X^2+partial_Y^2+partial_z^2. The auxiliary p=y1+y2,q=y1-y2 coordinates have a different factor-two Laplacian. Check all coordinate changes and the minus sign in p A_z-2z A_p=0, equivalently X A_z-z A_X=0.

Group 1: verify complete classification of EVERY entire Helmholtz W with W_YY=0 and zero trace on ANY nonempty real open saddle patch. Prove real-open-to-entire identity, global affine dependence W=B+YC, the identities at X=0 and z=0, entire division without a hidden pole, and the quotient A(X,z) independent of Y. Check the exact PDE coefficient equations, complex u=X+iz,v=X-iz invariance, diagonal Taylor coefficients, Cauchy bounds giving an entire F(S) globally, and the full ODE 4S F''+8F'+k^2 F=0. Verify the convergent recurrence b_(n+1)=-k^2 b_n/[4(n+1)(n+2)], exhaustion and uniqueness, c=W_z(0), and the converse at every real and complex point. No positive-definite moving-domain theorem, approximate paraxial argument or assumption on a general quotient is allowed to replace these derivations. A general saddle quotient can depend on Y.

Group 2: verify the exact intrinsic angular functional G_{k,c}, including BOTH terms, every sign and coefficient. Pairings are bilinear with positive Fourier sign. The circle parameter measure dtheta is ordinary unit-circle arclength; d sigma_C=dtheta/(2pi) is the separately displayed normalized version. The disk normalization is ordinary area pi k^2, not sphere area. Check disk moments, the entire disk transform and the distributional divergence/Green formula for w=(i partial_s+2 partial_xi partial_eta)a with a=c/(pi k^2)1_Bk delta_0(eta). Check that derivative-of-test-function signs are consistent with delta-prime signs and that the parameter derivative satisfies d/dt f(k omega(theta,t))|0=k partial_eta f. Do not treat this angular first-order curve-normal distribution as a sphere-normal derivative or as a surface density.

Verify exactly that the ambient radius-k pushforward has sphere-normal order zero and obeys (k^2-|xi|^2)w=0. Verify W_G equals the entire classified wave, has the actual all-point saddle trace, and is nonzero exactly when c!=0. Check support equals the FULL great circle omega_Y=0, including both omega_z poles, with a local test at all nonpolar arcs and closure at the poles. Check exact first angular normal order and the non-measure proof: psi_n=omega_X sin(n omega_Y) has sup norm <=1 but G(psi_n)=2cn/k^2. Do not insert hidden finite-measure or finite-atom assumptions.

For arbitrary finite-order angular distributions, verify BOTH implications omega_Y^2 g=0 iff W_g,YY=0, including differentiation, k scaling and Fourier injectivity for compact-sphere distributions. Check the harmonic/polynomial moment argument and the necessary convergence in every smooth seminorm; arbitrary distribution order along the circle is allowed before classification. The multiplication equation is stronger than set support on the great circle: verify the explicit second t derivative countertest to the latter implication. The one-complex-dimensional kernel claim must exhaust all distributions obeying the multiplication equation, not just smooth densities or derivative atoms selected in advance.

Group 3: the strict-cap conclusion is only within that annihilator class, with supp g contained in {omega_z>=a} for some a>0. Verify separately empty support if a>1 and a smooth cutoff to omega_z>=a/2 otherwise. Justify every finite-order distribution seminorm, the polynomial-in-t factor and exponential decay on x=(0,0,it). Check Phi_k(-t^2)>=1 for all t>0 and hence |W(0,0,it)|>=|c|t. This excludes c!=0 at every finite tangential order. The assertion is not full saddle-trace injectivity for all cap distributions. No unspecified nonunit vector is involved in the final cap statement.

Group 4: verify ALL real zero points of the classified wave. Positive real zeros of Phi_k are simple by regular ODE uniqueness and have no finite accumulation; no unproved zero asymptotic or exact Bessel-zero claim is imported. The real zero set is exactly the union of Q=0 and the cylinders X^2+z^2 in Z_k. Check both gradient formulas and that intersections are precisely singular real zeros, all other real zeros are regular in the stated nonzero-gradient sense, and the vertex derivative is c. For c=0 all zeros are singular.

Independently verify the stronger whole-boundary exclusion for ANY nonzero entire W with W_YY=0, even without Helmholtz or a saddle trace. The real bounded set Omega is nonempty and open, and need not be smooth or connected. Check that an interior W!=0 point exists by analytic identity, that the containing Y-line component has two distinct finite boundary endpoints, and that a nonzero affine complex function cannot vanish at both. Do not tacitly assume regular zeros, connected boundary, spectral simplicity or convexity. This must rule out assembling saddle and cylindrical zero pieces into any complete bounded zero wall.

Section 9 is also explicitly in scope. Verify the claim that omega_Y^3 g=0 implies W is quadratic in Y and that exact saddle trace then gives an entire quotient A=a0(X,z)+Y a1(X,z), including the apparent X=0 divisibility issue rather than dividing by X without proof. Verify the displayed all-j coefficient identity (15) for a finite polynomial quotient, with correct endpoint conventions a_j=0 outside its degree range. The actual finite tests cover five chosen quotient cases m=0,...,4; they check only this identity. No solution, existence, classification or strict-cap exclusion for the omega_Y^3 class, or for arbitrary normal order, is asserted. Check the three-equation specialization in RESUME.md against (15).

Reconstruct and run the supplied standard-library exact calculations in a NEW verifier-private writable directory without modifying the frozen source. Read the complete code and real stdout/JSON/stderr first. Recompute all 45 truncation cases for k=1,3/2,2 and N=0,...,14 against their explicitly NONZERO exact residual k^2 a_N Q(X^2+z^2)^N; all 270 polynomial assertions; all 8775 angular Taylor coefficients through total degree 24; all 273 disk moment coefficients; and all five next-system identity tests. Check every count, coefficient, normalization and actual asserted equality. These finite checks are not interval numerical proofs or a substitute for the convergent all-order analytic argument. Complex c follows by exact linearity, not by a sampled complex-amplitude computation.

Actual author check execution was once, exit 0, with CHECKS.stdout.json byte-identical to CHECKS.json and empty CHECKS.stderr.txt. No actual failed author proof or solver execution occurred in this small packet. Preserve that truth; do not manufacture failure records. Separately, earlier pending-preparer source discovery observed an absent directory before the author wrote it, and root initially tried nonexistent generic filenames REPRODUCE.md/SOURCES.md/FAILURES.md before reading the correct actual manifest-named records. Those are timing/read-path observations, not failures of the author mathematics. They do not amend the frozen FAILURES_AND_LIMITS.md.

Review all standard foundations and their exact roles. No new literature retrieval or primary download was used by the author; do not infer source reading or a theorem from hashes. The elementary analytic, distributional, disk Green/moment, ODE and harmonic-completeness arguments are given in full at their stated scopes. There is no reliance on Paley-Wiener, an accepted M81 candidate, or a Bessel asymptotic. If any asserted elementary implication still needs justification, identify it explicitly.

The original coefficient-one single-plane fixed-k,d inverse obstacle problem remains unresolved. The explicit nonzero saddle spectrum is NOT strict-cap, is NOT a finite measure, and yields NO complete bounded zero boundary. No outgoing physical total field, second obstacle or equal far field was supplied. The restricted whole-wall theorem must not be promoted to the original all-obstacle theorem. Return one full native verdict for the exact complete frozen statement and proof, reporting real errors/gaps and preserving the boundary between proved restricted classification, the exact opposing construction, the checked next-system identity and open larger classes.



Use AGENTS.md to verify the above proof for the statement.