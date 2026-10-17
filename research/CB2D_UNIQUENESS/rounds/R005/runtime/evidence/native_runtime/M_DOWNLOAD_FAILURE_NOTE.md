# Actual primary-source download failure

At the real exec call chunk 6848bb, Invoke-WebRequest for https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf returned exit code 1 with `Authentication failed, see inner exception.` The subsequent Get-FileHash reported the output PDF did not exist. This is a public-result transcription, not a saved raw response object. No TLS or policy bypass was attempted. A permitted web-tool primary-source read will be used; if it cannot supply the proof, the dependency remains unread.
