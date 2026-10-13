# C1 — fixed intensity interaction, complete source cost

Terminal verdict: CHECKPOINT

The selected interaction is completely evaluated at author level. No uniqueness case closes. N/X/CB/SC remain OPEN. Contribution level D; FRESH_NOT_SUBMITTED; NOT_FORMALIZED.

For the same actual unit-plane pair J-U001, define mathematical zero extensions W_j, rho=|W_1|^2-|W_2|^2, and A=Re(grad W_1 tensor grad conjugate W_1-grad W_2 tensor grad conjugate W_2). These vanish on E and retain both actual hidden-fluid fields. The fixed weight is phi=|.|*rho, without any rescaling or changed physical field. Let X=grad phi,

    Q=double_integral rho(y) A(x):(I-e tensor e)/|x-y| dxdy,
    P=integral_Gamma1 (X.nu_1)|q_1|^2
                        -integral_Gamma2 (X.nu_2)|q_2|^2.

The full commutator and both complete original walls give

    4pi||rho||_2^2+2Q+P=0.

Distinct smooth materials would give rho nonzero by own-exterior continuation. The exact first unpaid inequality is therefore an INDEPENDENT actual-source estimate 2Q+P>=0. It is not furnished by this identity.

A spatial reconstruction makes the cost concrete. With

    B(y)=integral_Gamma1 nu_1(x).(x-y)/|x-y| |q_1(x)|^2
                    -integral_Gamma2 nu_2(x).(x-y)/|x-y| |q_2(x)|^2,

one has B(y)=-4pi rho(y)-2 integral A(x):(I-e tensor e)/|x-y|dx and P=integral rho B. On strict nesting this yields the necessary inequality B(y)<=-4pi rho(y)<=0 and P<=-4pi integral_Omega |U_1|^4<0. Thus the positive discrepancy square is paid by an actual negative two-wall pressure. This is a necessary source relation, not an incompatibility or a new nesting exclusion.

For general geometry the nine material/hidden-fluid interaction terms are retained explicitly. The mixed term has no sign from convexity of |x-y|, because both rho and A are signed. A minimal exact local Helmholtz test rejects that pointwise sign argument; it does not construct or refute an actual obstacle pair. Equal force and torque remove only constant and skew-linear tests. The surviving complete matrix moment is integral x_l dm_i=-2 integral A_il, and B(R eta)=-(2/R)(tr G-eta.G eta)+O(R^-2), G=integral A. No unaccounted far tail or missing force term remains.

Read the proof attempt in [FIRST_DERIVATION_001.md](FIRST_DERIVATION_001.md) and its completed evaluation in [DERIVATION_002.md](DERIVATION_002.md). The second file independently checks the same constants through distributional stress and the intensity Laplacian. Full round34 and round33 S/P were read; their provenance is bound in READ_SCOPE.json and FOREIGN_EVIDENCE_LEDGER.json. No foreign verdict was used as a premise, and no acceptance is inherited.

This is a C1 mechanism boundary and return to the main author. It does not end the run, pause the topology Goal, close other roles, or authorize a new stage. No owned descendants or verifier requests exist. Effective child service tier/backend remain UNKNOWN; request IDs belong to the main's actual registry.
