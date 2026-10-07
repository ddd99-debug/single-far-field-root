# Metadata script transport errors

Before any PowerShell execution, two functions.exec attempts to save the final metadata script failed:

1. `SyntaxError: missing ) after argument list`: a PowerShell backtick newline escape ended an outer JavaScript template literal.
2. `ReferenceError: role is not defined at exec_main.mjs:48:54`: PowerShell braced variable syntax was interpreted as JavaScript template interpolation.

Neither attempt reached apply_patch or executed a calculation; no script or report was written by either attempt. The corrected saved source uses Environment.NewLine and PowerShell subexpressions. Actual failed tool returns are preserved in the conversation; this record identifies their exact errors and scope. These are metadata transport errors, not approval denials, service retries or mathematical rejection. No proof depends on them.
