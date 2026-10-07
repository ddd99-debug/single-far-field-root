# Read-only path lookup error

At 2026-10-04 about 04:48 UTC, Get-Content inputs/c108/C105/BINDING.json failed because that unmanifested short path does not exist. The actual C105 binding files have longer manifest paths. This was a tool/navigation error, not a mathematical rejection. No file was changed, no service called, and no acceptance inferred. The same command successfully read DEPENDENCY_SCOPE.md, including its corrected verification01 versus uncalled submission01 metadata.
