# R011 health metadata scope

The copied health script's mode string mentions an "empty prior HORIZON_DOCTOR.txt". That is inherited R010 template wording, not evidence that R011 created or observed such a file. R011's actual fresh doctor stdout is the empty string and its exit code is 1 with connection-refused stderr, as recorded by the fresh command in HEALTH_COMPLETION_001.json. No health success or service change is inferred. The Rethlas/Horizon upstream drift and existing local modifications remain unchanged.
