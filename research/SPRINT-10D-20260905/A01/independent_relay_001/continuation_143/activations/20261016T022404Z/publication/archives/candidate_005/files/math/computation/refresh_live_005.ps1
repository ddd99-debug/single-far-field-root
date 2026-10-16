$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$resultDir=Join-Path $workspace 'results/c143'
$utf8=[System.Text.UTF8Encoding]::new($false)
$resume=@'
# C143 same-activation resume

CHECKPOINT. T_Q1 and general CB UNRESOLVED. The phase continues after local
freezes and reviews. Current main work is the POST-FIRST-CROSSING actual
source-cycle/branch law. Read RESULT.md, packet005 and journals017-022.

Packets001-004 have actual native correct responses with empty errors/gaps,
ONLY within their exact ACCEPTANCE_PACKET_00n.json scopes:
001 actual return/quartic defect;002 central exclusion and explicit visible
source contact;003 local ambient exit and finite-block consequence;004
regular actual period with conditional wall tests. No acceptance transfers.
Latest accepted run004:20261016T042001Z_32ff18d39e1c,
session01a142f0-3c36-76d0-b026-087b46c7793b,
response SHA256df00e41fed679dc2a31df27f2828f0ec313e29b0115ca792bd566c0d75e4d0ba.

Packet005 is FROZEN AND READY, not accepted. Coordinator owns dispatch.
Review target T_first_contact_continuation_Q1, exact packet002 visible start:
b0=Q rho e1 has a reference-wall patch in G_D with exterior-K collar in
the common infinity component. No hidden-start accessibility is inferred.
The candidate gives compatible full actual/sharp holomorphic germs through
the FIRST original-real-source incidence, retaining all multiple contacts.
It does not exclude a new D class or identify the later physical far branch.

Exact005 bindings:
STATEMENT_PACKET_005.md4727bytes,
0963ee922f2277a895cded95744aa333d4ba458da9af3e4caef36e10fcd9e8e3;
PROOF_PACKET_005.md49648bytes,
572921ed809653250fe443768ec7d2469fe30a8e892f2b75cc110f380faed04d;
DEPENDENCIES_PACKET_005.md6497bytes,
6b24bc7304b3328361c41e9d0084863a5a2badc4bfe85e1a43ff271957676607;
REVIEW_READY_005.json12253bytes,
06a88915e385c44d614c027baf4f8f2c241ba9046420670da40fc11e91bb80ca.
All twelve old frozen statement/proof/dependency files001-004 were checked
unchanged during this freeze. Do not overwrite any frozen or old journal byte.

The new proof uses Y=(z,b,ib), b^4=(z^4+z^2-1)/2,
N=(n,m,i ell), chi=n^2+m^2-ell^2>0, first-source theta>=-b'.
The closed forward arc theta>=theta_+=-4b/(n+sqrt(chi)), plus(z,0,0),
has entire R-to-source segments outside K. Its actual first D sources
therefore have common-fluid s_D=s_K and both ambient analytic traces.
The remaining compact sources have d=N.(v-Y)<=-eta<0.

The actual source deformation is v1,v2 unchanged,
v3_new=y3-sqrt((y3-v3)^2+lambda psi(v)), root initially y3-v3.
It transports the FULL Green two-form and has q_new=q_y(v)+lambda psi(v).
The positive-q homotopy pays the entry lift. The cutoff moves the chain;
it is never a holomorphic replacement density. On a past null rim
y_h(a)=(1-h)Y+h a, q_yh(v)=(1-h)q_Y(v)+h|a-v|^2, so only v=a can be
incident. Bad sources have P_M(y_h)<0 uniformly for small h. This pays
a positive compact source gap on the WHOLE closed exterior initial patch,
including all wall corners, with actual holomorphic data and source norms.

Lorentz Gaussian normal coordinates give principal normal coefficient1
and no mixed normal principal term. Tangential commutators satisfy
E_m'<=C(m+1)E_m+C sum_(j>=2)binom(m,j)B^j j! E_(m-j+1)+lower.
The factorial majorant has an exponentially shrinking but positive radius.
The PDE recovers normal derivatives with an extra constant per normal
order, yielding factorial bounds and full analyticity across the wall.
A structure-preserving smooth Galerkin construction and exact causal flux
are included; the negative mass is retained. Energy uniqueness on an actual
past open set identifies the constructed analytic solution with the same
incoming germ. Schapira is NOT imported as a black-box theorem.

First OPEN arrow after this local candidate: construct or constrain the
actual source cycle/branch through the subsequent incidence interval so
that its OWN two-phase far estimate is paid. Do not identify the mixed
solution with a later principal real-source integral by fiat. Packet003
keeps exact entry/exit lifts and full traces; packet004 keeps possible
regular periods and source-period versus target-return distinctions.
The radius-four source lift c=1 in004 is NOT an actual target monodromy.
The full-wall pairing is2i kappa||F||^2 but return preservation is not
automatic. Hidden starts are a separate unresolved limitation.

Journal019 proves all finite incoming jets by source integration by parts,
but no factorial estimate from smooth gamma_D. This is preparation; the
initial analytic patch in020 supplies the different factorial input used
in021-022. Old journal002 translation error and journal003 correction are
preserved. Correct normalization phase:
F_norm(theta)=a^-1 exp(ik(O theta-d).c)F_phys(O theta).

Sole author, RH_MODE=RETHLAS_ONLY, V2_FULL_HISTORY within this workspace.
No helpers, author verifier, Horizon, controllers, Goal/timer, Git mutation,
configuration/account/install/paid changes. Coordinator owns review and
publication. Requested Astra/ultra/priority; backend UNKNOWN. Actual native
memory_init/theorem-search permission refusals and old download refusal
are preserved without retry/bypass. Ordinary math files remain writable.

Immutable T0=2026-10-16T02:24:04.326263Z. Two-hour checkpoint recorded04:24.
Next06:24,08:24,10:24 UTC; mature freeze priority10:24; closeout11:54;
HARD_END12:24:04.326263Z, no model action after. Existing watchdog is not
reset. Local correct or a turn return does not complete the research phase.
'@
[System.IO.File]::WriteAllText((Join-Path $resultDir 'RESUME.md'),$resume,$utf8)
foreach($base in @('STATEMENT','PROOF','DEPENDENCIES')) {
 [System.IO.File]::Copy((Join-Path $resultDir ($base+'_PACKET_005.md')),(Join-Path $resultDir ($base+'.md')),$true)
}
$state=Get-Content -LiteralPath (Join-Path $resultDir 'STATE_DELTA.json') -Raw | ConvertFrom-Json
$state.candidate=@('T_first_contact_continuation_Q1')
$state.candidate_status='PACKET_005_FROZEN_READY; NOT_ACCEPTED'
$state.frozen_manifest='results/c143/REVIEW_READY_005.json'
$state.first_open_arrow='continued actual zero-wall germ -> paid source-cycle/branch law through subsequent incidences supplying an actual far two-phase estimate'
$state.latest_research='results/c143/journal/022_initial_geometry_and_energy_audit.md'
$state.independent_acceptance | Add-Member -NotePropertyName packet_005 -NotePropertyValue 'NO_VERDICT; exact new candidate only' -Force
$state | Add-Member -NotePropertyName last_author_save_utc -NotePropertyValue ([DateTime]::UtcNow.ToString('o')) -Force
$state | Add-Member -NotePropertyName ready_manifest_sha256 -NotePropertyValue '06a88915e385c44d614c027baf4f8f2c241ba9046420670da40fc11e91bb80ca' -Force
[System.IO.File]::WriteAllText((Join-Path $resultDir 'STATE_DELTA.json'),($state|ConvertTo-Json -Depth 12),$utf8)
$graph=@'
flowchart TD
 C048["C048 complete Appendix F: actual positive exterior problem"] --> P2["Packet002 carrying proof: full sources, sharp, trace and tail"]
 P2 --> A1["Packet001 scoped correct: actual return and quartic defect"]
 P2 --> A2["Packet002 scoped correct: central exclusion and visible first incidence"]
 P2 --> A3["Packet003 scoped correct: local ambient entry/exit and finite-block consequence"]
 P2 --> A4["Packet004 scoped correct: regular actual periods and conditional wall tests"]
 A2 --> FIRST["Same Y: actual first source contact"]
 FIRST --> GEO["New geometry: forward visible ambient sources; backward d strictly negative"]
 GEO --> SOURCE["Full actual Green positive-q deformation; closed exterior initial footprint"]
 SOURCE --> ENERGY["Smooth mixed construction; causal flux; factorial tangent and normal estimates"]
 ENERGY --> P5["Packet005 FROZEN candidate: same full germ through first contact; no verdict"]
 P5 -. "OPEN: actual post-crossing cycle and branch law" .-> TAIL["Paid own-cycle two-phase far estimate"]
 A3 -. "entry and exit still require payment" .-> TAIL
 A4 -. "periods and source/target return distinctions retained" .-> TAIL
 TAIL -. "not yet proved; hidden starts also unresolved" .-> Q["T_Q1 and general CB UNRESOLVED"]
'@
[System.IO.File]::WriteAllText((Join-Path $resultDir 'DEPENDENCY_GRAPH.mmd'),$graph,$utf8)
$files=Get-ChildItem -LiteralPath $resultDir -File -Recurse | Where-Object {
 $_.Extension -ne '.sha256' -and $_.FullName -notmatch '[\\/]review_00[45][\\/]'
} | Sort-Object FullName
$lines=[System.Collections.Generic.List[string]]::new()
foreach($file in $files) {
 $relative=[System.IO.Path]::GetRelativePath($workspace,$file.FullName).Replace('\','/')
 $lines.Add((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relative)
}
[System.IO.File]::WriteAllLines((Join-Path $resultDir 'CHECKSUMS.sha256'),$lines,$utf8)
[ordered]@{saved_utc=$state.last_author_save_utc;checksum_entries=$lines.Count;manifest='results/c143/REVIEW_READY_005.json';verdict='CHECKPOINT';accepted_005=$false}|ConvertTo-Json -Compress
