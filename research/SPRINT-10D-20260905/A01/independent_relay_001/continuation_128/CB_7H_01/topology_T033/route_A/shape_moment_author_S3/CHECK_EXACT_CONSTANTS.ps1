# Supplementary exact integer checks; not an independent proof verifier.
$ErrorActionPreference = 'Stop'
$s3Checks = @(
    @{ name='1/sqrt(2) < 5/7 and 1/(5sqrt(2)) < 1/7'; left=[bigint]49; right=[bigint]50 },
    @{ name='entire small-z l>=2 tail < 1/100'; left=([bigint]2*875*100); right=([bigint]405*874) },
    @{ name='286/315 > 9/10'; left=([bigint]315*9); right=([bigint]286*10) },
    @{ name='342/3125 > 1/10'; left=[bigint]3125; right=([bigint]342*10) },
    @{ name='26/225 > 1/10'; left=[bigint]225; right=([bigint]26*10) },
    @{ name='22/7 < 291/91'; left=([bigint]22*91); right=([bigint]291*7) },
    @{ name='1/sqrt(10) < 19/60'; left=([bigint]60*60); right=([bigint]19*19*10) },
    @{ name='50/81 > 89/180'; left=([bigint]89*81); right=([bigint]50*180) },
    @{ name='1/3 - 203/400 < 0'; left=[bigint]400; right=([bigint]203*3) }
)
$s3Rows = foreach ($s3Check in $s3Checks) {
    $s3Pass = $s3Check.left -lt $s3Check.right
    if (-not $s3Pass) { throw ('Exact inequality failed: ' + $s3Check.name) }
    [pscustomobject]@{
        name=$s3Check.name
        left_integer=$s3Check.left.ToString()
        right_integer=$s3Check.right.ToString()
        strict_less_than=$s3Pass
    }
}
[pscustomobject]@{
    method='exact BigInteger comparisons only; no radius or angular sampling'
    scope='supplementary rational constants; does not verify the mathematical proof'
    results=@($s3Rows)
} | ConvertTo-Json -Depth 5
