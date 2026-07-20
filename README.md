# Gawad Lab marketplace

A private Claude plugin marketplace for the Gawad Lab. It hosts the
**gawad-lab-toolkit** plugin (weekly plans, results reports, protocols,
project proposals).

Repo: `gawad-lab-stanford/gawad-lab-marketplace`

## For lab members — install once

In Claude Cowork / Claude Code:

    /plugin marketplace add gawad-lab-stanford/gawad-lab-marketplace
    /plugin install gawad-lab-toolkit@gawad-lab

Then just ask in plain language — "plan my week", "report my results",
"write up my protocol", "help me brainstorm a project".

(Members need read access to the repo and their Anthropic org must allow
plugin installation.)

## For the PI — publishing updates

1. Edit the skills under `plugins/gawad-lab-toolkit/skills/`.
2. Bump `version` in `plugins/gawad-lab-toolkit/.claude-plugin/plugin.json`.
3. Commit and push. Members update via `/plugin`.
