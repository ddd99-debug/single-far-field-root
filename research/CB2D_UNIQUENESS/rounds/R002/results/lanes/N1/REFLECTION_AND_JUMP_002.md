# N1: the exact curved-wall reflection defect and continuation jump

RH_MODE=RETHLAS_ONLY. Author derivation under the hypothetical nested physical pair. This continues the full-source attempt; it does not replace the incident field or claim N2.

## 1. Exact reflection defect

Let f be the normalized exterior conformal map for the now-proved analytic outer wall. In a collar on both sides, set

    X(t,theta)=f(exp(t+i theta)),
    N(t,theta)=|exp(t+i theta) f'(exp(t+i theta))|^2,
    v(t,theta)=U(X(t,theta)), Q(theta)=v_t(0,theta).

For the local calculation no global mapping theorem is needed: given any regular analytic counterclockwise parametrization gamma(theta), its holomorphic extension gives X(t,theta)=gamma(theta-i t) on a sufficiently small rectangle. The complex inverse function theorem supplies local injectivity, and positive t points outward. This has exactly the same conformal PDE and curvature calculation below. Thus the local reflection claims do not depend on a chart extending across the entire shell.

Then v_tt+v_theta,theta+k^2 N v=0 and v(0,theta)=0. The physical Schwarz reflection across this wall corresponds locally to t -> -t, with theta fixed. It is not a Helmholtz symmetry unless the transformed coefficient also reflects correctly.

Define v_sharp(t,theta)=-v(-t,theta), z=v-v_sharp. Direct substitution gives

    (partial_t^2+partial_theta^2+k^2 N(t))v_sharp
        =k^2(N(t)-N(-t))v_sharp,
    (partial_t^2+partial_theta^2+k^2 N(t))z
        =-k^2(N(t)-N(-t))v_sharp,
    z(0)=z_t(0)=0.

The full analytic Taylor recurrence, with v=sum A_j t^j and N=sum N_j t^j, is

    A_0=0, A_1=Q,
    (j+2)(j+1) A_(j+2)=-A_j''-k^2 sum_(r+s=j)N_r A_s.

It follows that

    v_tt(0)=0,
    v_ttt(0)=-Q''-k^2 N(0)Q,
    v_tttt(0)=-2k^2 N_t(0)Q,
    U(X(t,theta))+U(X(-t,theta))
       =-(k^2/6)N_t(0,theta)Q(theta)t^4+O(t^6).

Let ell(theta)=|f'(exp(i theta))|, and let kappa be signed curvature of the counterclockwise outer curve, positive on a circle. Since

    N_t(0)=2 ell^2 Re(1+w f''/f')=2 kappa ell^3,
    Q=ell q_+,

the leading defect is -(k^2/3)kappa ell^4 q_+ t^4. This statement uses the actual q_+ of the same U. A compact analytic Jordan curve is not straight on any open arc; q_+ is not identically zero on an open arc by Cauchy uniqueness. Therefore the defect cannot vanish identically in a wall collar. No sign for the nonlocal remainder follows from this formula.

The derivation includes every Taylor coefficient; truncation is used only to display the first nonzero obstruction. The exact PDE for z above, not its fourth-order truncation, is the reflection relation to be retained globally if continuation is attempted.

## 2. Exact exterior-layer continuation jump

Write V_+=S_(Gamma_+)q_+, with Phi=(i/4)H_0^(1), L Phi=-delta, and material-to-fluid normal. The actual exterior representation and its zero extension give

    V_+=p-U in G_+,
    V_+=p in D_+,
    partial_nu V_+|exterior - partial_nu V_+|interior = -q_+.

The analytic continuation of the exterior germ through Gamma_+ is therefore

    V_+^cont=p-U,

on its actual shell continuation. It is not the original interior layer integral p. Its difference from that integral is exactly -U. Since U=p-S_(Gamma_-)q_- in G_-, the continuation throughout A is

    V_+^cont=S_(Gamma_-)q_-,
    S_(Gamma_+)q_+ - V_+^cont=U in A.

At Gamma_- the two displayed functions have the same value p, but their normal derivatives differ by q_-. The second full zero wall supplies equality of values, not equality of Cauchy data. Thus analytic uniqueness cannot identify these functions across either wall by values alone. The two normal jumps are the shell field's genuine Cauchy traces.

## 3. Source-specific quantities retained

In this chart the incident wave remains exp(ik d dot X(t,theta)); it is not replaced by a free mode. On any enclosing physical circle, the signed-order b_m and recurrence from PROOF_DRAFT_001.md remain exact. Neither the jump nor the reflection defect introduces a new illumination. The source-specific candidate would have to show that this exact b cannot coexist with the nonlocal remainder z and both actual wall traces.

## 4. Attempted global implication and first failure

Attempt: propagate a zero curve through the outer Schwarz reflection, iterate with the inner wall, and force a reflected singularity into the physical exterior where U is analytic.

First unpaid line: U=0 on a curve does not imply U=0 on its Schwarz-reflected image. The exact defect z is nonzero in a generic outer collar, and the second wall does not make its defining right hand side vanish. Even access to an inner Schwarz map is unavailable until inner-wall analyticity and its continuation domain have independently been proved. Local analyticity of Gamma_+ gives no global single-valued Schwarz map on the whole shell.

This is a failure of this simple iteration, not a proof that every nonlocal continuation strategy fails. The next executable calculation is to express the exact remainder as a Cauchy/Volterra operator on Q and identify which singularities of the Schwarz map are unavoidable for the actual fixed-source Q, including potential cancellation by that remainder.

## 5. Literature context and scope audit

Savina, *On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)*, paper_id=Savina-2010, arXiv_id=1009.1262, was downloaded and extracted in this lane. The definitions, statement of Theorem 3.1, and its proof in Sections 4.1--4.5 were read. Its global theorem is introduced for an algebraic curve, whereas the present outer wall is only known to be analytic. The local convergent construction is relevant; a global algebraic continuation theorem cannot be imported for the full target.

For Helmholtz, the paper's characteristic coefficients are A=B=0, C=k^2/4, so AB-C=-k^2/4. After the exact plane-wave gauge, the operator becomes Delta+2ik d dot grad: its characteristic A,B still satisfy AB-C=-k^2/4. Thus the special factorization AB-C=0 in its Theorem 5.7 never applies for k>0. The plane-wave gauge cannot convert this to harmonic Schwarz reflection.

The paper's Theorem 5.1 proof says vanishing of a nonlocal integral would require its integrand data to vanish. That implication is not justified for an individual solution, so no such per-solution noncancellation claim is imported. The exact local defect above is derived independently and gives the precise statement needed here.

## Reproduction

Differentiate the transformed PDE four times at t=0, or iterate the displayed recurrence; derive N_t from the logarithmic derivative of w f'(w). Derive the layer jump from L(W_+)=q_+ delta_(Gamma_+) and L Phi=-delta. No floating-point tests, auxiliary physical incidents, or whole-target verifier are used.

Verdict: CHECKPOINT.
