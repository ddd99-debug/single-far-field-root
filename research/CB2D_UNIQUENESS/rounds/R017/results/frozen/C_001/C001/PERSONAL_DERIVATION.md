# C001 independent derivation — finite coordinate transfer and actual sheared-wall response

INDEPENDENT FIRST AUTHOR DRAFT, frozen with the accompanying manifest. RH_MODE=RETHLAS_ONLY. TERMINAL_DUAL_TRACK. No P/main/R current draft has been read. This file is not blueprint_verified.md. Original k,d, unit amplitude, both real phases, all sources and complete kernels are retained. No old source-zero certificate is a premise.

## 1. Normalization and first concrete construction

Use y=k O^T x, Oe1=d, without translation or amplitude modification. All constructions below use k=1 and p=e^{ix1}; pull physical lengths back by 1/k. Original 2D far-field normalization is unchanged. Physical normal-source L2 norms acquire sqrt(k).

The first proposed mechanism is conformal transport of an exact annular zero pair. Let A0={a<|z|<b}; let R solve R''+r^-1 R'+(1-m²/r²)R=0, R(a)=R(b)=0, m>=1. Define phi=(R cos(m theta),R sin(m theta)). No assertion that these are the COMPLETE kernel is made here; the obstruction applies already to the selected two fields.

Let f be holomorphic and one-to-one on a neighborhood of cl(B_b), with f' nowhere zero. D=f(B_a), Omega=f(B_b) are legal strictly nested smooth Jordan materials. The concrete finite map f(z)=z/(1-epsilon z), 0<epsilon b<1, sends each B_r to the disk with center c_r=epsilon r²/(1-epsilon² r²) on the first axis and radius rho_r=r/(1-epsilon² r²). Its pole is outside the outer material; it is a coordinate-map pole, not a physical fluid source. The transported eigenfields themselves have no singularity in the physical shell. This is an eccentric, finite deformation, not a C4 perturbation.

## 2. Exact conformal body obstruction

For v_j(f(z))=phi_j(z), the chain rule gives

    (Delta_y+1)v_j(f(z))=(1-|f'(z)|^-2) phi_j(z).

Both zero walls survive, but the physical Helmholtz equation does not. Since R is not identically zero on any interval and cos/sin have no common zero, vanishing of BOTH body residuals forces |f'|=1 on a dense open set and then everywhere. Cauchy–Riemann, or Delta log|f'|=0 followed by local polar differentiation, makes f' constant: f is a rigid Euclidean motion. Thus the exact eccentric map fails the homogeneous shell test before source matching or spectral truncation. Keeping the displayed body term is mandatory.

This is an exact obstruction to this proposed construction, not N2[2]. It does not exclude general shape changes followed by full PDE correction.

## 3. Nonlinear scalar-amplitude repair also fails to create a nonsymmetric shell

Permit a single real C² amplitude A(z), not assumed nowhere zero, and set v_j(f(z))=A(z)phi_j(z). Suppose both v_j solve the physical homogeneous equation and are not identically zero. Pulled back, their equations are

    2 grad A.grad phi_j + [Delta A+(|f'|²-1)A]phi_j=0.       (3.1)

Multiply j=2 by phi1 and subtract j=1 times phi2. Since

    phi1 grad phi2-phi2 grad phi1=(m R²/r)e_theta,

we get (2m R²/r²) A_theta=0. Radial ODE uniqueness makes the zeros of R isolated; continuity then gives A_theta=0 EVERYWHERE, including the nodal circles. Hence A=A(r).

On any radial interval where A R!=0, (3.1) says |f'(re^{i theta})|² is radial. Such an interval exists by the nontriviality assumption. Put g=f'. Because f is conformal on the full disk, g is zero-free and has a holomorphic logarithm there. h=log|g| is harmonic. A radial harmonic function on the indicated ring is c log r+d. Its conjugate has period 2pi c; since log g is single-valued on the disk that period is zero, hence c=0. Thus |g| is constant on an open ring. Differentiating a local holomorphic g, or the open mapping argument proved by Cauchy–Riemann, forces g constant on the disk. Therefore f is affine and both walls remain concentric circles (possibly scaled/translated).

No division by a normal trace, physical source, A at a zero, or R at a zero was used globally. Division was confined to a nonempty radial interval where A R!=0, after which holomorphic continuation gives the global conclusion. A common nonsingular constant real GL2 change of the two fields commutes with the calculation and does not change the conclusion.

If f is defined only on the shell, the disk logarithm argument is unavailable. Then radial |f'| implies f'=c z^n with integer n, and univalence/single-valuedness leaves affine or inversion cases; both still map concentric circles to concentric circles, with inversion interchanging the boundary ordering. That extension is not needed for the concrete disk-defined mechanism.

The first false line in the proposed amplitude repair is therefore: 'a real scalar amplitude can remove the conformal body forcing while preserving the two transported angular phases on a genuinely eccentric shell.' Equation (3.1) rules it out. Arbitrary matrix-valued spatial corrections are not covered; they reintroduce a full coupled PDE problem.

## 4. Required source and actual physical response closure

For any two legal nested materials, and ANY shell field w=0 on both walls with Lw=f, j=partial_nuOmega w, e=j-q_Omega, glue w to the ACTUAL outer total field. Its distributional equation is f 1_A-e delta_Sigma. The outgoing difference from the ACTUAL inner total field has equation -f 1_A+e delta_Sigma. Therefore, in the original normalization,

    F_D-F_Omega=-R_D^(vol,infinity)f+R_D^(surf,infinity)e.   (4.1)

Both real phases and the complete volume/surface operators remain. Formula (4.1) reconstructs the sign convention of fully read R015 MAIN004 §§2–6. Coefficient changes at fixed geometry cannot change its left-hand side.

For the conformal pair, the body f_j is exactly the nonzero expression in §2. The actual sources of its TWO eccentric disks must instead be recomputed independently. For a disk B_r(c),

    U(x)=exp(i d.c) sum_(n in Z) i^|n| [J_|n|(|x-c|)
          -J_|n|(r) H_|n|^(1)(|x-c|)/H_|n|^(1)(r)]
          exp(i n(arg(x-c)-arg d)),
    q(c+r e_theta)=exp(i d.c) sum_(n in Z)
          [-2i i^|n|/(pi r H_|n|^(1)(r))] exp(i n(theta-arg d)),
    F(theta)=4i exp(i(d-theta).c) sum_(n in Z)
          J_|n|(r)/H_|n|^(1)(r) exp(i n(arg theta-arg d)).    (4.2)

All integers are retained. These follow by separation, the original unit plane expansion, the Wronskian JH'-J'H=2i/(pi r), and the stated outgoing normalization. The denominator is nonzero for r>0 because simultaneous real J,Y zeros contradict their Wronskian. Numerical evaluations and their error classification are appended separately; no finite sum changes (4.2) into the exact target.

## 5. Materially different attack: nonconformal shear, actual forward fields

Let T_beta(u,v)=(u+beta v²,v) and rotate the resulting geometry through alpha=pi/5 while keeping p=e^{ix1}. Fix D=O_alpha T_1(B_3). Let Omega_beta=O_alpha T_beta(B_5), with beta in a bounded interval about 1. These are explicit analytic, and therefore C-infinity, legal Jordan interiors: T has global smooth inverse (x,y)->(x-beta y²,y) and determinant one. Both reference walls are embedded, and their images enclose the images of the disks. They are not a small C4 family. Their reflection axis is oblique to the actual d, so that reflection does not annihilate one of the original incident characters.

A sufficient strict inclusion is 3+9|beta-1|<5. Indeed T_beta^-1 T_1 maps (u,v) to (u+(1-beta)v²,v), whose norm on B3 is at most 3+9|beta-1|. The common core B1 is inside D because |T_1^-1 x|<=|x|+|x|²<3 for |x|<=1; it is also inside every admissible outer material. There are no hidden common-fluid components in this nested construction. No singular trial source is placed in fluid.

The full annular kernel is NOT asserted to have dimension two, or zero. No two eigenvectors are selected. The computation uses the two exact exterior forward equations, which remain invertible at all interior Dirichlet resonances. A spectral lower bound from horizontal sections is lambda1>=pi²/[4(25-9)] when beta=1, which is below 1 and hence inconclusive; it is not evidence of resonance or near-matching. The first working version stopped its character check at 'both reflection characters are excited.' That was insufficient. The sharper complete two-phase check below excludes this quadratic family from N2[2]. The original numerical rows remain failed-route evidence.

For the ACTUAL inner field on the outer wall put T=U_D|Sigma and J=partial_nuOmega U_D-q_Omega. The actual difference U_D-U_Omega is outgoing outside Omega, with value T and normal J, and satisfies J=Lambda_out T. Thus (T,J), computed from the actual sources on the SAME two geometries, is an honest complete Cauchy residual. It is not a free source loading or a projection onto an assumed doublet. The GL2 source-projection residual is UNKNOWN until the full annular kernel is determined. This distinction is kept in every table.

## 6. Corrected cheap screen: oblique reflection needs FOUR real directions

Suppose a nested pair is invariant under a Euclidean reflection S fixing an axis through the origin, and d and Sd are neither equal nor opposite. If the two actual far fields agree, U_D restricted to the shell vanishes on both walls. The SAME original field composed with S also vanishes there. The four REAL shell solutions

    Re U_D, Im U_D, Re(U_D composed S), Im(U_D composed S)

are linearly independent. A dependence on the shell extends throughout the own connected exterior of D by constant-coefficient unique continuation. Outside a large disk its incident part is a real combination of cos(d.x), sin(d.x), cos((Sd).x), sin((Sd).x), plus a decaying scattered part. Choose a ray whose four projected frequencies +/-d.xi,+/-Sd.xi are distinct. The large-interval mean square of this finite exponential sum is the sum of its nonzero coefficient squares; it cannot decay. Thus all coefficients vanish.

For completeness, constant-coefficient unique continuation here follows from the harmonic lift e^t u(x) in one extra real coordinate: its Laplacian is zero, its local Poisson-ball expansion is analytic, and the real-analytic identity theorem propagates vanishing over overlapping balls. No physical second incident wave was applied; reflection acts on the same original actual field, with an exactly tracked transformed incident part.

Consequently a same-data pair with this reflection has dim_R K_A>=4. This is an exact all-kernel necessary condition, not a numerical eigenvalue count. In the quadratic shear the reflection axis is at alpha=pi/5 to d, so the condition applies. The family cannot furnish N2[2]. This does not exclude a higher-multiplicity equal-data pair; nor does it turn the computed nonzero physical differences into a universal theorem.

## 7. A finite asymmetric geometry with no Euclidean symmetry

Replace the quadratic shear by

    T_(beta,gamma)(u,v)=(u+beta v²+gamma v³,v),
    D=O_alpha T_(1,1/25)(B3),
    Omega_(beta,gamma)=O_alpha T_(beta,gamma)(B5).          (7.1)

The initial outer parameters are (1,1/25). The cubic displacement from the quadratic wall reaches 5 at v=5; this is a finite geometric change. It is not evidence of a root. The new endpoint remains an actual two-parameter geometry, never a replacement physical incidence. The map is a global polynomial diffeomorphism of determinant one. Its inverse is explicit. Both domains are nonempty bounded connected Jordan interiors, with connected own exteriors. Their areas are exactly 9pi and 25pi, so their positive distinctness is not supplied by a shrinking area difference.

Here is an exact check of ALL Euclidean symmetries. Before the harmless rotation, let (u,v) be uniform in B_r and center x=u+beta v²+gamma v³ by subtracting beta r²/4. The covariance C and third-moment vector z=E[(X,Y)(X²+Y²)] satisfy

    Cyy=r²/4,
    Cxx-Cyy=beta² r⁴/16+5 gamma² r⁶/64,
    Cxy=gamma r⁴/8,
    z=(beta r⁶/256)(4 beta²+27 gamma² r², 24 gamma).        (7.2)

To check these formulas directly, odd disk moments vanish and

    E[u^(2i)v^(2j)] = r^(2i+2j) (2i)! (2j)! /
                     [4^(i+j) i! j! (i+j+1)!].           (7.3)

Equation (7.3) follows by polar integration and integration by parts of sine/cosine even powers. In z_x, the two terms linear in beta r⁴ cancel, a cancellation retained in (7.2).

Put X0=4 beta²+27 gamma² r² and Y0=24 gamma. Apart from the strictly positive factor (beta r⁶/256)²,

    det(z,Cz)= (gamma r⁴/8)
       [X0(-8 beta²+12 gamma² r²)-576 gamma²].            (7.4)

It is strictly negative when beta,gamma>0 and 3 gamma² r²<2 beta². These inequalities hold for r=3,5 along the entire finite path used below. Since Cxy!=0, its eigenvalues are distinct. A Euclidean symmetry of the material fixes its centroid and preserves C and z. The only possible nonidentity rotation commuting with a real symmetric matrix with distinct eigenvalues is a half turn; that would send the nonzero z to -z and is impossible. A reflection must have an eigenaxis of C; invariance of z would make z an eigenvector, contradicted by (7.4). Translations cannot preserve a nonempty bounded set. Thus there is no nontrivial Euclidean symmetry, for either material, at any point on the stated path.

This is a geometry screen. No annular multiplicity, normal-pair winding, source matching or inverse is inferred from it.

## 8. Complete nonconformal forcing and a second exact ansatz obstruction

The triangular map has F(v)=beta v²+gamma v³. Its pullback metric is

    A=[[1+F'²,-F'],[-F',1]], det DT=1.

For a reference field phi with (Delta+1)phi=0, the physical transported field w=phi composed T^-1 has the exact body residual

    (Lw) composed T = F'² phi_uu-2 F' phi_uv-F'' phi_u.    (8.1)

For a reference eigenfunction -Delta phi=lambda phi, add (1-lambda)phi to the right. This formula keeps every off-resonant mode. Area preservation does not remove any of these terms.

There is also a boundary obstruction to rescuing the angular pair by a common smooth real amplitude. In physical coordinates let r,theta be the pulled-back polar coordinates, and suppose

Here theta is used in local branches; its gradient is a well-defined one-form on the annulus and no zero-period or global single-valued phase assumption is made. The integer-m sine/cosine fields themselves are globally defined.

    w1=A R(r)cos(m theta), w2=A R(r)sin(m theta)

are two homogeneous solutions vanishing on both walls, with R a nontrivial radial Dirichlet eigenfunction. The current is

    w1 grad w2-w2 grad w1=m A² R² grad theta,
    div(m A² R² grad theta)=0.                            (8.2)

At a radial boundary r=r0, R'(r0)!=0 by ODE uniqueness. The coefficient of r-r0 in (8.2) is

    2m A_boundary² R'(r0)² grad r.grad theta.

Hence it vanishes. No division by A or normal traces is made. If grad r.grad theta is nonzero on an open boundary arc, then A_boundary=0 there, so BOTH w_j have zero Dirichlet AND normal traces on that arc. Zero extension across the arc is a weak homogeneous Helmholtz solution, then smooth/analytic by the harmonic-lift argument; vanishing in its open zero side forces w_j=0 throughout the connected shell. This contradicts the intended nontrivial pair.

For the triangular shear,

    grad r.grad theta = r^-1 e_r^T A e_theta
       =r^-1[-F'² cos(theta)sin(theta)-F' cos(2theta)].     (8.3)

At theta=pi/2 it equals F'(r)/r=2 beta+3 gamma r>0. It remains nonzero on an open arc. Therefore this common-amplitude transplanted doublet cannot give any nontrivial physical homogeneous pair on the actual asymmetric shear shells. This is an exact local obstruction, distinct from the conformal bulk argument. It treats zeros by open-arc Cauchy continuation rather than dividing by them.

The new actual forward computation does NOT use this impossible ansatz. It solves the exterior problems afresh. Arbitrary spatial matrix corrections, the actual full annular kernel and general two-phase solutions are not excluded by (8.2)–(8.3).

## 9. Direct physical finite step, without an assumed annular spectrum

On each actual material, compute its actual q from the full combined source equation

    (1/2 I+K'-i V)q=partial_nu p-i p.                     (9.1)

Here V is the single layer with Phi=(i/4)H0^(1), K' is its average normal derivative with the material normal, and both are full boundary operators. It follows from Vq=p and (1/2 I+K')q=partial_nu p. Conversely, the homogeneous combined equation yields an interior impedance problem: the imaginary part of Green's identity gives zero boundary trace, then both Cauchy traces zero and the field zero. The exterior outgoing Dirichlet uniqueness and the single-layer jump then give q=0. Compactness/Fredholm on a smooth wall gives invertibility. Interior Dirichlet eigenvalues are retained; none is divided out.

The exact fields and output are

    U_D=p-S_D q_D, U_Omega=p-S_Omega q_Omega,
    R(theta)=-int_Gamma e^-i(theta.y) q_D ds
             +int_Sigma e^-i(theta.y) q_Omega ds.          (9.2)

These are recomputed for every changed geometry, with both real phases and physical arclength. The unknown complete annular kernel is never replaced by two numerical vectors. Its dimension, all common normal zeros, and the GL2 source-projection residual are reported UNKNOWN.

The actual restriction U_D|A is homogeneous but has the retained outer value T, so it is NOT declared a Dirichlet eigenfunction off a root. If one wants a zero-wall representation, choose a complete smooth collar lift ell of T, zero near the inner wall, and put w=U_D-ell. Then

    f=Lw=-Lell,
    e=partial_nuOmega w-q_Omega=J-partial_nuOmega ell,
    R=R_D^(vol,infinity)(Lell)
       +R_D^(surf,infinity)(J-partial_nuOmega ell).        (9.2a)

Every lift derivative, full body forcing and full conormal remain. Their numerical enclosure is UNKNOWN. The direct two-forward-solve route avoids introducing this auxiliary representation; it does not set its body residual to zero.

For a real displacement of the OUTER wall with normal speed h, differentiating its zero Dirichlet condition gives the outgoing Euler derivative with boundary value -h q_Omega. Thus the derivative of R is the full outgoing response to +h q_Omega. For beta and gamma controls,

    h_beta=v² (O_alpha e1).nu,
    h_gamma=v³ (O_alpha e1).nu.                            (9.3)

No auxiliary physical incident wave is used. The source q is the original actual source; the derivative field is a mathematical shape derivative.

The numerical implementation uses the combined potential (D-iS)mu for this outgoing boundary datum. Its equation is (1/2 I+K-iV)mu=h q, and its far field is

    F_der(theta)=-i int (theta.nu+1)mu exp(-i theta.y)ds.   (9.4)

The N512 derivative selected ONE finite step in the scaled (25 beta,125 gamma) coefficient metric:

    delta_beta=-0.01198414029589928,
    delta_gamma=-0.007632510416286908.                     (9.5)

The frozen decimal endpoint is beta=0.9880158597041008, gamma=0.03236748958371309. The stored doubles specify the numerical geometry; for an exact legal geometry one may take the displayed decimals as rational numbers. Their double-versus-rational discrepancy is not an exact response error certificate. Higher-resolution comparisons keep the SAME chosen endpoint, not a reoptimized one. The finite step and all derivative/source arrays are preserved.

## 10. Paid finite geometry, separately from unpaid response certification

For 0<=t<=1, linearly interpolate (beta,gamma) from (1,.04) to (9.5). For any point in the inner reference disk,

    |T_(beta,gamma)^-1 T_(1,.04)(u,v)|
       <=3+9|beta-1|+27|gamma-.04|.

Thus the reference inclusion margin along the path exceeds 1.686. The inverse outer map is Lipschitz with constant at most

    L=1+2 beta*5+3 gamma*25<=14.

Both y-coordinates lie in [-5,5] when applying this bound. Therefore physical wall separation is >1.686/14>.1204 in normalized units. Areas remain 9pi and 25pi. The entire fixed closed disk B1 stays in the common material core, since |T_(1,.04)^-1 x|<=1+1+.04<3 there. All geometry lies in B35. These are analytic inequalities, not grid tests.

Here is a positive reach bound without assuming star shape. On the r-circle parameterization, minimal angular separation delta<=pi gives

    |gamma(t)-gamma(s)| >= 2r delta/(pi L),
    sup|gamma''| <= H=r+4 beta r²+9 gamma r³.

The normal component of a chord is at most H delta²/2 by Taylor's integral formula. Hence chord² divided by twice its normal component is at least 4r²/(pi² L² H). If a point had two distinct nearest boundary points at distance smaller than this number, the equality of its two squared distances would contradict precisely that chord bound. Thus the nearest point is unique in that tube, proving the asserted reach bound. At the outer wall r=5, L<=14 and H<=150; pi²<10 gives reach>1/3000. The inner wall has the larger bound from r=3,L<=8.08,H<=48.72. Combining with half the positive wall separation gives the same >1/3000 reach for the union of the two walls.

The straight coefficient path has cumulative C0 wall displacement

    <=25|delta_beta|+125|delta_gamma|<1.254,

and cumulative first and second parameter-derivative costs each bounded by

    50|delta_beta|+375|delta_gamma|<3.462.

For the second derivative use |(sin²)''|<=2 and |(sin³)''|<=3. Every finite endpoint is polynomial/analytic and hence C-infinity. All physical lengths and these geometric costs scale by 1/k. There is no infinite iteration, no claimed C-infinity limiting root, and no claimed continuation inverse radius.

Numerical results and their remaining full-source/tail gaps are recorded in NUMERICAL_EVIDENCE.md before freezing.
