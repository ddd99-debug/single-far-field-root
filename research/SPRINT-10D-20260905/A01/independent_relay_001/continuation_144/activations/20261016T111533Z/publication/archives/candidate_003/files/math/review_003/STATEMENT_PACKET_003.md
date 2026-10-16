# T_actual_cycle_bound: complete actual cycles with uniform support and source norm

Verdict: CHECKPOINT. Status: AUTHOR_RESEARCH_REVIEW_READY. No independent verdict for this packet is asserted. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. This freezes the existing calculations020+024+028, not a new route or T_QN proof.

## Hypotheses and actual source labels

Let P(y)=sum_(i=1)^3(y_i^4+y_i^2)-1, K={P<0}, kappa>0, delta in S^2, and p_sigma(y)=exp(sigma i kappa delta.y), sigma=+1,-1. Let D be nonempty bounded connected material with complete compact connected embedded one-sided C-infinity boundary and connected exterior, with closure(D) compactly contained in K. Hypothetically assume equality of the complete complex far fields of D and K for the SAME coefficient-one incident plane wave p_+.

Let u_+ be the actual total field and u_-=u_+^sharp, where full sharp is defined before complex restriction. On the real exterior q_+=partial_nu_D u_+ and q_-=bar(q_+), with the material-to-fluid normal. The shell field is the same e=u_+ on K\closure(D), zero on both full walls; no independent density is introduced.

Fix ONE apex Y=R+i B e in Q={P=0} and its actual empty disk supplied by accepted T_Q_closed_cone, where B>0 and e is a real unit vector. Use an oriented real orthonormal frame (e1,e2,e) and write X in their first two coordinates. Set

    E={R+X: |X|<=B},
    C_(T0)={R+X+i T e: T0<=T<=B, |X|<=B-T}.

The accepted predecessor supplies the same two full holomorphic fields U_sigma on a neighborhood of every fixed C_(T0), 0<T0<B, matched to the original physical roots/fields on the strict cone and to the unchanged005 germ near Y. It also supplies single-valued overlap matching for this cone. Every real material contact of E is transverse. No T0=0 neighborhood is assumed.

For f in {U_sigma,p_sigma,s_sigma=U_sigma-p_sigma}, let F_f(X)=f(R+X) and G_f(X)=i partial_e f(R+X) on E, using actual one-sided exterior traces at contacts. Let F_j^f=sup_E|D_X^j F_f| and G_j^f=sup_E|D_X^j G_f|, with operator norms. These finite real-data norms exist by fixed-obstacle smooth exterior regularity. Put

    A0(f)=exp(kappa B)[(1+kappa B)F_0^f+B(F_1^f+G_0^f)],
    A1(f)=exp(kappa B)[(1+kappa B)F_1^f+B(F_2^f+G_1^f)]
       +exp(kappa B)[(2kappa+kappa^2 B)F_0^f
          +2(1+kappa B)F_1^f+B F_2^f+(1+kappa B)G_0^f+B G_1^f].

Take A0,A1 to be the maxima of these quantities over both phases and the three stated fields. These are fixed actual finite constants, not uniform over D, kappa or apices.

## Conclusion

For every 0<t<B/2 there is an epsilon_t>0 and a COMPLETE closed two-cycle V_t on the kernel cover r^2=(Y-v).(Y-v), consisting of the following faces. Put tau=B-t and rho_t=sqrt(tau^2-epsilon_t^2).

- Two identical source disks v=R+X+i t e, |X|<=rho_t, with opposite orientations and opposite roots r=+i sqrt(tau^2-|X|^2) and its negative.
- Their connecting annulus

      r=epsilon_t exp(i phi), pi/2<=phi<=3pi/2,
      v=R+sqrt(tau^2+r^2)e_theta+i t e,
      0<=theta<=2pi,

  oriented by dr wedge dtheta, with the square root near tau. Its angular ends and both disk boundaries match exactly.

Every face uses the SAME actual full source germ f. Its source-field label is distinct from the kernel-root label. The annulus lies inside a paid source collar at this fixed t; its allowed width may shrink with t. On every face

    |f|<=A0+1, |grad_v f|<=A1+1.

All cycle projections lie in |v|<=|R|+2B. Their two disk areas total2pi(tau^2-epsilon_t^2); their annulus has exact Hermitian area2pi^2 epsilon_t^2. Counting both disks and the annulus with multiplicity, the TASK source norm satisfies

    N_kappa(V_t;f)
       :=integral_(V_t) ((1+kappa)|f|+|grad_v f|) dA_H
       <=2pi^2 B^2[(1+kappa)(A0+1)+A1+1].              (S1)

The support and displayed norm bound are independent of t, despite the potentially shrinking source radii. For each fixed t, the complete Green integral

    I_(V_t)[f](y)=integral_(V_t)
       (f grad_v Phi_sigma-Phi_sigma grad_v f) contracted with
       dv1 wedge dv2 wedge dv3,
    Phi_sigma=exp(sigma i kappa r)/(4pi r),

is the SAME full holomorphic germ f(y) on some actual three-complex-variable neighborhood of Y. The two Green layers and the entire rim contribution are included. This local target neighborhood is allowed to depend on t and epsilon_t; no uniform target domain is asserted.

One may add ONE fixed sufficiently large physical sphere S_L with its original physical traces and continued physical roots. On the local target neighborhood,

    I_(S_L)[s_sigma]=0, I_(S_L)[p_sigma]=-p_sigma,
    I_(S_L)[U_sigma]=-p_sigma.

Consequently S_L+V_t has the original exterior plane charge0, its total-field integral is U_sigma-p_sigma, and its scattered-field integral is s_sigma. These equal the continued ORIGINAL Gamma_D representation on the matched incoming/full germ. Original inner traces (0,q_sigma) for U and (-p_sigma,q_sigma-partial_nu p_sigma) for s are retained. The complete compensated source norm is at most the right side of(S1) plus the finite fixed physical N_kappa(S_L;f), and its support radius is bounded by max(L,|R|+2B).

Under v=R+O xi, O in SO(3), Oe3=e, the plane factors remain exp(sigma i kappa delta.R)exp(sigma i kappa (O^T delta).xi). Their product over the two phases is1.

## Scope exclusions and first open arrow

This is uniform actual SUPPORT and SOURCE norm for these complete LOCAL cycles. It does not prove target arrival, a new forward escape target, a uniform holomorphic base radius, an h=0 or T0=0 germ, any arbitrary-chain homotopy or period classification, a fixed far-core representation, a strict endpoint product bound, a new competitor exclusion, or T_QN.

One-sided real traces and their bounds are proved in the accompanying proof; they are not an ambient complex extension at a contact. Neither the bounded norm nor compactness is used to claim arrival. Full C-anti-invariant terms, derivative layers, plane compensation and source/root label distinctions remain.

First unpaid arrow for C144: from these actual local cycles to a complete same-field relative Green transfer reaching a genuinely new forward target, with the original plane charge and every new source face, derivative layer, root cut and period paid.
