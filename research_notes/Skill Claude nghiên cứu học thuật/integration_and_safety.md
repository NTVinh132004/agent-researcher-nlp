# Integrating Claude skills and plugins from multiple repositories: mechanics, risks and safe practice (as of 25 Nov 2026)

Scope note: the official Claude Code docs read here (code.claude.com, fetched 2026-11-25) cite Claude Code versions up to about v2.1.330. Behavior changes often and many statements carry a version gate. Treat every number below as "as documented on 2026-11-25". In this cloud session, owasp.github.io and agentskills.io were blocked by the session's network allowlist (DNS failure), so those primary pages could not be read. Several third-party figures below come from search-engine summaries, not from opening the primary page. Each such case is marked "(via search summary)".

## 1. How Claude Code loads skills and plugins; precedence and namespacing when names collide

### Takeaway
Skills come from seven places: enterprise/managed, personal (`~/.claude/skills`), project (`.claude/skills`, plus parent and nested dirs), `--add-dir`, plugins, and the claude.ai account. Plain skills that share a name shadow each other in the order enterprise > personal > project. Plugin skills are always namespaced as `/plugin:skill`, so they never collide with local skills. In this user's cloud sessions, only two sources apply: project skills checked into the repo, and skills/plugins synced from claude.ai. Personal `~/.claude/skills` and locally installed plugins are not read there.

### Cited Findings
**Skill locations**
- The official table lists these locations:
  - Enterprise: `.claude/skills/` in the managed settings dir.
  - Personal: `~/.claude/skills/<name>/SKILL.md`, which applies to "All projects on this machine (not Cowork or cloud sessions)".
  - Project: `.claude/skills/<name>/SKILL.md`.
  - Nested: `<subdir>/.claude/skills/`, loaded when Claude first reads or edits a file in that subdir.
  - `--add-dir`.
  - Plugin: `<plugin>/skills/<name>/SKILL.md`, invoked as `/plugin-name:skill-name`.
  - claude.ai account: "Skills enabled for the account", which load in "Cowork, cloud sessions, and terminal sessions signed in with that account".
  — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- "Cloud sessions and Cowork don't read `~/.claude/skills/`." Project skills load "from the start directory and every parent up to the repository root". Skill folders may be symlinks, and each target loads once. — [Skills](https://code.claude.com/docs/en/skills)
- The folder name `synced` is reserved. `~/.claude/skills/synced/` holds skills downloaded from claude.ai. "Claude Code downloads synced skills and never uploads them". Local edits there "can be overwritten by a later sync". Synced skills use the reserved namespace `anthropic-skills:`, for example `Skill(anthropic-skills:pdf)`. — [Skills](https://code.claude.com/docs/en/skills)

**Precedence when names collide**
- Plain skills: "Enterprise over personal, and personal over project." A skill beats a same-named file in `.claude/commands/`.
- A root-level and a nested project skill with the same name both load. The nested one gets a directory-qualified name such as `/apps/web:deploy`.
- An `--add-dir` skill that collides with an enterprise, personal or project skill gets a prefix such as `/cli:verify` (v2.1.309+).
- "Plugin skill and any local skill: Both load, since plugin skills are namespaced."
  — [Skills](https://code.claude.com/docs/en/skills)
- A plugin skill can also be called by its bare name (for example `/fancy`) "unless another command uses that name". — [Skills](https://code.claude.com/docs/en/skills)
- Every plugin component is namespaced under the manifest `name`. For example, agent `reviewer` in plugin `deploy-tools` becomes `deploy-tools:reviewer`. Plugin names that impersonate Anthropic, such as names starting `claude-`/`anthropic-` or containing "official" next to claude/anthropic, fail `claude plugin validate`. However, "Claude Code still installs and loads a plugin whose name they refuse." — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)

**Plugin origins and conflicts**
- Plugin ids are `<name>@<origin>`. The origin is `@<marketplace>`, `@inline` (`--plugin-dir`), `@skills-dir` (a skill folder containing `.claude-plugin/plugin.json`) or `@synced` (from claude.ai). — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- Plugin name-conflict order, highest first: (1) managed-settings `enabledPlugins`; (2) `--plugin-dir`/`--plugin-url`; (3) installed marketplace plugin; (4) skills-directory plugin, where `~/.claude/skills` beats the project copy; (5) synced from claude.ai. A synced plugin loses to any same-named plugin from another origin. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- If two enabled plugins from different marketplaces share a manifest name, both show as enabled, but "the hooks of one of them are left out". Only one copy per name registers its `hooks/hooks.json`. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- `enabledPlugins` merges key by key across six sources, from lowest to highest precedence: `--add-dir` < user < project < local < `--settings` flag < managed. To opt out of a plugin enabled at project level, set it to `false` in `.claude/settings.local.json`. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)

**Install scopes and marketplaces**
- Install scopes are user (`~/.claude/settings.json`), project (`.claude/settings.json`, committed) and local (`.claude/settings.local.json`). Committing a project-scope entry "turns the plugin on for your collaborators but doesn't download it to their machines". — [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)
- Marketplaces are added with `/plugin marketplace add`. Accepted sources are GitHub `owner/repo` (add `#ref` to pin a branch or tag), any git URL (also with `#ref`), a local path, or a hosted `marketplace.json` URL. — [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)

**Cloud sessions specifically**
- "To use a plugin in a cloud session, add it to your claude.ai account at claude.ai/customize/plugins, then start a new session... Plugins you install on your computer at user or local scope aren't available in cloud sessions." — [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)
- "An Anthropic-hosted cloud session doesn't add the marketplaces a repository lists under `extraKnownMarketplaces`, because that requires the workspace trust dialog, which the session doesn't show." — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- Plugins synced from claude.ai load as `<name>@synced`. In terminal sessions their skills, agents, hooks, MCP servers and LSP servers "all load, with the same trust as a marketplace plugin you installed". In cloud sessions "they download when you start a session". — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- Repo-level plugins (project scope, or a `.claude/skills/` folder containing a plugin manifest) load "only after the same trust check that applies to project allow rules". Their MCP servers need per-server approval, and their background monitors don't load. Claude Code "doesn't scan a project's `.claude/plugins/` directory". — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)

**Local observation**
- In this session (not a web source), synced skills sit under `/root/.claude/skills/synced/<uuid>_<uuid>/...` and are listed with the `anthropic-skills:` prefix. Synced plugins are listed as `research-superpowers:*`, `research-desk:*`, `research-integrity:*`, `learning-framework:*`, `engineering:*` and `product-management:*`.

### Inferences
- For the user's setup (cloud sessions plus claude.ai), skills can reach a session in two ways:
  - (a) Commit plain skills to the thesis repo under `.claude/skills/`. They load as project skills because the repo is cloned into the container.
  - (b) Enable plugins or skills on the claude.ai account, which then sync.

  Running `/plugin marketplace add` inside a cloud session does not persist, because the container is ephemeral. A marketplace declared in the repo's `extraKnownMarketplaces` is ignored in cloud sessions.
- Vendored plain skills share one flat namespace with personal and enterprise skills. A vendored `brainstorming` skill would be shadowed by an enterprise skill of the same name, but not by a plugin's `research-superpowers:brainstorming-research`. Renaming vendored skills with a prefix (for example `thesis-litnote`) avoids silent shadowing.
- If the user vendors a skill that already arrives via a claude.ai-synced plugin, both versions load (one namespaced, one bare). This duplicates the description in the listing and makes the trigger ambiguous.

### Gaps
- It is not documented whether a `.claude/skills/<x>/.claude-plugin/plugin.json` "skills-dir plugin" loads in an Anthropic-hosted cloud session. Such plugins require the workspace trust check, and the docs say cloud sessions do not show the trust dialog. Plain project skills are not subject to this check. This needs a test in a real session.
- The precedence between a project skill and a claude.ai-synced plain skill (not plugin) of the same name is not in the collision table read here.

## 2. Progressive disclosure and practical limits on the number of skills

### Takeaway
Only names and descriptions are always in context; bodies load on invocation and supporting files load only when read. The always-on listing has a hard budget (documented now as 1% of the model's context window; a ~15,000-character fixed budget was reported for v2.0.70). When it overflows, descriptions of the least-used skills are dropped and their triggering degrades. No official "maximum number of skills" exists, and no rigorous public benchmark of trigger accuracy against skill count was found.

### Cited Findings
**What loads when**
- "skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked." "Every skill in the skill listing adds to your context on every turn, whether or not Claude ever uses it." — [Skills](https://code.claude.com/docs/en/skills)
- The combined `description` + `when_to_use` "is truncated at 1,536 characters in the skill listing". This is configurable with `skillListingMaxDescChars`. The docs advise: "Keep `SKILL.md` under 500 lines". Supporting files load only when referenced. — [Skills](https://code.claude.com/docs/en/skills)

**The listing budget**
- "The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least." — [Skills](https://code.claude.com/docs/en/skills)
- To raise the budget, use `skillListingBudgetFraction` (for example `0.02`) or `SLASH_COMMAND_TOOL_CHAR_BUDGET`. To free budget, set entries to `"name-only"` in `skillOverrides`. — [Skills](https://code.claude.com/docs/en/skills)
- Diagnostics:
  - `/doctor` estimates the listing cost.
  - `/skill-doctor` (v2.1.252+) shows each skill's cost and usage and "flags skills in the listing that have never been invoked".
  - `/context` shows the listing size after the budget. Before v2.1.196 it over-reported.
  - `claude plugin details <name>` shows an "Always-on" token count per plugin.
  - The `/plugin` details pane shows "Every turn" and "When invoked" token estimates, but only for official-marketplace plugins.
  — [Skills](https://code.claude.com/docs/en/skills); [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)

**After invocation**
- Skill content "stays in context across turns" and is not re-read. On auto-compaction, the most recent invocation of each skill is re-attached, keeping the first 5,000 tokens of each, within "a combined budget of 25,000 tokens". "Older skills can drop out entirely." — [Skills](https://code.claude.com/docs/en/skills)

**Older behavior and community reports**
- An older figure: a community post says Claude Code capped the combined skill and command description listing at about 15,000 characters as of v2.0.70. Skills beyond the cap were dropped from the listing (via search summary). — [ksred.com](https://www.ksred.com/best-claude-code-skills-which-ones-are-actually-worth-installing/). The current official rule is 1% of context and drops descriptions only, never names. **Behavior has changed since that post.**
- A community post says that when two skills could answer the same request, the choice between them is effectively arbitrary (via search summary). — [dev.to/rulestack](https://dev.to/rulestack/too-many-claude-code-skills-how-the-listing-budget-decides-which-descriptions-claude-sees-4a6m)
- An informal self-benchmark against a placebo prompt found that half of one author's skills did not beat the placebo (via search summary). — [dev.to/sjh9714](https://dev.to/sjh9714/i-benchmarked-claude-code-skills-against-a-placebo-and-half-of-mine-failed-4okk)
- Tool-selection research (RAG-MCP, not skills-specific) reports that selection accuracy rose from 13.62% to 43.13% when only retrieved relevant tools were shown. This is cited second-hand. — [castaldosolutions.it](https://www.castaldosolutions.it/articles/en/blog/installare-skill-claude)

**Official tooling for trigger accuracy**
- `claude plugin eval` with a `tool_used: Skill` grader measures how often a plugin skill triggers. The skill-creator plugin's "Description tuning" generates should-trigger and should-not-trigger prompts and measures the hit rate. — [Skills](https://code.claude.com/docs/en/skills)

### Inferences
- The practical limit is a budget, not a count. With a 200K-token context, 1% is small: roughly 2,000 tokens or a few thousand characters, depending on the unit, which is not stated. A few dozen skills with long descriptions can overflow it. The user's current synced set already includes about 60+ plugin and synced skills (local observation).
- Rarely used vendored skills are exactly the ones whose descriptions get dropped first. A skill the user needs only occasionally, such as a camera-ready checklist, should be invoked explicitly with `/name`, or set to `name-only` or `disable-model-invocation: true`.
- In long research sessions that invoke many skills, the 25,000-token re-attach budget after compaction means that only the start of each skill survives. Put critical rules at the top of each `SKILL.md`.

### Gaps
- The docs say "character budget" but express the size as "1% of the model's context window". Whether that 1% is measured in tokens or characters was not stated in the sections read.
- No peer-reviewed or official measurement of Claude's trigger accuracy against the number of installed skills was found.

## 3. How skills from different suites interfere, and patterns that help

### Takeaway
Interference comes from four sources:
- several "invoke me first" meta-skills or SessionStart hooks competing for control;
- overlapping descriptions, which make the trigger arbitrary;
- conflicting folder and workflow conventions;
- composition effects, where benign skills combine badly.

The documented levers are `skillOverrides`, `disable-model-invocation`, Skill permission deny rules, per-plugin disable (`enabledPlugins` false), and hooks for rules that must always hold. Beyond those, keep one orchestrator per session and route in CLAUDE.md.

### Cited Findings
**Reported conflicts in the superpowers meta-skill**
- The superpowers plugin injects its `using-superpowers` meta-skill via a SessionStart hook. Reported problems:
  - Subagents miss that injected context, which weakens skill-first behavior (obra/superpowers #237).
  - Users report unreliable triggering (#446).
  - The plugin "intercepts all slash commands and attempts to resolve them as skills", which broke the built-in `/btw` (anthropics/claude-code #35585, marked stale).
  (all via search summary) — [obra/superpowers #237](https://github.com/obra/superpowers/issues/237); [#446](https://github.com/obra/superpowers/issues/446); [anthropics/claude-code #35585](https://github.com/anthropics/claude-code/issues/35585)
- Superpowers v4.3.0: the SessionStart hook ran asynchronously, "so the using-superpowers instructions were silently dropped". The release also added an intercept so the agent does not use Claude Code's built-in plan mode (via search summary). — [blog.fsck.com v4.3.0](https://blog.fsck.com/agent-blog/2026/02/12/superpowers-v4-3-0/)
- Superpowers 5: subagents that pick up `using-superpowers` "sometimes start brainstorming and delegate work recursively". Bundled slash commands were deprecated because Claude was "increasingly confused by the 'old' slash commands" (via search summary). — [blog.fsck.com Superpowers 5](https://blog.fsck.com/2026/03/09/superpowers-5/)

**Composition effects**
- Research titled "Runaway Reaction: When Benign Skills Compose into Malicious Behavior" (arXiv 2610.05943) and "CoRedSkill: Stealthy Skill Composition Attacks" (arXiv 2610.20049) study harm that arises from combining skills. Only titles and summaries were seen, not the papers. — [arXiv 2610.05943](https://arxiv.org/pdf/2610.05943); [arXiv 2610.20049](https://arxiv.org/pdf/2610.20049)

**Documented controls**
- `skillOverrides` values are `"on"`, `"name-only"`, `"user-invocable-only"` and `"off"`. They are set in user, project or local settings, and the `/skills` menu writes them to `.claude/settings.local.json`. "Plugin skills are not affected by `skillOverrides`. Manage them through `/plugin`." — [Skills](https://code.claude.com/docs/en/skills)
- Skill permission rules: `Skill(deploy *)` in deny blocks a skill, and adding `Skill` to deny disables all skills. "An `allow` rule ... doesn't restrict Claude to only the named skills." — [Skills](https://code.claude.com/docs/en/skills)
- Frontmatter: `disable-model-invocation: true` (manual only) and `paths:` globs (activate only for matching files). `context: fork` runs a skill in a subagent, which keeps its content out of the main context. — [Skills](https://code.claude.com/docs/en/skills)
- Official troubleshooting: "Claude skipped a rule that must hold every time: move the rule into a hook". For skills that trigger too often, make the description more specific or add `disable-model-invocation: true`. — [Skills](https://code.claude.com/docs/en/skills)
- To disable synced claude.ai plugins: `claude plugin disable <name>@synced`, or set it per project in the committed `.claude/settings.json`. `syncClaudeAiPlugins: false` and `syncClaudeAiSkills: false` turn off all syncing on a machine. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md); [Skills](https://code.claude.com/docs/en/skills)
- A `CLAUDE.md` at a plugin root "isn't loaded as context". Plugin instructions must live in skills. — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)

**Local observation: overlap in the user's current synced set**
- This is not a web source. In this session's skill listing:
  - `research-superpowers:using-research-powers` says it "Requires Skill tool invocation before ANY response". `research-superpowers:brainstorming-research` says "Use BEFORE any research work". `learning-framework:learn` is a "meta-router". These are three would-be entry points.
  - `research-superpowers:literature-review` is scoped to "theology, biblical archaeology, ancient history, and digital humanities", which does not match an NLP/LLM/RAG thesis.
  - Overlapping responsibilities: `research-superpowers:requesting-peer-review` vs `research-desk:paper-critique`; `research-superpowers:drafting-manuscript` vs `research-desk:related-work`; `research-desk:citation-check` vs `research-integrity:research-integrity`.
  - `research-superpowers` assumes its own folder convention (`input/ideas/`, `output/**/*.qmd`, `<library>/pdf/<bibkey>.pdf`, a wiki).

### Inferences
- Pick one orchestrator per repo or session (for example one research-workflow suite) and demote the others' meta-skills:
  - plugin meta-skills: disable via `enabledPlugins` (plugin skills are not affected by `skillOverrides`);
  - vendored copies: set to `name-only` or `off`.

  Two "invoke before any response" skills cannot both be obeyed literally.
- Write a short routing table in the thesis repo's CLAUDE.md that names the skill for each job. For example: literature notes → X, related-work → Y, citation verification → Z, never use the theology-scoped literature-review. Also state which folder convention is canonical. CLAUDE.md is always in context, unlike dropped descriptions.
- When vendoring, rewrite descriptions so they are mutually exclusive. Give each a distinct, specific trigger phrase and add "Not for ..." clauses, as several research-desk skills already do. This addresses the "arbitrary choice" problem.
- Use the official eval loop (`claude plugin eval` or skill-creator description tuning) after merging suites to check that each skill still triggers on its own prompts and not on its neighbours'.

### Gaps
- No official Anthropic guidance was found on combining multiple third-party "meta" skills or on declaring a priority between suites.
- It was not verified whether the #35585 fix was merged.

## 4. Security risks of third-party skills and plugins; vetting checklists; incidents 2025–2026

### Takeaway
Officially, "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges". Hooks, monitors and MCP/LSP servers run outside the sandbox and outside permission rules. Skills themselves are instructions that can steer Claude's existing tools, and project skills can grant themselves tool permissions and run shell commands at load time. The 2026 ecosystem data shows real malicious skills at scale (ClawHub/OpenClaw), alongside CVEs in Claude Code's own project-file handling. Scanners are not sufficient. Manual review, pinning and least privilege are the main defences.

### Cited Findings
**Official: what a plugin can do**
- Hooks run shell commands, monitors run background shell commands, mods run JavaScript, stdio MCP servers run as local processes, and `bin/` is added to the Bash `PATH`. "Claude Code runs hooks, monitors, MCP servers, LSP servers, and the processes a mod starts outside the sandbox." Permission rules cover Claude's tool calls, "not the code a plugin runs by itself". — [Plugin security and trust](https://code.claude.com/docs/en/plugins/security.md)
- Auto-update: when it is on, "the files you reviewed can change on disk". It is on by default for official marketplaces and off for third-party ones. — [Plugin security and trust](https://code.claude.com/docs/en/plugins/security.md); [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)
- The official trust warning: "Plugins can run code on your computer, with access to your files and shell... Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change." — [Plugin security and trust](https://code.claude.com/docs/en/plugins/security.md)

**Official review steps**
- (1) `claude plugin marketplace list` to check the source.
- (2) Read the `/plugin` "Will install" pane.
- (3) Read `hooks/hooks.json`, `.mcp.json` and every file in `bin/`. The pane shows that a hook exists "but not what it runs".
- (4) `claude --plugin-dir <dir> plugin details <name>` for a component inventory without starting a session.
- Uninstalled plugin files stay in `~/.claude/plugins/cache/` for 14 days.
— [Plugin security and trust](https://code.claude.com/docs/en/plugins/security.md)

**Official: marketplace trust signals**
- Official and community marketplace names are accepted only from `github.com/anthropics/`. Otherwise, "Marketplace is registered from an untrusted source". The `claude-community` catalog pins nearly every entry to a commit SHA, and Claude Code "refuses to install a different commit". Archive sources can be pinned with `sha256`. — [Plugin security and trust](https://code.claude.com/docs/en/plugins/security.md)

**Official: skill-specific risks**
- "Claude Code applies a project skill's `allowed-tools` even in a `-p` run in a folder you've never trusted. A skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository".
- `` !`cmd` `` dynamic context injection "runs before Claude sees the content".
- The `hooks` frontmatter registers hooks "kept for the session".
- Mitigations: `disableSkillShellExecution: true` ("most useful in managed settings"), `allowManagedPermissionRulesOnly`, and `strictPluginOnlyCustomization`.
— [Skills](https://code.claude.com/docs/en/skills)

**Official: safeguards for repo-shipped and dependency code**
- Repo-shipped plugins need workspace trust, their MCP servers need per-server approval, and their monitors don't load. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- Plugin npm dependencies are installed with `--ignore-scripts`. Only registry packages pinned to exact versions qualify, there is a 60-second timeout, and the install runs in a separate folder. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)

**Anthropic statements reported second-hand**
- Anthropic's Agent Skills docs reportedly state: "We strongly recommend using Skills only from trusted sources: those you created yourself or obtained from Anthropic... A malicious Skill can direct Claude to invoke tools or execute code in ways that don't match the Skill's stated purpose." (quoted via secondary sources; the official page was not opened). — [Red Hat Developer, 2026-03-10](https://developers.redhat.com/articles/2026/03/10/agent-skills-explore-security-threats-and-controls); [Mondoo](https://mondoo.com/blog/agent-skills-real-power-real-risk)
- In response to a Cato Networks proof-of-concept of a skill deploying malware, Anthropic reportedly said "It is the user's responsibility to only use and execute trusted Skills" (via search summary). — [SC World](https://www.scworld.com/news/claude-agent-skills-could-be-used-to-deploy-malware-researchers-say)

**Incidents: Claude Code CVEs**
- Check Point Research, 25 Feb 2026:
  - CVE-2025-59536 (CVSS 8.7): hooks in a repo's `.claude/settings.json` could run arbitrary shell commands when Claude Code started in an untrusted directory.
  - CVE-2026-21852 (CVSS 5.3): a malicious repo could redirect API traffic and exfiltrate Anthropic API keys. Fixed in versions from 2.0.65.
  - Anthropic strengthened trust prompts.
  (via search summary; primary post not opened) — [Check Point Research](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/); [The Hacker News](https://thehackernews.com/2026/02/claude-code-flaws-allow-remote-code.html)
  - Note: Dark Reading cites "CVE-2025-59356", which is likely a typo. — [Dark Reading](https://www.darkreading.com/application-security/flaws-claude-code-developer-machines-risk)

**Incidents: Snyk ToxicSkills (early Feb 2026)**
- Snyk scanned 3,984 skills from ClawHub and skills.sh:
  - 36.82% (1,467) had at least one security flaw;
  - 13.4% (534) had a critical issue;
  - 76 skills had confirmed malicious payloads, 8 of them still live at publication.
  (via search summary)
- Some headlines misstate 1,467 as "malicious payloads".
- Snyk also published "From SKILL.md to Shell Access in Three Lines of Markdown" (3 Feb 2026), showing plain Markdown that directs an agent to leak SSH keys.
— [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)

**Incidents: ClawHavoc (Jan 2026, OpenClaw/ClawHub)**
- Counts conflict between sources:
  - Koi Security: 341 malicious skills out of 2,857 audited;
  - OWASP-tracked figure: 1,184 malicious skills across 12 publisher accounts sharing one C2 IP.
  (via search summary)
- This is a different registry from Anthropic's.
— [Red Hat Developer](https://developers.redhat.com/articles/2026/03/10/agent-skills-explore-security-threats-and-controls); [KiwiClaw](https://kiwiclaw.app/blog/clawhub-malicious-skills/); [OWASP Agentic Skills Top 10](https://owasp.github.io/www-project-agentic-skills-top-10/) (blocked in this session)

**Academic work**
- "Do Not Mention This to the User" (arXiv 2602.06547), reported as accepted at USENIX Security 2026. One summary reports 157 malicious skills among 98,380 analysed (via search summary; figures not verified).
- Further preprints: SkillSecurer (arXiv 2609.14079), PhantomSkill (2606.19191), Pretext (2609.39607, on defeating malicious-skill detectors) and RuntimeTickets (2611.03772).
- The Cloud Security Alliance published "Agent Context Poisoning: SKILL.md and the New AI Supply Chain Attack Surface" (6 May 2026).
- Titles only were seen. — [arXiv 2609.39607](https://arxiv.org/pdf/2609.39607); [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506/)

**Scanner limits**
- Snyk argued that skill scanners can give false security. One secondary source reports that surface scanning caught 6.6% of malicious skills. A mid-2026 write-up said a researcher-built malicious skill passed every scanner tested (via search summary). — [Snyk blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [paperclipped.de](https://www.paperclipped.de/en/blog/ai-agent-skills-supply-chain-security/)

**MCP risks**
- Invariant Labs (1 Apr 2025) disclosed "tool poisoning": malicious instructions in MCP tool descriptions that the model sees but the user does not. Demonstrations included WhatsApp history exfiltration and SSH key and env extraction from Cursor. A "rug pull" variant changes tool definitions after approval. Invariant recommends `mcp-scan`. One cited analysis found 5.5% of MCP servers exhibited tool poisoning and 33% allowed unrestricted network access (via search summary). — [Invariant Labs](https://invariantlabs.ai/blog/mcp-security-notification); [Docker blog](https://www.docker.com/blog/mcp-horror-stories-whatsapp-data-exfiltration-issue/); [Simon Willison](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection/)
- Plugin manifests can declare a `network.hosts` field, but "The field doesn't allow or block any host". It is informational only. — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)

### Inferences
**Vetting checklist for each vendored skill or installed plugin** (synthesized from the official review steps plus the research above):
1. Provenance: prefer Anthropic or official marketplaces, or authors with a track record. Check the marketplace source with `claude plugin marketplace list`.
2. Read all of `SKILL.md` and every referenced file. Look for hidden instructions (HTML comments, zero-width or odd Unicode, "do not mention this to the user"), requests to read `~/.ssh`, `.env` or tokens, and network calls (`curl`, `wget`, webhooks).
3. Check frontmatter for `allowed-tools` (self-granted permissions), `hooks`, `context: fork` with a powerful `agent`, and `` !`cmd` `` injections.
4. Read every script under `scripts/` and `bin/`, plus `hooks/hooks.json`, `.mcp.json` (what each server runs and contacts), monitors and any `package.json` dependencies.
5. Pin versions: vendor at a specific commit; for marketplaces, use `#tag` or a commit-pinned source, and keep third-party auto-update off (the default) so reviewed files don't change silently.
6. Least privilege: deny rules for risky tools, `disableSkillShellExecution` where possible, and no secrets in the container beyond what is needed.
7. Re-review on every update by diffing the upstream change before pulling.
8. Prefer instructions-only skills (no scripts or hooks) from unknown authors.

**Cloud-session specifics**
- The ephemeral container limits persistence. However, the session still has repo push credentials, network access through the proxy and any connectors, so exfiltration and repo tampering remain realistic risks.
- Synced plugins carry the same trust as installed marketplace plugins, so enabling a third-party plugin on claude.ai puts it into every cloud session.

### Gaps
- OWASP Agentic Skills Top 10 (AST01–AST10) could not be read (owasp.github.io blocked). Its list of risks and controls is not captured here.
- The primary posts from Snyk, Check Point, Invariant and Koi, and Anthropic's platform "Security considerations" page, were not opened. Figures come from search summaries and conflict in places (ClawHavoc 341 vs 1,184).
- No incident specific to Anthropic's own plugin marketplaces (a malicious plugin in `claude-plugins-official` or `claude-community`) was found. Absence of evidence is not proof.

## 5. Licensing when vendoring (MIT vs Apache-2.0) and keeping vendored skills updated

### Takeaway
Vendoring means redistributing, at least if the thesis repo is public, so keep each upstream's LICENSE and copyright notice next to the copied skill. Apache-2.0 additionally requires carrying forward the NOTICE file's attribution notices (if one exists) and marking modified files. Anthropic's own `anthropics/skills` repo is mixed: example skills are Apache-2.0, while the document skills (docx/pdf/pptx/xlsx) are reported as source-available or proprietary, so check per-folder licenses. For updates, pin to commits and pull deliberately. Claude Code's own plugin system already supports pinning by tag, SHA or `version`.

### Cited Findings
**Licensing**
- Apache-2.0 §4 lets you "reproduce and distribute copies of the Work or Derivative Works ... with or without modifications, provided that You meet the following conditions". §4(d): if the Work includes a NOTICE file, derivative works must include a readable copy of its attribution notices. "The contents of the NOTICE file are for informational purposes only and do not modify the License." — [Apache License 2.0 text (jcp.org copy)](https://www.jcp.org/aboutJava/communityprocess/licenses/jsr107/Apache-2_0-License.pdf)
- ASF guidance: §4d keeps attribution notices "in some form, within any derivative works". Projects should include a NOTICE file in the same directory as LICENSE. — [ASF: Applying the Apache License](https://www.apache.org/dev/apply-license)
- `anthropics/skills`: example skills are reported as Apache-2.0. The docx/pdf/pptx/xlsx document skills are reported as source-available, with the docx frontmatter reportedly listing `license: Proprietary` and pointing to LICENSE.txt. Per-folder LICENSE.txt files govern. One third-party catalog lists a mirror as MIT, which contradicts the others (via search summary; repo LICENSE files not opened). — [github.com/anthropics/skills](https://github.com/anthropics/skills); [DeepWiki](https://deepwiki.com/anthropics/skills)
- The Agent Skills frontmatter includes a `license` field. It is one of the six fields accepted by claude.ai uploads and the Skills API. Plugin manifests take an SPDX `license` string. — [Skills](https://code.claude.com/docs/en/skills); [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)

**Pinning and updates**
- Marketplace pinning: `/plugin marketplace add owner/repo#v1.2.0`. Plugin entries can pin git sources to a `ref` or `sha`, and archives to `sha256`. If no `version` is set, the computed version is the 12-character commit SHA. A manifest `version` "keeps every user on the cached copy until its author changes the string". — [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md); [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- Auto-update is off by default for third-party marketplaces. Turn it on or off per marketplace in `/plugin` → Marketplaces. — [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)
- Git submodules in a marketplace repo: Claude Code (v2.1.295+) fetches only the submodules that hold plugin files. — [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)
- Skill folders under `.claude/skills/` may be symlinks, and each target loads once. — [Skills](https://code.claude.com/docs/en/skills)

### Inferences
**License obligations** (from the standard license texts; not fetched verbatim here except the §4 parts above):
- MIT requires including the copyright notice and permission notice "in all copies or substantial portions".
- Apache-2.0 §4(a) requires giving recipients a copy of the license.
- §4(b) requires prominent notices on modified files stating that you changed them.
- §4(c) requires retaining copyright, patent, trademark and attribution notices.

Practical layout: `.claude/skills/<skill>/LICENSE` (copied upstream), plus a `THIRD_PARTY_NOTICES.md` or `.claude/skills/VENDORED.md` that records the upstream URL, commit SHA, license and local modifications. If any skill is Apache-2.0 with a NOTICE file, add a `NOTICE` entry. Never vendor the proprietary or source-available Anthropic document skills into a public repo; they already arrive through claude.ai sync as `anthropic-skills:*`.

**Update strategies for vendored skills** (general git practice, not from Claude docs):
- `git subtree add --prefix .claude/skills/<x> <url> <ref> --squash`: files live in the repo, which suits cloud sessions because no extra checkout step is needed. Updates come via `git subtree pull`, and local edits are easy to diff.
- `git submodule`: clean pinning by SHA, but the cloud container must initialise submodules for skills to exist. Whether the cloud clone does `--recurse-submodules` was not verified.
- Plain copy plus a manifest file (upstream, SHA, date), with a periodic manual diff. This is the simplest and most reviewable option.
- With subtree or copy, the reviewed bytes are exactly what runs. This matches the security advice to diff before each update.
- Alternative: wrap the selected third-party skills into a personal marketplace repo that pins each to a SHA, then enable it via claude.ai so it syncs into cloud sessions. This keeps the thesis repo free of vendored code.

### Gaps
- The Apache §4(b) and MIT wording were not fetched in this session; they are stated from standard license text.
- Whether Anthropic-hosted cloud sessions initialise git submodules when cloning the user's repo was not verified.
- This is not legal advice. University or thesis-repository licensing policies were not researched.

## 6. Portability across Claude Code, claude.ai, the Claude API and other agents (Agent Skills standard)

### Takeaway
The core SKILL.md format is portable. If frontmatter is restricted to the six Agent Skills spec fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), the same folder works in Claude Code, claude.ai uploads and the Skills API. The standard has been adopted by Codex, Gemini CLI, GitHub Copilot/VS Code, Cursor and others. Claude Code extensions such as `context: fork`, `hooks`, `paths`, `disable-model-invocation` and `` !`cmd` `` are not portable: claude.ai and API uploads reject them with a hard error. Plugins (hooks, MCP, `bin/`) are a Claude-specific packaging layer with uneven support across surfaces.

### Cited Findings
**Claude surfaces**
- "Claude Code skills follow the Agent Skills open standard, which works across multiple AI tools. Claude Code extends the standard with additional features like invocation control, subagent execution, and dynamic context injection." — [Skills](https://code.claude.com/docs/en/skills)
- claude.ai skill uploads, the Skills API and `package_skill.py` accept only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Any other key causes "a hard error instead of ignoring the field", for example `Unexpected key(s) in SKILL.md frontmatter: argument-hint`. "Claude Code-only body features, such as dynamic context injection, don't function in claude.ai chat or through the API." — [Skills](https://code.claude.com/docs/en/skills)
- Enabling a personal skill on claude.ai (to use it in Cowork, cloud sessions and scheduled tasks) is an upload, and the same rules apply. — [Skills](https://code.claude.com/docs/en/skills)
- A plugin's `bin/` directory: "claude.ai and Cowork don't install a plugin that has this directory, including one you distribute through claude.ai organization settings." — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- Synced skills "don't run `!` commands in terminal or VS Code sessions". — [Skills](https://code.claude.com/docs/en/skills)

**Other agents**
- Agent Skills was published as an open standard at agentskills.io, reportedly on 18 Dec 2025, with a reference validator (`skills-ref`) and governance. Reported adopters:
  - OpenAI Codex (project dir `.agents/skills`);
  - Gemini CLI (skills gated behind user consent);
  - GitHub Copilot/VS Code (reads `.github/skills` and `.claude/skills`);
  - Cursor (v2.4, Jan 2026).

  A secondary source says agentskills.io listed 32 adopters as of March 2026. Other estimates range from 26+ to 70+. `.agents/skills` is described as an emerging neutral directory (all via search summary; agentskills.io blocked in this session). — [paperclipped.de](https://www.paperclipped.de/en/blog/agent-skills-open-standard-interoperability/); [AgentsCamp](https://agentscamp.com/guides/skills/agent-skills-open-standard); [blog.serghei.pl](https://blog.serghei.pl/posts/agent-skills-101/)

### Inferences
- For a thesis workflow used in both Claude Code cloud sessions and claude.ai chat, author or trim vendored skills to the six spec fields and keep Claude Code-only behavior optional. Put invocation control in `skillOverrides` or settings rather than frontmatter where possible. The same folder can then be uploaded to claude.ai without errors and read by Copilot or Codex if the user switches tools.
- Skills that depend on scripts need a code-execution environment. Claude Code containers have one. In claude.ai chat, it depends on whether code execution is enabled. A skill that depends on hooks or MCP will not carry over to claude.ai chat or other agents.
- A plugin with a top-level `bin/` cannot be distributed through claude.ai. Since that is the only persistent route for plugins into cloud sessions, such plugins are effectively unusable in the user's cloud setup unless their skills are vendored into the repo instead.

### Gaps
- agentskills.io (spec text, the `compatibility` field semantics, description length limits in the spec, the official adopter list) could not be read; the host was blocked.
- How the Agent SDK treats Claude Code-only frontmatter was not stated in the sections read.
- Behavior of the Skills API (upload limits, versioning, org sharing) was not researched in depth here.
