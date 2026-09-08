# Bessel, angular-symbol and ideal-Watson subaudit

RH_MODE = AUDIT_RH. Model/effort: inherited gpt-6-astra / ultra. History: current user packet and this run's prompt only. This is a bounded subaudit, not a whole-packet verdict.

The assigned mathematical interfaces were reconstructed in manuscript order. No substantive failure of the A5/A7 bootstrap, positive-support actual symbol representation, endpoint density matching, D/Q normalizations, or ideal one-root Watson calculation was found. Two local proof-text defects are recorded in `statement_checks.json` and were reported to the root before synthesis.

1. **ANG-01, first false displayed bound.** In ANGULAR_SYMBOL_CLOSURE §4 the complex-disk inequality with `(2L)^(2h)/(2h)!` is false for unrestricted L>0. With h=1 and L=1/4 the inner sum is 9/32 and the claimed bound is 1/8. Restricting the disk radius to L>=1, or using `(1+L)^(2h)/(2h)!`, fixes this local estimate without changing any density or theorem constant. The real-line integer-remainder estimate is separately sound.
2. **ANG-02, unsupported intermediate limit.** ACTUAL_BESSEL_SYMBOLS_v3 §6 says the logarithm of the E7 remainder divided by r^(1/3) tends uniformly to zero. Only an upper bound follows; no zero-free/lower bound is given. The stated reflected upper bound for the actual field still follows by the triangle inequality, so this sentence is unnecessary.

Fresh exact arithmetic replay succeeded: 3,981 angular identities and 277 Watson identities. These checks establish only finite algebra. The infinite symbol tails, compact beta integrals, all angular endpoints, and differentiated uniform remainders were checked analytically and separately. Replays used only the installed interpreter and preserved full outputs and logs below this directory.

The Watson source extracted from its code fence includes a trailing blank line. Removing only extra trailing whitespace and retaining one final newline gives SHA256 `4a9885624e82bbfdb74b0645a38dbd83984f4ec50779abd58c3a90c171e3d573`, matching the supplied original source binding. The replay source itself was not changed; its own hash is recorded.

Reproduction: run `angular/exact_angular_checks.py` or `watson/exact_watson_checks.py` with `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -X utf8` from a new copied directory if preserving the existing generated JSON. Read `statement_checks.json` for each derivation and its dependency boundary. External DLMF reference checks were assigned back to the root, not replaced with this review's opinion.

First open arrow for the root: adjudicate the exact completed contrast assembly together with these two local proof-text defects and the independent remaining lanes.

AUDIT_FAILED
