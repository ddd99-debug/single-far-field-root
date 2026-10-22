# Complete detector matrix: initial derivation

Author: max, controlled continuation round 5, 2026-10-11. Execution backend: PHAROS. Status: UNVERIFIED AUTHOR DERIVATION; not a fact or a general uniqueness claim. No submission turn is held.

## Scope and conventions

Fix the original k>0 and d in S². Let the original complete smooth CB materials satisfy closure(D_-) compactly contained in D_+. Write Ω=D_+ minus closure(D_-). Let ψ_1,...,ψ_m be a real basis of the COMPLETE Dirichlet eigenspace at k²; E_C is its complexification. Material normals are ν_±, so the shell normal is -ν_- on its inner wall. Put q_j^±=∂_(ν_±)ψ_j, with the shell-side derivative in that material direction. Every q_j^± is real.

Let Φ(z)=exp(ik|z|)/(4π|z|), D=-i∇/k, a_j=S_+q_j^+, b_j=S_-q_j^-. Complete Green representation, without an interior inverse, gives

    ψ_j=a_j-b_j in Ω; a_j=b_j in D_- and G_+.

Consequently the whole-wall far-field transforms coincide:

    Q_j(ω)=∫_(Γ_+) exp(-ikω·y)q_j^+(y)dS_y
          =∫_(Γ_-) exp(-ikω·x)q_j^-(x)dS_x.

Here Q_j(-ω)=conjugate(Q_j(ω)). Write c_k=k/(16π²), R_j=Re a_j and H_j=Im a_j. Direct integration of the sine kernel gives the entire field

    H_j(x)=c_k∫_(S²) exp(ikω·x)Q_j(ω)dω.

The R_j initially are only defined in D_+; H_j is entire independently of any continuation property of R_j.

## Every matrix entry, including the conjugate pairing

For a sphere polynomial f define, with the first matrix index the conjugate-linear slot,

    X(f)_ij=∫_(Γ_-) q_i^-(x) f(D_x)a_j(x)dS_x,
    C(f)=[X(f)-X(conjugate(f))^*]/(2i),
    G(f)_ij=c_k∫_(S²) f(ω)conjugate(Q_i(ω))Q_j(ω)dω.

The star is matrix conjugate transpose; conjugate(M) without a star means entrywise conjugation. In particular C(f) is NOT the entrywise imaginary part of X(f). For real f it is Hermitian. The value for v=Σz_jψ_j is z^*C(f)z. Its associated sesquilinear entry for v=Σz_jψ_j and w=Σw_jψ_j is z^*C(f)w.

To retain the diagonal wall terms explicitly, set

    I_++(f)_ij=∫_(Γ_+)q_i^+ γ_+^in[f(D)a_j],
    I_+-(f)_ij=∫_(Γ_+)q_i^+ f(D)b_j,
    I_-+(f)_ij=∫_(Γ_-)q_i^- f(D)a_j=X(f)_ij,
    I_--(f)_ij=∫_(Γ_-)q_i^- γ_-^out[f(D)b_j].

The diagonal terms are one-sided traces of the differentiated potentials, including their local jumps; they are not unrestricted classical double integrals of singular differentiated kernels. Let Σ be a complete inner parallel to Γ_+ enclosing D_-, and use its material-outward normal. For

    B(u,w)=(1/(2i))∫_Σ [conjugate(u)∂_n w-w∂_n conjugate(u)],
    L(f)_ij=B(ψ_i,f(D)ψ_j),

finite-order Green transfer and the complete zero boundary values give

    L(f)=-(I_++(f)-I_+-(f))/(2i)
         =-(I_-+(f)-I_--(f))/(2i)
         =G(f)-C(f).                                      (1)

The last equality follows by expanding B(a_i-b_i,f(D)(a_j-b_j)): the a/a term is zero because a_i,a_j solve throughout the enclosed interior; the b/b term is G(f); the two mixed terms sum to C(f). Specifically they are X(f)/(2i) and -X(conjugate(f))^*/(2i). No wall or cross term has been removed. In particular L(1)=0 and C(1)=G(1) as matrices, not only on one vector.

## The finite detector is summed first

For N≥0 and ε in {+1,-1}, put

    P_N^ε(ω)=((1+ε d·ω)/2)^N,
    T_N^ε=P_N^ε(D)=2^(-N)(1-ε i∂_d/k)^N.

The exact integrated outgoing matrix is

    X_N^ε,ij=∫_(Γ_-×Γ_+)q_i^-(x)q_j^+(y)
                  T_N^ε Φ(x-y)dS_y dS_x.                 (2)

All binomial terms in T_N^ε are included before any estimate.

For ε=+1 the conjugate pairing itself has the fully expanded entries

    C_N^+,ij=(1/(2i))∫_(Γ_-×Γ_+)
       [q_i^-(x)q_j^+(y)T_N^+Φ(x-y)
        -q_j^-(x)q_i^+(y)T_N^-conjugate(Φ(x-y))]dS_y dS_x.

Both walls occur in both terms, and the second term exchanges i,j as well as reversing the derivative sign.

For the coefficient formula, set

    Z_ij(t)=∫_(Γ_-)q_i^-(x)a_j(x+t d)dS_x.

For t near zero this is a holomorphic germ. The compact separated walls give a common complex neighborhood: the possible complex roots of (x-y+t d)·(x-y+t d) have modulus |x-y|, bounded below by the wall gap. Then

    X_N^ε,ij=(-ε i/(2k))^N
       [∂_t^N (exp(ε ikt) Z_ij(t))]_(t=0).              (3)

Equivalently, the derivative in (3) is N! times the coefficient of t^N. Expanding (3) gives exactly (2), with no interchange of an infinite derivative sum. This formula combines the directional derivatives before taking absolute values. The corresponding formula with R_j in place of a_j defines Y_N^ε.

The sine-kernel term can now be integrated exactly:

    ∫_(Γ_-)q_i^- T_N^ε H_j=G_N^ε,ij,
    X_N^ε=Y_N^ε+iG_N^ε,
    C_N^ε=G_N^ε+A_N^ε,
    A_N^ε=(Y_N^ε-(Y_N^ε)^*)/(2i),
    L_N^ε=-A_N^ε.                                      (4)

Here Y_N^ε is the full cross transfer with kernel T_N^ε[cos(k|x-y|)/(4π|x-y|)]. Thus (4) has isolated the first remaining term after the entire sine kernel, both conjugate pairings, and the finite detector operator have been summed.

There is an actual bound on the known term. Since ∫_(S²)P_N^ε=4π/(N+1),

    |G_N^ε,ij|≤[4πc_k/(N+1)]||Q_i||_∞||Q_j||_∞.          (5)

This bounds the integrated radiation matrix, not the remaining cosine transfer A_N^ε.

## What conjugation says at this matrix level

Because R_j is real on real arguments and conjugation reverses D,

    Y_N^-=conjugate(Y_N^+),
    G_N^-=conjugate(G_N^+),
    X_N^+-conjugate(X_N^-)=2iG_N^+.

Taking the Hermitian skew part yields

    C_N^++conjugate(C_N^-)=2G_N^+,
    A_N^++conjugate(A_N^-)=0,
    L_N^++conjugate(L_N^-)=0.                            (6)

Thus the conjugation computation determines the SUM of the forward matrix and the conjugate reverse matrix. It leaves precisely A_N^+ free at the level of this calculation. Equation (6) alone does not say that either summand tends to zero. In the limit the two terms may cancel.

This is the matrix integral of the exact identity

    P(conjugate(v))=conjugate(Pv)+2iK(q_(conjugate(v))^+),

where P(v)=S_+q_v^+ on D_+ and K uses the sine kernel. It is the already known radiation relation in a fully polarized, resummed form; it is not being declared a new bridge.

## First remaining inference

The real entire-admissible space A consists of real coefficients a for which Σa_jR_j extends entirely. The admissible complex space is A+iA: subtract the already entire H combinations from the real and imaginary parts of P(a+ib). This is a direct general-smooth calculation; C020's submitted radial scope is not silently generalized by citation.

Writing I=P(A+iA), coefficient conjugation gives an antilinear involution J_I on I (P injective as in verified b94bf5a4f5a56f58). Ordinary function conjugation differs from J_I by the smooth Herglotz term above. That term has NOT been proved to belong separately to I. No bound on A_N^+ follows from this finite-dimensional decomposition in the present derivation.

The next audit is an explicit finite-dimensional logical test retaining this defect, a positive radiation Gramian, and a unit-plane vector. It will test only the proposed inference from these identities, not construct a physical pair.

## Dependencies and source use

Verified facts recalled: 4438cebb4584682f (conditional positivity and detector limitations), b94bf5a4f5a56f58 (complete-shell map and its injectivity proof), and statement of 2abf707933a28273 (actual exceptional source is retained). No new fact has been submitted. The matrix calculations here are unverified internal derivations, not premises promoted to the graph.

Read for comparison: complete C020 S2/P2 including Lemmas 1,2,4; complete C087 REQ3 statement/proof, especially §§2–5; complete MATH003 and MATH004 MASTER_DERIVATION; the earlier max finite-flux note; both current operator notes. C087 REQ4 was not substituted for REQ3. Historical sources and operator notes are comparison material, not graph predecessors.
