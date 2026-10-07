# Final-seal source transport error

A functions.exec call forming the final-seal scripts failed at JavaScript parse with `SyntaxError: Unexpected identifier 'n'`: a PowerShell newline backtick ended the surrounding template literal. No nested tool ran and no file was written. This is preserved separately from the earlier ledger errors. The corrected saved scripts use Environment.NewLine; no mathematical file or old configuration changes. The actual successful integrity checks, not script annotations, determine the seal status.
