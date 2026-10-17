# R005/A — Actual mixed source system: tangent symbol and its precise limitation

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. Parent RUN_ID and activation are exactly those in `runtime/ACTIVATION_BINDING.json`. This is a conditional tangent calculation at the same R002 M004 normalized component S. It is neither a proof of mixed zero mass nor an independent audit. No physical auxiliary illumination, density optimization, same-data deformation, or nonresonance hypothesis is introduced.

## 1. Statement, hypotheses, and the actual positive-mass entry

Retain the full original problem: preselected k>0 and d=(cos alpha,sin alpha), the coefficient-one p(z,w)=exp(lambda z+eta w), lambda=(ik/2)e^(-i alpha), eta=(ik/2)e^(i alpha), the original smooth Jordan source Gamma, actual q=partial_nu U, U=p-Sq, only U-p outgoing, and Sq=p throughout the original material. The companion is the reflected conjugate phase with p^#=p^(-1) and the kernel E^c=E-iJ/2. All source logarithms are on the canonical arriving lift.

If the particular angular measure mu assigns positive mass to Mixed, its reflection symmetry makes the z-source mixed face positive. R003 M001 gives finite limits on the same S and same canonical R. R003 M004 uses a single fixed derivative F=partial_z^(m-1)(VH#-V#H), whose F_z,F_w traces are nonzero almost everywhere by angular uniqueness. Its one-sided implicit graph therefore gives, near almost every z-source mixed arrival,

    w=phi(z), z in G next to a source arc,
    phi holomorphic on G and C-infinity up to that arc,
    phi'(b)!=0, phi(b) in G*,
    U_n(z,phi(z))=U#_n(z,phi(z))=0,

with the actual fixed integer n. This is not a two-sided continuation. To obtain a uniform positive-mass piece, take a countable subcover of the regular lifted collar neighborhoods and then a countable family of compact source subintervals. Some resulting set E has mu(E)>0. Shrinking that collar keeps phi in a compact subset of G* and keeps its actual n fixed. Thus all local source operations below concern an actual collar with the prescribed sheet, not an invented endpoint.

This reconstruction uses the bodies of R003 M001/M004 and R004 B/LOCALIZED_ANGULAR_ACTION_003. The latter's uniform characteristic-path construction also justifies its conditional action integral, but no global mu moment is transferred to mu|E/mu(E) here.

The result calculated below is a local high-frequency tangent symbol. At a point b with A=U_w(b,phi(b)) and B=U#_w(b,phi(b)), its two-phase shape/graph block on the exterior Hardy half is

                  [ -q(b)       A ]
    M(b,xi<0) =   [ -bar(q(b))  B ].                     (1.1)

The local orientation is fixed in section 4. Its determinant is -Delta(b), where

    Delta(b)=q(b)B-bar(q(b))A.                            (1.2)

The scalar Delta is not asserted nonzero. It is not a modulus square. A nonzero Delta makes this particular frozen half-frequency block invertible; this calculation does not establish the hypotheses of an analytic free-boundary regularity theorem, nor exclude the actual collar.

## 2. Exact source equations retained before taking a symbol

Set t_a=(z-a)(w-bar(a)), J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2 and B_0(t)=(J(t)-1)/t. Let L_a be the full actual source logarithm. Then

    U=p-integral E(t_a)q(a)ds_a
          +(1/(4pi))integral J(t_a)L_a q(a)ds_a,

    U#=p^(-1)-integral E^c(t_a)bar(q(a))ds_a
          +(1/(4pi))integral J(t_a)L_a bar(q(a))ds_a.   (2.1)

R004's exact decomposition gives

    U_z=lambda p+C_q/(4pi)+R_q,  U_w=eta p+T_q,
    U#_z=-lambda p^(-1)+C_barq/(4pi)+R_barq^c,
    U#_w=-eta p^(-1)+T_barq^c,                         (2.2)

where C_r(z)=integral r(a)/(z-a)ds_a and

    R_q=integral (w-bar(a))[-E'(t_a)+J'(t_a)L_a/(4pi)
                                      +B_0(t_a)/(4pi)]q(a)ds_a,
    T_q=integral {(z-a)[-E'(t_a)+J'(t_a)L_a/(4pi)]
                         +J(t_a)/(4pi(w-bar(a)))}q(a)ds_a.      (2.3)

The companion replacements in (2.3) are E -> E^c and q -> bar(q). On the actual graph (2.2) yields both old Cauchy equalities with the original p and p^(-1). None of (2.1)-(2.3) is dropped from the exact system. In particular the defect in (1.2) is exactly

    Delta=q[-eta p^(-1)+T_barq^c]
                -bar(q)[eta p+T_q] at (b,phi(b)).       (2.4)

There is no known sign for (2.4). Sheet-dependent full J terms remain in T, and changing the integer changes the specified arriving field.

## 3. Fixed geometry cannot supply a free density direction

One must distinguish fixed and varying geometry. For fixed Gamma and fixed original p, a density variation r preserving the complete interior identity satisfies S r=0 throughout D. It has zero boundary trace by continuity. Its exterior single layer is outgoing, so exterior Dirichlet uniqueness gives S r=0 in G. The normal-derivative jump then gives r=0. This argument preserves all interior resonances; it never inverts the boundary single-layer operator at k.

Thus treating q and bar(q) as two arbitrary adjustable densities at fixed Gamma would be an illegitimate overdetermined-system test. The only shape tangent considered next is a mathematical linearization of the displayed exact source identities with the original p held fixed. It is not assumed to integrate to a family of same-data obstacles, nor is any such family constructed.

## 4. Local source calculation of the shape tangent

Freeze a source point and rotate/translate local coordinates so the positive source tangent is tau=1 and the material-to-fluid normal is nu=-i. Material is locally y>0; fluid is y<0. Write a real smooth normal displacement as

    a_epsilon(s)=s-i epsilon h(s),

and the pulled-back density measure as

    q_epsilon(a_epsilon(s))ds_epsilon
                         =[q(s)+epsilon r(s)+o(epsilon)]ds.

The unknown r includes the arclength variation. Curvature and unfrozen coefficients produce lower-order terms in the calculation. The fixed p has zero Eulerian variation.

First use the COMPLETE interior identity, not just a physical boundary trace. For the frozen Laplace singularity of the actual Helmholtz kernel,

    Phi_sing(x,y;s)=-(1/(2pi))log sqrt((x-s)^2+y^2).

For a nonzero tangential frequency xi, its density potential in y>0 is

    (S_sing r)^hat(xi,y)=e^(-|xi|y) rhat(xi)/(2|xi|).

Moving the source by -i h differentiates this kernel by

    -h partial_(a_y) Phi_sing = -h y/[2pi((x-s)^2+y^2)].

Its convolution with q has multiplier -(1/2)e^(-|xi|y) on hq. The Eulerian variation of Sq=p is therefore zero in the material only if its principal terms obey

    rhat(xi)=|xi| (hq)^hat(xi).                         (4.1)

The conjugate phase gives the same relation with q replaced by bar(q). The fixed k Helmholtz correction has a milder local singularity and does not alter (4.1). Equation (4.1) is only the principal relation, not an exact global DtN identity.

Now evaluate at a mixed point (z,c), with c confined to the actual compact subset of G*. The singular part of the source field is

    +(1/(4pi))integral log(z-a)q(a)ds_a.

Its Eulerian shape variation is

    (1/(4pi))integral [log(z-s)r(s)+i h(s)q(s)/(z-s)]ds.         (4.2)

At z=t-i0, the Fourier multiplier of 1/(t-i0) is

    -i pi sign(xi)+i pi=2pi i 1_{xi<0}.                (4.3)

This follows from PV(1/t) and its elementary upper/lower half-plane residue, or by differentiating the logarithm and closing the exponential contour. Thus, for P_- the negative-frequency projection, the logarithmic term in (4.2) has symbol -P_-r/(2|xi|), while its moving-source Cauchy term has symbol -P_-(hq)/2. Substitution of (4.1) gives

    delta U_mixed = -P_-(h q) + terms of order <= -1 in h,
    delta U#_mixed = -P_-(h bar(q)) + terms of order <= -1.      (4.4)

Here and below the order statement is the frozen localized symbol statement: coefficients are frozen at b and xi tends to either infinity. It is not a claim of an already constructed global analytic pseudodifferential calculus.

Why the rest cannot change this leading block: J(t_a)-1 has a factor z-a and hence its logarithmic kernel is one order smoother before the density derivative; the derivative of that factor contributes at most a logarithmic kernel to a shape variation. E,E^c and the w-log are smooth in the source parameter near b because c stays separated from Gamma*. Far source pieces are also smooth. The actual finite deck correction is entire and contributes a smooth source kernel. All of them remain in the exact equation and can affect lower-order compatibility and global continuation.

Finally let v be the boundary variation of the mixed w endpoint while b varies by -i h. Differentiating the two exact zero equations gives

    delta U-i h U_z+A v=0,
    delta U#-i h U#_z+B v=0.                           (4.5)

Since U_z=-phi' A and U#_z=-phi' B on the actual graph, put

    chi=v+i phi' h.

This is precisely the graph variation at fixed z. On the fluid side it is holomorphic; its leading boundary frequencies therefore lie in the same exterior half as (4.3). Equations (4.4)-(4.5) give

    -q P_-h +A chi = lower-order terms,
    -bar(q) P_-h +B chi = lower-order terms.            (4.6)

This proves the frozen block (1.1). Conjugation relates the opposite frequencies of the real h and the reflected w-source problem; q and bar(q) have not been made independent inputs. At a point with qA!=0, the exact degeneracy condition is

    B/A=bar(q)/q.                                     (4.7)

If A=0 or q=0, division in (4.7) is unavailable; (1.2) is the valid invariant expression. No degenerate set is deleted.

## 5. Complementing-condition and scope audit

The domain used in the symbol screen is the one-sided exterior source collar. The unknown normal displacement h is real; chi is the boundary value of a one-sided holomorphic graph variation; r is determined at principal order by the interior full-layer identity. The leading Helmholtz interior decay roots are +/-|xi|. The actual exterior Hardy trace picks xi<0 in the stated orientation. The two mixed boundary equations have principal block (1.1).

Its invertibility requires Delta!=0. The exact source system currently gives no theorem that Delta is nonzero, zero, or finite type on all positive-mass collars. Even where Delta!=0, concluding analytic regularity would require a justified nonlinear analytic elliptic boundary formulation with the full source remainders and real/holomorphic boundary spaces. This note does not invoke such a theorem. If analytic regularity were established locally, it would still not exclude the collar: passage past all sources on the same S and an original-plane global contradiction would remain necessary.

The fixed unit p enters (2.1), (2.4), and the fixed-inhomogeneity argument leading to (4.1). The homogeneous principal block itself loses the distinction between a unit plane and a general fixed incident solution. It therefore cannot by itself be the single-illumination uniqueness mechanism.

## 6. Exact pressure test of the proposed final local implication

The old local Helmholtz test also tests a NEW assertion here, namely whether nonzero Delta alone excludes a mixed collar. It does not.

Fix 0<a<k, beta=sqrt(k^2-a^2)>0, ell=pi/a and

    V(x,y)=sin(a x)exp(i beta y),
    V#(x,y)=sin(a x)exp(-i beta y).

Both solve Helmholtz, are physical conjugates, vanish on x=0 and x=ell, and have a mixed complex zero graph w=2ell-z. At b=i y on x=0,

    q=a exp(i beta y),
    A=V_w(b,2ell-b)=-(a/2)exp(-beta ell+i beta y),
    B=V#_w(b,2ell-b)=-(a/2)exp(beta ell-i beta y).

Hence

    qB-bar(q)A=-a^2 sinh(beta ell)!=0.                 (6.1)

Thus even analytic local walls and the nondegenerate symbol coexist with a mixed collar in the local PDE problem. This is only an abstract test of that exact implication. It has no compact Jordan source, original unit-plane incident field, outgoing scattering decomposition, or actual angular mu. It is not a physical counterexample and is not used to alter the target.

## 7. Dependencies, search, reproducibility, and first unpaid arrow

Full local bearing bodies: R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002, N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001, M_GLOBAL_LOG_LIFT_004, M_DIAGONAL_CORNER_BARRIER_008 and I/INTERFACE_CHECK; R003 M_ANGULAR_ARRIVALS_001, M_MIXED_COLLAR_004, A/MIXED_COLLAR_BRIDGE_004, B/SOURCE_ACTION_002, M_ACTION_DECK_COCYCLE_002; all three assigned R004 B drafts. Paths, exact current hashes and full line ranges are in runtime/READING_LEDGER.jsonl. Old review labels are not extended.

Native search_001 returned unrelated micromagnetic, elasticity and harmonic lemmas; none supplies a theorem for the coupled mixed system. The web fallback located standard layer/shape material, but no external theorem is imported. Exact request and response files are retained. The symbol above is obtained directly from the original local logarithm, full interior identity and elementary Fourier kernels.

Reproduce (4.1) from the interior kernel variation, (4.3) with the exterior y<0 convention, the two terms in (4.2), then the moving-endpoint terms in (4.5). Direct substitution gives the determinant and (6.1). No numerical evidence is involved.

First unpaid arrow: the complete actual original-source equations, beyond this local tangent block, exclude a positive-mu same-S mixed collar. Mixed mass, corner-only tail, N2 and X2 remain unproved. Further research will use a different full-source relation rather than repeat the symbol calculation.

Terminal verdict for this bounded draft: CHECKPOINT.
