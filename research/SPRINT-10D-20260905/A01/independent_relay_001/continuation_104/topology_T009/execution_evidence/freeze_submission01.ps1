$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location) 'results/c018_topology/T009'
$packet=Join-Path $stage 'submission01'
$utf8=[System.Text.UTF8Encoding]::new($false)
$names=@('STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','OLD_SECTION_APPLICATION.md')
$proof=[System.IO.File]::ReadAllText((Join-Path $packet 'PROOF.md'))+"`n`n---`n`n"+[System.IO.File]::ReadAllText((Join-Path $packet 'DEPENDENCY_SCOPE.md'))+"`n`n---`n`n"+[System.IO.File]::ReadAllText((Join-Path $packet 'OLD_SECTION_APPLICATION.md'))
$service=Join-Path $packet 'SERVICE_PROOF.md'
if(Test-Path -LiteralPath $service){throw 'Existing service object must not be overwritten'}
[System.IO.File]::WriteAllText($service,$proof,$utf8)
$names+=@('SERVICE_PROOF.md')
$binding=[ordered]@{packet='submission01';frozen_utc=[DateTime]::UtcNow.ToString('o');statement='STATEMENT.md';proof='SERVICE_PROOF.md';service_calls=0;reviewer_first_reports=0;old_section_application='conditional provenance application; not existence certified by standalone theorem';files=@()}
foreach($name in $names){$path=Join-Path $packet $name;$binding.files+=@{path=$name;bytes=(Get-Item -LiteralPath $path).Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}}
[System.IO.File]::WriteAllText((Join-Path $packet 'BINDING.json'),($binding|ConvertTo-Json -Depth 8),$utf8)
$lines=@($binding.files|ForEach-Object{$_.sha256+'  '+$_.path})
[System.IO.File]::WriteAllText((Join-Path $packet 'CHECKSUMS.sha256'),(($lines -join "`n")+"`n"),$utf8)
$binding|ConvertTo-Json -Depth 8
