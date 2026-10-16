# Original-wall incidences on the complex source curtain

AUTHOR_RESEARCH. This tests a specific proposed merger of025's surviving charged period with the physical outer source system. It does not prove that the actual field is singular, or rule out other source chains. The accepted source neighborhoods in review002 remain available, with precisely their proved sizes and labels.

## 1. Actual coordinates and a proposed outgoing source face

Fix the ONE accepted same-Q apex Y=R+i B e and one actual contact A. Set n=(R-A)/B and choose t perpendicular to n,e. In the actual real wall chart write

    x=A+f(tau,u)n+tau t+u e,
    f(0,0)=f_tau(0,0)=0, f_u(0,0)=m,
    f_tautau(0,0)=k, fluid side xi>f(tau,u).

Empty-disk contact gives k<=1/B. No wall analyticity is assumed. The material-to-fluid normal at A is (n-m e)/sqrt(1+m^2).

Use the complex source coordinates already paid in review002:

    v=A+(zeta/2)(n+i e)+(eta/2)(n-i e)+w t.

Then q_Y(v)=-(2B-zeta)eta+w^2. Fix a=2Bh with 0<h<1 and d=2B-a>0. One concrete path on this complex null surface is

    zeta=a, w=i s, eta=-s^2/d,                    (N1)
    v_s=A+((a-s^2/d)/2)n+i((a+s^2/d)/2)e+i s t.

Here s is real and small. The point v_0 is on the accepted real null curtain. Its full holomorphic source neighborhood already pays v_s for sufficiently small s. Formula(N1) alone gives no larger field domain.

## 2. Two new ORIGINAL-wall incidences

For an original real source x=A+xi n+tau t+u e, direct calculation gives

    Re q_(v_s)(x)=xi^2+tau^2+u^2-(a-s^2/d)xi-2B s^2/d,
    Im q_(v_s)(x)=-(a+s^2/d)u-2s tau.             (N2)

In particular q_(v_s)(A)=-2B s^2/d<0 for s!=0. On the imaginary-zero plane,

    u=-2s tau/(a+s^2/d).

Put tau=s rho and use the ACTUAL C^2 wall graph. With

    c=1-a k/2 >=1-h>0,

the real part restricted to the wall, divided by s^2, converges in C^1 on bounded rho intervals to

    c rho^2+2m rho-2B/d.                         (N3)

The roots are distinct:

    rho_+ =(-m+sqrt(m^2+2B c/d))/c,
    rho_- =(-m-sqrt(m^2+2B c/d))/c.

For every sufficiently small nonzero s, the implicit function theorem therefore gives two actual wall points x_+(s),x_-(s), with

    tau_+/-=s rho_+/-+O(s^2),
    u_+/-=-(2/a)s^2 rho_+/-+O(s^3),
    xi_+/-=s^2[(k/2)rho_+/-^2-(2m/a)rho_+/-]+O(s^3). (N4)

The stated remainders use the supplied C-infinity wall, and constants may depend on this fixed positive h. The determinant of the original-wall map (tau,u) -> (Re q,Im q) at these points is

    -2a s(c rho_+/-+m)+O(s^2)
      =-/+ 2a s sqrt(m^2+2B c/d)+O(s^2),          (N5)

so these are transverse original-wall incidences for s!=0. This assertion is local near A; it does not exclude additional incidences elsewhere on the original wall.

The opposite signs in(N5) do not make the full Green contributions cancel. They locate the endpoints of a local negative-real-root cut on the original wall. The actual densities there are q_D^sigma(x_+/-)=q_D^sigma(A)+O(s); no independent density is introduced and no nonvanishing assumption on q_D(A) is made.

## 3. The full term that such a source-face transition must retain

Use alpha_sigma[f]=f partial_nu Phi_sigma-Phi_sigma partial_nu f on the original wall, with the orientation and physical outer cap already fixed in025. For the total field U_sigma,

    U_sigma|Gamma_D=0,
    alpha_sigma[U_sigma]=-Phi_sigma q_D^sigma dS. (N6)

For s_sigma=U_sigma-p_sigma the COMPLETE expression is

    alpha_sigma[s_sigma]
      =-p_sigma partial_nu Phi_sigma
       -Phi_sigma(q_D^sigma-partial_nu p_sigma).  (N7)

Thus imposing the actual zero wall leaves the original normal source in(N6), and the scattered expression keeps both Green terms. The original translated/rotated p factors from review002 are unchanged.

For a root flip r -> -r, r^2=q, write

    C(q)=Phi_sigma(r)-Phi_sigma(-r)=cos(kappa r)/(2pi r),
    partial_nu C=-(cos(kappa r)+kappa r sin(kappa r))
                                  partial_nu q/(4pi r^3).

The complete cut difference is therefore

    Delta alpha_sigma[U_sigma]=-C(q)q_D^sigma dS,
    Delta alpha_sigma[s_sigma]
      =-p_sigma partial_nu C-C(q)(q_D^sigma-partial_nu p_sigma). (N8)

At the two nearby incidences,

    partial_nu q=-a(1-i m)/sqrt(1+m^2)+O(s),       (N9)

which is nonzero for small s. Thus the derivative-layer cut term is present even at a point where the total trace is zero. These are kernel-root differences for a FIXED actual source label; they do not describe or identify a source-field label jump.

## 4. What this calculation pays and where this proposed step stops

The full accepted germ at v_0 already continues to the portion of(N1) inside its actual neighborhood. New incidences(N4) there do not imply a field singularity: the continued field has been supplied independently by the reverse Goursat construction. Conversely, absence of a singularity on that paid portion does not extend its holomorphic radius.

The proposed next operation was to follow(N1) out of the paid neighborhood and use the original real-wall Green formula to identify the next source face, ultimately joining the period in025 to the physical outer cap. Equations(N2)-(N5) show why that proposed payment is unavailable: the original wall is already incident along this path, at two explicit actual points, for every sufficiently small nonzero s. A branch choice in that original formula requires the cut faces(N8), their overlap primitives and the continued actual source label. The old principal-source-gap argument does not apply there. No deformation of the C-infinity wall density to a complexified wall is licensed.

This is an exact failure of the proposed ORIGINAL-SOURCE-GAP justification, not proof that a same-label continuation through these points is impossible. The first unpaid face remains the portion of the complex curtain outside the supplied holomorphic source neighborhood, with its complete field value/normal trace and the cut compensation(N8). The actual lower-base trace i(nu.e)q_D from024 and the scattered period -p from025 remain in the full system.

No new successor, endpoint estimate, arbitrary-period classification or T_QN proof is asserted. This local diagnostic is not proposed for independent review. A subsequent carrying step must supply a genuinely new domain of the same field, or a direct two-wall constraint on the retained period, rather than declaring these original-wall incidences absent.

Dependencies: the complete accepted review002 actual-contact chart and root/field match;024 for the distinction between real trace bounds and complex radii;025 for the precise charged period being transported; the displayed elementary differentiation and C^2 implicit-function computation. No external theorem beyond ordinary IFT, no new loading, and no author-side verification are used.
