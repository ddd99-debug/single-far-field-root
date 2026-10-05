# C114 author C: early actual-field derivation

RH_MODE = RETHLAS_ONLY. HISTORY_AWARE bounded author, no descendants. Requested model gpt-6-astra, effort ultra; effective backend UNKNOWN. This is an author derivation, not an accepted theorem. Only this directory is writable by this role. Later findings are appended in numbered files.

## Object, hypotheses and dependencies

Use the attained C111 positive state S*=S(t0), t0=tau_old/4, the full exterior inner solver, actual nonspherical walls A=X_Q and B=X_1, and fixed denominator zeta*. All real controls and the outer wall unknown remain. Definitions and source are the full T019 task, shared EXACT_PLANE_PENCIL.md and C113 review_packet002 DEFINITIONS/PROOF. No old outcome label is a premise. The original p is unchanged. All equations below use k=1 normalization.

## A concrete residual and its flux derivative

On the fixed anchor slice, forward linearity gives exactly

    Fbar(t)=beta ell fP, beta=(1-t)/(1-t0), ell=(t-t0)/(1-t).
    bbar(t)=beta(b0+ell bP).

Here fP and bP belong to the SAME complete normalized plane response; they are not independent loads. This residual includes every angular degree. In particular beta ell=(t-t0)/(1-t0); at ell=1 it is fP/2, so reducing geometry or source-coordinate radii cannot reduce it.

The actual source-free fluid shell and its zero inner wall give

    Im integral_B conjugate(Fbar) bbar dS=0.

For a real variation, pulled back to the same outer chart, let j be the relative area derivative. Exact differentiation gives

    Im integral_B [conjugate(delta Fbar)bbar
                    +conjugate(Fbar)(delta bbar+j bbar)]dS=0.

The delta bbar term includes the source, geometry, center and tangential transport derivatives of the actual re-solved field. It cannot be omitted off zero. If a projected correction produces delta Fbar=-Fbar+r with real constant r, its required remaining row is

    r Omega=-Im integral_B conjugate(Fbar)(delta bbar+j bbar)dS,
    Omega=integral_B Im bbar dS.

Thus nonlinear constant recovery and surjectivity of a projected linear equation are distinct. This identity alone supplies no correction.

## First unsupported arrow, saved before further analysis

The complete actual source-specific residual -P0(beta ell fP), together with all low/gauge/mean/center rows and dc/t0, has NOT been shown to admit a real uneliminated correction with an affordable full shape/source norm at a new finite-plane state. Neither a scalar flux reserve nor the old SECTION residual bound proves that range-and-cost assertion.

## Scope and reproduction

This is an exact identity and identified proof obligation, not a protected tube or a new exact state. Reproduce by linearity of the complete inner Dirichlet problem and differentiating the shell Green identity including its current area. No scattering approximation, finite-mode model, numeric continuation, service call or model test was used. The next analysis tests the actual residual/source alignment and the seed-to-anchor flux transfer, and must keep the original Rt and cumulative width costs.
