$ErrorActionPreference = 'Stop'
$auditSourceUri = 'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png'
$auditClient = [System.Net.Http.HttpClient]::new()
$auditClient.Timeout = [TimeSpan]::FromSeconds(25)
$auditSha = [System.Security.Cryptography.SHA256]::Create()
try {
    $auditBytes = $auditClient.GetByteArrayAsync($auditSourceUri).GetAwaiter().GetResult()
    $auditHash = [Convert]::ToHexString($auditSha.ComputeHash($auditBytes)).ToLowerInvariant()
    [pscustomobject]@{
        Url = $auditSourceUri
        Bytes = $auditBytes.Length
        SHA256 = $auditHash
        MatchesSubmittedBinding = ($auditHash -eq '6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5')
    } | ConvertTo-Json -Compress
} finally {
    $auditSha.Dispose()
    $auditClient.Dispose()
}
