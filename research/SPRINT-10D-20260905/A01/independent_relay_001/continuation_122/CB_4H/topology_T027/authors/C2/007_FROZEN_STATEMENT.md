# C122-C2-CAP-SEAM-001, statement version 002

Fix the original k>0, d in S^2 and p(x)=exp(ik d.x), with coefficient exactly one. Choose orthonormal coordinates with third axis d. Put epsilon=1/20, c=21/20, and

    eta_0(s)=0 for s<=1,
    eta_0(s)=integral_1^s (s-v)exp(-1/(v-1))dv for s>1.

In dimensionless y=r omega, mu=omega_3, let

    D_+^0={ ((r-1)/epsilon)^2+eta_0((1-mu)/(1+mu))<1 },
    D_-^0=M D_+^0,

where M reflects the third coordinate. The stereographic missing pole has a neighborhood disjoint from the corresponding material.

Retain exactly the radial and angular cutoffs of C1/006_CAP_REFINEMENT_AND_EXACT_HIDDEN_CELLS.md: lambda_r equals one on [1/2,3/2], zero for r<=1/4 or r>=2, uses the frozen monotone smooth transitions, L_lambda=sup|lambda_r'|, w=min(1/1000,1/(100(1+L_lambda))); chi is the frozen even nonnegative monotone cutoff equal to one on |mu|<=w/2 and zero on |mu|>=w. No cutoff, cap, scale or field is reselected. Define

    Psi_+(r,omega)=(r+c mu chi(mu)lambda_r(r))omega,
    Psi_-(r,omega)=(r-c mu chi(mu)lambda_r(r))omega,
    D_+(L)=(L/k)Psi_+(D_+^0),
    D_-(L)=(L/k)Psi_-(D_-^0).

For every L in [5pi,15pi], in particular the primary L=10pi, let U_+^L,U_-^L be the two ACTUAL sound-soft total fields on their own complete connected exteriors:

    (Delta+k^2)U_j^L=0 on G_j^L=R^3\closure(D_j(L)),
    U_j^L=0 on the WHOLE boundary of D_j(L),
    U_j^L=p+s_j^L,  s_j^L outgoing.

Use the one fixed sphere Sigma=boundary B_(30pi/k) and the full response

    R_L=Tr_Sigma(U_+^L-U_-^L) in H^(1/2)(Sigma;C).

Then R_L is nonzero for every such L. Equivalently the complete complex far fields of the two actual scattered fields differ. The far-field convention is s_j^L(x)=exp(ik|x|)f_j^L(x/|x|)/|x|+O(|x|^-2); equality is unaffected by converting both fields to the same historical 4pi convention.

The two materials are distinct smooth ball-like CB/SC materials. All hidden common fluid, all overlap and difference cells, all original zero walls, the original k,d,p and all angular modes remain in these actual problems. This statement does not assert any uniform quantitative response gap, does not propagate equality from O to H, and does not claim uniqueness for the full CB class.
