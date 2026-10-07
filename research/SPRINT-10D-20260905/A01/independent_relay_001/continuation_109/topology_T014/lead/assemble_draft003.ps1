$ErrorActionPreference='Stop'
$base='results/c018_topology/T014'
$leadPath="$base/lead/CRITICAL_COLLAR_DRAFT002.md"
$dtnPath="$base/authors/H-forward/GAUGED_DTN_DERIVATION_004.md"
$volPath="$base/authors/H-forward/BACKWARD_VOLTERRA_INVERSE_007.md"
$liftPath="$base/authors/H-forward/TRACE_LIFT_CONSTANTS_005.md"
$lead=[IO.File]::ReadAllText((Join-Path (Get-Location) $leadPath))
$dtn=[IO.File]::ReadAllText((Join-Path (Get-Location) $dtnPath))
$vol=[IO.File]::ReadAllText((Join-Path (Get-Location) $volPath))
$lift=[IO.File]::ReadAllText((Join-Path (Get-Location) $liftPath))
$part1=$lead.Substring($lead.IndexOf('## 1. Declared physical object and assumptions'))
$part1=$part1.Substring(0,$part1.IndexOf('## 8. Exact scope and first downstream test'))
$part2=$dtn.Substring($dtn.IndexOf('## 2. Moving-domain differentiability'))
$part2=$part2.Substring(0,$part2.IndexOf('## 7. Limits and first open arrow'))
$part2=$part2.Replace("the lead's exact lens estimate",'Part I (the exact lens estimate)')
$part2=$part2.Replace("the lead's lens result",'Part I')
$part2=$part2.Replace("the lead's lens proof, restated to expose constants, not an independent discovery claim",'the proof in Part I, restated to expose the level-dependent constants')
$part2=$part2.Replace('GEOMETRY_CONSTANTS_002','Part I section 2 and Part III below')
$part2=$part2.Replace('as in C095','as in the definitions above')
$part2=$part2.Replace('by the lead','by Part I')
$part3=$lift.Substring($lift.IndexOf('Let ell='))
$part3=$part3.Replace('The non-small Joukowski bounds from 002','The non-small Joukowski geometry in Part I section 7')
$part3=$part3.Replace('from 002','from Part I section 2')
$part3=$part3.Replace('in 004','in Part II')
$part4=$vol.Substring($vol.IndexOf('## 1. Exact hypotheses and constants'))
$part4=$part4.Substring(0,$part4.IndexOf('## 6. Scope and comparison'))
$part4=$part4.Replace('lead CRITICAL_COLLAR_DRAFT002 and GAUGED_DTN_DERIVATION_004','Parts I-II above')
$part4=$part4.Replace('From 004 section 6','From Part II section 6')
$part4=$part4.Replace('as proved in 005','as proved in Part III')
$prefix=@'
# Complete proof of the declared non-small forward theorem

This proof uses actual outgoing solutions on complete exteriors, with a fixed enclosing sphere only as an exact variational representation. It proves the geometric forward theorem in STATEMENT_DRAFT003.md. No actual zero-control state, real shape inverse, branch extension or original-plane endpoint is a conclusion. In Parts I-IV, b is a far logarithmic level unless an explicitly subscripted historical seed radius is mentioned. The letter A0 (or A in Part II) always denotes N+1/2 when it is an angular operator; material A is D_(log Q).

The ordinary Sobolev trace, compactness and local elliptic estimates used in the real-domain argument have their usual smooth-domain meaning. They can be obtained on a finite boundary chart cover by Fourier trace extensions exp(-t sqrt(1+|xi|^2)), Fourier tail compactness, tangential difference quotients, and solving for the second normal derivative using uniform real ellipticity. Part II supplies their application with the actual outgoing inverse and correct domain dependence. No analytic pseudodifferential theorem, complex-rotated inverse certificate, or historical verdict is assumed.

# Part I. Exact critical collar and normalized transfer

'@
$suffix=@'

# Part V. Fixed-target and downstream scope

Every use of an exterior solution before gluing is on its own proven fluid domain. In Part IV a new shell solution is constructed, and its complete value and physical normal trace agree with the existing exterior solution on X_1; only then is the joined field an actual solution on the larger exterior. It is not an unproved evaluation of an opponent's field in its solid. There is no artificial wall source, deleted shell mode or independently assigned far trace.

The non-small spheroids in Part I are explicit linear images of balls, so their material interiors are simply connected, their entire boundaries connected, and their full exteriors connected by the same linear homeomorphism. The theorem does not make them simultaneous zero walls for p. For the original fixed k,d, rotation and the similarity x=Oy/k restore the physical equation and coefficient-one plane; k and d never become controls.

The complete real shape equation at an actual two-zero-wall state is still
 -E(a h_A)+b_normal h_B+M f_true=0,
 f_true=t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot(partial_3-i)q_z),
with REAL h_A,h_B and c_sec=dot c_sec=0. The theorem proves bounds for E and its complex inverse on their precise analytic spaces. It does not bound the reflected real difference, force its symbol away from zero, remove a finite kernel/cokernel, solve the two low compatibility rows or supply the weighted constant/barycenter constraints. These are separate mathematical conditions, not consequences of outgoing uniqueness.

C105's known S0 remains an actual auxiliary-incidence state in its historical local section. Neither its existence nor its analytic arc is a premise of Parts I-IV. Applying the new forward theorem to that specific state at specified widths first requires its actual farther real/complex domain budgets; choosing smaller widths or an earlier state is an explicit old-local choice, not a larger attained region. Even where these budgets hold, the original-p endpoint and any new zero-control range remain unproved.

## Reproduction

Verify the gauge from the metric, the pole quotient from symmetric Taylor expansion, and the reference Green jump. Apply bounded capped weights before taking the high-output split and the monotone limit. Differentiate the complete representation at the inner endpoint with the actual far trace retained. Construct the outgoing DtN by the real variational inverse before deriving Riccati. Finally solve the backward Volterra equation by its factorial Picard series and check both physical Cauchy traces at the gluing surface. All arguments are analytic; no numerical certificate, finite physical-mode approximation, floating solve or formal proof build is part of this object.
'@
$nl=[Environment]::NewLine
$proof=$prefix+$part1+$nl+'# Part II. Actual moving-domain DtN and its full remainder'+$nl+$nl+$part2+$nl+'# Part III. Ordinary physical lifting and trace constants'+$nl+$nl+$part3+$nl+'# Part IV. Quantitative inverse by the actual Cauchy relation'+$nl+$nl+$part4+$suffix
$dir=Join-Path (Get-Location) "$base/lead/draft003"
[IO.Directory]::CreateDirectory($dir)|Out-Null
$target=Join-Path $dir 'PROOF.md'
$stream=[IO.File]::Open($target,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try{$bytes=[Text.UTF8Encoding]::new($false).GetBytes($proof);$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');purpose='EXACT_MATHEMATICAL_ASSEMBLY_NOT_VALIDATION';sources=@($leadPath,$dtnPath,$volPath,$liftPath)|ForEach-Object{[ordered]@{path=$_;sha256=(Get-FileHash -LiteralPath $_ -Algorithm SHA256).Hash.ToLowerInvariant()}};output="$base/lead/draft003/PROOF.md";output_sha256=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $target).Length}
$record|ConvertTo-Json -Depth 6

