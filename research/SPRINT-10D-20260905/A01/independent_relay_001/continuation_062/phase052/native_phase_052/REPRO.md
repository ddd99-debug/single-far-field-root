# Reproduction and evidence scope

Use the already installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. All scripts use the standard library. Do not install dependencies or overwrite frozen phases. Copy selected scripts and their explicitly named input JSON files into a newly authorized output directory for a replay; scripts write next to themselves.

The numerical dependency order is response_search.py run_a45, refit_test.py run_a, repaired_search.py repair_b, radial_test.py run_a, feedback_diagnostic.py repair_b, solver_checks.py, peak_search.py, final_diagnostics.py, common_ball_test.py. run_a/repair_b/peak_c JSONs and logs preserve all iterations; independent outputs include complete sampled fields. The new common-component test uses the final peak geometry and recomputes both old boundaries jointly. Its estimate is NOT certified by the one-component star-shaped theorem.

No numerical output is a mathematical certificate. Solver checks, source refinement, angular shifts and radial minima are sanity/hostile diagnostics. No old certificate was rerun unchanged. The complete analytic candidate does not depend on these values.

build_candidate.py reads only complete phase051/F and local S/P_BODY, then writes full P/req1 and source binding. author_scope_check.py preserves the rejected original and produces the explicit B-regularity repair S2/P2. SCOPE_DIFF identifies the two exact replacements. req2_PREPARED is the pre-verdict prepared version; req2 is the actual second submitted object. bind_return.py extracts exact returned content, checks equality to the structured object and request statement, and records hashes. The native service return is preserved before analysis.

The theorem proof is all-mode analytic, with no Lean/Horizon claim. Existing proof foundations and public papers are included/read as described in SOURCE_BINDING and LITERATURE; no private unavailable parent or old verdict is a premise. Final nonauthor original-goal audit has not been reached.
