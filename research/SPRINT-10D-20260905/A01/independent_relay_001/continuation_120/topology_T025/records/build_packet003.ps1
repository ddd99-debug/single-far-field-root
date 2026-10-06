$ErrorActionPreference='Stop'
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$old=Join-Path $base 'review_packet002'
$new=Join-Path $base 'review_packet003'
if(Test-Path -LiteralPath $new){throw 'packet003 already exists'}
New-Item -ItemType Directory -Path $new | Out-Null
$enc=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath $old -File -Filter '*.md' | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $new $_.Name)}
function Replace-Exact([string]$name,[string]$before,[string]$after) {
 $path=Join-Path $new $name
 $txt=[IO.File]::ReadAllText($path)
 if(-not $txt.Contains($before)){throw ('replacement absent: '+$name+' / '+$before)}
 [IO.File]::WriteAllText($path,$txt.Replace($before,$after),$enc)
}
Replace-Exact 'DEFINITIONS_AND_INTERFACES_B.md' 'For an axial wall C=diag(c,c,-2c) and F is axial by rotation invariance. On a round wall r=b,' 'For a wall AND boundary datum q both invariant under rotations about e3, C=diag(c,c,-2c) and F is axial by rotation invariance. On a round wall r=b with axisymmetric q,'
Replace-Exact 'PROOF_B.md' 'For a complex normal q on a round outer sphere, B002 gives' 'For an axisymmetric complex normal q on a round outer sphere, the definitions in DEFINITIONS_AND_INTERFACES_B.md give'
Replace-Exact 'PROOF_B.md' "Round shells fail the sign, but exact nonspherical shells can attain it." "The supplied round seed fails the sign, but exact nonspherical shells can attain it. Indeed, for every field in that seed's complete degree-0/3 eigenspace, F=0: the squared terms have even parity and the degree-0/3 cross term is orthogonal to every degree-1 coordinate. Hence trace M=-Fz=0 at this seed, preventing positive definiteness. No general assertion about all other round shells is used."
Replace-Exact 'PROOF_B.md' 'More positivity identities alone will not supply the absent physical Cauchy identification.' 'The particular M-sign test does not supply that identification. No impossibility assertion about additional positivity identities or other physical constraints follows from this calculation.'
$before='For small real parameters they are smooth nested positive radial graphs. Pull their Dirichlet Laplacian back to the fixed shell using a smooth radial interpolation of the two boundary displacements. The uniformly elliptic quadratic form on fixed H01 is real analytic in the three parameters.'
$after=@'
For small real parameters they are smooth nested positive radial graphs. Choose real smooth radial cutoffs equal to one near their respective seed boundary and zero near the other. They give a diffeomorphism Phi_theta from the seed shell to the changed shell by interpolating both displayed boundary displacements, preserving axial symmetry. Its derivative and inverse are uniformly bounded for sufficiently small parameters theta=(eps,sigma,eta). Write J_theta=det D Phi_theta>0. The ACTUAL pulled energy and mass forms on fixed H01 are

    a_theta(w,z)=int J_theta (D Phi_theta^-T grad w).(D Phi_theta^-T grad z),
    m_theta(w,z)=int J_theta w z.

Use their complex sesquilinear extensions when needed. The physical spectral equation is a_theta=lambda m_theta. To work on fixed L2, the unitary physical pullback is w=J_theta^(1/2)(u composed with Phi_theta); its energy form is a_theta(J_theta^-1/2 w,J_theta^-1/2 z). Both forms and the positive mass multiplier are real analytic and uniformly elliptic in a small neighborhood on this fixed domain. Thus the family is the genuine changing Dirichlet Laplacian, not an energy-only operator with incorrectly frozen mass.
'@
Replace-Exact 'PROOF_B.md' $before $after
$before='Choose their basis gauge so their first derivatives have no added u0,v0 components (normalization and an analytic real basis rotation allow this). Their norms at zero can be left as the unnormalized phi choices above.'
$after=@'
Here and below derivatives of fields on physical overlap are Eulerian. Choose first a physically L2-orthonormal real basis of the exact double eigenspace. Differentiation of its physical inner products has no boundary term because both fields have zero trace. The matrix of kernel components of their Eulerian derivatives is therefore skew. A real analytic orthogonal basis rotation cancels that skew matrix at zero, while normalization has already removed the diagonal components. Multiplying the two fields by their fixed seed norms now gives u0,v0 as displayed, with no added u0,v0 components in their Eulerian first derivatives. This gauge fixes eigenfield representation only; it creates no physical source parameter. Uniform finite-order elliptic estimates after the above actual pullback give the boundary C1 Taylor remainders used below.
'@
Replace-Exact 'PROOF_B.md' $before $after
Replace-Exact 'DEPENDENCY_SCOPE.md' 'Both reviewers must read all seven mathematical .md files in this directory completely; SOURCE_BINDINGS.json records the author source transformations, not a mathematical verdict. The eight .md files count includes this scope file; the exact frozen file inventory is BINDING.json. No other model''s report or verification result is supplied.' 'Both reviewers must read all nine mathematical .md files in this directory completely, including ENDPOINT_DETAIL_A.md. SOURCE_BINDINGS.json records source transformations, not a mathematical verdict. The exact frozen file inventory is BINDING.json. No other model''s report or verification result is supplied.'
Replace-Exact 'DEPENDENCIES_AND_DELTA_A.md' 'Read STATEMENT.md and PROOF.md completely.' 'Read STATEMENT_A.md, PROOF_A.md and ENDPOINT_DETAIL_A.md completely.'
Replace-Exact 'PROOF_A.md' 'STATEMENT.md' 'STATEMENT_A.md'
Replace-Exact 'STATEMENT.md' 'These three files are byte-identical copies from packet001.' 'STATEMENT_A.md is unchanged from packet001; the mathematical argument is retained, with navigation corrections and the separate endpoint detail specified in this packet.'
Replace-Exact 'EXACT_SEED_B.md' '# Complete reused seed derivation (exact section extraction)' '# Complete reused seed derivation (scoped transcription)'
Replace-Exact 'EXACT_SEED_B.md' 'Set E_l=H_l(b)/H_l(a).' 'Define H_l=j_l+i y_l and set E_l=H_l(b)/H_l(a).'
$path=Join-Path $new 'EXACT_SEED_B.md'
$txt=[IO.File]::ReadAllText($path)
$marker='For later use the complete plane expansion'
$idx=$txt.IndexOf($marker)
if($idx -lt 0){throw 'unused M0 paragraph absent'}
$txt=$txt.Substring(0,$idx)+'The unused original M0 plane-residual display is omitted from this scoped dependency. The complete spectral exclusion, E_l, gamma, alpha and beta above are the only seed information used in B.'+[Environment]::NewLine
[IO.File]::WriteAllText($path,$txt,$enc)
$sourceRows=@()
$diffs=@()
foreach($file in (Get-ChildItem -LiteralPath $new -Filter '*.md' -File | Sort-Object Name)){
 $op=Join-Path $old $file.Name
 $oh=(Get-FileHash -LiteralPath $op -Algorithm SHA256).Hash.ToLower()
 $nh=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower()
 $sourceRows+=[ordered]@{name=$file.Name;predecessor=('review_packet002/'+$file.Name);old_sha256=$oh;new_sha256=$nh;changed=($oh -ne $nh)}
 if($oh -ne $nh){
  $oldLines=[IO.File]::ReadAllLines($op)
  $newLines=[IO.File]::ReadAllLines($file.FullName)
  $diffs+=[ordered]@{name=$file.Name;old_sha256=$oh;new_sha256=$nh;old_lines=$oldLines;new_lines=$newLines}
 }
}
[IO.File]::WriteAllText((Join-Path $new 'SOURCE_BINDINGS.json'),([ordered]@{predecessor='review_packet002';predecessor_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $old 'BINDING.json') -Algorithm SHA256).Hash.ToLower();transformations=$sourceRows;old_originals_unchanged=$true}|ConvertTo-Json -Depth 10),$enc)
[IO.File]::WriteAllText((Join-Path $base 'records/PACKET002_TO_003_EXACT_CHANGED_TEXT.json'),($diffs|ConvertTo-Json -Depth 10),$enc)
$rows=@(Get-ChildItem -LiteralPath $new -File | Sort-Object Name | ForEach-Object {[ordered]@{name=$_.Name;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()}})
$bind=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T025';packet='review_packet003';declared_objects=@('A: coaxial prolate original-plane injectivity','B: actual shell-sign compatibility, not physical plane matching');files=$rows;mathematical_files_full_read_required='All nine .md files including ENDPOINT_DETAIL_A.md';prior_peer_or_service_verdict_supplied=$false;service_permission='Known denial not retried';formalization='NOT_FORMALIZED';hashes_do_not_certify_correctness=$true}
[IO.File]::WriteAllText((Join-Path $new 'BINDING.json'),($bind|ConvertTo-Json -Depth 10),$enc)
[ordered]@{packet='review_packet003';binding_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'BINDING.json') -Algorithm SHA256).Hash.ToLower();files=$sourceRows}|ConvertTo-Json -Depth 10

