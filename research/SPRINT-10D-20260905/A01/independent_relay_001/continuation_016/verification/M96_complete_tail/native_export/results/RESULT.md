# M96 independent verification

Terminal verdict: **AUDIT_FAILED**.

The requested complete package cannot be accepted because its supplied source
and raw certificate are not bound by the same SHA-256. No unresolved mathematical
error or analytic gap was found after the reconstructions recorded below and in
the run memory. The strict JSON verdict is `wrong` because the source-binding
requirement is part of this verification boundary.

RH_MODE=AUDIT_RH. History visibility: current user packet, its current-run
`prompt.md`, local verifier instructions, public primary sources and fresh work.
Requested mathematical roles: gpt-6-astra / ultra. Effective backend identity:
UNVERIFIED. No prior verifier acceptance or other lane's mathematics was used.

## Exact computation

The supplied executable was extracted unchanged and run with argument `02` in
`certificate_audit/verifier_root`. Its `parents[3]` output destination stays in
that new verifier-owned tree. The installed interpreter was used; no runtime or
package was installed or changed.

Recursive comparison checked every key, array length, type and scalar value.
All 1,310 non-hash scalar leaves matched exactly, including roots, endpoint
intervals, pivots, multipliers, inverse row bounds, rational inequalities and
Python metadata. The sole mismatch is `source_sha256`:

- Raw certificate: `6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94`.
- Supplied source, as captured with CRLF: `9045a7f46bc231b3d5a378ec3c34a8457788754dc9a4d4c470a69781a09994a8`.
- Supplied source with LF serialization: `e8cbf5846641ff2e9f36102abc7026654be57519cb51b7802bb7ccdc406ee3b9`.

Neither ordinary newline convention nor the checked terminal-newline variants
matches the claimed digest. This is missing byte-provenance evidence, not a
counterexample to the finite inequalities. The fresh certificate independently
supports those inequalities with the supplied executable.

## Mathematical findings

The exact arithmetic, Taylor remainders, first-two-root isolation, nonzero
divisors and finite inverse bound below 13 pass reconstruction. The infinite
operator argument was checked separately, including both head/tail couplings,
the coefficient norm conversion, factorial forcing, reconstruction at infinity
in degrees zero and one, whole-wall identities, outgoing smooth convergence and
the removable polar factors.

The uniform reversed-Hankel estimate and its differentiated majorants support
the radial and first-field asymptotics. The coefficient remainder in (26) has
the stated unique dominant term and phase. Its complete angular series has
the stated order 1/3 and type, with a noncancelling lower bound on the positive
imaginary axis. The commutator, source identity, both wall asymptotics, determinant
argument, resonance flux factor and necessary order-1/2 bound also reconstruct.

One reviewer flagged the meaning of `s_l` in (35). Root reconstruction resolves
this concern: for the scalar wall condition `Im(C_l h_l(r))=g_(r,l)`, (35) is
`s_l=Im(C_l)`. The component and full outgoing rapidity conditions are equivalent
here. This observation is retained in the detailed audit and memory; it is not
an unresolved gap in the final report. Explicitly displaying the two real
equations would improve the exposition.

METHOD's auxiliary counterexamples are valid. The finite numerical diagnostics
remain unverified observations and nonpremises; none was used as all-degree
evidence. No actual nonlinear mismatch lower bound was established.

## Scope and one first open mathematical arrow

> Prove a lower bound on an unbounded sequence of the actual dgamma_l in
> (33), after the exact cancellations in (30)--(31), that violates (36)
> (or prove a corresponding violation of (34)).

QTAIL, QTAIL4 and both original fixed-k,d, coefficient-one inverse-obstacle
alternatives remain unresolved. The selected first field is an auxiliary seed
derivative. No obstacle counterpair, global uniqueness theorem, higher jet
certificate or Lean proof is asserted.

## Repair and reproduction

Supply the original source bytes matching the raw certificate, or freeze the
supplied source with its actual hash and a regenerated certificate. Preserve
the old pair and disclose the provenance correction. Mathematical value
agreement alone cannot establish equality of source bytes.

See `certificate_audit/AUDIT.md` for exact reproduction commands and arithmetic
review, `certificate_audit/comparison.json` for every compared scalar path,
`AUDIT_DETAILS.md` for the analytic reconstruction and root adjudication, and
`nonlinear_audit/RESULT.md` for the independent nonlinear review. Raw stdout,
stderr, executable source, fresh JSON and checksums are retained. The final
machine-readable report is `verification.json`.
