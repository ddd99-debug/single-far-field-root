# Actual preparation failure

At the first attempt to assemble S/P, functions.exec returned SyntaxError: Invalid or unexpected token before executing the nested node call. No mathematical request was dispatched and no partial files were created by that failed invocation. The statement was then created by apply_patch and the proof assembled through a smaller node call. This is a tool/preparation failure, not a mathematical rejection.
