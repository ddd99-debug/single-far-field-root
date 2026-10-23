# Operator preferences

The setup session fills in this file for the deployment. Project sessions
read it through a link in their project directory. Keep preferences current;
store credentials in the ignored `config/pharos.env` file.

## Operator

- **Name / how to address:** Not set.
- **Language:** Simplified Chinese (zh-CN).
- **Timezone:** Asia/Shanghai.

## Standing preferences

- **Notifications:** Not set.
- **Default worker roster:** Use the official CLI default (xhigh:3,max:4) unless specified.

## Per-project pointers

Add the project name and location of its records when needed. Each project's
problem is stored in `runtime/projects/<project>/PROBLEM.md`.

## Notes

Record any additional deployment preferences here.

This deployment uses Ubuntu-24.04 WSL2 at /home/ddd/src/Pharos, a dedicated runtime and ChatGPT subscription login. Installation and bounded acceptance checks do not authorize launching a research project.

## Desktop-account policy (explicit user instruction, 2026-10-11)
User: “以后都是直接使用桌面当前账号，模型保持不变，不需要再问我”. Pharos uses the current desktop ChatGPT account through its shared auth.json pointer to /mnt/c/Users/dell/.codex/auth.json. Synchronizing to the desktop current account is authorized for future Pharos work without asking again; preserve the existing model configuration. Credentials/credential backups are private runtime data, never research archives. This does not authorize extra stages or changes to other research software.

