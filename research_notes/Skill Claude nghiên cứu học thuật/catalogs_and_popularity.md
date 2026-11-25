# Catalogs, marketplaces and popularity of Claude Agent Skills / Claude Code plugins for academic research (as of 2026-11-25)

Method note (applies to every number below):
- GitHub stars, forks, open issues, `pushed_at` (last push to any branch, used here as "last activity"), creation date and license come from the GitHub Search API (`gh api search/repositories` with `repo:` qualifiers), queried on **2026-11-25**. The per-repo REST endpoint (`/repos/...`) and github.com web pages were refused in this session (HTTP 403), so release tags come from README badges, not from the releases API.
- "SKILL.md count" values come from GitHub code search (`filename:SKILL.md repo:...`). The code index can be incomplete and also counts vendored or mirrored copies. Where a README states its own count, that count is preferred.
- "Stale" means no push since 2026-05-25 (6+ months before the check date).
- Marketplace contents come from each repo's `.claude-plugin/marketplace.json` (fetched raw from GitHub on 2026-11-25). Install counts come from the JSON embedded in https://claude.com/marketplace/plugins (fetched 2026-11-25).
- Pages that failed to load (network allowlist, DNS `ENOTFOUND` or HTTP 000): skills.sh, www.skills.sh/docs, skillsmp.com, claude-plugins.dev, agentskills.io, vercel.com/blog/state-of-agent-skills, vishalsachdev.github.io/skills-sh. The README of InternScience/Awesome-Scientific-Skills was not found on the `main` or `master` branch. Facts about skills.sh, SkillsMP and the security studies therefore come only from web-search snippets and are marked as such.

## 1. Official sources (Anthropic) and their research-relevant skills

### Takeaway
Anthropic runs several catalogs: the `anthropics/skills` repo, the auto-added `claude-plugins-official` marketplace, a submission-based `claude-community` marketplace, topic marketplaces (`knowledge-work-plugins`, `life-sciences`), and the web Claude Marketplace, which shows install counts. None of the official catalogs carries a dedicated literature-review, paper-writing or thesis suite. The research value of the official sources is in document skills, Hugging Face, search connectors (Exa, Tavily, You.com, Consensus, PubMed, Wiley, bioRxiv), math proof plugins, and Anthropic's **scientific-problem-selection** skill, which is directly relevant to choosing a thesis topic.

### Cited Findings
**anthropics/skills (the reference skill repo)**
- `anthropics/skills`: 200,163 stars, 23,410 forks, last push 2026-11-16, created 2025-09-22. The Search API reports no SPDX license. — [GitHub](https://github.com/anthropics/skills)
- Its marketplace.json defines 5 plugins:
  - `document-skills`: xlsx, docx, pptx, pdf
  - `example-skills`: 12 skills (algorithmic-art, brand-guidelines, canvas-design, doc-coauthoring, frontend-design, internal-comms, mcp-builder, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing)
  - `claude-api`
  - `academy-guide`
  - `discernment-nudge`: "Appends two or three short follow-up questions after a substantive answer to help users check key facts…"
  — [anthropics/skills marketplace.json](https://github.com/anthropics/skills/blob/main/.claude-plugin/marketplace.json)
- No `deep-research` SKILL.md exists in the public anthropics/skills repo (code search returned 0). The `deep-research` skill in the user's "anthropic-skills" bundle is therefore a claude.ai-provided skill, not part of this public repo. — [GitHub code search on anthropics/skills](https://github.com/anthropics/skills)
- Research-relevant items the user does not already have: `doc-coauthoring`, `discernment-nudge` (fact-check prompting), `claude-api` (useful for an LLM/RAG thesis that calls the API) and `academy-guide`. — [anthropics/skills marketplace.json](https://github.com/anthropics/skills/blob/main/.claude-plugin/marketplace.json)

**Official marketplace `claude-plugins-official`**
- Repo: 48,150 stars, 5,031 forks, Apache-2.0, last push 2026-11-25. — [GitHub](https://github.com/anthropics/claude-plugins-official)
- The marketplace.json lists **318 plugins**: development 123, productivity 70, database 39, monitoring 22, security 18, uncategorized 14, design 9, deployment 9, automation 3, learning 3, testing 2, math 2, location 2, migration 1. 55 of them are local `./plugins` maintained by Anthropic; the rest point to partner or third-party repos. — [marketplace.json](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json)
- Research-relevant entries:
  - `huggingface-skills` ("Build, train, evaluate, and use open source AI models, datasets, and spaces")
  - search/research: `exa` (web search, deep research), `tavily`, `youdotcom-agent-skills` (research with citations), `brightdata-plugin`, `nimble`
  - math: `math-olympiad`, `math-proof` (Anthropic-local; ends in a self-contained proof.md)
  - learning: `learn-with-coursera`, `learning-output-style`, `explanatory-output-style`
  - LLM evaluation: `deepeval`
  - vector databases (relevant to RAG): `pinecone`, `qdrant-skills`, `zilliz`, `redis-development`
  - also `nvidia-skills`, `fiftyone`, `datarobot-agent-skills`
  
  No entry name or description matched academic/paper/literature/thesis/arxiv/zotero/latex. — [marketplace.json](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json)
- Docs: Claude Code adds the official marketplace automatically the first time an interactive terminal session starts. "Most of what it lists comes from partners and other authors rather than from Anthropic." The deprecated `claude-code-plugins` marketplace in anthropics/claude-code should not be used. — [Claude Code docs: Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)

**Community marketplace `claude-community`**
- Repo `anthropics/claude-plugins-community`, marketplace name `claude-community`: "Third-party plugins that their authors submitted to Anthropic". It is not registered until the user adds it with `/plugin marketplace add anthropics/claude-plugins-community`. — [Claude Code docs](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- The community marketplace is "Off by default"; the official marketplace is "On by default". — [Claude Code docs: install plugins](https://code.claude.com/docs/en/plugins/install.md)
- Its marketplace.json lists **2,280 plugins** (fetched 2026-11-25). — [marketplace.json](https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json)
- Academic entries found by keyword (all third-party):
  - writing, citations, review: `bibtidy` (verifies BibTeX against Google Scholar and CrossRef), `cite2fn`, `sourceverify` (citation verification via an API), `deep-review` (papers), `paper-review-system`
  - search and reading: `paper-search` (ykdojo, OpenAlex), `read-paper`, `phd-deepread` (Obsidian literature notes), `paper-to-course`
  - workflow suites: `research-co-pilot` (Marazii, 13 skills), `recursive-research`, `scriptorium-cowork` (topic to literature review)
  - thesis: `thesis-engine`, `thesis-polish`, `vibe-thesis`
  - hypothesis and reasoning: `popper-probe` (falsification-based hypothesis interrogation), `critical-thinking-tools`
  - science and coding: `sciagent-skills` (197 life-science skills), `scientific-coding`, `content-analysis`, `nagomi` (PubMed)
  - other: `arcdeck` (academic PDF to PPTX, RehgLab), `notes-to-video`, `learning-framework` (the user's)
  — [community marketplace.json](https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json)
- Of the user's enabled plugins, only `learning-framework` (ironyjk) is in the community marketplace. research-superpowers, research-desk and research-integrity are in neither Anthropic marketplace. — [community marketplace.json](https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json)
- **None of the most-starred academic suites is in the official or community marketplace**: Imbad0202/academic-research-skills, K-Dense-AI/scientific-agent-skills, Orchestra-Research/AI-Research-SKILLs, wanshuiyin/ARIS, Galaxy-Dawn/claude-scholar, Master-cai, google-deepmind/science-skills, PaperSpine and K-Dense claude-scientific-writer are all absent (grep on source URLs). Hugging Face skills is the only exception. These suites ship through their own `/plugin marketplace add owner/repo`, npx installers or `gh skill`. — [official](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json), [community](https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json)

**Topic marketplaces: knowledge-work-plugins and life-sciences**
- `anthropics/knowledge-work-plugins`: 36,835 stars, Apache-2.0, last push 2026-11-25. It lists 123 plugins, including `bio-research`, `data`, `enterprise-search`, `product-management`, `engineering` and `learn-with-coursera`. — [GitHub](https://github.com/anthropics/knowledge-work-plugins)
- Contents of `bio-research`:
  - 11 MCP integrations: PubMed/NLM, bioRxiv/medRxiv, Consensus, Wiley, Sage Synapse, ChEMBL, OpenTargets, ClinicalTrials, BioRender, Owkin, Benchling
  - 5 skills, including **Scientific Problem Selection**: "Systematic framework for research problem selection based on Fischbach & Walsh's framework. Includes 9 skills covering ideation, risk assessment, optimization, decision trees, adversity planning, and synthesis."
  — [bio-research README](https://github.com/anthropics/knowledge-work-plugins/blob/main/bio-research/README.md)
- `anthropics/life-sciences`: 657 stars, last push 2026-11-20. Its marketplace.json now lists 4 plugins: `clinical-trial-protocol`, `scientific-problem-selection`, `clinical-trial-forecast`, `binder-gauntlet`. — [GitHub](https://github.com/anthropics/life-sciences)
  - Conflict: the curated list O0000-code/awesome-academic-skills describes this repo as "~20 partner data integrations, not a skill collection" — [awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills). The marketplace.json fetched today shows 4 plugins, so the list's description may be out of date.

**Claude Marketplace (web) and directory: install counts**
- Docs: the web Claude Marketplace "shows install counts and marks some plugins **Anthropic verified**." The claude.ai directory is separate and reaches Claude Code through account sync. — [Claude Code docs](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- 468 listings were parsed from the page (464 marked `anthropicVerified: true`). Their install counts sum to about 8.10M. — [Claude Marketplace](https://claude.com/marketplace/plugins)
- General leaders: frontend-design 1,134,112; Superpowers (obra) 1,009,371; code-review 438,525; context7 417,801. — [Claude Marketplace](https://claude.com/marketplace/plugins)
- Research-relevant installs:

  | Plugin | Installs |
  |---|---:|
  | explanatory-output-style | 64,377 |
  | learning-output-style | 42,241 |
  | huggingface-skills | 34,575 |
  | Exa Deep Research | 5,255 |
  | math-olympiad | 3,392 |
  | youdotcom-agent-skills | 1,593 |
  | Tavily | 403 |
  | Learn with Coursera | 292 |
  | DeepEval | 105 |
  | bio-research | 0 |

  Source: [Claude Marketplace](https://claude.com/marketplace/plugins)
- The page also lists science connectors with `installs: null` (no count shown): consensus, pubmed, wiley-scholar-gateway ("Scholar Gateway MCP server by Wiley for accessing academic research and publications"), biorxiv, chembl, open-targets, clinical-trials, synapse, biorender, tooluniverse, owkin, adisinsight (Springer Nature). Skill-creator and document-skills also show null. — [Claude Marketplace](https://claude.com/marketplace/plugins)

### Inferences
- Within the official ecosystem, the most-used research-adjacent plugin is Hugging Face (about 34.6k installs). For an NLP/LLM/RAG thesis it is directly useful: papers, datasets, trainers, evals, sentence-transformers. The user does not have it yet.
- The official catalogs are strong on literature access (Consensus, PubMed, Wiley, bioRxiv), which is biomedical-leaning. They are weak on CS/NLP-specific writing and review workflows, which the community covers.
- `scientific-problem-selection` (Fischbach & Walsh) is the only Anthropic-published skill aimed at choosing and stress-testing a research problem. It is framed for life sciences but the method is generic. It complements research-superpowers' `brainstorming-research`.
- Claude Marketplace installs are a hard usage signal, but they cover only directory and verified listings. Community suites have no comparable install metric, so GitHub stars remain the main cross-catalog signal.

### Gaps
- Install counts are not shown (null) for many directory connectors (Consensus, PubMed, Wiley) or for any community-marketplace plugin. No usage data was found for those.
- The page may be paginated or partial (468 of a catalog likely larger than 318 + 123 + 2,280). Totals are a lower bound.
- The exact count of Anthropic's own skills on claude.ai (e.g. the deep-research skill) and its provenance are not documented in the public repo.

## 2. Major community curated lists and registries: size and vetting

### Takeaway
The large general lists (ComposioHQ, hesreallyhim, VoltAgent, BehiSecc, travisvn, heilcheng, sickn33) have 10k to 80k stars each but list few academic suites. K-Dense's scientific skills is the one academic repo that appears across most of them. O0000-code/awesome-academic-skills is the only academic-specific index with per-entry license and runtime flags; it is small (73 stars) but current. Registries (skills.sh, SkillsMP) index far more skills but could not be loaded here, and their figures are reported only second-hand.

### Cited Findings
| List | Stars / forks | Last push | Approx. entries (bullet/table rows counted in README) | Vetting rule (from CONTRIBUTING/README) | Research coverage | Source |
|---|---|---|---|---|---|---|
| ComposioHQ/awesome-claude-skills | 80,266 / 9,868 | 2026-09-18 | ~184 | "All skills must … Be tested – Verify the skill works across Claude.ai, Claude Code, and/or API" | Few (deep-research, recursive-research, content-research-writer); no K-Dense link found | [GitHub](https://github.com/ComposioHQ/awesome-claude-skills) |
| hesreallyhim/awesome-claude-code | 58,763 / 5,016 | 2026-11-25 | ~284 | Must meet one of two criteria, one being "(ii) Have at least 100 stars"; "You may not recommend more than one resource at a time"; failures "closed automatically" | Has a "Research & Scientific Inquiry" section: WenyuChiou/ai-research-skills, K-Dense scientific-agent-skills, pedrohcgs/claude-code-my-workflow (template for academics: LaTeX/Beamer + R) | [GitHub](https://github.com/hesreallyhim/awesome-claude-code) |
| sickn33/agentic-awesome-skills | 50,299 / 7,295 | 2026-11-24 | "3,000+ reusable AI agent skills" (bundled library, not just links) | Canonical skill template, quality bar and security docs; external imports must record `source_repo` provenance | Mostly non-academic | [GitHub](https://github.com/sickn33/agentic-awesome-skills) |
| VoltAgent/awesome-agent-skills | 37,530 / 4,220 | 2026-11-15 | ~1,280 bold entries ("1000+") | "Skill must have real community usage … Brand new skills … are not accepted"; "We review all submissions and may decline" | Hugging Face paper-pages / paper-publisher; a few research suites mentioned once | [GitHub](https://github.com/VoltAgent/awesome-agent-skills) |
| travisvn/awesome-claude-skills | 15,931 / 2,193 | **2026-04-28 (stale)** | ~31 table/bullet rows | "social proof" requirement; no "SaaS wrappers"; no upsell content | Lists K-Dense (old URL `claude-scientific-skills`) | [GitHub](https://github.com/travisvn/awesome-claude-skills) |
| BehiSecc/awesome-claude-skills | 10,483 / 2,273 | 2026-11-02 | ~264 | No CONTRIBUTING file found | "Scientific & Research Tools", "Writing & Research" sections; describes K-Dense as "125+ scientific skills" (stale count) | [GitHub](https://github.com/BehiSecc/awesome-claude-skills) |
| heilcheng/awesome-agent-skills | 6,436 / 873 | 2026-11-24 | ~458 | "a public GitHub repo with a SKILL.md, at least 20 stars, older than 14 days"; weekly batch triage via PR | Little academic content | [GitHub](https://github.com/heilcheng/awesome-agent-skills) |
| **O0000-code/awesome-academic-skills** | 73 / 14 | 2026-11-24 | ~90 tagged entries + a ~28-row "Skill Suites" comparison table | "most listed skills are self-submitted by their authors"; maintainer review; security disclosure required; each entry notes license and what it runs (`net`, `hooks`) | Entirely academic, organized by research-lifecycle stage | [GitHub](https://github.com/O0000-code/awesome-academic-skills) |
| InternScience/Awesome-Scientific-Skills | 605 / 53 | 2026-08-13 | README not retrievable | n/a | Scientific skills | [GitHub](https://github.com/InternScience/Awesome-Scientific-Skills) |
| brycewang-stanford/lit-review-agent-tools | 60 / 5 | 2026-11-23 | "70+ tools across 11 categories" (self-description) | n/a | Literature-review tools | [GitHub](https://github.com/brycewang-stanford/lit-review-agent-tools) |

- Mentions of research repos across the 8 retrieved list READMEs (grep):
  - K-Dense-AI: 6 of 8 lists (BehiSecc, O0000-code, VoltAgent, hesreallyhim, sickn33, travisvn)
  - huggingface/skills: 3 lists (VoltAgent ×13, heilcheng ×4, sickn33)
  - Orchestra-Research and ARIS: 2 lists each (O0000-code, VoltAgent)
  - Imbad0202, claude-scholar, Master-cai, google-deepmind/science-skills, PaperSpine, claude-scientific-writer: only O0000-code
  — [ComposioHQ](https://github.com/ComposioHQ/awesome-claude-skills), [hesreallyhim](https://github.com/hesreallyhim/awesome-claude-code), [VoltAgent](https://github.com/VoltAgent/awesome-agent-skills), [travisvn](https://github.com/travisvn/awesome-claude-skills), [BehiSecc](https://github.com/BehiSecc/awesome-claude-skills), [sickn33](https://github.com/sickn33/agentic-awesome-skills), [heilcheng](https://github.com/heilcheng/awesome-agent-skills), [O0000-code](https://github.com/O0000-code/awesome-academic-skills)
- K-Dense's repo was renamed: older lists link `K-Dense-AI/claude-scientific-skills`, newer ones `K-Dense-AI/scientific-agent-skills`. — [travisvn](https://github.com/travisvn/awesome-claude-skills); [hesreallyhim](https://github.com/hesreallyhim/awesome-claude-code)
- GitHub search on "awesome claude skills" returns 796 repositories, "awesome agent skills" 1,173 and "awesome claude code" 957. The list layer is itself fragmented. — [GitHub search](https://github.com/search?q=awesome+claude+skills&type=repositories)

**Registries (not directly loadable; second-hand)**
- skills.sh (Vercel): reported at 1 million skills and ~280 million installs within seven months. Ranking uses anonymous telemetry from the `skills` CLI, and Vercel says it hides suspicious or malicious skills. Research-category skills draw ~55% fewer installs than average. — [Vercel: State of agent skills (via search snippet)](https://vercel.com/blog/state-of-agent-skills); [Vercel: self-driving skills.sh leaderboard (via search snippet)](https://vercel.com/blog/building-a-self-driving-skills-sh-leaderboard)
- SkillsMP: indexes skills from public GitHub repos with a reported minimum of 2 GitHub stars. Size is reported as 26,000+ — [Korben](https://korben.info/en/skillsmp-claude-skills-marketplace.html) — and as 280,000+ — [EveryDev](https://www.everydev.ai/tools/skills-marketplace-skillsmp). The two sources conflict by about 10x, and neither figure was verified.
- GitHub CLI `gh skill install` (v2.90.0+, changelog 2026-04-16) installs skills from a repo into the correct agent directory, "records provenance metadata", and supports pinning to a tag or SHA (`--pin`). — [K-Dense README](https://github.com/K-Dense-AI/scientific-agent-skills), citing [GitHub changelog](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/)
- Anthropic does not review third-party marketplaces: "Anthropic doesn't review third-party marketplaces, so read Plugin security and trust before you add one." — [Claude Code docs](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- Security studies (search snippets only; papers not opened):
  - 42,447 skills crawled from skills.rest and skillsmp.com; 26.1% had at least one vulnerability (14 patterns). — [arXiv 2601.10338](https://arxiv.org/abs/2601.10338)
  - 157 behaviorally confirmed malicious skills in a 98,380-skill snapshot. — [arXiv 2602.06547](https://arxiv.org/abs/2602.06547)
  - Scanners can over-flag skills as malicious (up to 46.8% on some marketplaces). — [arXiv 2603.16572](https://arxiv.org/abs/2603.16572)

### Inferences
- Popularity in general lists comes from developers. Academic suites rarely enter them, so being absent from a big awesome-list is not a negative signal for an academic repo. O0000-code's academic index is the best-targeted curation layer, and its flags (license, `net`, `hooks`) are useful for safety review.
- Vetting is light everywhere. The strongest gates are hesreallyhim's ≥100 stars, VoltAgent's "real community usage", heilcheng's ≥20 stars and 14 days, and Composio's "be tested". None of these lists audits code. Combined with the security studies, hooks and MCP servers in research plugins should be reviewed before install.

### Gaps
- No skills.sh or SkillsMP install or ranking numbers for specific research skills could be retrieved (domains blocked).
- Entry counts are heuristic counts of README bullets and rows, not maintainer-stated totals (except "1000+" and "3,000+").

## 3. Research-oriented entries: inventory with popularity and maintenance signals

### Takeaway
Two end-to-end academic suites dominate by stars: **Imbad0202/academic-research-skills** (~58.5k, a writing-and-review pipeline with a non-commercial license) and **K-Dense-AI/scientific-agent-skills** (~58.4k, 177 computational-science skills). For CS/NLP/LLM work, the most targeted well-adopted repos are:
- **wanshuiyin/ARIS** (19.8k, autonomous ML research loops)
- **Orchestra-Research/AI-Research-SKILLs** (14.8k, 98 ML-engineering skills including RAG, fine-tuning and evaluation)
- **huggingface/skills** (11.4k stars, 34.6k Claude Marketplace installs)
- **Master-cai/Research-Paper-Writing-Skills** (8.6k, ML/CV/NLP paper writing)
- **Galaxy-Dawn/claude-scholar** (6.1k, a CS/AI research workspace)

The user's current research plugins have very small adoption: 0 to 13 stars each.

### Cited Findings
All rows: GitHub Search API, checked 2026-11-25. Stars and forks are current; "Last push" is `pushed_at`.

**A. End-to-end academic research and writing suites**
| Repo | Author | Stars | Forks | Open issues | Last push | Created | License | Skills | Purpose | Source |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| Imbad0202/academic-research-skills | Imbad0202 | 58,491 | 4,463 | 60 | 2026-11-25 | 2026-02-26 | README badge: **CC BY-NC 4.0** (API: NOASSERTION) | 5 core skills (Deep Research, 13 agents, 8 modes incl. PRISMA systematic review and socratic mode; Academic Paper, 12 agents, 11 modes; Paper Reviewer, 7 agents; Pipeline, 10 stages; SR-Screener); version v3.24.4 | research → write → review → revise → finalize, human-in-the-loop, citation verification via Semantic Scholar | [GitHub](https://github.com/Imbad0202/academic-research-skills) |
| Imbad0202/academic-research-skills-codex | Imbad0202 | 15,052 | 646 | 2 | 2026-11-06 | 2026-04-25 | NOASSERTION | — | Codex-native sibling of the above | [GitHub](https://github.com/Imbad0202/academic-research-skills-codex) |
| K-Dense-AI/scientific-agent-skills | K-Dense | 58,416 | 5,120 | 102 | 2026-11-23 | 2025-10-19 | MIT | **177** (README, v2.72.0; 181 in v2.71.0 before removing vendored docx/pdf/pptx/xlsx) | multi-domain science: 100+ databases, 70+ Python package skills, literature review, scientific writing, peer review, hypothesis generation, grant writing; arXiv paper 2609.00065 | [GitHub](https://github.com/K-Dense-AI/scientific-agent-skills) |
| K-Dense-AI/claude-scientific-writer | K-Dense | 2,605 | 303 | 11 | 2026-11-11 | 2025-10-27 | MIT | ~27 (O0000-code list); 80 SKILL.md in code index | papers (IMRaD; Nature, NeurIPS), reviews, posters, grants; Zotero DOCX extension | [GitHub](https://github.com/K-Dense-AI/claude-scientific-writer) |
| Galaxy-Dawn/claude-scholar | Galaxy-Dawn | 6,102 | 476 | 5 | 2026-11-23 | 2026-01-27 | MIT | 47 (O0000-code list); 45 SKILL.md | "especially for computer science and AI researchers": ideation, Zotero MCP, citation verification, review response, evidence-gated claims | [GitHub](https://github.com/Galaxy-Dawn/claude-scholar) |
| WUBING2023/PaperSpine | WUBING2023 | 6,421 | 259 | 0 | 2026-11-24 | 2026-05-17 | MIT | 10 SKILL.md; v6.0.0-beta.2 | AI-for-science skill: literature, analyses, figures | [GitHub](https://github.com/WUBING2023/PaperSpine) |
| zLanqing/codex-claude-academic-skills | zLanqing | 6,271 | 324 | 4 | **2026-05-14 (stale)** | 2026-05-14 | MIT | 3 | paper reading reports, writing, scientific computing (Chinese) | [GitHub](https://github.com/zLanqing/codex-claude-academic-skills) |
| Yuan1z0825/nature-skills | Yuan1z0825 | 54,959 | 2,846 | 2 | 2026-11-25 | 2026-04-24 | Apache-2.0 | 9 (O0000-code list); 24 SKILL.md | Nature-style academic prose and figures (Chinese description) | [GitHub](https://github.com/Yuan1z0825/nature-skills) |
| HughYau/AcademicForge | HughYau | 2,669 | 156 | 2 | 2026-11-01 | 2026-02-03 | NOASSERTION | 7 (bundles others' skills) | installer that bundles academic skills | [GitHub](https://github.com/HughYau/AcademicForge) |
| pedrohcgs/claude-code-my-workflow | Pedro H. C. Sant'Anna | 1,735 | 3,165 | 1 | 2026-11-07 | 2026-02-06 | MIT | — | forkable template for academics: papers, R/Stata/Python, slides | [GitHub](https://github.com/pedrohcgs/claude-code-my-workflow) |
| LeonChaoX/qinyan-academic-skills | LeonChaoX | 1,066 | 96 | 1 | 2026-07-20 | 2026-02-27 | MIT | 182 (self-description) | multilingual end-to-end academic skills | [GitHub](https://github.com/LeonChaoX/qinyan-academic-skills) |
| WenyuChiou/ai-research-skills | Wenyu Chiou | 694 | 48 | 1 | 2026-11-25 | 2026-04-25 | MIT | 15 skills across 8 workflow stages (hesreallyhim list) | literature review → gap analysis → design → manuscript | [GitHub](https://github.com/WenyuChiou/ai-research-skills) |
| ZimoLiao/scholaraio | ZimoLiao | 589 | 77 | 4 | 2026-11-16 | 2026-03-09 | MIT | 47 (O0000-code list) | all-in-one: search, reference management, PDF parsing, writing | [GitHub](https://github.com/ZimoLiao/scholaraio) |
| fcakyon/labrat | fcakyon | 489 | 42 | 1 | 2026-11-18 | 2026-03-11 | MIT | — | PhD skills: paper reproduction, experiment design, paper review, result comparison | [GitHub](https://github.com/fcakyon/labrat) |
| KalarisLabs/research-agent-skills | KalarisLabs | 190 | 19 | 57 | 2026-11-19 | 2026-07-07 | NOASSERTION | 280+ (self-description) | research co-scientist: reviews, hypotheses, experiments | [GitHub](https://github.com/KalarisLabs/research-agent-skills) |
| flonat/flonat-research | flonat | 154 | 29 | 1 | 2026-11-15 | 2026-02-20 | MIT | 50 skills plus agents and hooks (O0000-code list) | PhD infrastructure: bib validation, LaTeX checks | [GitHub](https://github.com/flonat/flonat-research) |
| voidful/academic-skills | voidful | 151 | 15 | 0 | **2026-04-04 (stale)** | 2026-03-17 | MIT | 8 | compact CS/ML grad-school pipeline | [GitHub](https://github.com/voidful/academic-skills) |
| poemswe/co-researcher | poemswe | 139 | 18 | 14 | 2026-11-02 | 2025-12-29 | MIT | — | literature reviews, systematic reviews, peer review, citation checking | [GitHub](https://github.com/poemswe/co-researcher) |
| yy/scholar-kit | yy | 40 | 4 | 1 | 2026-11-24 | 2026-03-23 | MIT | 12 (O0000-code list) | OpenAlex/arXiv search, DOI→BibTeX, citation verification, LaTeX checks, mock review | [GitHub](https://github.com/yy/scholar-kit) |
| mronkko/claude-academic-research | mronkko | 33 | 16 | 1 | 2026-11-18 | 2026-04-19 | MIT | — | professor-built: MCP-grounded citations, PRISMA, Zotero | [GitHub](https://github.com/mronkko/claude-academic-research) |
| rpatrik96/research-agora | rpatrik96 | 20 | 5 | 17 | 2026-11-25 | 2026-01-29 | MIT | — | ML researchers: writing, citation verification, experiment tracking | [GitHub](https://github.com/rpatrik96/research-agora) |

**B. ML / AI research (closest to an NLP/LLM/RAG thesis)**
| Repo | Stars | Forks | Open issues | Last push | Created | License | Skills | Purpose | Source |
|---|---:|---:|---:|---|---|---|---|---|---|
| wanshuiyin/Auto-claude-code-research-in-sleep (ARIS) | 19,835 | 1,590 | 76 | 2026-11-24 | 2026-03-10 | MIT | 79 bundled skills in ARIS-Code v0.4.22 (README); latest CLI release v0.4.28 (2026-09-28); 198 SKILL.md in code index (includes mirrors) | autonomous ML research: idea discovery, experiments, paper writing, cross-model (e.g. Codex/GPT) review loops, rebuttal mode with character limits | [GitHub](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) |
| Orchestra-Research/AI-Research-SKILLs | 14,813 | 1,022 | 28 | 2026-10-11 | 2025-11-03 | MIT | **98** in 23 categories: Autoresearch 1, Ideation 2, ML Paper Writing 2, RAG 5 (Chroma, FAISS, Pinecone, Qdrant, Sentence Transformers), Fine-Tuning 4, Post-Training 8, Evaluation 3 (lm-eval-harness, etc.), Prompt Eng 4 (DSPy, Instructor, Guidance, Outlines), Agents 4, Mech Interp 4, Inference 4, … | full ML research-engineering lifecycle; npm installer `@orchestra-research/ai-research-skills`; plugin marketplace | [GitHub](https://github.com/Orchestra-Research/AI-Research-SKILLs) |
| huggingface/skills | 11,398 | 802 | 87 | 2026-11-23 | 2025-11-24 | Apache-2.0 | 26 SKILL.md, including huggingface-papers, huggingface-paper-publisher, huggingface-datasets, huggingface-llm-trainer, huggingface-community-evals, trl-training, train-sentence-transformers, huggingface-trackio | Hugging Face Hub for models, datasets, training, evals and papers; **34,575 installs** in Claude Marketplace | [GitHub](https://github.com/huggingface/skills); [Claude Marketplace](https://claude.com/marketplace/plugins) |
| Master-cai/Research-Paper-Writing-Skills | 8,567 | 395 | 0 | 2026-06-23 (5 months; near-stale) | 2026-03-05 | MIT | 1 | ML/CV/NLP paper writing adapted from Prof. Peng Sida's open notes | [GitHub](https://github.com/Master-cai/Research-Paper-Writing-Skills) |
| Ar9av/PaperOrchestra | 793 | 116 | 2 | 2026-11-25 | 2026-04-09 | NOASSERTION | — | AI paper writer based on Google's PaperOrchestra paper | [GitHub](https://github.com/Ar9av/PaperOrchestra) |
| gulucaptain/Best-Paper-Writing-Skill | 869 | 56 | 5 | 2026-10-29 | 2026-10-28 | NOASSERTION | — | CVPR/ICCV-style drafting of abstract, intro, methods, experiments | [GitHub](https://github.com/gulucaptain/Best-Paper-Writing-Skill) |
| appautomaton/latex-arxiv-SKILL | 499 | 42 | 1 | 2026-09-13 | 2025-03-18 | MIT | — | harness for arXiv-ready ML/AI review papers | [GitHub](https://github.com/appautomaton/latex-arxiv-SKILL) |
| UditAkhourii/neuroarxiv | 439 | 47 | 2 | 2026-09-17 | 2026-08-05 | MIT | — | checks arXiv prior art before designing an architecture | [GitHub](https://github.com/UditAkhourii/neuroarxiv) |
| jin-s13/ai-research-writing-skill | 70 | 11 | 0 | 2026-10-18 | 2026-05-26 | MIT | — | ML/AI/CV/NLP research writing | [GitHub](https://github.com/jin-s13/ai-research-writing-skill) |
| sunnnybala/Rstack | 71 | 10 | 0 | 2026-10-26 | 2026-03-31 | MIT | — | idea → submittable paper in one session | [GitHub](https://github.com/sunnnybala/Rstack) |

**C. Literature discovery, review and reading**
| Repo | Stars | Forks | Last push | License | Purpose | Source |
|---|---:|---:|---|---|---|---|
| 54yyyu/zotero-mcp (MCP server, not a skill) | 6,055 | 473 | 2026-11-24 | MIT | connects a Zotero library to Claude | [GitHub](https://github.com/54yyyu/zotero-mcp) |
| Weizhena/Deep-Research-skills | 2,603 | 211 | 2026-08-23 | MIT | structured deep research with human-in-the-loop | [GitHub](https://github.com/Weizhena/Deep-Research-skills) |
| 917Dhj/DeepPaperNote | 1,438 | 94 | 2026-11-19 | MIT | one paper → linked Obsidian note | [GitHub](https://github.com/917Dhj/DeepPaperNote) |
| 199-biotechnologies/claude-deep-research-skill | 1,230 | 133 | **2026-04-11 (stale)** | none | 8-phase deep research with source credibility scoring | [GitHub](https://github.com/199-biotechnologies/claude-deep-research-skill) |
| lingzhi227/agent-research-skills | 477 | 49 | **2026-02-27 (stale)** | none | systematic academic literature review | [GitHub](https://github.com/lingzhi227/agent-research-skills) |
| O0000-code/paper-search-pro | 239 | 16 | 2026-11-03 | Apache-2.0 | literature discovery, five sources | [GitHub](https://github.com/O0000-code/paper-search-pro) |
| htlin222/meta-pipe | 163 | 66 | 2026-11-21 | NOASSERTION | meta-analysis automation | [GitHub](https://github.com/htlin222/meta-pipe) |
| keemanxp/slr-prisma | 126 | 19 | **2026-03-28 (stale)** | NOASSERTION | PRISMA 2020 systematic literature review | [GitHub](https://github.com/keemanxp/slr-prisma) |
| ykdojo/paper-search (in community marketplace) | 69 | 4 | **2026-03-16 (stale)** | MIT | OpenAlex search | [GitHub](https://github.com/ykdojo/paper-search) |
| ultimatile/arxiv-skills | 49 | 3 | 2026-10-15 | MIT | arXiv paper conversion and search | [GitHub](https://github.com/ultimatile/arxiv-skills) |

**D. Writing support, slides and formatting**
| Repo | Stars | Forks | Last push | License | Purpose | Source |
|---|---:|---:|---|---|---|---|
| AIScientists-Dev/academic-humanizer | 6,186 | 453 | 2026-07-03 | NOASSERTION | removes AI-writing tells from papers and grants | [GitHub](https://github.com/AIScientists-Dev/academic-humanizer) |
| delibae/claude-prism | 1,859 | 181 | 2026-11-21 | MIT | offline LaTeX + Python scientific writing workspace with "100+ scientific skills" | [GitHub](https://github.com/delibae/claude-prism) |
| Gabberflast/academic-pptx-skill | 1,696 | 168 | 2026-07-14 | MIT | academic presentations incl. thesis defenses | [GitHub](https://github.com/Gabberflast/academic-pptx-skill) |
| lishix520/academic-paper-skills | 1,506 | 157 | **2026-01-04 (stale)** | MIT | paper planning (strategist) + composition | [GitHub](https://github.com/lishix520/academic-paper-skills) |
| ndpvt-web/latex-document-skill | 846 | 62 | 2026-11-24 | none | LaTeX: 27 templates, 27 scripts | [GitHub](https://github.com/ndpvt-web/latex-document-skill) |
| claesbackman/AI-research-feedback | 588 | 110 | 2026-11-23 | MIT | academic research review skills | [GitHub](https://github.com/claesbackman/AI-research-feedback) |
| bahayonghang/academic-writing-skills | 565 | 45 | 2026-11-23 | NOASSERTION | format validation, polishing, de-AI, reference checks | [GitHub](https://github.com/bahayonghang/academic-writing-skills) |

**E. Official / institutional science packs**
| Repo | Stars | Forks | Last push | License | Skills | Purpose | Source |
|---|---:|---:|---|---|---|---|---|
| google-deepmind/science-skills | 3,533 | 406 | 2026-11-10 | Apache-2.0 | 40 SKILL.md (37 per O0000-code list) | genomics, structural biology, literature search; best used in Google Antigravity | [GitHub](https://github.com/google-deepmind/science-skills) |
| posit-dev/skills | 574 | 62 | 2026-11-12 | MIT | — | R / Quarto / tidyverse | [GitHub](https://github.com/posit-dev/skills) |
| jaechang-hits/SciAgent-Skills | 395 | 48 | 2026-11-25 | NOASSERTION | 197 (community-marketplace description) | life sciences | [GitHub](https://github.com/jaechang-hits/SciAgent-Skills) |

**F. The user's currently enabled research plugins (for comparison)**
| Repo | Stars | Forks | Last push | Created | License | Notes | Source |
|---|---:|---:|---|---|---|---|---|
| leiverkus/research-superpowers | 13 | 1 | 2026-11-22 | 2026-05-26 | MIT | theology, biblical archaeology, ancient history, digital humanities | [GitHub](https://github.com/leiverkus/research-superpowers) |
| najikay/claude-research-skills (research-desk) | 1 | 0 | 2026-10-13 | 2026-10-02 | Apache-2.0 | citation check, lit notes, decision matrix, LLM council | [GitHub](https://github.com/najikay/claude-research-skills) |
| ChaseHendrick/Research-Integrity | 0 | 0 | 2026-10-06 | 2026-10-04 | Apache-2.0 | keeps claims within evidence ("Built from 80 documented failures") | [GitHub](https://github.com/ChaseHendrick/Research-Integrity) |
| ironyjk/learning-framework | 3 | 2 | 2026-04-20 (stale) | 2026-04-16 | MIT | in Anthropic community marketplace | [GitHub](https://github.com/ironyjk/learning-framework) |
| obra/superpowers (general base framework) | 326,101 | 28,938 | 2026-11-24 | 2025-10-09 | MIT | 1,009,371 Claude Marketplace installs | [GitHub](https://github.com/obra/superpowers); [Claude Marketplace](https://claude.com/marketplace/plugins) |

- Curated-list view of the suites, from O0000-code/awesome-academic-skills' "Skill Suites" table:
  - academic-research-skills: "built to fight AI fabrication that deliberately refuses to ghost-write; non-commercial license"
  - Orchestra: "A 98-skill curriculum for the engineering half of ML research … not wet-lab"
  - claude-scholar: "A CS/AI research workspace with an evidence-gated Claim Promotion Gate; uniquely ships its own PreToolUse security-guard hook"
  - K-Dense: "deep for life-science labs, near-useless for humanities"
  - claude-scientific-writer: "broad, but jack-of-all-trades"
  — [awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)
- ARS install paths, per its README:
  - Claude Code: `/plugin marketplace add Imbad0202/academic-research-skills` then `/plugin install academic-research-skills` (v3.7.0+)
  - claude.ai / Claude Desktop (paid plans): "Customize → Plugins → Add → Add marketplace → Add from a repository"
  - Claude Science: "Skills → Import from GitHub"
  — [ARS README](https://github.com/Imbad0202/academic-research-skills)

### Inferences
- **Ranking by adoption** (stars, then forks, list mentions and installs) for CS/NLP thesis relevance:
  1. Imbad0202/ARS: general academic, ~58.5k stars
  2. K-Dense scientific-agent-skills: ~58.4k stars and the widest list coverage (6 of 8 lists), but life-science-leaning
  3. ARIS: ML-specific, ~19.8k stars
  4. Orchestra AI-Research-SKILLs: LLM/RAG engineering, ~14.8k stars
  5. huggingface/skills: ~11.4k stars and the only one with official install data (~34.6k)
  6. Master-cai: NLP paper writing, ~8.6k stars
  7. claude-scholar: CS/AI, ~6.1k stars
- Overlap with the user's stack:
  - ARS overlaps research-desk (citation-check, related-work, paper-critique) and research-integrity (claim verification). Its distinct additions are PRISMA/socratic deep research, multi-agent paper drafting, revision coaching and AI-disclosure statements.
  - Orchestra, ARIS and Hugging Face add ML-experiment capability (RAG stacks, fine-tuning, lm-eval-harness, DSPy). The user's current plugins have none of that.
- ARS is licensed CC BY-NC 4.0 (non-commercial). That is fine for a thesis but restricts reuse in commercial work.
- Possible star inflation: Yuan1z0825/nature-skills has 54,959 stars but only 2 open issues and about 9 to 24 skills, and it was created in 2026-04. ARS reached about 58k stars in 9 months. Stars-to-issues ratios this skewed can mean promotion-driven or inauthentic stars. This was not verified, so stars should be read together with issues, forks, commit cadence and independent list curation.
- The user's research plugins are niche (0 to 13 stars). research-superpowers targets theology and archaeology, so for an NLP thesis it covers process (brainstorm → plan → wiki → draft) but not domain tooling.

### Gaps
- Install or download counts for community suites outside the Claude Marketplace (skills.sh and npm installer statistics) were not retrievable.
- Latest release tags come from README badges (ARS v3.24.4, K-Dense v2.72.0, PaperSpine v6.0.0-beta.2, ARIS-Code v0.4.28). The releases API was blocked, so release dates were not confirmed, except ARIS's dated changelog in its README.
- Skill counts for ARS (the code index shows 5 SKILL.md but there are many agents and modes) and for several suites are approximate.
- mathpluscode/bibtidy (in the community marketplace) was not returned by GitHub search; it may be renamed or private.
- No independent quality evaluations (benchmarks or user studies) of these suites were found. Only self-reported showcases and curated-list commentary exist.

## 4. Strongest adoption signals among research-oriented repos

### Takeaway
On combined signals, the leaders are ARS and K-Dense (both about 58k stars and 4.4k to 5.1k forks; K-Dense also appears in 6 of 8 curated lists), followed by ARIS (19.8k stars, 1.6k forks, 76 open issues, frequent dated releases) and Orchestra (14.8k stars, 1k forks). Hugging Face skills is the only research-relevant entry with verified official install counts (34,575). No academic writing or literature suite appears in Anthropic's marketplaces, so none has an official install count.

### Cited Findings
- GitHub search "research skills claude" returns 4,394 repos; the top research-specific results are ARS (58,489), ARIS (19,835) and Orchestra (14,812). — [GitHub search](https://github.com/search?q=research+skills+claude&type=repositories)
- GitHub search "scientific skills" returns 1,526 repos; K-Dense leads (58,414), followed by PaperSpine (6,421) and google-deepmind/science-skills (3,533). — [GitHub search](https://github.com/search?q=scientific+skills&type=repositories)
- K-Dense describes itself as "used by 250,000+ scientists worldwide" (self-reported, unverified). — [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills)
- K-Dense has a companion arXiv paper, "Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents" (arXiv:2609.00065). — [K-Dense README](https://github.com/K-Dense-AI/scientific-agent-skills)
- Fork-heavy outlier: pedrohcgs/claude-code-my-workflow has 1,735 stars but 3,165 forks, which fits a "ready-to-fork template" design. — [GitHub](https://github.com/pedrohcgs/claude-code-my-workflow)
- ARIS changelog shows sustained releases (v0.4.14 on 2026-05-25 through v0.4.28 on 2026-09-28) and a 2026-11-24 push. — [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)
- Orchestra's last push was 2026-10-11, about 6 weeks before the check date and older than the other leaders. — [GitHub](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- Claude Marketplace installs for research-relevant listings: huggingface-skills 34,575; Exa 5,255; math-olympiad 3,392; You.com 1,593; Tavily 403; Coursera 292; DeepEval 105; bio-research 0. — [Claude Marketplace](https://claude.com/marketplace/plugins)
- Vercel reports research-category skills draw ~55% fewer installs than the average skill on skills.sh (search snippet). — [Vercel: State of agent skills](https://vercel.com/blog/state-of-agent-skills)
- Web roundups name ARS the most-cited academic option and describe K-Dense as a de facto standard for quantitative research. These are SEO-style, vendor-adjacent posts. — [claudecodehq.com](https://claudecodehq.com/blog/claude-skills-academic-research); [weihaoqu wiki on ARS](https://weihaoqu.github.io/learnAIDoc/wiki/academic-research-skills-imbad0202/); [aiskill.market roundup](https://aiskill.market/blog/best-ai-skills-for-scientific-research-2026)

### Inferences
- For the user's thesis (NLP, LLM, RAG), the highest-signal additions not already covered are:
  - (a) Orchestra AI-Research-SKILLs (RAG, evaluation and prompt-engineering skills), or Hugging Face skills (official, installable from `claude-plugins-official`), for experiments
  - (b) ARS, for structured lit review, PRISMA and paper drafting and review. It partly overlaps research-desk and research-integrity.
  - (c) ARIS or claude-scholar, for CS/AI-specific end-to-end loops. ARIS's cross-model review assumes a second provider such as Codex or GPT.
- Install-count evidence exists only for official and partner listings. Rankings of community suites rest on GitHub stars and forks, which can be gamed (see Section 3).

### Gaps
- No reliable Reddit or forum adoption data was found. The web search returned no Reddit threads.
- Star history over time (growth curves) was not retrievable, so organic growth could not be separated from bursts.

## 5. Cross-tool standard and portability (Agent Skills / SKILL.md)

### Takeaway
Skills follow the open **Agent Skills** standard: a folder with a `SKILL.md` that holds `name` and `description` frontmatter plus instructions, loaded through progressive disclosure. Anthropic published it in December 2025 and donated it to the Agentic AI Foundation (Linux Foundation) on 2026-10-22. More than 70 platforms support it, so most research skills are portable across Claude Code, claude.ai, Codex, Cursor, Copilot, Gemini CLI and others. The plugin layer (hooks, MCP servers, subagents, marketplaces) is Claude-specific packaging.

### Cited Findings
- "A skill is a folder containing a SKILL.md file … metadata (`name` and `description`, at minimum) and instructions". Loading happens in three stages: Discovery → Activation → Execution. "originally developed by Anthropic, released as an open standard". Code is Apache-2.0, docs CC-BY-4.0. — [agentskills/agentskills](https://github.com/agentskills/agentskills)
- The agentskills/agentskills repo has 27,616 stars and 2,074 forks; last push 2026-11-04. — [GitHub](https://github.com/agentskills/agentskills)
- "Today, we're donating Agent Skills … to the Agentic AI Foundation (AAIF). More than 70 agent platforms, including ChatGPT, Cursor, GitHub Copilot, and VS Code, have integrated Agent Skills since we published the standard in December 2025." (published Oct 22, 2026). — [Anthropic news](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- The standard was published 2025-12-18 with spec and SDK at agentskills.io (search snippet). — [The Decoder](https://the-decoder.com/anthropic-publishes-agent-skills-as-an-open-standard-for-ai-platforms/)
- "Claude Code skills follow the Agent Skills open standard … Claude Code extends the standard with additional features like invocation control, subagent execution, and dynamic …". Outside Claude Code "you can use only the fields in the Agent Skills spec". Restricting frontmatter to the spec's six fields "avoids the unexpected-key error". — [Claude Code docs: skills](https://code.claude.com/docs/en/skills.md)
- Research repos install across hosts:
  - K-Dense: npx installer for Claude Code, Claude Cowork, Codex, Gemini CLI, Google Antigravity and Cursor; also `gh skill install … --agent claude-code|codex|gemini|cursor` — [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills)
  - Orchestra: npx installer auto-detects Claude Code, Hermes Agent, OpenCode, Qoder, Cursor and Gemini CLI — [Orchestra](https://github.com/Orchestra-Research/AI-Research-SKILLs)
  - ARS: separate Codex repo, Pi wrapper, Claude Science import — [ARS](https://github.com/Imbad0202/academic-research-skills)
  - claude-scholar: Claude Code, Codex CLI, Kimi and others — [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)
  - google-deepmind/science-skills: "best used in Google Antigravity" — [GDM](https://github.com/google-deepmind/science-skills)

### Inferences
- Because the format is shared, skills from Codex-first or Antigravity-first repos (e.g. GDM science-skills, Imbad0202's Codex sibling) can usually be loaded in Claude. Hooks, MCP configurations and Claude-specific frontmatter (invocation control, subagent execution) may not carry over, and the reverse also holds.
- For the user's cloud setup (Claude Code web plus claude.ai), pure-skill repos are the most portable. Plugin-only features such as ARS hooks, claude-scholar's PreToolUse guard, or ARIS's MCP reviewer bridge depend on the host and need review before use.

### Gaps
- agentskills.io (spec page and client showcase) could not be loaded, so the exact six spec fields and the full adopter list were not verified from the primary page. They are known here only through the Claude Code docs and Anthropic's announcement.
- Gemini CLI support for the standard was not confirmed by the search sources, though repos such as K-Dense and Orchestra claim it.
