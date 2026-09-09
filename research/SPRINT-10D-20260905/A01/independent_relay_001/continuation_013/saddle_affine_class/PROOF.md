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
