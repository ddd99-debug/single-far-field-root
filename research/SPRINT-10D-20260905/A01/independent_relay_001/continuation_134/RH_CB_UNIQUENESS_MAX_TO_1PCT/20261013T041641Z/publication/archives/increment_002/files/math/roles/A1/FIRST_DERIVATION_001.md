# A1 first derivation: exact two-phase incoming profiles of the actual nested field

Author checkpoint; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra / ultra; requested priority inherited, effective model/effort/backend/service tier UNKNOWN to this role. No descendants. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. This is a readable mathematical derivation, not a verifier acceptance. N/X/CB/SC remain OPEN.

## Hypotheses and actual object

Use J-U001 exactly: fixed k>0, d in S^2, p(x)=exp(ik d.x), coefficient one; smooth legal CB obstacles with cl(D1) contained in D2, actual outgoing scattered fields s_j, U_j=p+s_j zero on their entire own boundaries, and equal FF4 far fields F. Normals nu_j point from material into own fluid. Write q=partial_nu1 U1 on Gamma1, r=partial_nu2 U2 on Gamma2. In Omega=D2\cl(D1), v=U1 is the complete complex Dirichlet shell field; its two oriented derivatives are q and r. On the inner shell boundary the shell outward normal is -nu1.

All formulas below use actual q,r, including every shell eigenmode. They do not let either derivative be freely prescribed. For j=1,2 let t_j=q,r respectively and

    (S_j t)(x)=integral_Gamma_j exp(ik|x-y|)/(4pi|x-y|) t(y) dS_y.

The exact source representation is S_j t_j=p in D_j and S_j t_j=-s_j in G_j. It follows either from Green representation and the radiation condition or from the single-layer jump: the continuous piecewise field p inside, -s_j outside has normal jump -t_j and is outgoing outside. No physical U_j is evaluated in D_j.

## Statement: actual source time reversal, with full FF4 constant

Define H a(x)=integral_S^2 exp(ik omega.x) a(omega) dS_omega, extended to distributions, and C a(omega)=overline{a(-omega)}. There is a second entire incident field

    f^T = exp(-ik d.x) - (ik/(8pi^2)) H(CF).                    (1)

For BOTH obstacles its actual total field is exactly overline{U_j}, its normal derivative is overline{t_j}, and its outgoing scattered field is -S_j overline{t_j}. Thus it also vanishes on both shell walls. This is an auxiliary mathematical incident field, not a second measured illumination.

Equivalently the complete real shell fields a=Re v and b=Im v have actual incident distributions

    alpha_R = (delta_d+delta_-d)/2 - (ik/(16pi^2)) CF,
    alpha_I = (delta_d-delta_-d)/(2i) + (k/(16pi^2)) CF.          (2)

Their two pairs of actual normal traces are (Re q,Re r) and (Im q,Im r). Neither profile belongs to L2(S^2); no nonzero complex linear combination of these two profiles belongs to L2(S^2).

## Complete derivation

The elementary sphere integral gives

    integral_S^2 exp(ik omega.z) dS_omega = 4pi sin(k|z|)/(k|z|).

Consequently, with I_j the imaginary part of the kernel of S_j (not the imaginary part of its complex output),

    I_j h = (k/(16pi^2)) H(Q_j h),
    Q_j h(omega)=integral_Gamma_j exp(-ik omega.y)h(y)dS_y.

The FF4 convention and s_j=-S_j t_j give Q_j t_j=-F, hence Q_j overline{t_j}=-CF. In particular I_j overline{t_j}=-(k/(16pi^2))H(CF), identically in all space. Both walls therefore give the SAME entire correction, not two independently chosen inputs.

Set f^T=overline p+2i I_j overline{t_j}. Because S_j-overline{S_j}=2i I_j as kernel operators,

    f^T-S_j overline{t_j}
      = overline p-overline{S_j} overline{t_j}
      = overline{p-S_j t_j}
      = overline{U_j}                         in G_j.

The term -S_j overline{t_j} is outgoing, and the expression has zero Dirichlet trace on all Gamma_j. Therefore it is the actual scattering solution for incident f^T, by uniqueness of the exterior sound-soft scattering problem. The identity holds up to the smooth boundary, so its normal trace is overline{t_j}. This proves (1), including all resonance cases: no interior boundary inverse was used.

Taking (U_j+overline U_j)/2 and (U_j-overline U_j)/(2i), their incident fields are (p+f^T)/2 and (p-f^T)/(2i); these yield (2) and the claimed q/r traces. The densities CF are smooth (indeed real analytic), since the compact smooth wall source has an analytic angular Fourier transform. For constants A,B, the atomic part of A alpha_R+B alpha_I is

    ((A-iB)/2) delta_d + ((A+iB)/2) delta_-d.

Since k>0 and d in S^2, d and -d are distinct. Both atomic coefficients vanish exactly when A=B=0. A nonzero point mass cannot equal an L2 density plus a smooth density. This proves the non-L2 assertion without truncation, an estimate at infinity, or any free eigenamplitude.

The Herglotz representation by distributions is unique. For completeness, if H mu=0 on a nonempty open set, analyticity gives H mu=0 everywhere. Its distributional spatial Fourier transform is a nonzero constant times the pushforward of mu onto the sphere |xi|=k; that pushforward is injective. Thus mu=0. In particular the two actual real shell fields a,b are linearly independent: if A a+B b vanished in an open shell component, its exterior total field would vanish by unique continuation in connected G1. Then its entire incident H(A alpha_R+B alpha_I) would be the negative of an outgoing field. An entire outgoing Helmholtz field vanishes, forcing A alpha_R+B alpha_I=0, hence A=B=0. Alternatively the original plane-wave tail directly rules out constant phase on an open fluid subset.

## Own-fluid, source, and tail checks

Only U1 in Omega subset G1 and U_j in their own G_j are used. On Gamma2, U1=U2 and their derivatives agree from the connected exterior, with smooth continuation of U1 across Gamma2 in G1. S_j inside D_j is a mathematical layer, never a claim of physical continuation. Both actual t_j are retained. The incoming part of overline U_j is absorbed exactly into the common entire correction 2i I_j overline t_j; it is NOT mislabeled outgoing. All sphere angles are retained in H(CF). The correction is smooth in incoming angle but is not deleted or replaced by an asymptotic tail.

## First unpaid implication and scope

The sought new implication would be:

    complete two-wall shell compatibility plus actual exterior source constraints
       => every compatible incoming distribution is L2 (or has no point atoms). (G1)

Neither finite dimensionality nor real/imaginary correlation proves (G1). Formula (2) shows exactly what (G1) would have to exclude for the actual fixed-p pair: a two-dimensional singular quotient with atoms at +d and -d. This is a conditional necessary condition, not a refutation of (G1), because existence of a distinct same-data pair remains unproved. A proof of (G1) would indeed exclude that pair. Claiming that (1) already regularizes the input would be false: its principal atomic term is explicit and unchanged.

## Next executable deduction

Analyze the same two-wall solution space under the exact anti-linear map alpha -> C alpha-(ik/(8pi^2)) C F_alpha. Derive the map induced on distributions modulo smooth profiles, and locate whether any own-exterior or shell equation removes its nonzero atomic quotient. In parallel express the two real interior incident germs as S_j Re(t_j) and S_j Im(t_j), so that any alleged smoothing can be tested at the actual layer-to-entire-continuation step, without the dimension=>L2 shortcut.

## Reproducibility and dependencies

Reproduce by the displayed sphere integral, the entire-wall Green representation, and conjugation. Required analytic facts: exterior Dirichlet uniqueness, Helmholtz unique continuation, outgoing uniqueness for an entire solution, and injectivity of the Fourier transform of compactly supported distributions. No historical acceptance label, truncated computation, or external paper is used. The next record will make the potentially unsupported continuation-to-regularity step explicit. No service verification was requested; existing refusal policy is preserved.

Terminal verdict: CHECKPOINT.
