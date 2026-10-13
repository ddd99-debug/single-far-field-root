# F2 continuation02 — complete outgoing correction and real exterior work

AUTHOR-UNVERIFIED working derivation. No submission or descendants. Same
Stage08, same sub27 home and original physical fields. The direct quota
override and project-root LIVE_STAGE.json have been read; no replacement
wallclock is set. All older bodies are preserved.

## 1. First exact formulas: the correction must carry the whole wall

Fix an ORIGINAL obstacle D, its entire connected own exterior G, and its
complete smooth wall Gamma, with material-outward normal nu pointing into
G. Let E_k f be the outgoing exterior Dirichlet solution with boundary f,
and Lambda_k f=partial_nu E_k f. The sign convention gives principal
symbol -|xi| for Lambda_k. No positivity of its real part is presumed.

For the actual carrier m and the axial Killing derivative K, put

    P=K^2+m^2, R_zeta=P-zeta K,
    W_zeta=R_zeta U, I_zeta=R_zeta p,
    b_zeta=W_zeta|Gamma, q_zeta=partial_nu W_zeta.

The complete outgoing correction and the corrected field are

    h_zeta=E_k b_zeta,
    T_zeta=W_zeta-h_zeta=I_zeta-E_k(I_zeta|Gamma).       (C2.1)

Indeed W_zeta-I_zeta=R_zeta s is outgoing with boundary b_zeta-I_zeta;
uniqueness on the connected ORIGINAL exterior gives

    q_zeta=Lambda_k b_zeta+e_zeta,
    e_zeta=partial_nu I_zeta-Lambda_k(I_zeta|Gamma).      (C2.2)

Thus T_zeta vanishes on all Gamma, with normal derivative e_zeta. This
is a mathematical derivative/source construction from the given field,
not another measured incidence. It imposes no invariance of Gamma.

With <f,g>=integral_Gamma conjugate(f)g, the exact REAL correction work is

    Q_k[b_zeta]:=-Re<b_zeta,Lambda_k b_zeta>
      =-Re<b_zeta,q_zeta>+Re<b_zeta,e_zeta>.            (C2.3)

Both integrals are over the entire original wall. The second is the
complete original incident/source response; it cannot be omitted.
The next sections will derive its frequency-dependent spectral estimate,
all infinity terms, and the precise surviving part of the finite defect.

First unpaid arrow at this initial save: control of the negative spectral
part and the complete source term strongly enough to force separation.
