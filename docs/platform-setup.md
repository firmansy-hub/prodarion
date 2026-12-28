# Platform setup

## Claude Code

The marketplace lists one plugin, `prodarion`, which bundles all six skills and their shared resources.

1. Open **Add marketplace**, enter `https://github.com/firmansy-hub/prodarion`, and select **Sync**.
2. Open **prodarion-marketplace**, select **prodarion**, and choose **Install**.
3. Start a fresh session in your working directory. Type `/prodarion:` and check for the six skills in the [catalog](../README.md#skill-catalog).

You can also run these commands inside Claude Code, one at a time.

```text
/plugin marketplace add firmansy-hub/prodarion
/plugin install prodarion@prodarion-marketplace
```

Try a read-only check in a new session.

```text
/prodarion:prodarion-core Read the bundled quality gates and list G0 through G4. Do not create or edit files.
```

Compare the response with the [quality gates](../shared/standards/quality-gates.md). If the marketplace was already registered, run `/plugin marketplace update prodarion-marketplace` and check the plugin's installation status.

Use the installed skill directory to resolve relative references to bundled standards, templates, and workflows. Keep project files in your own working directory, outside the plugin cache. Copy the bundled `projects/_template` into your workspace for a new project only. Supply the explicit project path when invoking a skill.

## Other workspaces

Open the repository root in a file-aware assistant and ask it to read `skills/prodarion-core/SKILL.md` and its referenced standards. For chat-only assistants, provide the relevant files manually. Use one approved session file per coding conversation.

## Maintainer checks

Run `claude plugin validate .` from the repository root with Claude Code installed. Then test installation and the read-only check above. The Python tests check repository structure and manifest consistency only.
