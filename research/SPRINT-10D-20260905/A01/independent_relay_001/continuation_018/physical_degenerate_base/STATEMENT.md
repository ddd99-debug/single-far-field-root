# Exact complex two-wall starting configuration — AUTHOR_ONLY

This is an auxiliary-incidence physical configuration for testing the geometric realization/continuation step. It is not a counterexample to the original single-plane conjecture, not a general uniqueness theorem, and has not received fresh verification.

Let k>0. Put

    t = (-15 + sqrt(160*pi^2 - 375))/4,
    a = -pi + sqrt(pi^2+t),   b=a+2*pi.

Let Y0=1/sqrt(4*pi) and let Y3 be any nonzero real spherical harmonic of degree three (for example the L²-normalized zonal harmonic about the target direction d). Let epsilon be a nonzero real number. With real spherical Bessel functions j_l,y_l and outgoing h_l=j_l+i*y_l, define

    phi_l(r)=y_l(a)*j_l(r)-j_l(a)*y_l(r),  l=0,3,
    eta_l=y_l(a)-i*j_l(a),
    U(x)=phi_0(k|x|)*Y0 + i*epsilon*phi_3(k|x|)*Y3(x/|x|),
    v(x)=eta_0*j_0(k|x|)*Y0
         +i*epsilon*eta_3*j_3(k|x|)*Y3(x/|x|),
    s(x)=i*j_0(a)*h_0(k|x|)*Y0
         -epsilon*j_3(a)*h_3(k|x|)*Y3(x/|x|).

The claim is: 0<a<1; the distinct balls D_a=B_(a/k) and D_b=B_(b/k) are admissible; U=v+s is the same exact sound-soft total field on both exteriors, with s outgoing. Both entire spherical boundary components are zero surfaces, and the complex normal derivative of U is nowhere zero on either. The common far field is

    F(hat_x)=(j_0(a)*Y0-epsilon*j_3(a)*Y3(hat_x))/k,

which is not identically zero. The annular Dirichlet eigenspace at k² has real dimension at least eight. The incident v has an L² density supported in spherical harmonic degrees 0 and 3, so it is not the coefficient-one plane wave and cannot substitute for the original input.

The proposed use is to test the *full physical linearized two-wall compatibility equation* in PROOF.md at an explicit degenerate configuration with a genuinely complex field and nowhere-vanishing normal derivatives. No continuation to the single plane is asserted. The first missing construction step is existence of a regular real shape solution for the prescribed incidence variation; a formal equation does not prove it.
