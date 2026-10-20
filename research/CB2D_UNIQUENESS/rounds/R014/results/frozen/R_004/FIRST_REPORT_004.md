# R014 / R / first frozen report 004

Stage: actual-source symbol and complete-contour certificate challenge.
Verdict at this first freeze: CHECKPOINT.
Role: participating nonleading challenger, nonauthor of coordinator 010/012;
not a fresh whole-problem reviewer. RH_MODE = RETHLAS_ONLY. Requested
Astra/ultra; actual backend UNKNOWN.

Original problem: cb2d/CB2D-R001-20261016. TERMINAL_DUAL_TRACK remains active.
The original fixed k,d, coefficient-one plane wave, all complete smooth
Jordan materials, all actual sources, resonances, tails and hidden fluid
remain the target. Native main and Goal identities are unchanged; neither
is being operated by this lane. Activation
CB2D-R014-20261020T150352Z-e3558c10; hard end
2026-10-20T21:03:52Z. Clock read before this freeze:
2026-10-20 16:46:35 UTC.

## Input versions

SHA-256, paths relative to this isolated workspace:

| Input | SHA-256 |
|---|---|
| input/coordinator/COORDINATOR_FULL_SOURCE_SYMBOL_010.md | 9835565bd271f44647988c4cfa1c578f2fb6e5302d085375ce9a0f95e19a1f63 |
| input/coordinator/COORDINATOR_SYMBOL_CERTIFICATE_012.md | 308ddd1f1e1fcdad616cd0b22f71f4b0dafa4251ae8d66f72e2e099422da06bd |
| input/coordinator/coordinator_probe_010/ACTUAL_SOURCE_SYMBOL.json | f3a5eaa20cb35ef3bcfbf8f54c4d620b1f91167df767fe40bca8cc3f5c499ea9 |
| input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json | f0cf0230d6bc39cd292034839d94c95c1a6aaf4dfee9bc34b19c74041a2f9b14 |
| input/coordinator/certificate_scripts/certify_symbol_011.py | 2460187bf51a2a4620e4c007dd9f90ae7f902767b730e878b691da1ae60ad885 |
| input/coordinator/certificate_scripts/certify_symbol_012.py | 191452e72dae8524965c3d972c1dbf7c19c6afb3aedc6f2c5c68985f502878ad |
| input/coordinator/certificate_scripts/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json | 7a2c59ee66d4298c2ff72274aa93d843d39f1c861c9f0399a171d2753dad9ac8 |

Both mathematical documents, both scripts, the failure receipt and the
short diagnostic have been read completely. The large certificate JSON
has been inspected, but its first raw display was truncated: this is not
a claim of complete human reading of every coefficient or crossing.
All its records will be parsed and compared in the subsequent audit.
Current input contract, mathematical targets, source map and clock have
also been read. Earlier 001/002/003 packets remain frozen.
CHECKSUMS_003.sha256 currently hashes to
296059b085c70842593df73589db753bcd0ec2657dcf5e04ef23a9ca050a44a6.

## Claim under challenge

For the actual original-plane disk fields at dimensionless a=2,b=6,
the far-field Newton equation pulled back to the outer trace is
E(h q2)-g q6=T. Its necessary real phase equation, without division at
q6 zeros, has desmoothed operator

    A = P^(-1) Im[M_conj(q6) E M_q2],   P_n = (1/3)^|n|.

Coordinator 010 proposes the positive-frequency principal symbol

    a_plus(theta) =
      [q6sharp(theta-i log 3) q2(theta)
       -q6(theta-i log 3) q2sharp(theta)]/(2i).

Coordinator 012 claims a complete-contour enclosure giving winding 6,
and hence real Fredholm index -12. That would exclude a right inverse
onto arbitrary desmoothed real phase data. It would not determine
whether the particular original residual f belongs to Ran(A).

## First checks and unpaid carrying links

The literal 011 failure is present: finite_moments constructs out but
does not return it. In 012 it returns out. The output destination also
changes. No certificate is inherited from the failed implementation.
The probe explicitly remains uncertified. The 4096-mesh comparison
failure must remain part of the successful script's record.

I have not yet reproduced or accepted the numerical certificate.
The next checks are the original q and scaling constants; analytic
sharp rather than nonreal pointwise conjugation; bounded conjugated
multiplication, compact off-diagonal blocks and the real index sign;
the gamma enclosure, every retained integer Hankel interval and every
omitted tail; exact Laurent coefficient construction; node coverage,
reflection and winding orientation; the full-contour/polygon homotopy;
and all floating operations covered by the declared Horner budget.

The arithmetic assertion radix=2,mant_dig=53 is not by itself an audit
of every binary64 operation. I will either derive a valid bound under
the stated model or identify the first unsupported implication.
Agreement of floating winding numbers does not fill this obligation.
Any added proof or correction is explicitly participating author work,
not independently accepted new mathematics.

Only a path-adapted reproduction of 012 may be executed, preserving
the original source and limiting all output to results/R014_R/.
No such adaptation, execution or mathematical repair precedes this
first-report freeze.

## Scope at freeze

U absent; B absent; N absent. No general N2/X2/X0/M conclusion.
Earlier scoped P/D findings are unchanged. The current candidate is
a D-scope operator obstruction at one actual trial, with acceptance
of its certificate still pending this audit. The first open arrow for
the physical correction is the particular full real right-hand side
to an admissible real correction, including the original equation at
q6 zeros. Neither an index nor a polygon winding supplies that arrow.

No whole verifier, service, memory/search retry, nested model, Git,
Goal or shared-store operation is authorized or used. Completion of
this stage will not close R014.
