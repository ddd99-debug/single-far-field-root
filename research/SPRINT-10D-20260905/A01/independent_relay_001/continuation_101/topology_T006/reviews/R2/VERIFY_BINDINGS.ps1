$ErrorActionPreference = 'Stop'
# Run from the supplied generation workspace. Read-only apart from stdout.
$expected = [ordered]@{
    'results/c018_topology/T006/submission01/STATEMENT.md' = 'a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518'
    'results/c018_topology/T006/submission01/PROOF.md' = '3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23'
    'results/c018_topology/T006/submission01/DEPENDENCIES.json' = '0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137'
    'results/c018_topology/T006/submission01/FREEZE_BINDING.json' = 'f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40'
    'results/c018_topology/T006/authors/C/downloads/Bierstone_Milman_1988.txt' = '740a6252efb6c14752ac8920dba19ed6d8cd11832f01bd083c77eacf863faead'
    'results/c018_topology/T006/authors/C/downloads/Bierstone_Milman_1988.pdf' = '86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38'
    'reviews/R2/REPORT.md' = '57522af673ca695af9e9f10d508b269959c7875f25cd138138696751dcb77e4d'
}
$bindings = foreach ($path in $expected.Keys) {
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant()
    if ($actual -cne $expected[$path]) { throw "Binding mismatch: $path" }
    [ordered]@{ path=$path; bytes=(Get-Item -LiteralPath $path).Length; sha256=$actual; matches=$true }
}
$statement = Get-Content -LiteralPath 'results/c018_topology/T006/submission01/STATEMENT.md' -Raw
$proof = Get-Content -LiteralPath 'results/c018_topology/T006/submission01/PROOF.md' -Raw
$theorem = $proof.Substring($proof.IndexOf('# theorem O:'))
$start = $theorem.IndexOf('## statement') + '## statement'.Length
$finish = $theorem.IndexOf('## proof')
$embedded = $theorem.Substring($start, $finish-$start).Trim()
$standalone = ($statement -replace '^#[^\r\n]*\r?\n','').Trim()
if ($embedded -cne $standalone) { throw 'Theorem statement body mismatch' }
[ordered]@{
    checked_utc=[DateTime]::UtcNow.ToString('o')
    all_expected_hashes_match=$true
    statement_body_exact_after_title_removal_and_outer_trim=$true
    bindings=@($bindings)
    mathematical_computation_performed=$false
} | ConvertTo-Json -Depth 6
