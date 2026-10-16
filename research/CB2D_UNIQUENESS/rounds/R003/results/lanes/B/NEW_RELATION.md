# R003/B new relation and exact scope

Status: author derivation, pending fresh review. RH_MODE=RETHLAS_ONLY.

For the actual M004 component S, its canonical lift to the logarithm-sum
cover X lies in one primitive level:

    dPsi=alpha(U,U#),       Psi|S=0,       Psi#=Psi.

The proof uses pi_1(X)=<(1,-1)> and the actual inner zero wall to kill
the only alpha period. It does not assume X is simply connected.

Every finite finite-sheet source arrival has Psi_e=0. C1 one-sided
regularity of the full fields is enough to extend Psi continuously;
no regularity of the arriving end of S is required. On the physical
source wall Psi=c_- is one real constant. Consequently every actual
mixed z-source arrival obeys, along its full actual characteristic path,

    integral (f dg-g df)=-c_-,

with f,g retaining the complete mixed integrals. Every actual corner
arrival obeys

    A(t_actual)=B(t_actual)=0,
    -1/4 integral_u^{t_actual}(B A'-A B')dv=-c_-.

Here A,B are the full unwrapped source integrals from SOURCE_ACTION_002,
and t_actual includes the arrival-determined integer turn. The equal
action value is shared by ALL arrivals of this same S.

The actual deck dependence is fully computed in DECK_COCYCLE_005. With
xi=-i/2, a=Psi(TQ)-Psi(Q), b=Delta(TQ)-Delta(Q), dDelta=gamma,

    Psi(T^nQ)-Psi(Q)=n a+xi b n(n-1)/2,
    da=xi gamma+xi² eta,       db=2xi eta,
    gamma=alpha(U,H#)-alpha(U#,H),   eta=alpha(H,H#).

The complete source loops give

    a_c=-1/4 integral_full_loop(B A'-A B')dv,
    b_c=i integral_full_loop(B H'-A(H#)')dv.

The cubic coefficient is zero because eta is entire-exact. The physical
pairing -N is real and cancels in the physical gamma period; it is not
a nonzero additive cocycle constant. Reflection gives b#=-b and
a#=-a+xi b, with reflected integer -n retained.

Actual unit-plane behavior proves that a and b do not both vanish
identically on X. This ambient fact does not exclude their common zeros
at the relevant source arrivals. At simultaneous U=U#=H=H#=0, the action
admits at most two decks unless the whole quadratic vanishes. No
nonvanishing or sign has been proved on that boundary locus.

The symmetric form beta has the exact nonzero period
integral beta=-iN(wind_z-wind_w)/2. Its full mixed jumps are reconstructed
in SOURCE_FLUX_DRAFT_001. That is a balanced source identity, not the
new exclusion sought by the task. The source action and deck formulas
supply additional necessary component information but no contradiction.

FIRST OPEN ARROW: prove that the actual original-plane-source arrival
set of this same nondegenerate S cannot satisfy its full phase, common
action and deck equations together with the coupled arrival constraints.

