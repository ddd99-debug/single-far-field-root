# M005 — why a separated filled component is not a new physical obstacle
AUTHOR_RESEARCH; fixed J-U001, original unit plane, all sources and hidden fluid retained. This is a direct test of the current E1/B2 bridge, not uniqueness or a topology-preserving reduction.

Let W_j be the mathematical own-solid zero extension and W_E the common field on E extended by zero. Both are locally Lipschitz; on every compact set the actual own-fluid gradients are bounded and the traces on the relevant zero walls vanish. Define the distribution mu_E=L W_E, with L=Delta+k^2. It is supported on boundary(E). On an ordinary exposed face of Gamma_j its density is q_j with the material-outward convention. On an exposed same-side coincident patch the common density is counted ONCE, not q_1+q_2. These local descriptions are not used to delete contact distributions: the global definition L W_E retains them without a stratification assumption.

The filled field u_j=W_j-W_E is compact and
    L u_j=q_j delta_Gamma_j-mu_E.                         (1)
This is a different source from the physical whole-wall q_j. Formula (1) also retains every buried/common-fluid contribution; it does not assume equality there.

Suppose the same-j separation conclusion of E1 is valid after its C044 audit. For a component C of O_j, choose a smooth real cutoff chi equal to one on a neighborhood of closure(C) and zero near every other same-j component closure. Compactness and positive separation make this possible. Since u_j vanishes off those closures, the cutoff derivatives have support where u_j=0 distributionally. Thus
    u_C=chi u_j,
    L u_C=chi(q_j delta_Gamma_j-mu_E).                    (2)
The compact nonradiating relative field u_C therefore has its COMPLETE exact source, not only the hidden Gamma_j term.

On an ordinary exposed opponent-wall entrance, j=1 for example, U_1 is in true fluid on both sides and its value is zero on Gamma_2. The interior filled field is U_1; its outward derivative is q_2. Zero extension produces source -q_2 delta_Gamma_2. This is exactly the second term of (2). On a buried own-wall face the source is +q_1. On an exposed own-wall face, q_1 in (1) cancels the same piece of mu_E. Hence the source can vanish on a whole exposed own-wall patch although the original physical normal q_1 does not.

For any compact smooth test psi the complete identity is
    integral u_C L psi
      = integral_Gamma_j chi q_j psi - <mu_E,chi psi>.    (3)
For an entire Helmholtz test the right side is zero. This equality is the legitimate non-scattering cancellation, not a separately imposed relation on freely chosen densities.

## Tested global consequence and first failed implication

It is invalid to identify u_C with an outgoing homogeneous field on all G_j: the opponent entrance carries -q_(3-j), generally nonzero. It is also invalid to identify chi q_j as the normal response of a new smooth whole-CB obstacle; the complete source includes the exposed-frontier subtraction and the cut geometry has not been proved smooth/connected-boundary/CB.

In particular, C033 cannot be applied to the vanishing of u_C on an exposed own-wall patch as if u_C were the actual p-response on G_j. This cutoff field has extra wall sources. The original p survives in W_j and W_E separately and cancels in their difference. Relabeling that difference as another unit-plane response would remove the source being tested.

The first missing bridge remains an ORIGINAL-SOURCE restriction on the two coupled complete measures in (3), strong enough to rule out a nonzero component. Separation and direct access permit exact localization but do not supply that restriction. No component deletion, new obstacle, state, or CB reduction is claimed.

## Reuse and dependency boundary

This is the same type of complete cutoff/non-scattering mechanism already located in C084; it is recorded as an interface test, not a novelty claim. The local physical calculations and (1)-(3) are direct. The unproved-in-this-file hypothesis of positive component separation is precisely what E2 is auditing against FULL C044/C033; no verdict is inherited. Without separation, (1) remains valid and (2) is not asserted with such a cutoff. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. N/X/CB/SC OPEN.

