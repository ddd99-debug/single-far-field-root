# C004 — fixed physical forward inverse pays a polynomial nonlinear corrugation budget

AUTHOR_RESEARCH, not a final review. This is C's distinct part of the A004/M004/M005 construction test. No matching inverse, root, new physical target or C-infinity geometry endpoint is assumed. The all-tail asymptotic coefficient is left to A; the nonlinear and geometric cost proved here is conditional only on that explicitly identified input when drawing a directional conclusion.

## 1. Statement and fixed actual data

Fix either actual material D=A or D=B in the shared separated nested pair, original k,d,p, and the complete actual solution U=p+s in its own connected exterior. Fix a compact patch P0 strictly inside a smooth wall patch P with |q|>=q0>0 on P, q=partial_nu U. Choose fixed real a,phi smooth on P, supp(a) contained in P0 and |grad_Gamma phi|>=c_phi>0 there. All zeros of q outside this patch are retained. For integer N>=1 put

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda(q h_N)/q),
    rho_(N,t)=t h_N+(t^2/2)g_N.                            (C4.1)

Use a fixed smooth extension of 1/q on P0, supported inside P; the product h_N makes g_N independent of this extension. H=div_Gamma nu and Lambda is the true complete outgoing own-exterior DtN. In particular Im Lambda is INCLUDED in Re(Lambda(qh_N)/q).

For every fixed output order r, there are finite constants depending on this ACTUAL base, patch, collar, k,p,r, but independent of N,t, for which the full far field obeys

    f(D_rho)-f(D)
       =t W_N^infinity+(t^2/2) Z_N^infinity+R_(N,t),

    ||R_(N,t)||_Cr(S2)
       <= C_r { |t|^3 N^5+|t|^4 N^8
                       +( |t|N+|t|^2N^4 )^3 },            (C4.2)

whenever ||rho||C1 is below a fixed small radius. W_N and Z_N are EXACT outgoing first and second Eulerian derivatives along (C4.1), with complete boundary traces

    W_N|Gamma=-q h_N,
    Z_N|Gamma=2h_N Lambda(qh_N)+Hh_N^2q-g_N q.              (C4.3)

If additionally |t|N^3<=1, the last term in (C4.2) is O(|t|^3N^3). In particular t_N=N^-7 gives

    ||R_(N,t_N)||Cr=O(N^-16)=o(t_N^2/N),
    ||rho_(N,t_N)||C2=O(N^-5).                            (C4.4)

No sharp semiclassical estimate on g_N is needed for these powers.

## 2. Fixed collar and exact variational operator

Choose a smooth tubular collar |s|<delta about the ENTIRE Gamma, with coordinates x=y+s nu(y). Choose a fixed smooth cutoff eta(s)=1 near0 and zero near the collar endpoints. Define

    Psi_rho(y+s nu(y))=y+[s+eta(s)rho(y)]nu(y),

and Psi_rho(x)=x outside the collar. This is linear in rho as an ambient displacement. Its C1 extension norm is bounded by a fixed C_ext. For sufficiently small ||rho||C1, it is an orientation-preserving C1 diffeomorphism; for the smooth profiles here it is smooth. It is identity near a fixed enclosing sphere Sigma and outside it. In the pair, choose the two collars disjoint and narrower than a fixed fraction of the actual gap. The support can be restricted to P by extending rho as zero.

Let O be the fixed truncated exterior between Gamma and Sigma, and

    X={v in H1(O;C): trace_Gamma v=0}.

The total field has zero trace on Gamma. At Sigma the exact boundary condition is

    (partial_r-Lambda_out)U=b_p,
    b_p=(partial_r-Lambda_out)p,

with ALL angular modes and this nonzero RHS. Neither p nor b_p is changed by Psi_rho, which is identity in a whole neighborhood of Sigma. Pulling back the physical total field yields the EXACT form

    A(rho)[u,v]
      = integral_O G_rho grad u . grad conjugate(v)
              -k^2 integral_O J_rho u conjugate(v)
              -<Lambda_out trace_Sigma u,trace_Sigma v>,
    G_rho=J_rho DPsi_rho^-1 DPsi_rho^-T,
    J_rho=det DPsi_rho,
    A(rho)u=l_p,  l_p(v)=<b_p,trace_Sigma v>.             (C4.5)

This form includes metric, volume, boundary transport and source dependence through the ACTUAL solution. There is no frozen q approximation in (C4.5). No extra area term is omitted: the inner trace is homogeneous Dirichlet, the outer surface is fixed, and the bulk change of variables is exact. Moving physical normal and wall-area effects reappear correctly on differentiating (C4.5), or equivalently the exact moved-wall trace.

## 3. Why the fixed inverse is on the asserted H1 space

A(0):X->X* is bounded. To see its Fredholm index, compare with

    integral_O grad u.grad conjugate(v)+integral_O u conjugate(v)
        -<Lambda_out,0 trace u,trace v>,

where Lambda_out,0 is the full exterior LAPLACE sphere DtN. Its negative is positive (multipliers (ell+1)/R on every spherical harmonic), so this comparison form is coercive on X. The volume difference is compact by the bounded-domain H1-to-L2 embedding. The sphere difference Lambda_out-Lambda_out,0 has lower order than one, since both have material-outward principal symbol -|xi|; it is compact H1/2(Sigma)->H-1/2(Sigma). Thus A(0) is Fredholm of index0.

A kernel element extends through Sigma to a homogeneous outgoing exterior Helmholtz solution with zero whole Gamma trace. The full Green imaginary part and outgoing uniqueness force it to vanish. Hence A(0) is an isomorphism X->X*, with some fixed finite M=||A(0)^-1||. This reasoning does not remove internal Dirichlet resonances, assume a layer-density inverse or assume a real shape inverse.

G_rho and J_rho are analytic functions of D(Psi_rho) in Linfinity for small C1 rho. Therefore

    ||A(rho)-A(0)||_(X->X*)<=C_A ||rho||C1.

Taking ||rho||C1<min(radius_collar,1/(2M C_A)) gives the actual inverse by a Neumann series and ||A(rho)^-1||<=2M. It is a small neighborhood of ONE fixed lawful geometry, not a uniform inverse on new arbitrary domains. The same analytic algebra extends to the complexification of C1 for Taylor estimates; only real rho defines a physical wall.

## 4. Full far-field analytic map and cubic estimate

The map rho->u(rho)=A(rho)^-1 l_p is analytic from this C1 ball into X. Its norm is bounded by 2M||l_p||X*. On the fixed outer sphere, the scattered trace is trace(u(rho))-trace(p). The complete outgoing sphere Dirichlet-to-far-field map is bounded H1/2(Sigma)->Cr(S2) for every fixed r; its kernel and all finite angle derivatives are smooth. Consequently

    F:rho -> f(D_rho)

is analytic C1(Gamma)->Cr(S2), and there exist finite fixed constants B_(j,r), j=1,2,3, with

    ||DF(0)rho||Cr<=B_(1,r)||rho||C1,
    ||D2F(0)[rho1,rho2]||Cr
                 <=B_(2,r)||rho1||C1||rho2||C1,
    ||F(rho)-F(0)-DF(0)rho-(1/2)D2F(0)[rho,rho]||Cr
                 <=B_(3,r)||rho||C1^3.                    (C4.6)

For example these constants follow from the bounded complex ball just constructed and the one/multivariable Cauchy estimate. They depend on the fixed inverse, collar-extension norm, exact coefficients and fixed outer observation map, not on an unproved derivative estimate at N-dependent geometries. No stronger interior regularity is needed for this output estimate. Since the outer map is complete, (C4.6) bounds all angular tails, not samples or selected modes.

## 5. Conservative polynomial bounds for the REAL acceleration

On the fixed smooth two-dimensional Gamma, the true exterior DtN is bounded H^(s+1)->H^s for every fixed s. This is fixed-domain boundary elliptic regularity, equivalently the complete order-one DtN property; its constant may depend on D,k,s. In particular

    ||Lambda(qh_N)||H3<=C||qh_N||H4<=C N^4.

Sobolev embedding H3(Gamma)->C1(Gamma), and H2->C0, give more specifically

    ||Lambda(qh_N)||C1<=C N^4,
    ||Lambda(qh_N)||C0<=C N^3.

Differentiating the exact product (C4.1), using the fixed bounded inverse q on P, therefore proves

    ||h_N||Cm<=C_m N^m,
    ||g_N||Cm<=C_m N^(m+3),  m=0,1,2,... .                (C4.7)

For m=1 this is O(N^4); the derivative falling on h_N costs N times the O(N^3) C0 bound, and the derivative falling on Lambda(qh_N) costs O(N^4). For general m use Lambda:H^(m+3)->H^(m+2) and the embedding H^(m+2)->Cm in surface dimension2. The constants also include actual q,H and the fixed patch cutoffs. This is deliberately weaker than the sharp oscillatory O(N^(m+1)); it is completely sufficient and independent of A's pending fine asymptotic.

## 6. The mixed Taylor terms must be paid

Insert rho=t h+(t^2/2)g into (C4.6), without dropping any polynomial term. The coefficient through t^2 is exactly

    t DF h+(t^2/2){DF g+D2F[h,h]},

which is (C4.3)'s physical Eulerian far-field jet. The remaining quadratic-polynomial terms are

    (t^3/2)D2F[h,g]+(t^4/8)D2F[g,g].                    (C4.8)

Using (C4.7), (C4.8) is bounded by C_r(|t|^3N^5+|t|^4N^8). The cubic remainder in rho is bounded by the last term of (C4.2). This proves (C4.2). With |t|N^3<=1, the strict sufficient condition

    |t|N^6 ->0                                         (C4.9)

makes every displayed error o(t^2/N). The explicit t_N=N^-7 satisfies it. The sharper tN^4 criterion in M005 follows if its sharper g_N C1=O(N^2) is separately proved, but it is NOT needed here.

## 7. Actual first radiation and conditional surviving second output

W_N^infinity=-T_D(qh_N), with a smooth complete kernel on Gamma x S2. Repeated integration by parts against exp(plus/minus iN phi), using |grad phi|>=c_phi on the support, proves for every fixed r,L

    ||W_N^infinity||Cr<=C_(r,L) N^-L.                    (C4.10)

For t_N=N^-7 and L=10 this gives ||t_N W_N^infinity||Cr=O(N^-17), whereas t_N^2/N=N^-15. This bound keeps the actual first-order field; it is not an average of two physical states. The full K=Im Lambda term was not removed from g_N or Z_N and is included in (C4.2).

If A proves for these SAME actual profiles and complete operators that

    N Z_N^infinity -> L_D in Cr(S2), with L_D!=0,          (INPUT-A)

then the established estimates imply

    (2N/t_N^2){f(D_(rho_N))-f(D)} -> L_D in Cr(S2).        (C4.11)

Thus a nonzero source-generated second-order output really survives in a SINGLE actual geometry for all sufficiently large finite N. This conclusion is conditional on INPUT-A, whose exact coefficients and nonvanishing C does not replace with a formal symbol. No statement that L_D is the needed two-wall residual or an admissible signed linear combination is made.

## 8. Strong geometry, pair, and stopping boundary

For t_N=N^-7, (C4.7) gives

    ||rho_N||Cm<=C_m(N^(m-7)+N^(m-11)).                  (C4.12)

In particular rho_N tends to zero in C2. For sufficiently large finite N it is inside the actual collar, retains a positive Jacobian and embedded wall, and has the original support. The ambient diffeomorphism preserves connectedness of material, ENTIRE boundary and own exterior; it preserves their topology. C2 closeness to a fixed smooth embedded compact wall gives a positive tubular/reach margin after decreasing the fixed neighborhood. In the nested pair disjoint collars and ||rho_A||C0+||rho_B||C0<gap/2 preserve strict nesting, connected shell and distinctness. Both responses are separately re-solved for the SAME original p. The far-field difference is the signed difference of their complete expansions; no cross evaluation in solid is used.

Every finite N gives a smooth lawful material. (C4.12) does NOT give convergence in all Cm simultaneously, a new C-infinity endpoint, a cumulative analytic-width budget, an iteration, or a uniform benefit per strong displacement. These are not claimed. No gap or reach at a new matching state is inferred.

FIRST UNPAID ARROW after INPUT-A is supplied: use the actual two-wall generated CONE, with its true common source and this shrinking output/strong-cost ratio, to correct the complete actual pair residual or prove a new physical incompatibility. This note pays the finite-step nonlinear remainder; it does not solve that arrow.

## 9. Dependencies and reproducibility

Inputs read FULL: shared object v001, A004, M004 and M005; exact C002/C067 predecessor comparisons are separate from this proof. The facts used here are fixed smooth boundary regularity, exterior uniqueness, compact Sobolev embedding, the complete outgoing sphere map, exact change of variables, Banach inverse perturbation and elementary Taylor algebra. No prior verdict, finite angular block, numerical approximation, service result or accepted endpoint is a premise. Reproduce (C4.5), the coercive-plus-compact inverse, (C4.6), the fixed Sobolev exponents, and the three explicit remainder terms in (C4.8)/(C4.2). No executable mathematical computation is used.

Correctness grade: AUTHOR_RESEARCH proof of a scoped nonlinear cost bound. Novelty versus complete predecessors not established. Physical matching state/range: NONE. CB/SC terminal contribution: NONE. NOT_SUBMITTED / NOT_FORMALIZED.
