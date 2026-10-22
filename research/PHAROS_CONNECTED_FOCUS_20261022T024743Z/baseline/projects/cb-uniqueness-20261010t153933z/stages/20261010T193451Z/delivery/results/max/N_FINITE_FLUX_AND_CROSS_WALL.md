# Finite-order flux and the cross-wall term

Working derivation for the bounded N source-bridge gate, 2026-10-10. UNVERIFIED: no fact_submit is authorized or performed. This is one self-contained method note, not a new graph predecessor. The endpoint remains open.

## 1. Objects and selected endpoint

Fix k>0 and d in S^2 before the obstacles. Let D_- and D_+ be any original legal strictly nested CB pair, with closure(D_-) compactly contained in D_+. Their nonempty bounded materials, full smooth one-sided embedded boundaries Gamma_- and Gamma_+, and their own exteriors have the connectivity required in the fixed problem. No symmetry, analyticity, star shape, nonresonance, or eigenvalue simplicity is added. Put Omega=D_+ minus closure(D_-), and retain every v in E_C={v in H_0^1(Omega;C):(Delta+k^2)v=0}, including every multiplicity. Material-outward normals are nu_+ and nu_-. Thus the outward normal of Omega is nu_+ on Gamma_+ and -nu_- on Gamma_-.

Let A be sphere-polynomial restrictions, with complex conjugation as involution; I_d={R in A:R(d)=0}. Set D_j=-i partial_j/k. Choose an inward parallel Sigma to the entire outer wall, with normal pointing out of its bounded interior O_Sigma, so that closure(D_-) is inside O_Sigma and closure(O_Sigma) is inside D_+. Define

 B_Sigma(u,w)=(1/(2i)) integral_Sigma [conjugate(u) partial_n w-w partial_n conjugate(u)],
 L_v(f)=B_Sigma(v,f(D)v).

The selected candidate is K_CPP,b: for every such pair and every v in the complete E_C, if L_v(conjugate(R)R)>=0 for every R in I_d, then A_l(v)/(2l+1) tends to zero, where A_l(v)=sum_{m=-l}^l |L_v(Y_lm)|^2 and {Y_lm} are orthonormal spherical harmonics for ordinary area. This candidate does not assume source matching. It is not proved here. H^-1 membership is a different sufficient endpoint and is not identified with this one.

## 2. Finite-order transfer, with the sign checked

Every fixed derivative of v is smooth in an interior collar; smooth boundary regularity gives its one-sided traces on the original walls. Green's identity makes B invariant under homology through a region where both arguments solve Helmholtz. For any fixed j and small real t, translation of the entire closed surface through its collar gives

 B_Sigma(u(.+t e_j),w(.+t e_j))=B_{Sigma+t e_j}(u,w)=B_Sigma(u,w).

The two surfaces are homologous within this collar. Differentiating at t=0 gives B(partial_j u,w)+B(u,partial_j w)=0. Since B is conjugate linear in its first argument,

 B(D_j u,w)=B(u,D_j w),
 B(R(D)u,w)=B(u,conjugate(R)(D)w).

Only finitely many derivatives occur for each fixed polynomial. No power series or high-order limit is passed through a flux. The form B is Hermitian, not positive definite. In particular

 L_v(conjugate(R)R)=B(R(D)v,R(D)v),
 L_v(conjugate(f))=conjugate(L_v(f)).

The relation (sum_j D_j^2-1)v=0 shows independence from the polynomial representative. One elementary justification that this is the entire vanishing ideal is polynomial division by x_3^2+x_1^2+x_2^2-1: the remainder is a(x_1,x_2)x_3+b(x_1,x_2); evaluating at the two roots over the open unit disk gives a=b=0 identically. Finally move B(v,v) from Sigma to Gamma_+. Its integrand vanishes there because v=0, and therefore L_v(1)=0. It is not assumed that v vanishes on Sigma.

These statements alone do not imply conditional positivity. For the strong candidate it is a hypothesis; for actual matching it follows in Section 3.

## 3. Actual matching: FF4 constants without stationary-phase shortcuts

Suppose, only in this section, the two full far fields agree for the fixed coefficient-one plane p(x)=exp(ik d.x). Rellich gives U_-=U_+ outside closure(D_+). The field v=U_-|Omega has zero trace on both complete original walls and belongs to the full E_C. Across Gamma_+ its Cauchy traces match those of the common outer U=p+s. The flux can therefore be moved to an exterior sphere. This gluing uses the actual same material-normal derivative, not just Dirichlet values.

For a fixed polynomial f, differentiating an outgoing layer representation at that fixed order gives

 f(D)s(r theta)=exp(ikr) f(theta)F(theta)/(4 pi r)+O(r^-2),

with the corresponding radial derivative. Consequently

 B(s,f(D)s)=c_k integral_S^2 f(theta)|F(theta)|^2 dtheta,
 c_k=k/(16 pi^2).

Indeed the leading integrand before multiplying by 1/(2i) is 2ik f|F|^2/(16 pi^2 r^2), and the sphere area element is r^2 dtheta. The form is independent of the enclosing sphere, so its limit is its exact value. The plane self term is zero by Green's identity in the ball. Finite-order transfer and D_j p=d_j p give, for complex f as well,

 B(p,f(D)s)=f(d)B(p,s),
 B(s,f(D)p)=f(d)B(s,p).

Thus L_v(f)=c_k integral f|F|^2+f(d)[B(p,s)+B(s,p)]. Setting f=1 and using the complete zero wall fixes the bracket as -M, where M=c_k||F||_2^2. Hence exactly

 L_v(f)=c_k integral f|F|^2-M f(d).                         (3.1)

Here M>0: a zero far field would imply s=0 in the connected exterior; its Dirichlet boundary condition would then say p=0 on the nonempty boundary, contrary to |p|=1. No second incidence or whole Green kernel is used. Equation (3.1) proves the conditional positivity required by K_CPP,b, since the negative term disappears for f=|R|^2 with R(d)=0.

Let rho=c_k|F|^2 in L^2(S^2), b_lm=integral rho Y_lm, and y_lm=Y_lm(d). Bessel's inequality gives sum_l ||b_l||^2<infinity. The addition formula gives ||y_l||^2=(2l+1)/(4pi): the diagonal sum is rotation invariant and its area integral is the dimension 2l+1. Therefore

 A_l=||b_l-M y_l||^2,
 |A_l/(2l+1)-M^2/(4pi)|
 <=||b_l||^2/(2l+1)+2M||b_l||/sqrt(4pi(2l+1)) ->0.          (3.2)

No exponential spherical-harmonic decay theorem is required. The alternative H^-1 sum also diverges under (3.2), but no implication between the two proposed general endpoints is used.

## 4. All four wall terms, with no inverse or kernel deletion

Define q_+=partial_nu+ v from Omega, and q_-=partial_nu- v from Omega. These are smooth for a shell eigenfield. They are not the adjoint vector eta_d of fact 2abf707933a28273. Let

 Phi_k(z)=exp(ik|z|)/(4pi|z|),
 a(x)=S_+q_+(x)=integral_Gamma+ Phi_k(x-y)q_+(y)dS_y,
 b(x)=S_-q_-(x)=integral_Gamma- Phi_k(x-y)q_-(y)dS_y.

Extend v by zero to all of R^3, denoting it by v_tilde. Testing its equation against a smooth compactly supported function, with the shell normal specified in Section 1, gives

 (Delta+k^2)v_tilde=-q_+ delta_Gamma+ +q_- delta_Gamma-.

Since (Delta+k^2)Phi_k=-delta, the field v_tilde-(a-b) is an entire outgoing homogeneous field and is zero. Equivalently this is Green representation with zero Dirichlet data on both complete walls. Thus

 v=a-b in Omega,
 a=b throughout D_- and throughout G_+.                    (4.1)

The second identity is not inferred by uniqueness of an interior Dirichlet problem. It follows from the global distribution identity; all resonant kernels survive. In particular the full FF4 transforms

 Q_+(theta)=integral_Gamma+ exp(-ik theta.y)q_+(y)dS_y,
 Q_-(theta)=integral_Gamma- exp(-ik theta.y)q_-(y)dS_y

agree. Denote their common smooth value by Q(theta).

Use the following one-sided integrals (only fixed f at a time):

 I_++^in(f)=integral_Gamma+ conjugate(q_+) gamma_+^in[f(D)a],
 I_+-(f)=integral_Gamma+ conjugate(q_+) f(D)b,
 I_-+(f)=integral_Gamma- conjugate(q_-) f(D)a,
 I_--^out(f)=integral_Gamma- conjugate(q_-) gamma_-^out[f(D)b].

Here in/out always refer to the material bounded by that wall, not to the shell normal. Vanishing of v on either original wall gives the two exact formulas

 L_v(f)=-(I_++^in(f)-I_+-(f))/(2i)
       =-(I_-+(f)-I_--^out(f))/(2i).                        (4.2)

The self terms have diagonal singularities. Phi has leading 1/(4pi|x-y|); an order-n derivative has leading homogeneity -n-1 before cancellations. They must be interpreted through the displayed one-sided trace of the potential, including local jump terms, not as arbitrary ordinary double integrals. At first order the material-normal jump is

 partial_nu S q|out-partial_nu S q|in=-q,
 (D_j S q)|out-(D_j S q)|in=(i/k)nu_j q.

Equation (4.1) therefore gives f(D)v=-(i/k)nu_j q on either wall when f(omega)=omega_j. In particular

 L_v(omega_j)=(1/(2k))integral_Gamma+ nu_{+,j}|q_+|^2
            =(1/(2k))integral_Gamma- nu_{-,j}|q_-|^2.       (4.3)

This checks both the material normals and the contact-term sign. The cross terms have x and y on different full walls; their kernels are smooth because the gap is positive. This statement is fixed-order only.

## 5. Exact reduction to the cross-wall interference functional

The outer potential a solves Helmholtz throughout D_+, hence throughout O_Sigma, so B_Sigma(a,f(D)a)=0. The inner potential b is outgoing outside Gamma_- and has far field Q; thus B_Sigma(b,f(D)b)=c_k integral f|Q|^2. To compute mixed terms, first move the polynomial derivative onto a by Section 2, then use the weak Green identity and (Delta+k^2)b=-q_- delta_Gamma-. This avoids taking high distribution derivatives across Gamma_-.

Set

 X_v(f)=integral_Gamma- conjugate(q_-(x)) f(D_x)a(x)dS_x
       =integral_Gamma- integral_Gamma+ conjugate(q_-(x))q_+(y)
          f(D_x)Phi_k(x-y)dS_y dS_x,
 C_v(f)=[X_v(f)-conjugate(X_v(conjugate(f)))]/(2i).

Then

 B(a,f(D)b)=-conjugate(X_v(conjugate(f)))/(2i),
 B(b,f(D)a)=X_v(f)/(2i).

Expanding B(a-b,f(D)(a-b)) yields

 L_v(f)=c_k integral_S^2 f|Q|^2-C_v(f).                     (5.1)

For real f, C_v(f)=Im X_v(f). Formula (5.1) accounts for all four terms of (4.2); it does not drop the diagonal singularities. Their net contribution is represented by the regular interior self-flux, the outgoing self-flux, and the mixed terms. At f=1 it gives C_v(1)=c_k||Q||_2^2, which is a balance identity, not a high-degree bound.

Under actual matching, q_+ is the physical outer normal source. Green representation for a sound-soft total field gives a=S_+q_+=p throughout D_+. Also b=-s_- outside D_- and Q=-F. Thus

 X_v(f)=f(d) integral_Gamma- conjugate(q_-)p,
 C_v(f)=M f(d).                                           (5.2)

Equation (5.1) then reproduces (3.1). In particular, the possible atom lies entirely in the cross-wall interference functional after the smooth outgoing density is separated. Equation (5.2) is a conditional diagnosis, not a construction of a matching pair.

## 6. What has not been paid

The smooth density in (5.1) has square-summable harmonic blocks. Therefore the selected endpoint reduces exactly to

 (1/(2l+1)) sum_m |C_v(Y_lm)|^2 ->0                       (OPEN)

for q_+,q_- which arise from the same complete shell eigenfield and satisfy the stated conditional positivity. The positive spatial gap alone is not an estimate in l: f=Y_lm(D) differentiates the spatial kernel l times. An interior collar estimate of the form C^l l! is not decay of these angular coefficients. The two complete zero walls gave (4.1), (4.2), and the cancellation of all Dirichlet double-layer terms. Those are previously available Green/source identities. No additional cancellation of the high-degree cross interference has been proved.

This file does not promote (OPEN) to a theorem, and does not claim that a smooth wall density belongs to an angular H^-1 space. It also makes no finite-dimensional projection, so the nonzero eta_d retained by fact 2abf707933a28273 is not removed.

## 7. Exact imported framework and reading scope

The actual full proofs of facts 4438cebb4584682f and 2abf707933a28273 were retrieved with fact_get(with_proof=true); their responses are saved in results/max/fact_readbacks/. Their statements are used only for the abstract representation limitation and the finite-codimension source obstruction. Sections 2-5 above rederive the flux/layer formulas and do not cite a lemma hidden only in a prior proof as a statement-level predecessor.

The primary layer/Green framework was read in S. N. Chandler-Wilde, I. G. Graham, S. Langdon, E. A. Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering, Acta Numerica 21 (2012), 89-305, DOI 10.1017/S0962492912000037, fixed published text in the baseline frozen packet. Relevant exact inputs: Theorem 2.14 (layer potentials solve Helmholtz off the complete wall and are outgoing); Theorem 2.15 at s=0 (single layers with H^-1/2 data are locally H^1); equation (2.41), p.115 (continuous single-layer trace and exterior-minus-interior normal jump -q); Theorem 2.19, p.116 (weak Green second identity); Theorems 2.20-2.21, pp.116-117 (interior/exterior full-boundary representations); Lemmas 2.5-2.8, pp.105-106 (far-field expansion and Rellich uniqueness). The definitions and neighboring proof passages were read, including the authors' references to deeper layer-potential proofs, which are not claimed as independently reread books. Their 1/r far-field coefficient is F/(4pi) in this note. The outgoing coefficient of each single layer and every fixed derivative used here are checked directly from Phi.

Every application is to a full original smooth wall or a smooth bounded collar with the material-outward normal. Connected exterior is used only where required for outgoing uniqueness/Rellich. No interior inverse is imported. Smooth one-sided regularity of v follows from Hunter's exact statement checked below. No source provides the missing angular endpoint.

Hunter, Notes on Partial Differential Equations, Chapter 4, Theorems 4.30-4.31, printed pp.115-116, [author PDF](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf): on a bounded C^{m+2} open set, a weak zero-Dirichlet solution of -Delta u=f in H^m belongs to H^{m+2}, with estimate C(||f||_{H^m}+||u||_{L^2}). Read the boundary flattening, tangential-difference-quotient proof, recovery of the second normal derivative, and higher-order statement. Applied with f=k^2v and iterated to the real and imaginary parts, it gives every fixed Sobolev order and then smoothness up to each original wall. It is an a priori regularity estimate and removes no resonant eigenfunction. No bound uniform in m is asserted.

## 8. Exact harmonic kernel: why a gap is not an angular estimate

Let H_lm(z)=|z|^l Y_lm(z/|z|), the homogeneous harmonic polynomial whose sphere restriction is Y_lm. Write r=|z|>0. Contracting the l-th radial derivative tensor against the symmetric trace-free coefficient tensor of H_lm kills every term containing a Kronecker delta. It leaves

 H_lm(partial_z)g(r)=H_lm(z)(r^-1 partial_r)^l g(r).

For h_l=h_l^(1), the spherical Hankel function with h_0(t)=-i exp(it)/t, the derivative recurrence gives (r^-1 partial_r)^l h_0(kr)=(-k)^l r^-l h_l(kr). Since Phi_k=ik h_0(kr)/(4pi), it follows exactly that

 K_lm(z):=Y_lm(D_z)Phi_k(z)
         =[ik i^l/(4pi)] h_l(kr)Y_lm(z/r).                 (8.1)

Consequently the cross-wall coefficient is the integral in Section 5 with K_lm(x-y), not the integral of the bounded oscillatory kernel exp(-ik theta.(x-y)) against Y_lm(theta). Confusing these two operations would change the functional.

Using the addition formula,

 (1/(2l+1))sum_m |K_lm(z)|^2
       =k^2 |h_l(kr)|^2/(64pi^3).                         (8.2)

The exact sum-of-squares identity, for t>0, is

 |h_l(t)|^2=j_l(t)^2+y_l(t)^2
   =sum_{r=0}^l [(2r)!(l+r)!/(2^{2r}(r!)^2(l-r)!)]t^{-2r-2}.

Every summand is nonnegative. The r=l term gives

 |h_l(t)|^2 >= [(2l)!/(2^l l!)]^2 t^{-2l-2}.              (8.3)

Its square-root lower bound has successive ratio (2l+1)/t, so for any fixed positive separation the raw normalized kernel block grows faster than any fixed geometric rate. This does NOT prove growth after integration against compatible q_+ and q_-, nor does it refute K_CPP,b. It proves that pointwise absolute kernel estimates cannot supply the required decay; a real cancellation after integration is indispensable.

Exact primary formulas checked: [NIST DLMF 10.47.10](https://dlmf.nist.gov/10.47.E10), h_l=j_l+i y_l; [10.51.3](https://dlmf.nist.gov/10.51.E3), the repeated derivative identity used in (8.1); [10.49.17-18](https://dlmf.nist.gov/10.49#E18), the finite positive sum used in (8.3). All orders are nonnegative integers and the evaluated argument is real positive, where j_l and y_l are real. These are exact identities; no large-argument asymptotic is substituted for a large-order estimate. The surrounding definitions and derivation notes were read. Equations (8.1)-(8.2) and the deduction (8.3) are the displayed calculation above, not a claim that NIST proves a two-wall theorem.

## 9. Minimal logical test of the weakened smooth-kernel inference

The auxiliary assertion being tested is only: for separated complete smooth walls and smooth densities, the cross functional C defined in Section 5 must have vanishing normalized harmonic blocks. This assertion omits the full same-eigenfield compatibility and is false. It must not be substituted for K_CPP,b.

Keep any fixed original legal strictly nested pair and the fixed unit p. Let q_+^phys be the actual normal density for the single obstacle D_+. Then S_+q_+^phys=p in D_+. To check this identity without interior nonresonance, extend its total field U_+ by zero through D_+. Its distributional Helmholtz source is q_+^phys delta_Gamma+. Therefore p-U_+^extended and S_+q_+^phys have the same source and outgoing behavior outside D_+; their difference is entire outgoing and zero. Now use only for this auxiliary test the smooth density q_hat_-=-ip|Gamma_-; no geometry, frequency, incidence, or amplitude is changed. The resulting cross pairing is

 X_hat(f)=integral_Gamma- conjugate(q_hat_-) f(D)p
         =i |Gamma_-| f(d),
 C_hat(f)=|Gamma_-| f(d).

It has sum_m|C_hat(Y_lm)|^2/(2l+1)=|Gamma_-|^2/(4pi)>0 for every l. The densities are smooth and the spatial cross kernel is smooth at every fixed order. This refutes precisely the auxiliary smoothness inference.

The missing assumption in this test is essential and explicit: q_hat_- is NOT asserted to be the normal trace of the same shell eigenfield as q_+^phys; a-b is NOT asserted to vanish on both walls; conditional positivity of its shell flux is NOT asserted. This is neither a counterexample to K_CPP,b nor a physical same-data pair. It is not a donor, mode, radius, or shape construction. The two complete-wall compatibility conditions, still present in the actual candidate, are exactly what a future estimate would have to exploit.

## 10. Direct proof screen and resulting gate assessment

The selected plan has three steps: reconstruct the finite/physical flux; isolate all self and cross terms; obtain normalized block decay from a new two-wall cancellation. The first two are written in full within this unverified note. The third remains OPEN after two direct attempts. Absolute estimates of the cross kernel fail to give decay by (8.2)-(8.3). Enforcing the complete trace/source identities (4.1)-(4.2) gives equality of the two wall fluxes and equality Q_+=Q_-, but the mixed pairing C_v remains. The single-wall source test in Section 9 rules out replacing that missing cancellation by smoothness and a positive gap.

No term has been shown to be canceled or bounded by the second complete zero wall beyond the known Green/source identities. In particular no new mechanism has been found that is unavailable in the single-wall Cauchy-continuation diagnosis. The gate recommendation is NO_MATURE_BRIDGE. This is a bounded research judgment about this attempted mechanism; K_CPP,b and the general N/X/CB/SC targets remain unresolved. All derivations here remain unverified method notes until a separately authorized actual acceptance.
