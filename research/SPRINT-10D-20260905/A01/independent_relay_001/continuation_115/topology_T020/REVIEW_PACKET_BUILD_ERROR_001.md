# Actual packet-build tool error

The first functions.exec request to create the review packet failed at JavaScript parsing with `SyntaxError: Unexpected identifier 'n'`. Its PowerShell source used backtick-newline notation inside a JavaScript template literal. No nested tool or write in that request executed. This was a tool-code delimiter error, not a mathematical rejection, review or service call. The subsequent script uses explicit character10 and preserves its own exact source/actual return. No previously frozen packet was overwritten.
