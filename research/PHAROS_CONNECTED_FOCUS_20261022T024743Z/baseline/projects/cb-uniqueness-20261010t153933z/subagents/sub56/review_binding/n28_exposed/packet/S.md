# Exposed-wall functions: the actual retuned response and a scaled analytic obstruction

stage11n, round28. PHAROS. **AUTHOR_UNVERIFIED; no fact_submit.**
This is one source-construction investigation, not an original counterpair.
The complete preceding author construction is reproduced in sources/ROUND27_S.md
and sources/ROUND27_P.md. Its unverified status is retained. The new argument is
P.md; the combined author argument requires independent review.

## Objects, controls, and the finite positive body

Fix the original k>0, d in S² and coefficient-one plane exp(ik d·x).
Use the round27 dimensionless first j1 zero R0, L0=R0+1, R=R0/k,
L=L0/k, six positive radii a_p=h exp(h beta_p), p=(j,±), fixed compact
real beta box, and the complete smoothed six-passage material Dhat_h.
Its explicit smoothed-min definition and all cavity/tube/junction pieces
are in the reproduced statement. Let T_B be its inner affine map with
real symmetric B, supported in r<R+1/(2k). Put rho=1/(16k).
Choose once a real C-infinity cutoff chi_o supported in |r-L|<rho,
equal to one on |r-L|<=rho/2. This cutoff is **not analytic**.

For a real smooth angular function f, of length dimension, define

    Psi_f(x)=x+chi_o(|x|) f(x/|x|) x/|x|,
    D_(h,f)=O Psi_f T_(B_h(f)) (k^{-1}Dhat_h).              (S1)

The fixed proper rotation O obeys Oe=d for a fixed physical direction e.
The map transports the entire material, all six apertures, both sides of
each outer junction and every fluid component. It is not a boundary
condition imposed on the missing disks. Its support is disjoint from the
inner affine support. The filled graph Gamma_f={r=L+f(omega)} used below
is only an exterior comparison surface, not the complete actual wall.

Fix sigma>0. In a real orthonormal spherical-harmonic basis define

    ||f||_(sigma,8)^2=sum_(l,m) exp(2sigma l)(1+l)^16 |f_lm|².

Let X_sigma be the closed real subspace of this Hilbert space whose
tangential jets of orders 0,...,5 vanish at every a=±e_j. Its complexification
is used only for estimates. There is a positive radius r_* independent of
h such that (S1), for real ||f||<r_*, is a legal CB body at every sufficiently
small positive h, with all passages positive. The six real entries B_h(f)
are determined by the exact physical condition

    Re Z_h(f,B_h(f))=t_h² A,
    t_h=h³ exp(-mu/h),                                   (S2)

where mu is the first square-root disk Dirichlet eigenvalue and A is a
fixed bounded real symmetric matrix. No closed-cavity spectral condition
is imposed in addition to (S2). B_h(f)=O(h³) uniformly. The positive
geometry radius and the parameter-ball restrictions are specified in P.

## Full fields and the first surviving function operator

Let P_f(y;x) be the complete outgoing Dirichlet Poisson kernel for the
exterior of the filled graph Gamma_f, with ordinary surface measure in y.
The points y_p=L a_p^axis, a_p^axis=±e_j, are fixed because f vanishes there.
Let V_f be that filled body's actual total field for exp(ik e·x).
Use the nonzero real cell constant gamma from the reproduced source:
gamma=-(2mu q/k³) A_in², q=ck j1'(kR), and
A_in=<(sqrt(-Delta_D)+Lambda_halfspace)^(-1)1,psi_1>.
All these are full energy operators on the unit disk.

Set c_(j,±)=exp(mu beta_(j,±)),

    H_(f,j)=gamma[c_(j,+)P_f(y_(j,+);.)
                         -c_(j,-)P_f(y_(j,-);.)],
    F_f=(H_f)^infinity,
    G_f=F_f^*F_f, b_f(e)=4pi F_f(-e),
    c_f=(A-ikG_f)^(-1)b_f(e), W_f=V_f+H_f c_f.            (S3)

Ordinary far field means exp(ikr)F/r; the original FF4 is 4pi F.
G_f includes every cross term. All coefficients in (S3) are determined
by the same geometry and the same original plane.

Choose b>L+2rho and 0<tau<log(b/(L+2rho)). Let Y_tau^s be the complex
trace Hilbert space on S_b with norm
sum exp(2tau l)(1+l)^(2s)|g_lm|², square-rooted; s>=0 is fixed.
The complete actual field and its real Frechet derivative satisfy

    sup_(||f||<=r_*) ||U_h[f]|S_b-W_f|S_b||_(Y_tau^s) <= epsilon_h,
    ||D U_h[0]-D W[0]||_(X_sigma -> Y_tau^s)
                                      <= C epsilon_h/r_*, (S4)
    epsilon_h ->0.

Here the proof first obtains uniform convergence on a larger **complex**
parameter ball; r_* is a strictly smaller real ball. This is an operator
norm statement at the same exactly retuned geometry. No effective
algebraic rate for epsilon_h is claimed. It is not inferred from
pointwise convergence or finite-h differentiability.

Write P=P_0, H=H_0, c=c_0, W=W_0, and let

    q0=partial_r V_0|S_L+Lambda_L(sum_p m_p delta_(y_p)),
    sum_p m_p delta_(y_p)=Tr_(S_L)(Hc).                    (S5)

Lambda_L is the full outgoing exterior sphere DtN. For f in X_sigma,
the product f q0 is an ordinary integrable function, with its specified
distributional meaning at each port. The complete limiting derivative is

    D W[0]f=-P(f q0)+H dc[f],                             (S6)
    dc[f]=(A-ikG)^(-1)(db[f]+ik dG[f]c),
    dH_j[f]=-P(f Lambda_L Tr H_j),
    db=4pi(dH)^infinity(-e),
    dG=(dH)^infinity* F+F* (dH)^infinity.                 (S7)

Thus T f=-P(f q0) is the surviving infinite-dimensional operator,
from the real space X_sigma to the underlying real space of Y_tau^s,
modulo the at most six-real-dimensional range of H dc. The source,
column, load, Gram, mouth and complement derivatives have not been
discarded. For a prescribed analytic complete outer wall Sigma in the
separated collar the identical formula is evaluated on Sigma. If
r=partial_nu W|Sigma, the phase operator is

    A_Sigma f=-Im(conjugate(r) P(f q0)|Sigma),             (S8)

plus the explicitly retained finite term Im(conjugate(r)H dc).
The real outer-wall velocity g contributes r g and is annihilated by this
projection. No division at zeros of r, whole-wall phase inverse or
surjectivity of (S8) is asserted.

## A precise obstruction to the unchanged exact-width analytic scheme

Select the source orientation from round27 with Hc nonzero, so some m_p
in (S5) is nonzero. This retains an actual original linked load.
For any integer M>=3 set

    f_M(omega)=product_(j=1)^3 (1-omega_j²)^M.             (S9)

It is a real analytic polynomial in X_sigma; a nonzero scalar multiple
can be placed in any stated control ball. At an active port its product
with q0 has a nonzero leading cusp proportional to |z|^(2M-3) in real
tangential coordinates z. Finite-order vanishing makes the product
integrable, but does not make it analytic.

Let delta_b=log(b/L). For every positive sigma'>0 and fixed s>=0,

    T f_M + sum_p finite Poisson derivatives at y_p
                         does NOT belong to Y_(delta_b+sigma')^s. (S10)

The finite sum may have arbitrary complex coefficients and any fixed
finite derivative orders. In particular H dc cannot cure (S10).
The exact first-order propagation bound
X_sigma -> Y_(sigma+delta_b)^s needed by an unchanged R019-style
full-response normalization is false for this family.

There is an actual finite-h consequence. Put
Hhat_h=w_h^phys/t_h at the tuned geometry, chat_h=t_h alpha_h, and

    T_h f=D U_h[0]f-Hhat_h D chat_h[0]f.

Then, interpreting a norm as +infinity when its argument is outside the
space,

    inf_(z in C³) ||T_h f_M+Hhat_h z||_(Y_(delta_b+sigma')^s)
                                                       -> +infinity. (S11)

This follows from (S4), full column convergence and their independence,
not from an assumption that the individual finite-h fields have a chosen
maximal holomorphy domain. It is a scaled full-operator obstruction, not
a parameter-counting argument or equal-order Sobolev claim.

## Exact endpoint and limitations

The exposed control has an order-one direct exterior response; no
exp(-mu/h) transfer multiplies T. The replacement difficulties are the
geometric analytic propagation distance, the port conormal coefficients,
and the actual phase degeneracies of (S8). The obstruction proves failure
of the stated full-response analytic scale, not failure of every phase
projection, every weighted analytic space, unrestricted moving-mouth
controls, or every exposed-wall construction.

No non-spherical whole zero-wall seed has been supplied. No independent
inverse/range estimate for (S8), positive nonlinear correction radius, or
complete original-pair residual payment is obtained. A different phase
space with independent geometric bounds remains an open construction
problem. R019's successful auxiliary section and original separated-
material return are not contradicted. There is no original equal-FF4
CB pair and no general uniqueness theorem in this packet.
