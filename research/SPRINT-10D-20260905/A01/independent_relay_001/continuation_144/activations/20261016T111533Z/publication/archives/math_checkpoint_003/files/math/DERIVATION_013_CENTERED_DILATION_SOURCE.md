# A source-aware centered dilation and its nonzero inner measure

AUTHOR_RESEARCH. This is the single calculation selected at the two-hour confluence. It uses the actual outgoing asymptotics in addition to the recorded Fourier interface. It does not strengthen007, produce a successor, or bound the common correction.

## Input and the estimate being tested

Keep010/012's f=V_D/P, F=hat(f), xi_0=kappa delta, c_0=(2pi)^3, and

    A=sum partial_i^4-Delta-1,
    M=hat(mu_D)/(|xi|^2-kappa^2-i0),
    A F=c_0 delta_xi0-M.

The new concrete input is the ACTUAL exterior decomposition u_D=p+s_D with s_D=O(r^-1) and each fixed-order real derivative of s_D=O(r^-1). Center the dilation at the original plane point:

    B=(xi-xi_0).grad_xi+3/2,
    BF=hat(g),
    g=-x.grad f-3f/2+i(xi_0.x)f.                      (D1)

A coercive source estimate that would suffice for this particular route is

    Re <M,BF> >= (3 c_0/2) Re F(xi_0).                (D2)

Indeed the complete dilation identity below would then make a strictly positive quadratic form nonpositive. (D2) is a TESTED SUFFICIENT ESTIMATE, not an accepted fact, not a renaming of the common correction, and not a claim that it follows from strict nesting. The task is to see whether the actual inner source supplies it.

## The first dilation is legal because the original plane cancels

On G_D, the plane component of (grad-i xi_0)f is p grad(1/P), of size O(r^-5). For the scattered component, applying the same first derivative gives O(r^-5); multiplying by x gives O(r^-4). Thus

    g=O(r^-4),  g in L^1(R^3),  x_i x_j g in L^2(R^3).

No delta occurs in the first derivative of the zero-extended f because its boundary value is zero. On compact sets g is bounded on each side of Gamma_D, although it generally has a jump. Hence

    BF belongs to H^2(R^3) and is continuous.           (D3)

This is a genuinely justified domain statement unavailable for an uncentered derivative that retains the plane's leading oscillation. It does not assert H^3 for F. An integration by parts, with vanishing outer flux O(R^-1) and f=0 on the inner wall, gives

    BF(xi_0)=(3/2)F(xi_0).                            (D4)

For example, apply the divergence theorem to x exp(-i xi_0.x)f. This proves (D4) without differentiating a possibly nonsmooth F at its point source.

## Complete finite dilation balance

Let a(F,G)=sum integral partial_i^2 F overline(partial_i^2 G)
 +integral grad F.grad bar(G)-integral F bar(G). Both F and BF are H^2, so the form pairing <AF,BF> is defined. The unitary centered dilation

    U_t F(xi)=exp(3t/2)F(xi_0+exp(t)(xi-xi_0))

has generator B. Differentiating its quadratic form, or using smooth cutoffs and taking the form limit, gives

    Q(F):=4 sum_i ||partial_i^2 F||_2^2+2||grad F||_2^2
       =2 Re <AF,BF>
       =3 c_0 Re F(xi_0)-2 Re <M,BF>.                 (D5)

The point-source contribution in (D5) is retained through (D4); it has not been discarded as a vanishing small cap. Both the principal-value and surface terms of M remain in the pairing. Q(F)>0 because the actual nonzero field makes f nonzero, and by Plancherel

    Q(F)=c_0 integral (4 sum_i x_i^4+2|x|^2)|f|^2.    (D6)

The actual wall resolvent is M=Fourier(p-V_D). Its pairing with BF is therefore

    <M,BF>=c_0 integral (p-V_D) bar(g).                (D7)

The integral is absolutely convergent, including its two separate p and V_D terms, since g is L^1 and both fields are bounded on real space. Using (D4), the p term in (D7) cancels the explicit point-source term in (D5). The remaining calculation is

    2 Re integral V_D bar(g)
       = integral (x.grad P)|f|^2.                    (D8)

This follows by integrating -P x.grad|f|^2-3P|f|^2. The inner boundary vanishes because f=0, and the outer boundary is O(R^-1). Since x.grad P=4 sum x_i^4+2|x|^2, (D8) is exactly (D6).

Thus the legal first centered dilation does NOT prove (D2). Its full source balance reduces to an automatic positive identity. In particular, replacing the outgoing wall term by a favorable sign would remove exactly the term that balances the positive commutator. No extra sign has yet been extracted from P<0 on D.

## The next iteration has a definite actual inner source

The same computation reveals a substantive source term that cannot be omitted in a higher estimate. On the fluid side of Gamma_D, the first field g has trace

    g_ext=-(x.nu) q_D/P.                              (D9)

It is zero on the material side. Consequently applying the physical operator in (D1) a second time yields, as a distribution,

    B^2 F = Fourier[1_G g_2]
         + Fourier[ (x.nu)^2 (q_D/P) delta_GammaD ],   (D10)

where g_2=-x.grad g-3g/2+i(xi_0.x)g is computed on the fluid side. The sign in (D10) follows from grad(1_G)=nu delta_GammaD and the trace (D9). The plane contribution to g_2 is O(r^-4); the scattered contribution is at worst O(r^-3), so 1_G g_2 is L^2. The surface term is not an L^2 function and cannot be absorbed in that fluid part.

This surface density is actually nonzero. The divergence theorem gives integral_GammaD x.nu=3|D|>0, hence x.nu is nonzero on an open patch. The actual q_D cannot vanish on an open boundary patch: if it and the Dirichlet trace vanished there, extension by zero across that patch would solve the constant-coefficient Helmholtz equation distributionally, be analytic, and vanish on an open set; connected exterior continuation would contradict the original plane. Thus (x.nu)^2 q_D/P is nonzero on some open patch.

Strict nesting gives the exact signed density pairing

    integral_GammaD bar(q_D) [(x.nu)^2 q_D/P]
      = -N_D,
    N_D:=integral_GammaD (x.nu)^2 |q_D|^2/(-P)>0.      (D11)

This is a finite, strictly signed quantity from the SAME actual inner source, with no star-shapedness assumption and no changed loading. It is not the assertion that the whole missing C correction has this sign. It also proves B^2 F is not L^2: a nonzero smooth surface measure cannot be an L^2 function, while the fluid term in (D10) is L^2. Any second-dilation estimate must explicitly retain this measure and its associated boundary/cutoff terms.

Full sharp has its point source at -xi_0 and the conjugate actual inner density before complex restriction. Repeating the centered calculation there retains the incoming prescription and gives the same real N_D. It does not identify the two complex endpoint corrections.

## First unproved arrow and continuation decision

The first centered form is legal and completely computed, but automatic. The higher iteration exposes the nonzero negative source pairing (D11). The next substantive question is whether a regularized higher source balance can use this signed pairing to prove an estimate such as (D2), while keeping all its other surface and cutoff terms. Neither (D11) alone nor the formal positive commutator pays that step. This is now a specific source quantity to carry, rather than an unspecified homogeneous correction or a source-free consumer.

No actual source continuation beyond005, common-correction norm, finite endpoint budget, or additional pair exclusion is claimed. Dependencies are010/012, the actual exterior asymptotics already used in packet002, the distributional derivative of a zero extension, elementary Green integration, and the explicit Fourier/dilation computations above. No external theorem or verifier acceptance is imported.
