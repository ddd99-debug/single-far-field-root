$ErrorActionPreference='Stop'
$own=Split-Path -Parent $PSScriptRoot
$utf8=[Text.UTF8Encoding]::new($false)
function Hash([string]$name) { (Get-FileHash -LiteralPath (Join-Path $own $name) -Algorithm SHA256).Hash.ToLowerInvariant() }
function WriteNew([string]$name,[string]$content) {
  $path=Join-Path $own $name
  if (Test-Path -LiteralPath $path) {
    if ([IO.File]::ReadAllText($path) -cne $content) { throw "Refusing changed artifact: $name" }
  } else { [IO.File]::WriteAllText($path,$content,$utf8) }
}
$expected=[ordered]@{
 'PROOF.md'='9478b8cef8bf8824e7d153cd94fe6cfc34cdac01c436ea333adb99095a6c7fa9';
 'INFINITE_OUTER_WALL_TEST.md'='d006ff067a749da9d9b43b3522f57dc8ef4fd138d0ee9b39c6ecb9ef40a9f3d3';
 'CANDIDATE_O_STATEMENT.md'='a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518';
 'CANDIDATE_O_PROOF.md'='9cee821dcf706549ced9f576a3f615c0a68c2497156328714588ffe5d5fe114b';
 'evidence/CANDIDATE_O_PROOF_v0.md'='b95ae24b2cf29c765d7a730b440e1a984f72d544e03aaf7537d5723df869e21a';
 'CANDIDATE_O_PROOF_v2.md'='81e02294d6def78c4b94fc1510d260ba91da1d901950628aed1f6be48d968d93'
}
foreach($key in $expected.Keys) { if((Hash $key) -cne $expected[$key]) { throw "Preserved bytes changed: $key" } }
$priorBinding=Hash 'evidence/CANDIDATE_O_BINDING.json'
$before=[IO.File]::ReadAllText((Join-Path $own 'CANDIDATE_O_PROOF.md'))
$anchor='For completeness the two control denominators require no finite certificate.'
if (($before.Split(@($anchor),[StringSplitOptions]::None)).Count -ne 2) { throw 'Anchor count wrong' }
$addition=@'
We also spell out the real outer normal constants used below. For l=0,3 the already proved identity phi_l(b)=0 says that the two real vectors (j_l(b),y_l(b)) and (j_l(a),y_l(a)) are proportional. Neither vector is zero by the Wronskian. Thus their proportionality factor is real and nonzero and equals

    E_l=H_l(b)/H_l(a),
    (j_l(b),y_l(b))=E_l*(j_l(a),y_l(a)).

Using the same Wronskian at b gives

    phi_l'(b)=j_l'(b)y_l(a)-y_l'(b)j_l(a)
             =[j_l'(b)y_l(b)-y_l'(b)j_l(b)]/E_l
             =-1/(b^2 E_l),                    l=0,3.

In degree zero H_0(r)=-i e^(ir)/r and b-a=2*pi, so E_0=a/b and phi_0'(b)=alpha0=-1/(ab). Consequently beta0=phi_3'(b)=-1/(b^2 E_3) is real and nonzero, and the actual seed's full outer normal trace is

    q_b=partial_r U0(b)=e^(i chi)*(alpha0+beta0*zeta*P3).

This is the normal derivative of the actual inner field on the spherical outer wall; no other scattered field or boundary density is substituted.
'@
$addition=$addition.Replace("`r`n","`n")+"`n`n"
$after=$before.Replace($anchor,$addition+$anchor)
if ($after.Replace($addition,'') -cne $before) { throw 'Unexpected text difference' }
WriteNew 'CANDIDATE_O_STATEMENT_final.md' ([IO.File]::ReadAllText((Join-Path $own 'CANDIDATE_O_STATEMENT.md')))
WriteNew 'CANDIDATE_O_PROOF_final.md' $after
function MakeDiff([string]$oldName,[string]$newName,[string]$outName) {
 $oldLines=[IO.File]::ReadAllText((Join-Path $own $oldName)).Replace("`r`n","`n") -split "`n"
 $newLines=[IO.File]::ReadAllText((Join-Path $own $newName)).Replace("`r`n","`n") -split "`n"
 $prefix=0
 while($prefix -lt $oldLines.Count -and $prefix -lt $newLines.Count -and $oldLines[$prefix] -ceq $newLines[$prefix]) { $prefix++ }
 $suffix=0
 while($suffix -lt $oldLines.Count-$prefix -and $suffix -lt $newLines.Count-$prefix -and $oldLines[$oldLines.Count-1-$suffix] -ceq $newLines[$newLines.Count-1-$suffix]) { $suffix++ }
 $start=[Math]::Max(0,$prefix-3)
 $oldEnd=[Math]::Min($oldLines.Count,$oldLines.Count-$suffix+3)
 $newEnd=[Math]::Min($newLines.Count,$newLines.Count-$suffix+3)
 $lines=[Collections.Generic.List[string]]::new()
 $lines.Add('--- '+$oldName); $lines.Add('+++ '+$newName)
 $lines.Add(('@@ -{0},{1} +{2},{3} @@' -f ($start+1),($oldEnd-$start),($start+1),($newEnd-$start)))
 for($i=$start;$i -lt $oldEnd;$i++) { $lines.Add('-'+$oldLines[$i]) }
 for($i=$start;$i -lt $newEnd;$i++) { $lines.Add('+'+$newLines[$i]) }
 WriteNew $outName (($lines -join "`n")+"`n")
}
MakeDiff 'evidence/CANDIDATE_O_PROOF_v0.md' 'CANDIDATE_O_PROOF.md' 'CANDIDATE_O_pre_review_repair.diff'
MakeDiff 'CANDIDATE_O_PROOF.md' 'CANDIDATE_O_PROOF_final.md' 'CANDIDATE_O_final.diff'
$statement=[IO.File]::ReadAllText((Join-Path $own 'CANDIDATE_O_STATEMENT.md'))
$statementBody=$statement.Substring($statement.IndexOf('Fix k>0')).Trim()
$markers=@('# lemma R:','# lemma C1:','# lemma C2:','# lemma C3:','# lemma C3b:','# lemma C5:','# lemma O1:','# lemma O2:','# lemma O3:','# theorem O:')
$checks=[ordered]@{
 all_required_parts_present=(@($markers | Where-Object { -not $after.Contains($_) }).Count -eq 0);
 statement_copied_exactly_in_proof=$after.Contains($statementBody);
 explicit_recurrence_4=$after.Contains('[rho_R(s,theta)^h]_(n-j)/h! * partial_r^h U_j(R,theta).    (4)');
 inner_support_induction_present=$after.Contains('This proves the induction using ONLY the inner geometry');
 finite_trial_observation_scope=$after.Contains('For any fixed finite-dimensional analytic family of trial outer graphs');
 all_outer_eliminated_before_Z=$after.Contains('Every outer radial graph sufficiently close to b');
 explicit_compact_cover=$after.Contains('Cover the compact lambda cylinder by finitely many');
 no_missing_theorem_C_reference=(-not $after.Contains('as in theorem C'));
 only_final_addition_is_radial_identity=($after.Replace($addition,'') -ceq $before);
 original_binding_unchanged=((Hash 'evidence/CANDIDATE_O_BINDING.json') -ceq $priorBinding)
}
foreach($key in $checks.Keys) { if(-not $checks[$key]) { throw "Artifact check failed: $key" } }
foreach($key in $expected.Keys) { if((Hash $key) -cne $expected[$key]) { throw "Preserved bytes changed: $key" } }
$binding=[ordered]@{
 observed_utc=[DateTime]::UtcNow.ToString('o');
 selected_statement='CANDIDATE_O_STATEMENT_final.md'; selected_proof='CANDIDATE_O_PROOF_final.md';
 statement_sha256=(Hash 'CANDIDATE_O_STATEMENT_final.md'); proof_sha256=(Hash 'CANDIDATE_O_PROOF_final.md');
 final_diff_sha256=(Hash 'CANDIDATE_O_final.diff'); pre_review_repair_diff_sha256=(Hash 'CANDIDATE_O_pre_review_repair.diff');
 preserved_first_binding_sha256=$priorBinding; preserved_files=$expected;
 basis='9cee821d first bound proof plus only explicit real E_0,E_3 / Wronskian normal-constant derivation';
 v2_state='Preserved additional completeness expansion made before latest steering; not selected as the final base';
 provenance='Author assembly revisions before independent review; no service rejection, submission or inherited acceptance';
 artifact_checks=$checks; mathematical_verification='NOT_SUBMITTED'
}
WriteNew 'evidence/CANDIDATE_O_BINDING_final.json' (($binding | ConvertTo-Json -Depth 7)+"`n")
$binding | ConvertTo-Json -Depth 7
