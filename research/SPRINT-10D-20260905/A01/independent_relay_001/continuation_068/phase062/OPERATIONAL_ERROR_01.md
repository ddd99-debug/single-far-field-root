# Actual post-return orchestration error

After archive_req1.py completed successfully and wrote exact response bindings and progress, the containing functions.exec attempted memory_append with a JavaScript variable r not declared in that invocation. The actual error was `ReferenceError: r is not defined at exec_main.mjs:3:512`. Files and response were already saved; the memory append had not run. A following invocation loaded the stored actual response and appended the intended record. No verifier call was repeated, no mathematical rejection occurred, and no submitted byte changed.
