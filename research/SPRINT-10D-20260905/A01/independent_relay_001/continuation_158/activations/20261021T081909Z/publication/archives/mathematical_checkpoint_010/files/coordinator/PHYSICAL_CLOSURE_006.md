# C158 author-side physical closure, 006

Status: coordinator mathematical contribution, not independent verification and not a proof that new numerical cells have positive margins. This records the exact final use of those margins when, and only when, they have been certified. It adds no hypotheses to A158 and is a standard interface, not a new physical exclusion mechanism.

Let K={sum(x_j^4+x_j^2)<1}, 0<rho<1, k>0. All obstacle normals point from material into fluid, and F uses u^s(r theta)=exp(ikr) F(theta)/r+O(r^-2). Set U_r=U_(rho K), U_o=U_K, f=U_r|boundary K, g=partial_nu U_o|boundary K. Both total fields use the SAME coefficient-one incident plane p=exp(ik d.x).

## Full outer trace and actual far field

If F_r=F_o, their outgoing difference vanishes in the exterior of K by Rellich and exterior connectedness. Its continuous boundary trace therefore gives f=0. Conversely, f=0 makes U_r an exterior sound-soft solution for K with precisely p and outgoing scattered part, so exterior uniqueness gives U_r=U_o there and equal full far fields. Thus a strict lower bound on the true value of U_r at a single point of boundary K excludes equal full far fields. That point is a proof witness, not extra observation data.

## Sign and complete correlated pairing

On Omega=K\closure(rho K), U_r is the actual homogeneous Helmholtz solution, vanishes on the whole inner wall, and has outer trace f. Green's first identity on this bounded smooth shell gives

    Im integral_boundary K conjugate(f) partial_nu U_r = 0.

There is no omitted inner term: its Dirichlet factor is zero on the entire inner boundary, independent of the shell's eigenvalues and their multiplicities. In the exterior of K, w=U_r-U_o is outgoing, has trace f, and radial far field F_r-F_o. On a large sphere, the outgoing radiation identity and Green's formula, with inner exterior-domain normal -nu, give

    Im integral_boundary K conjugate(f) partial_nu w
       = k integral_S2 |F_r-F_o|^2.

Since partial_nu w=partial_nu U_r-g, subtraction yields exactly

    Im integral_boundary K conjugate(f) g
       = -k ||F_r-F_o||_(L2(S2))^2.

Hence, after a physical nonzero witness is paid, this pairing is strictly negative. No source, side, or resonance is removed, and no lower bound for the far-field norm has been assumed.

## Full resonance trace image

Let E be the complete Dirichlet eigenspace at k^2 of the smooth shell Omega, and N(E) its complete outer normal trace image. If g belonged to N(E), choose e in E with outer trace zero, inner trace zero, and outer normal derivative g. Glue e on Omega to U_o outside K. Zero values and matching material-outward normal derivatives across boundary K imply, by the distributional Green formula, that the glued field has no layer source there. It is the original-p outgoing sound-soft solution outside rho K; exterior uniqueness identifies it with U_r. Its outer trace is zero, contradicting the physical nonzero witness. Thus g is not in N(E). This argument includes E={0} and every possible eigenspace multiplicity. E is finite dimensional by compact resolvent, so N(E) is closed in any specified trace Hilbert norm in which its smooth functions lie; the distance of g to N(E) is strictly positive pointwise in parameters. No uniform distance over the entire open parameter range is asserted.

## Six signed coordinate axes, including reflections

For every real orthogonal signed coordinate permutation S, S K=K and S(rho K)=rho K. The function x -> U_B(S^-1 x;k,d) satisfies the actual Helmholtz equation outside B, all its zero boundary values, incident exp(ik (S d).x), and outgoing scattered radiation. Uniqueness therefore proves

    U_B(S x;k,S d)=U_B(x;k,d),
    F_B(S theta;k,S d)=F_B(theta;k,d),

for B=K and B=rho K. Choose S e1 to equal any one of the six signed axes. Equality for that axis would imply equality for e1 after substituting S theta and hence contradict its certified exclusion. Orthogonal reflections preserve outgoing exp(ikr); complex conjugation is never used. This finite symmetry argument proves only the six axes, not arbitrary incidence directions.

## Remaining obligation

Nothing above certifies a single new cell. The actual first unpaid arrow is still a continuous, complete physical nonzero observation on every currently uncovered closed ledger leaf, followed by independent review of the full A158 proof and certificates.
