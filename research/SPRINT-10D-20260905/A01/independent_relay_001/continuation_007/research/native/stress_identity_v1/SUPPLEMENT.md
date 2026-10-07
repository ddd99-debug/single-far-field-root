# Additional proof for arbitrary contacts and crossings

## Analytic regularity detail
In the complete physical-analyticity proof included below, one can make the regularity bootstrap explicit. The solved boundary equation is mu=-2p-2(K_q-i eta V_q)mu. The smooth-surface layer operators gain one Holder derivative, locally uniformly for q near the fixed positive real k, and are analytic in these mapping norms. The equation therefore bootstraps the norm-analytic density successively from C^{0,alpha} to every C^{m,alpha}. The trace identities and local Dirichlet regularity give the corresponding differentiated smooth exterior traces. This supplements the included proof without changing its statement.

## Spatial derivative detail
The outgoing spatial derivative used in the included physical-stress proof can be read directly from the compact-sphere representation of a radiating field s. For x=r omega, uniformly for y on the fixed integration sphere,

    partial_a Phi_k(x,y)=ik(a dot omega)exp(ikr)exp(-ik omega dot y)/(4pi r)+O(r^-2).

The same differentiated expansion holds for the normal-y derivative of the kernel. Differentiating the representation hence proves that partial_a s is outgoing with far field ik(a dot omega)F. Since (partial_a-ik a dot d)p=0 exactly, the field V_a in the stress proof is outgoing with the far field stated there. This does not differentiate an uncontrolled remainder.

# lemma lem:relative-dilation-pressure

## statement
For an arbitrary same-data pair in the separately stated theorem, P_2(c)-P_1(c)=2k^2Q, with no boundary separation, contact or crossing restriction.

## proof
Fix a ball B_R containing both obstacles and c. Set

    T_j=Re(grad U_j tensor conjugate(grad U_j))
            -I(|grad U_j|^2-k^2|U_j|^2)/2.

The included stress proof derives div T_j=0, symmetry, and

    trace(T_j)=-|grad U_j|^2/2+3k^2|U_j|^2/2.

Apply the divergence theorem to T_j(x-c) on the individually smooth domain G_j intersection B_R. On the obstacle boundary the outward normal of the integration domain is minus nu_j, and T_j nu_j=|q_j|^2 nu_j/2. Consequently

    integral_{S_R}(x-c) dot T_j nu - P_j(c)/2
       = (1/2) integral_{G_j intersection B_R}
                       (-|grad U_j|^2+3k^2|U_j|^2).

Subtract the j=2 identity from the j=1 identity. The entire outer integrals cancel, since Rellich and unique continuation give U_1=U_2 with all derivatives in a neighborhood of S_R. Separately, ordinary Green's identity for each field, with its own whole zero boundary, gives

    integral_{G_j intersection B_R}(|grad U_j|^2-k^2|U_j|^2)
          = Re integral_{S_R} conjugate(U_j) partial_r U_j.

Its right sides agree. The relative gradient integral is therefore exactly k^2Q, while the relative mass integral is Q. Substitution into the subtracted stress identity gives (P_2(c)-P_1(c))/2=k^2Q, as claimed. There is no integration over the possibly rough difference, and no matching assertion in bounded common-exterior pockets. All quantities are finite before subtraction.

# theorem thm:full-plane-moments-and-relative-dilation

## statement
STATEMENT_INSERT

## proof
The complete physical-stress proof below establishes both plane-specific vector identities for every admissible obstacle and the strict sign for a nonempty obstacle. Equality of F makes their right sides identical for a same-data pair. The preceding relative-dilation-pressure lemma gives P_2(c)-P_1(c)=2k^2Q for arbitrary geometry. The complete relative-intensity/common-scaling proof below establishes L_F(B_c)=2k^2Q, with the exact coefficient-one scaling of the original plane. Equating these formulas proves the asserted identity. Its strict nested conclusion follows from the positive-mass argument in that same complete proof. None of these steps uses the auxiliary standing-wave diagnostic or its force calculation.

## Scope, dependencies, first open arrow and reproduction
Every carrying proof is included verbatim before the final supplemental lemmas and theorem. The exact source files and their hashes are in ASSEMBLY_AUDIT.json; a prior verdict is not a premise. The mathematical inputs are the original physical boundary-value problem, classical layer traces and local elliptic regularity, explicitly derived Green and stress identities, and the exact scaling transformation. The first unresolved arrow is exclusion or exact realization of an isolated same-data original physical pair satisfying these identities. Nonzero first variation and positive relative mass for nesting do not exclude an isolated coincidence. The source and verification ledgers distinguish the helper's auxiliary diagnostic from this theorem.

Reproduce the proof by checking the signs on the two smooth truncated exteriors, the outgoing kernel differentiation and the exact affine scaling; no numerical computation is required. The saved request contains every proof block below plus this supplement and the exact statement.
