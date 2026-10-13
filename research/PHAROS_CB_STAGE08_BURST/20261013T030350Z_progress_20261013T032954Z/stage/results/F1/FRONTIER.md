# F1 whole-candidate frontier — 2026-10-13T03:25 UTC

Exact existing cosine X model; ONE actual analytic field V; both signs,
all resonant origins and all bottom equations retained. No native submission.
Main body: PROOF.md, especially (F1.12)–(F1.17).

Put a=kappa^2/(1-kappa X)^2, g=epsilon cos(r theta),
Q_2=w_2 dot grad_XY V on wall 2, and
beta_2=1+f_(2,t)^2+a(gamma_(2,X))f_(2,theta)^2>0.
For the ACTUAL sector let s_2 be its outward sign relative to grad F_2,
sigma_t its wall-2 t-branch sign, and delta=s_2 sigma_t.
The exact positive wall balance is

    Wpos(rho):=integral_wall2 (g')^2 |t|^5 beta_2 |Q_2|^2
             =delta B(rho)-M_(-delta g')(rho),
    B(rho)=integral_sector a g(2r^2|V_theta|^2+r^4|V|^2/2),
    M_f(rho)=rho Re integral_cut
                  [2f bar(V_theta)V_rho+f' V bar(V_rho)].

The lawful finite partner f V_theta+f'V/2 has the FULL forcing
P W_f=a(2f'V_theta theta+2f''V_theta+f'''V/2). It was not treated
as a homogeneous two-wall field.

If the actual first row is V_q=A H_q,
A=c_+e^(im theta)+c_-e^(-im theta), m=mu(q)>r, then

    C_q=pi q^2 epsilon^2 r^2(|c_+|^2+|c_-|^2)/(2q+4)>0,
    Wpos=C_q rho^(2q+4)+O(rho^(2q+5)),
    B=O(rho^(2q+5)),
    M_(-delta g')=-C_q rho^(2q+4)+O(rho^(2q+5)).

This is independently checked from the ACTUAL finite coefficient
[V_(q+4)]_new cosine=-(eta q/zeta)g A H_(q+4). Its signed cross term
supplies exactly -C_q in the transverse cut. A positive wall load is
therefore present, but the local cut pays it completely.

The unweighted angular current has a separate precise limitation:
J V=bar V(-theta) preserves the full analytic kernel, and its load
vanishes on every J-real vector. Coefficientwise its matrix is purely
imaginary and skew in the full origin/sign basis; it detects relative
phase interference only. If a nonzero kernel exists it has a nonzero
J-real component, so this angular pairing cannot be coercive on all K.
No existence of K is inferred.

FIRST UNPAID ARROW: connect the original complete plane-wave/DtN source
to an opposite inequality for the complete cut/bulk quantity. F2 handles
that global physical consumer; these local identities do not supply it.
Dependencies/read scope: SOURCE_LEDGER.md. All formulas remain helper
candidates; actual kernel zero and general X/CB/SC are unproved.
