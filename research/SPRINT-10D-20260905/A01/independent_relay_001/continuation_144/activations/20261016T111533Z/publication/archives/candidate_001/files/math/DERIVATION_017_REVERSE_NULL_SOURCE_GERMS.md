# Reverse transport of the actual first-exit germ on a transverse null strip

AUTHOR_RESEARCH. Same C144 activation. This is a conditional source-germ enlargement calculation, not T_QN, not a complete forward Green-chain successor, and not a review request. It uses the actual mixed output of C143 packet005. It does not follow merely from a positive tube about an auxiliary separator.

## Statement being established and its extra hypothesis

Assume the exact hypothetical same-data T_QN pair. Keep the original first contact Y_*=(z_*,b,i b) and the full actual two-sign germ U_* from005. Let a be an ORIGINAL Gamma_D source with q_(Y_*)(a)=0. In the source plane put

    n=(Re Y_*-a)/b,  e_3=(0,0,1),

and choose a real unit vector t perpendicular to n,e_3. The circle identity gives |n|=1. Impose, for THIS calculation only,

    nu_D(a).n>0.                                      (T0)

For every compact interval 0<h_0<=h<=h_1<1 whose upper end is initially inside the supplied U_* ball, the calculation below gives a chain of full three-complex-variable source germs along

    v_h=a+h(Y_*-a).

The chain starts at the same U_* label and agrees on its physical-side overlaps with the original actual D field. Its finite radii and norms are obtained by the explicit estimates below. In particular it can pay a source point of this ray outside the original U_* ball when such a point is chosen in the compact interval. It does not reach h=0, does not supply an ambient germ at a, and does not cover a first-contact point with nu_D(a).n=0. These omissions are not extra hypotheses on T_QN itself.

Both U_+ and the full sharp U_- are transported, starting from their already supplied distinct physical labels. No conjugation of a point on the Wick slice is substituted for full sharp.

## 1. Null coordinates and the actual side germ

Translate a to zero for this calculation only. Use

    v=a+(zeta/2)(n+i e_3)+(eta/2)(n-i e_3)+w t.

Then

    (v-a)^2=zeta eta+w^2,
    Delta+kappa^2=4 partial_zeta partial_eta+partial_w^2+kappa^2.  (T1)

The ray has zeta=2bh, eta=w=0. Write an original real source as

    x=a+xi n+tau t+v_3 e_3.

The exact target-source square is

    q=xi^2+tau^2+v_3^2+zeta eta
        -(zeta+eta)xi-i(zeta-eta)v_3-2w tau+w^2.         (T2)

For real zeta=2bh and eta=epsilon>0, w=0, the real disk of the target has center a+(zeta+epsilon)n/2 and radius (zeta-epsilon)/2. For sufficiently small epsilon it lies strictly inside the first source-free disk, with a positive gap at a. Thus the ORIGINAL full formula

    A_+(zeta,w)=p(v)-integral_GammaD Phi_+(v-x)q_D(x)dS_x,
    A_-(zeta,w)=p^-(v)-integral_GammaD Phi_-(v-x)bar(q_D(x))dS_x   (T3)

at eta=epsilon uses the same physical principal roots. This is the actual sound-soft source q_D, not a density chosen for the strip. In its original two-layer form it is -D p-S q_D+S partial_nu p; reduction to (T3) is only on the paid exterior germ. No moved source value is assigned -p.

For a real source with v_3=0, the first-contact disk condition is

    xi^2+tau^2-2b xi>=0.

Consequently (T2) at eta=epsilon,w=0 gives

    q >= [1-h-epsilon/(2b)](xi^2+tau^2)+2bh epsilon.    (T4)

For v_3!=0 its imaginary part is -(2bh-epsilon)v_3. There is no original-source zero on this side. In physical Wick coordinates these targets also lie strictly inside the causal past of Y_*. Near the upper end,005 identifies (T3) with U_* on full neighborhoods. This supplies the initial label match; it is not inferred from equal scalar values on a curve.

## 2. A parabolic full-complex side neighborhood

The extra transversality(T0) makes Gamma_D a smooth graph

    xi=f(tau,v_3),
    f(0,0)=0, f_tau(0,0)=0, f_v3(0,0)=m=-nu_3/nu_n,

with fluid on the side xi>f. Because the first open disk is D-free,

    f(tau,0)<=b-sqrt(b^2-tau^2)
                 <=tau^2/(2b)+C tau^4.                (T5)

The first inequality concerns the local graph near a, not a global convexity assumption on D. Smoothness also gives

    f(tau,v_3)=f(tau,0)+m v_3+O(|v_3|(|tau|+|v_3|)).   (T6)

Fix zeta in the real compact interval I=[2bh_0,2bh_1]. Enlarge I slightly inside (0,2b) before selecting any constants, so the later complex discs also have their real parts in this enlarged interval. At eta=epsilon,w=0, use Im q=-(zeta-epsilon)v_3 to control |v_3|. Subtract m Im q from Re q. Equations(T5)-(T6), with h_1<1 (or the slightly enlarged upper endpoint), give, after decreasing the fixed graph patch and epsilon_0,

    |q| >= c[epsilon+tau^2+|v_3|],                    (T7)

uniformly on that patch, zeta in I, and 0<epsilon<epsilon_0. Here is the absorption explicitly: the leading real part is at least c_1 tau^2+zeta epsilon, while the remaining possibly negative terms are bounded by C|v_3|(|tau|+|v_3|+epsilon). The exact imaginary part controls |v_3|; decreasing the patch absorbs these errors into a fixed multiple of |q|. Both xi^2 and v_3^2 have nonnegative real coefficients before this absorption. The constants may depend on nu_n^{-1}, the local C^2 graph bounds and I.

On this graph |xi|<=C(tau^2+|v_3|). Therefore

    |partial_zeta q|=|epsilon-xi-i v_3|
                      <=C[epsilon+tau^2+|v_3|].       (T8)

A complex change W in the target w changes q by W^2-2W tau. The elementary estimate 2 sqrt(epsilon)|tau|<=epsilon+tau^2 shows that this is a small fraction of(T7) when |W|<=c_w sqrt(epsilon) and c_w is small enough. A change |eta-epsilon|<=c_eta epsilon is likewise absorbed. Equation(T8) allows a complex zeta change of a fixed size d_zeta>0, independent of epsilon.

Sources outside the graph patch cause no hidden loss: on I x (Gamma_D minus that patch), the ray eta=w=0 has no incidence. Indeed

    q_(v_h)(x)=h q_(Y_*)(x)+(1-h)|a-x|^2,

and its imaginary part forces x_3=0 at an incidence; the nonnegative first term then forces x=a. The compact off-patch set consequently has a positive gap already at epsilon=0. Shrink d_zeta,c_w,c_eta,epsilon_0 to preserve that gap too.

We have thus constructed actual physical-side product neighborhoods of the form

    zeta within d_zeta of a real point in I,
    |eta-epsilon|<c_eta epsilon,
    |w|<c_w sqrt(epsilon),                            (T9)

with a common all-source lower bound |q|>=c_* epsilon. Their roots extend from the actual real-zeta side values. The target polydiscs are simply connected, so these are unique lifts of the entry roots. Roots are not being identified with later source-germ labels.

This parabolic radius estimate is the new quantitative input to the following propagation calculation. It is not an estimate for the uncomputed common correction at a far endpoint.

## 3. Actual side norms, including both phases

All target and original source positions above lie in a fixed bounded set. Choose R with |v-x|<=R there. Then |sqrt(q)|<=R and(T9) gives

    |Phi_sigma| <= exp(kappa R)/(4pi sqrt(c_* epsilon)). (T10)

In particular the holomorphic functions A_sigma on the eta=epsilon slice satisfy

    ||A_sigma|| <= C_p+
       exp(kappa R)||q_D||_(L1(GammaD))
                           /(4pi sqrt(c_* epsilon)). (T11)

The actual smooth trace from the fixed positive problem has this finite L1 norm; the same norm controls its full sharp. No future source norm is introduced. Differentiating the complete kernel, or using Cauchy on smaller product neighborhoods, also pays actual source derivatives. All original-wall angular modes remain in the integral.

The estimate uses the complete kernel Phi_sigma on its supplied entry sheet. Neither the C part nor the original p_sigma is discarded. The initial U_* norm comes separately from005's actual mixed problem, not from pointwise evaluation of(T3) at eta=0.

## 4. Explicit Goursat continuation and its radius cost

For a step starting at zeta=zeta_j, use A(zeta,w)=U(zeta,epsilon,w) from(T3), and B(eta,w)=U(zeta_j,eta,w) from the previously paid full germ. These agree at their corner by the label match. Let

    D(zeta,eta,w)=A(zeta,w)+B(eta,w)-A(zeta_j,w).

The exact integral equation for(T1) is

    U=D-(1/4) integral_(zeta_j)^zeta integral_epsilon^eta
                         (partial_w^2+kappa^2)U(s,t,w) dt ds.     (T12)

Suppose the data are bounded by M on |w|<rho and on the displayed zeta/eta discs. At |w|<r<rho put d=rho-r. The n-th Volterra term has the bound

    M (L_zeta L_eta/4)^n/(n!)^2
        sum_(j=0)^n binom(n,j) kappa^(2n-2j) (2j)!/d^(2j)
      <= M [L_zeta L_eta(1+kappa^2 d^2)/d^2]^n.        (T13)

The two factors n! come from the two ordered integrations; the w derivatives use Cauchy's inequality, and (2n)!/(4^n(n!)^2)<=1. Thus the series converges normally, solves(T12), and is bounded by M/(1-Q) whenever

    Q=L_zeta L_eta(1+kappa^2 d^2)/d^2<1.              (T14)

Uniqueness follows by applying the same estimate to the zero-data difference. This is a direct analytic estimate, not an invocation of an unspecified characteristic continuation theorem.

Take rho=c_w sqrt(epsilon), r=rho/2, and an eta disc centered at epsilon with radius 2 epsilon. It crosses eta=0. With epsilon<=epsilon_0, choose a fixed Delta>0 so that Delta<=d_zeta and

    8 Delta(1+kappa^2 c_w^2 epsilon_0/4)/c_w^2 <= 1/2. (T15)

Then L_zeta=Delta,L_eta=2epsilon gives Q<=1/2. The step length is independent of epsilon. The initial B data must cover that eta disc and |w|<rho; this is paid by choosing epsilon small enough inside the previous full germ.

## 5. A finite chain, with an explicit noncircular choice of radii

Begin at a point of the ray in the supplied U_* ball. Fix I as above, with h_1<1. The geometry constants(T7)-(T9) and Delta(T15) are fixed BEFORE choosing the later continuation radii. Traverse I downward in steps of size at most Delta/2. This requires at most

    N=1+ceiling(2 length(I)/Delta)

steps. At each new center the preceding Goursat domain has a zeta margin at least Delta/2, an eta neighborhood of radius epsilon_j about zero, and w radius c_w sqrt(epsilon_j)/2. Taking, for example, epsilon_(j+1)<=epsilon_j/64, and decreasing the first epsilon once to fit U_*, pays the next B slice and its full closed data discs. No limiting positive radius is inferred from compactness: N is a finite explicit count and epsilon_N is a positive finite product.

If M_j is the preceding full-germ norm on the specified smaller domain, (T11)-(T14) give a finite recursive bound of the form

    M_(j+1)<=2[2 C_A(1+||q_D||_L1)epsilon_(j+1)^(-1/2)+M_j]. (T16)

Constants can be enlarged once for the original plane and the initial corner. The source value and gradient on a further smaller ball follow by the explicit remaining Cauchy margins. All dependencies are the actual005 norm, actual q_D, fixed local geometry and the finite step list.

On the eta-positive overlap the original field satisfies the same Goursat data, so uniqueness identifies the new solution with that physical-side germ. On the starting slice it is the previous U label. The full analytic identity on these open overlaps propagates the actual label through every step. The argument is repeated for the full sharp with its incoming kernel and original p^-.

For different first-contact points a, keep the resulting source labels separately unless an actual open overlap proves agreement. Compactness of a set of contact points is not used to assert gluing of different continuation branches.

## 6. What has and has not been supplied

Under(T0), this calculation pays new FULL source germs at every fixed h>0 on the chosen reverse null segment, with finite explicit radius/norm recursions. These germs lie on the old cut eta=0, where the original fixed-real-source formula was incident; they are not obtained by resetting that formula there. In strict nesting the actual first contacts are on the backward arc, so near Y_* this direction enters the complex material side of the quartic. The mixed exterior lens alone was not a source formula on that whole ray.

No endpoint at a is obtained: the constants can deteriorate as h_0 tends to zero. No germ at a real point inside D is postulated. If nu_D(a).n=0, the graph argument(T5)-(T8) is unavailable; this file does not replace it by a compactness or genericity argument. No first-contact set is assumed finite, Morse, nonvanishing in density, or composed solely of transverse points.

Most importantly, new source germs alone are NOT a complete forward target transport. To insert them in a source-chain deformation one must still exhibit the chain, the old original-source pieces, its sides, the compensating caps and the original exterior plane charge. On those now-paid source charts the full form remains

    alpha_sigma[U_sigma-p_sigma]
      =i_( (U_sigma-p_sigma) grad Phi_sigma
                    -Phi_sigma grad(U_sigma-p_sigma))Omega.

Both layers and all root/source-label overlap terms from001 remain. A local target sphere is not substituted as a bounded core. This file supplies no endpoint product below one and excludes no new D by itself.

## First remaining transition and reproducibility

First remaining transition for this branch: turn the newly paid reverse-null source charts into one complete, correctly charged relative Green deformation reaching a forward target outside the existing005 exit neighborhood. It is not enough to cite the existence of those charts. The tangential-contact case is also retained as an explicit scope boundary, not silently added to the theorem.

Reproduce(T2) by expansion in the real orthonormal frame; derive(T5) from the same original closed first disk; use the exact imaginary part in(T7), then perturb(T2) to obtain(T9). Expand the double Volterra integral to obtain(T13); the finite recursion in section5 supplies the actual radius and norm accounting. Carrying sources are the complete C143 packet005 first-disk geometry and full mixed germ, packet002/C048 actual q_D/Green/sharp foundation, and001's Green conventions. No external theorem, model-only verification verdict, free source density or additional physical illumination is imported.
