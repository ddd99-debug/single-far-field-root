$ErrorActionPreference='Stop'
$base='results/c018_topology/T014'
$packet="$base/packet01"
[IO.Directory]::CreateDirectory((Join-Path (Get-Location) $packet))|Out-Null
function WriteNew([string]$p,[string]$s){
 $stream=[IO.File]::Open((Join-Path (Get-Location) $p),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
 try{$b=[Text.UTF8Encoding]::new($false).GetBytes($s);$stream.Write($b,0,$b.Length)}finally{$stream.Dispose()}
}
$proof=[IO.File]::ReadAllText((Join-Path (Get-Location) "$base/lead/draft003/PROOF.md"))
$extra=[IO.File]::ReadAllText((Join-Path (Get-Location) "$base/lead/RADIAL_AND_SCOPE_COMPLETION004.md"))
$extra=$extra.Substring(0,$extra.IndexOf('## Completion notes for draft004'))
$proof=$proof.Replace('STATEMENT_DRAFT003.md','STATEMENT.md')
$proof=$proof.Replace('# Part I. Exact critical collar and normalized transfer',$extra+[Environment]::NewLine+'# Part I. Exact critical collar and normalized transfer')
$proof=$proof.Replace('Require positive real M,J,','Write D_s for the bounded material whose whole boundary is X_(e^s). Every exterior is connected. Require positive real M,J,')
$proof=$proof.Replace('For a scalar v in H1(a,b)',@'
Conversely on any lifting collar, (2) gives physical energy at most E_geom squared times cylinder energy, with
 E_geom^2=max(2,sup[2|alpha|^2+2|beta|^2+e^(2s)J]).
This follows from |x-y|^2<=2|x|^2+2|y|^2. Both metric constants have explicit real domains.

For a scalar v in H1(a,b)
'@)
$proof=$proof.Replace('for the lead lens and D6','for the exact lens estimate and D6')
$proof=$proof.Replace('The Joukowski family in Part I section 2 and Part III below verifies','The Joukowski family in Part I section 7 verifies')
$statement=[IO.File]::ReadAllText((Join-Path (Get-Location) "$base/lead/STATEMENT_DRAFT003.md"))
$statement=$statement.Replace('it is differentiable on the indicated dense smooth/Sobolev domains','it is C1 as H^(m+2)_zon->H^m_zon for every integer m>=0 (with the corresponding finite smooth geometric bounds), while B:H^(m+1)_zon->H^m_zon is bounded')
WriteNew "$packet/PROOF.md" $proof
WriteNew "$packet/STATEMENT.md" $statement
$files=@("$packet/STATEMENT.md","$packet/PROOF.md")
$files|ForEach-Object{[ordered]@{path=$_;bytes=(Get-Item -LiteralPath $_).Length;sha256=(Get-FileHash -LiteralPath $_ -Algorithm SHA256).Hash.ToLowerInvariant()}}|ConvertTo-Json

