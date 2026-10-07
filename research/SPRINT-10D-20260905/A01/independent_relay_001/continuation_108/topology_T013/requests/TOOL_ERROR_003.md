# Orchestration parse error

A functions.exec call intended to send two author messages and append a branch record failed at JavaScript parse time with SyntaxError: Unexpected token '-'. The unquoted object key remaining_non-small_case caused the error. No nested tool from that call executed. The corrected call used remaining_non_small_case and returned two actual submission IDs and the actual branch_update receipt. This is a tool error, not a mathematical rejection or an additional role/service request.
