# Actor-filter correction, before dispatch

The first operational scan saved as ENTRY_ACTORS.json matched command text containing `/bin/codex` and `--yolo`. It erroneously matched its own shell's embedded script and missed the actual resumed main, whose flag is `--dangerously-bypass-approvals-and-sandbox`. That scan is preserved as historical output and is not a valid actor count.

Before either Stage10 actor was launched, main reran the scan using exact `/proc/PID/comm == codex` and project-scoped cwd. It found only actual main PID1597. The later START_ACK.json and ACTORS_1304.json use that corrected predicate and show main1597, newsub38/5922, max2/39/5923 plus reserved rootops=4. No submission or over-cap launch was based on the erroneous filter. No process was signalled and no worker status was edited.
