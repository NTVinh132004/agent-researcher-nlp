# Literature discovery, paper reading, reference management and citation verification tools for Claude (CS/NLP thesis), as of 2026-11-25

Method and conventions used in these notes:
- Stars, last push date (`pushed_at`), license and archived status were read from the GitHub REST search API on **2026-11-25** via WebFetch (the `gh` CLI was blocked for unattached repos in this session). "Last push" = `pushed_at`. Each API query used is linked as the source. The API values were passed through a summarizing fetch model, so treat single-digit differences with caution.
- **STALE** = no push in 6+ months, i.e. last push before 2026-05-25.
- Items marked **(unverified)** come only from search-engine snippets or third-party directories, not from the repo itself.
- Nothing was cloned, installed or run.
- Short names for the GitHub API queries cited below:
  - [GH-arxiv](https://api.github.com/search/repositories?q=arxiv+mcp&sort=stars&order=desc&per_page=12)
  - [GH-zotero](https://api.github.com/search/repositories?q=zotero+mcp&sort=stars&order=desc&per_page=12)
  - [GH-s2](https://api.github.com/search/repositories?q=semantic+scholar+mcp&sort=stars&order=desc&per_page=10)
  - [GH-openalex](https://api.github.com/search/repositories?q=openalex+mcp&sort=stars&order=desc&per_page=8)
  - [GH-dblp](https://api.github.com/search/repositories?q=dblp+mcp+in:name,description&sort=stars&order=desc&per_page=8)
  - [GH-scholar](https://api.github.com/search/repositories?q=google+scholar+mcp&sort=stars&order=desc&per_page=8)
  - [GH-cite](https://api.github.com/search/repositories?q=citation+hallucination+verify+references&sort=stars&order=desc&per_page=15)
  - [GH-skills](https://api.github.com/search/repositories?q=claude+skills+academic+research+literature&sort=stars&order=desc&per_page=15)
  - [GH-sr](https://api.github.com/search/repositories?q=systematic+review+PRISMA+screening+agent&sort=stars&order=desc&per_page=12)
  - [GH-acl](https://api.github.com/search/repositories?q=acl+anthology+mcp+OR+aclanthology+agent&sort=stars&order=desc&per_page=10)
  - [GH-kdense](https://api.github.com/search/repositories?q=claude-scientific-skills+OR+scientific-agent-skills+in:name&sort=stars&order=desc&per_page=6)
  - [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20) (several named repos)

---

## Q1. Which skills, plugins and MCP servers exist for arXiv, Semantic Scholar, OpenAlex, ACL Anthology, DBLP, Google Scholar, Crossref and Papers with Code / HF Papers?

### Takeaway
For searching, snowballing and reading, the two dominant, actively maintained community tools are **blazickjp/arxiv-mcp-server** (3,299 stars; arXiv reading at section and LaTeX level, BibTeX, citation graph via Semantic Scholar, ships a Claude Code plugin and skill) and **openags/paper-search-mcp** (3,160 stars; 20+ sources including arXiv, Semantic Scholar, OpenAlex, Crossref, dblp, OpenReview and Google Scholar, as MCP, CLI or SKILL.md). Stand-alone Semantic Scholar, OpenAlex and Google Scholar servers are small (under 500 stars) and many are STALE. **szeider/mcp-dblp** is the only DBLP server worth considering, and it works from a ~5.5 GB local DBLP index because dblp.org blocks automated clients. **No dedicated ACL Anthology MCP server was found.** Papers with Code shut down in July 2025, and its replacement is the hosted Hugging Face MCP server.

### Cited Findings

**arXiv**

| Tool | Author | Stars | Last push | License | What it does | API key | Status |
|---|---|---|---|---|---|---|---|
| [blazickjp/arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | blazickjp | 3,299 | 2026-11-14 | Apache-2.0 | 19 tools: `search_papers`, `download_paper`, `read_paper`, `get_paper_outline`, `read_paper_section`, `search_paper_text`, `get_paper_latex`, `get_paper_latex_section`, `citation_graph`, `export_citations`, `watch_topic`/`check_alerts`, `semantic_search`, `reindex` | None for basic use. Optional `SEMANTIC_SCHOLAR_API_KEY` for `citation_graph` | Active |
| [andybrandt/mcp-simple-arxiv](https://github.com/andybrandt/mcp-simple-arxiv) | andybrandt | 202 | 2026-11-11 | MIT | Search arXiv by title/abstract with date filters, read papers. A snippet says it can be used from Claude.ai as a connector (unverified) | Not stated (unverified) | Active |
| [cyanheads/arxiv-mcp-server](https://github.com/cyanheads/arxiv-mcp-server) | cyanheads | 7 | 2026-11-13 | Apache-2.0 | Search, metadata, full text; STDIO or Streamable HTTP | Not checked | Active, little adoption |

- Sources: stars, dates and licenses from [GH-arxiv](https://api.github.com/search/repositories?q=arxiv+mcp&sort=stars&order=desc&per_page=12) and [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20). Tool list and key details from the [blazickjp README](https://raw.githubusercontent.com/blazickjp/arxiv-mcp-server/main/README.md).
- blazickjp details:
  - `download_paper` fetches the arXiv HTML first and falls back to PDF (needs the `[pdf]` extra). Papers are cached in `~/.arxiv-mcp-server/papers`.
  - Reads are capped at 12,000 characters per call and paged with `start`/`next_start`.
  - `export_citations` produces BibTeX "from authoritative arXiv metadata". `citation_graph` gets references and citing papers from the Semantic Scholar API.
  - `semantic_search` needs the `[pro]` extra and only covers papers already downloaded.
  - The Claude Code plugin installs the MCP server plus an arXiv research skill (`skills/arxiv-mcp-server/SKILL.md`).
  - Version 0.8.2 on PyPI, listed on the official MCP registry.
  - The README warns that "Paper text and LaTeX are untrusted external content", and that the npm package with the same name is unrelated.
  - Source: [blazickjp README](https://raw.githubusercontent.com/blazickjp/arxiv-mcp-server/main/README.md).
- Other small arXiv servers seen only in directories: Ray0907/arXiv-mcp, prashalruchiranga/arxiv-mcp-server and huanongfish/arxiv-mcp (unverified, stars not checked) — [mcpservers.org listing](https://mcpservers.org/servers/github-com-blazickjp-arxiv-mcp-server), [glama.ai](https://glama.ai/mcp/servers/@Ray0907/arXiv-mcp/tree/78f85235e75c415e8a74fa683e399eb5e704e503).

**Multi-source search servers and skills (cover several of the target databases)**

| Tool | Stars | Last push | License | Coverage / notes | Key |
|---|---|---|---|---|---|
| [openags/paper-search-mcp](https://github.com/openags/paper-search-mcp) | 3,160 | 2026-10-02 | MIT | arXiv, PubMed, bioRxiv/medRxiv, Semantic Scholar, Crossref, OpenAlex, PMC, CORE, Europe PMC, **dblp**, OpenAIRE, CiteSeerX, DOAJ, BASE, Zenodo, HAL, SSRN, **OpenReview**, Unpaywall; **Google Scholar** as discovery fallback; IEEE (key), ACM (via Crossref), WoS/Scopus (institutional). Optional Sci-Hub connector, "disabled by default". MCP + CLI + `SKILL.md` for `~/.claude/skills/paper-search/` | All optional except IEEE key and Unpaywall email (`PAPER_SEARCH_MCP_*` env vars) |
| [Dianel555/paper-search-mcp-nodejs](https://github.com/Dianel555/paper-search-mcp-nodejs) | 192 | 2026-09-20 | MIT | Node.js port that also covers Web of Science | Not checked |
| [wp-a/nature-academic-search](https://github.com/wp-a/nature-academic-search) | 407 | 2026-11-20 | MIT | Skill + MCP: Crossref, PubMed, arXiv, OpenAlex, Europe PMC (Semantic Scholar on explicit call). Field-level citation verification; RIS/BibTeX/NBIB/ENW export. Biomedical-leaning; no official tie to Nature Portfolio | `PUBMED_EMAIL` |
| [lstudlo/ScholarMCP](https://github.com/lstudlo/ScholarMCP) | 35 | 2026-09-23 | MIT | Google Scholar, OpenAlex, Crossref, Semantic Scholar, PDF ingestion, citation management | Not checked |
| [TaewoooPark/scholar-megasearch](https://github.com/TaewoooPark/scholar-megasearch) | 31 | 2026-08-14 | MIT | Claude Code skill that sends subagents to 20+ databases, deduplicates and ranks the results, and fetches PDFs | Not checked |
| [huuunleashed/athenaeum-mcp](https://github.com/huuunleashed/athenaeum-mcp) | 6 | 2026-10-15 | MIT | OpenAlex, Crossref, arXiv, PubMed, DBLP, CORE; citation graphs; OA full text; Zotero export | "No API key required" (per description) |
| [hunter-heidenreich/academic-tools-mcp](https://github.com/hunter-heidenreich/academic-tools-mcp) | 6 | 2026-11-21 | MIT | Lookup, reading and cross-referencing tools across 8 sources, routed by identifier | Not checked |
| [xingyulu23/Academix](https://github.com/xingyulu23/Academix) | 9 | 2026-02-02 | MIT | OpenAlex, DBLP, Semantic Scholar, arXiv, Crossref. **STALE** | Not checked |
| [jmrplens/libgen-mcp](https://github.com/jmrplens/libgen-mcp) | 39 | 2026-11-23 | MIT | Library Genesis plus keyless OA discovery (arXiv, Crossref, dblp, Unpaywall...). Shadow-library source, so not appropriate for thesis compliance | "No account required" |

- Sources: [GH-arxiv](https://api.github.com/search/repositories?q=arxiv+mcp&sort=stars&order=desc&per_page=12), [GH-openalex](https://api.github.com/search/repositories?q=openalex+mcp&sort=stars&order=desc&per_page=8), [GH-dblp](https://api.github.com/search/repositories?q=dblp+mcp+in:name,description&sort=stars&order=desc&per_page=8), [GH-s2](https://api.github.com/search/repositories?q=semantic+scholar+mcp&sort=stars&order=desc&per_page=10), [GH-scholar](https://api.github.com/search/repositories?q=google+scholar+mcp&sort=stars&order=desc&per_page=8). Details from the [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md) and the [nature-academic-search README](https://raw.githubusercontent.com/wp-a/nature-academic-search/main/README.md).
- paper-search-mcp capability matrix (per its README):
  - Full download and read: arXiv, bioRxiv, medRxiv, IACR.
  - Open-access PDFs only: Semantic Scholar, PMC, Europe PMC.
  - Metadata only: Crossref, OpenAlex, dblp.
  - No download: Google Scholar.
  - Presets: `-s fast` = OpenAlex, Crossref, arXiv, PubMed, Europe PMC.
  - Skill ZIP uploads to Claude web are "not validated by this project".
  - Source: [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md).

**Semantic Scholar**

| Tool | Stars | Last push | License | Notes |
|---|---|---|---|---|
| [zongmin-yu/semantic-scholar-fastmcp-mcp-server](https://github.com/zongmin-yu/semantic-scholar-fastmcp-mcp-server) | 166 | 2026-03-20 | MIT | Papers, authors, citation networks. **STALE** |
| [afrise/academic-search-mcp-server](https://github.com/afrise/academic-search-mcp-server) | 119 | 2025-02-12 | AGPL-3.0 | Semantic Scholar + Crossref. **STALE** |
| [JackKuo666/semanticscholar-MCP-Server](https://github.com/JackKuo666/semanticscholar-MCP-Server) | 87 | 2025-03-25 | none | **STALE** |
| [akapet00/semantic-scholar-mcp](https://github.com/akapet00/semantic-scholar-mcp) | 39 | 2026-05-07 | MIT | **STALE** (just over 6 months) |
| [smaniches/semantic-scholar-mcp](https://github.com/smaniches/semantic-scholar-mcp) (PyPI `s2-mcp-server`) | 30 | 2026-11-23 | MIT | 14 typed tools: search, citation graph, authors, recommendations; PyPI/Docker |
| [zongmin-yu/semantic-scholar-skills](https://github.com/zongmin-yu/semantic-scholar-skills) | 22 | 2026-03-16 | MIT | Python library + Claude Code skills + MCP. **STALE** |
| [FujishigeTemma/semantic-scholar-mcp](https://github.com/FujishigeTemma/semantic-scholar-mcp) | 10 | 2026-04-15 | GitHub API shows no license | **STALE**. A search snippet called it MIT-licensed, which conflicts with the API |

- Sources: [GH-s2](https://api.github.com/search/repositories?q=semantic+scholar+mcp&sort=stars&order=desc&per_page=10), [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20). The s2-mcp-server tool count is from [PyPI s2-mcp-server](https://pypi.org/project/s2-mcp-server).
- The PyPI package `semantic-scholar-mcp` (hy20191108) adds open-access PDF to Markdown conversion. Its docs say commercial use may need a PyMuPDF commercial license. The GitHub repo was not checked (unverified) — [PyPI semantic-scholar-mcp](https://pypi.org/project/semantic-scholar-mcp/).
- No official Semantic Scholar (Ai2) MCP server appeared in the results — [search summary of PyPI results](https://pypi.org/project/s2-mcp-server).

**OpenAlex**

| Tool | Stars | Last push | License | Notes |
|---|---|---|---|---|
| [oksure/openalex-research-mcp](https://github.com/oksure/openalex-research-mcp) | 62 | 2026-11-12 | MIT | Search 240M+ works, citation analysis, trends, collaboration networks |
| [benedict2310/Scientific-Papers-MCP](https://github.com/benedict2310/Scientific-Papers-MCP) | 63 | 2025-08-14 | none | arXiv + OpenAlex. **STALE** |
| [drAbreu/alex-mcp](https://github.com/drAbreu/alex-mcp) | 58 | 2025-08-11 | MIT | **STALE** |
| [LeoGitGuy/alex-paper-search-mcp](https://github.com/LeoGitGuy/alex-paper-search-mcp) | 35 | 2026-04-13 | MIT | **STALE** |
| [cyanheads/openalex-mcp-server](https://github.com/cyanheads/openalex-mcp-server) | 18 | 2026-11-18 | Apache-2.0 | All 8 OpenAlex entity types, filter/sort, group-by aggregation; STDIO or Streamable HTTP. A "Public Hosted Server" is mentioned in a directory listing (unverified) |

- Sources: [GH-openalex](https://api.github.com/search/repositories?q=openalex+mcp&sort=stars&order=desc&per_page=8), [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20), [mcpservers.org cyanheads/openalex-mcp-server](https://mcpservers.org/servers/cyanheads/openalex-mcp-server).
- Also seen but not checked on GitHub: the npm package `openalex-mcp` (reetp14) — [unpkg README](https://app.unpkg.com/openalex-mcp@0.1.7/files/README.md) — and the Rust crate `papers-mcp`, whose semantic search needs an API key — [docs.rs papers-mcp](https://docs.rs/crate/papers-mcp/0.1.4).

**DBLP**
- [szeider/mcp-dblp](https://github.com/szeider/mcp-dblp) (Stefan Szeider): 48 stars, last push 2026-11-22, MIT — [GH-dblp](https://api.github.com/search/repositories?q=dblp+mcp+in:name,description&sort=stars&order=desc&per_page=8).
  - 7 tools: `search` (boolean), `fuzzy_title_search` (with `similarity_threshold`), `get_author_publications`, `get_venue_info`, `add_bibtex_entry`, `export_bibtex`, `set_dblp_mirror`.
  - BibTeX entries are written by the server in DBLP's format, "so the model doesn't rewrite the bibliographic fields".
  - Searches run on a local index "without rate limits" and need about **5.5 GB of disk** on first start (Python 3.11+).
  - The dblp.org web fallback "currently blocks automated clients", so that call returns an error.
  - Install: `claude mcp add mcp-dblp -- uvx mcp-dblp`.
  - Source: [mcp-dblp README](https://raw.githubusercontent.com/szeider/mcp-dblp/main/README.md).
  - It has an accompanying Feb 2026 arXiv paper whose stated rationale is separating the LLM from the bibliographic data source to prevent hallucinated citations — [arXiv 2602.01686 (search snippet; page failed to load)](https://arxiv.org/abs/2602.01686).
- Other DBLP servers:
  - [flbrandh/dblp-mcp](https://github.com/flbrandh/dblp-mcp): 0 stars, last push 2026-03-28. **STALE**.
  - [billyldc/zotero_addbib_mcp](https://github.com/billyldc/zotero_addbib_mcp): 1 star, 2026-01-20, GPL-3.0. Adds dblp entries to Zotero; self-described as experimental, "may cause unexpected behavior in your Zotero library". **STALE**.
  - Source: [GH-dblp](https://api.github.com/search/repositories?q=dblp+mcp+in:name,description&sort=stars&order=desc&per_page=8).

**ACL Anthology**
- A GitHub search for ACL Anthology MCP servers or agents returned no dedicated server — [GH-acl](https://api.github.com/search/repositories?q=acl+anthology+mcp+OR+aclanthology+agent&sort=stars&order=desc&per_page=10).
- The only ACL-aware agent tool found is [TMLlaboratory/cite-resolve](https://github.com/TMLlaboratory/cite-resolve): 0 stars, 2026-11-16, MIT. It is an agent skill that verifies references against Crossref, DataCite, arXiv, **ACL Anthology** and Semantic Scholar (description only) — [GH-acl](https://api.github.com/search/repositories?q=acl+anthology+mcp+OR+aclanthology+agent&sort=stars&order=desc&per_page=10).
- A general web search for OpenAlex/DBLP/ACL Anthology MCP servers also "found nothing on DBLP or ACL Anthology MCP servers" — [WebSearch results via mcpservers.org](https://mcpservers.org/servers/cyanheads/openalex-mcp-server).

**Google Scholar** (no official API; every tool scrapes or automates a browser)

| Tool | Stars | Last push | License | Notes |
|---|---|---|---|---|
| [cookjohn/gs-skills](https://github.com/cookjohn/gs-skills) | 553 | 2026-03-13 | MIT | Claude Code skills: search, citation tracking, full text, Zotero export via **Chrome DevTools MCP** (browser automation). **STALE** |
| [JackKuo666/Google-Scholar-MCP-Server](https://github.com/JackKuo666/Google-Scholar-MCP-Server) | 436 | 2025-03-25 | none | **STALE** |
| [Byron993/google_scholar_mcp](https://github.com/Byron993/google_scholar_mcp) | 87 | 2025-05-10 | MIT | **STALE** |
| [mochow13/google-scholar-mcp](https://github.com/mochow13/google-scholar-mcp) | 26 | 2025-08-18 | none | TypeScript, Streamable HTTP. **STALE** |
| [LWaetzig/google-scholar-search-mcp](https://github.com/LWaetzig/google-scholar-search-mcp) | 2 | 2026-11-16 | MIT | Uses the `scholarly` library; keyword, author and citation search plus BibTeX |

- Sources: [GH-scholar](https://api.github.com/search/repositories?q=google+scholar+mcp&sort=stars&order=desc&per_page=8), [GH-zotero](https://api.github.com/search/repositories?q=zotero+mcp&sort=stars&order=desc&per_page=12), [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20).
- The `google-scholar-search-mcp` docs warn that your IP "may be temporarily blocked (usually 24-48 hours)" if you exceed Google Scholar's limits — [PyPI google-scholar-search-mcp (search snippet)](https://pypi.org/project/google-scholar-search-mcp/).

**Crossref**
- No popular dedicated Crossref MCP server was identified. Crossref is mainly used *inside* multi-source servers (paper-search-mcp) and citation verifiers (bibtex-verifier, bibverify, co-researcher; see Q3) — [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md), [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md).
- Crossref is "free with no registration" — [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md).

**Papers with Code / Hugging Face Papers**
- Papers with Code shut down around 24–25 July 2025 (Meta sunset) and its domain redirects to Hugging Face Trending Papers. The replacement lacks the task-based SOTA leaderboards, and the historical data survives as GitHub/HF dataset mirrors — [Codesota shutdown record](https://www.codesota.com/papers-with-code/shutdown), [hyper.ai news](https://hyper.ai/en/news/42900), [HF forum: missing dataset after migration](https://discuss.huggingface.co/t/missing-dataset-after-paperswithcode-migration/167174).
- [huggingface/hf-mcp-server](https://github.com/huggingface/hf-mcp-server) (official): 325 stars, last push 2026-11-23, MIT — [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20).
  - Hosted endpoint `https://huggingface.co/mcp`. Claude Code: `claude mcp add hf-mcp-server -t http https://huggingface.co/mcp?login`. claude.ai: "Hugging Face" in the connector gallery.
  - Anonymous access gives "public reads". Repo creation, Jobs, Spaces and sandbox tools need authentication.
  - The README does not name a paper tool explicitly; it mentions papers only in the `?bouquet=ptc` toolset.
  - Source: [hf-mcp-server README](https://raw.githubusercontent.com/huggingface/hf-mcp-server/main/README.md).
  - HF docs say "papers semantic search" is one of the server's tools (search snippet) — [HF Hub docs: agents-mcp](https://huggingface.co/docs/hub/en/agents-mcp), [HF blog: MCP for research](https://huggingface.co/blog/mcp-for-research).
- Community PyPI package `huggingface-mcp-server` (shreyaskarnik) has `get-paper-info` and `get-daily-papers` (unverified, repo not checked) — [PyPI huggingface-mcp-server](https://pypi.org/project/huggingface-mcp-server/).

**Large research skill bundles for Claude Code (relevant to discovery and reading)**

| Bundle | Stars | Last push | License | Relevance |
|---|---|---|---|---|
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) (ARS) | 58,490 | 2026-11-25 | README: **CC BY-NC 4.0** (GitHub shows NOASSERTION) | deep-research (lit-review, systematic-review with PRISMA), SR-Screener, citation-check, Semantic Scholar verification; Claude Code plugin or claude.ai Customize → Plugins |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 58,415 | 2026-11-23 | MIT | "#1 Agent Skills library for science". Apparently the successor or new name of `claude-scientific-skills` (see Inferences) |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) (ARIS) | 19,835 | 2026-11-24 | MIT | Markdown-only skills for autonomous ML research; includes a `citation-audit` skill |
| [aiming-lab/AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) | 14,951 | 2026-08-19 | MIT | Autonomous idea-to-paper; has a literature-search SKILL.md with PRISMA screening |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) | 6,101 | 2026-11-23 | MIT | Semi-automated research assistant across ideation → publication (README not read) |
| [lingzhi227/agent-research-skills](https://github.com/lingzhi227/agent-research-skills) | 477 | 2026-02-27 | none | "deep-research: systematic academic literature review". **STALE** |
| [poemswe/co-researcher](https://github.com/poemswe/co-researcher) | 139 | 2026-11-02 | MIT | Literature, systematic and peer review; citation verification (see Q3/Q4) |
| [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills) | 73 | 2026-11-24 | CC0-1.0 | Curated index of academic agent skills |

- Sources: [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20), [GH-kdense](https://api.github.com/search/repositories?q=claude-scientific-skills+OR+scientific-agent-skills+in:name&sort=stars&order=desc&per_page=6), [GH-skills](https://api.github.com/search/repositories?q=claude+skills+academic+research+literature&sort=stars&order=desc&per_page=15). ARS details and license from the [ARS README](https://raw.githubusercontent.com/Imbad0202/academic-research-skills/main/README.md).
- ARIS `citation-audit` listing — [tessl.io registry](https://tessl.io/registry/skills/github/wanshuiyin/Auto-claude-code-research-in-sleep/citation-audit/review). AutoResearchClaw literature-search skill — [raw SKILL.md](https://raw.githubusercontent.com/aiming-lab/AutoResearchClaw/main/.claude/skills/literature-search/SKILL.md) (search snippet; not fetched).
- ARS needs an `ANTHROPIC_API_KEY` exported for its setup — [ARS README](https://raw.githubusercontent.com/Imbad0202/academic-research-skills/main/README.md).

### Inferences
- **Best fits for an NLP thesis, by job:**
  - Searching and reading arXiv: blazickjp/arxiv-mcp-server. It is mature and active, and its section-level and LaTeX reads plus server-generated BibTeX lower both context cost and the risk of invented metadata.
  - Broad recall across arXiv, Semantic Scholar, OpenAlex, dblp and OpenReview: openags/paper-search-mcp.
  - Canonical CS bibliographic records: szeider/mcp-dblp.
  - Trending NLP papers with code: the HF MCP server or its claude.ai connector.
- **Overlap with what the user already has.** research-desk's reference-lookup MCP already covers OpenAlex and arXiv lookup plus citation neighbours. A dedicated OpenAlex server adds little beyond aggregation and group-by analytics (cyanheads), and most OpenAlex servers have very few stars.
- **ACL Anthology gap.** ACL Anthology is the canonical venue for NLP, yet nothing dedicated was found. In practice, ACL papers are reached through DBLP (mcp-dblp), Semantic Scholar or OpenAlex. Whether ACL Anthology DOIs are registered with Crossref was not verified here.
- **K-Dense naming.** The GitHub search for "claude-scientific-skills" returned `K-Dense-AI/scientific-agent-skills`, and a desktop extension still refers to the "claude-scientific-skills corpus". This suggests a rename, but the rename itself was not verified.
- **Star counts are a weak signal for this use case.** The two ~58k-star bundles (ARS, K-Dense) are broad, general-science or social-science suites. ARS's license is non-commercial, which is fine for a thesis.
- **Avoid for a thesis:** the Google Scholar scrapers are mostly STALE and fragile, so use them only as a discovery fallback. Shadow-library connectors (libgen-mcp, and paper-search-mcp's optional Sci-Hub) raise compliance issues.

### Gaps
- No dedicated ACL Anthology MCP server or skill was found. The ACL Anthology's own Python library or API was not researched.
- Install counts and download numbers (PyPI, npm, Smithery or glama usage) were not collected. The official MCP registry, Smithery and glama.ai were not queried directly; only mcpservers.org and glama snippets came through search.
- READMEs were not read for: andybrandt/mcp-simple-arxiv (key requirements), smaniches, oksure, cyanheads/openalex, Galaxy-Dawn/claude-scholar and K-Dense (which literature skills it contains).
- Not researched: Ai2 Asta or other official Semantic Scholar tooling, and any Anthropic-hosted claude.ai research connectors (for example PubMed or Scholar Gateway, which are unverified for this account).
- Not checked on GitHub: the `hy20191108/semantic-scholar-mcp` and `reetp14/openalex-mcp` repos.

---

## Q2. Which Zotero integrations are most used, and do they work through the local API or the web API?

### Takeaway
**54yyyu/zotero-mcp** (6,055 stars, active, MIT) is by far the most-adopted Zotero MCP server.
- Reads: in local mode it reads `zotero.sqlite` directly.
- Writes: through Zotero's local API on new Zotero versions, or through the Zotero Web API (API key + library ID).
- Extras: semantic search, PDF page reads and annotation creation.

The second most-used is **cookjohn/zotero-mcp** (1,295 stars). It is a Zotero plugin that serves MCP over Streamable HTTP from inside Zotero on `127.0.0.1:23120`, so it is local only.

For a **cloud** Claude Code session, only web-API mode (or a hosted bridge) can reach the user's library, because localhost Zotero is not reachable from the cloud container.

### Cited Findings

| Tool | Stars | Last push | License | Mechanism |
|---|---|---|---|---|
| [54yyyu/zotero-mcp](https://github.com/54yyyu/zotero-mcp) | 6,055 | 2026-11-24 | MIT | Python MCP server. Local, web and hybrid modes |
| [cookjohn/zotero-mcp](https://github.com/cookjohn/zotero-mcp) | 1,295 | 2026-11-12 | MIT | Zotero plugin with an embedded MCP server (Streamable HTTP, `http://127.0.0.1:23120/mcp`) |
| [kujenga/zotero-mcp](https://github.com/kujenga/zotero-mcp) | 162 | 2026-08-07 | MIT | Lightweight Python server; local API (`ZOTERO_LOCAL=true`, Zotero must be running) or Zotero web API |
| [yilewang/llm-for-zotero](https://github.com/yilewang/llm-for-zotero) | 3,623 | 2026-11-19 | AGPL-3.0 | "Open-source research agent system for your Zotero library" (in-Zotero agent; whether it exposes MCP was not checked) |
| [poco-ai/Agentero](https://github.com/poco-ai/Agentero) | 2,881 | 2026-11-25 | MIT | Research workspace: PDF Q&A with citations, vault, writing |
| [papersgpt/papersgpt-for-zotero](https://github.com/papersgpt/papersgpt-for-zotero) | 2,716 | 2026-11-24 | AGPL-3.0 | Zotero AI plugin with a "built-in MCP server" |
| [docsagent/docsagent](https://github.com/docsagent/docsagent) | 580 | 2026-11-16 | none | Local MCP over Zotero, Obsidian and Apple Notes; iPhone app |
| [introfini/ZotSeek](https://github.com/introfini/ZotSeek) | 245 | 2026-11-15 | none | Local semantic search with a built-in MCP server for Claude Code and Codex |

- Stars, dates and licenses: [GH-zotero](https://api.github.com/search/repositories?q=zotero+mcp&sort=stars&order=desc&per_page=12) and, for kujenga, [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20).
- **How 54yyyu/zotero-mcp works** (all per its [README](https://raw.githubusercontent.com/54yyyu/zotero-mcp/main/README.md)):
  - **Reads:** "in local mode reads come straight from `zotero.sqlite`".
  - **Local API:** "Allow other applications on this computer to communicate with Zotero" must be enabled. Requires Zotero 7+.
  - **Writes:** go to the running Zotero (local; the README as summarized says "Zotero 10+", which may be a misreading, so verify) after a one-time `zotero-mcp authorize-local`. On older Zotero, writes need `ZOTERO_API_KEY` and `ZOTERO_LIBRARY_ID` (web API). Web and hybrid modes are documented separately.
  - **Tools:** 38 tools in the default profile, 51 in the full set, selected with `ZOTERO_MCP_TOOLSETS`. They cover search (title, author, tag, collection, full text, meaning), reading full text and PDF page ranges, page images for math and tables (`pdf` extra), creating highlights and area boxes, notes, annotation extraction, adding items by DOI/URL/ISBN/BibTeX/file including OA PDFs, collection and tag management, and merging duplicates.
  - **Semantic search:** local, OpenAI, Gemini or Ollama embeddings via ChromaDB (`semantic` extra).
  - **Scite:** optional features, "need no account".
  - **Install:** `uv tool install zotero-mcp-server`, then `zotero-mcp setup` for Claude Desktop. For Claude Code, add an `mcpServers` entry to `~/.claude.json`. `zotero-mcp install-skill` teaches shell-capable agents to use `zotero-cli` instead.
  - **Caveats:** "Windows and WSL2 edge cases" and possible breakage from "Zotero schema changes".
- **How cookjohn/zotero-mcp works** (per its [README](https://raw.githubusercontent.com/cookjohn/zotero-mcp/main/README.md)):
  - Runs inside Zotero 7.0+ and serves MCP over Streamable HTTP on port 23120, with no separate process.
  - "32 tools in 6 categories": search, collections, semantic search (OpenAI/Ollama embeddings), full-text database, write operations, citations/bibliography.
  - Write operations can be toggled off. Items moved to the Trash stay recoverable, since "permanent deletion is not supported".
  - Bibliography export "Requires Better BibTeX".
  - "Local-only operation". The README names Claude Desktop, Cherry Studio and Cursor; Claude Code is not mentioned.
- **kujenga/zotero-mcp:** set `ZOTERO_LOCAL="true"` for the local API, which "can be a bit more responsive, but requires that the Zotero app be running on the same computer with the API enabled". Otherwise it uses the web API — [kujenga README](https://raw.githubusercontent.com/kujenga/zotero-mcp/HEAD/README.md) (via search snippet).
- `zotero-mcp-local` (PyPI) reads the local `zotero.sqlite` directly (`ZOTERO_DB_PATH`) and has a Claude Code setup path — [PyPI zotero-mcp-local](https://pypi.org/project/zotero-mcp-local) (search snippet).
- **Hosted "MCP for Zotero" service** (per Zotero forum threads): users sign in, enter a Zotero API key and get an MCP endpoint URL. A thread is titled "3,000 people are now using MCP for Zotero". One user's Claude Desktop config used the remote SSE format, which `claude_desktop_config.json` does not support; the fix needed Node.js and `mcp-remote`. Sources: [Zotero forum: 3,000 people...](https://forums.zotero.org/discussion/133030/3-000-people-are-now-using-mcp-for-zotero-heres-what-they-did-with-it), [Zotero forum: MCP for Zotero](https://forums.zotero.org/discussion/130133/). These are search-snippet summaries; the forum pages failed to load and the operator was not identified.
- **ZotPilot:** an MCP server for semantic search, classification and literature-review drafting over a local Zotero library, aimed at Claude Code. Its author said Zotero's built-in search "wasn't cutting it anymore for 300+ papers" — [Zotero forum: ZotPilot](https://forums.zotero.org/discussion/130483/zotpilot-mcp-server-for-semantic-search-classification-and-literature-review-drafting-from-your-z) (snippet; repo not identified).

### Inferences
- **For this user's setup** (Claude Code cloud plus claude.ai):
  - Local-API, sqlite and plugin modes only work when Claude runs on the same machine as Zotero, which means Claude Desktop or local Claude Code.
  - A cloud container needs 54yyyu or kujenga in **web-API mode**: a Zotero API key plus library ID, sent to `api.zotero.org`. That host must be allowed in the environment's network allowlist, and the key is best stored as an environment credential, not pasted in chat.
  - The cloud setup loses 54yyyu's local semantic index and local PDF access unless attachments are synced to Zotero storage.
- **BibTeX workflow.** Better BibTeX remains the de facto bridge from Zotero to LaTeX citekeys. cookjohn relies on it for bibliography export, so a thesis in LaTeX would usually keep Better BibTeX auto-export of the `.bib` in the repo and let Claude read that file. This is an inference; Better BibTeX itself was not researched.
- **Write access is a risk surface.** Both 54yyyu and cookjohn can modify the library. Start read-only (use the write-ops toggle or a read-only API key).

### Gaps
- Install counts and usage figures per Zotero server could not be compared; only stars were checked. The forum "3,000 users" claim is unverified.
- The 54yyyu "Zotero 10+" write requirement needs confirmation against the repo's `docs/`.
- Not researched: whether a Zotero web-API key can be scoped read-only for the MCP server, and Zotero's own API rate limits.
- Not checked: whether `papersgpt-for-zotero` or `llm-for-zotero` work with Claude Code.

---

## Q3. Which tools verify that citations exist and that they support the claim, and how do they compare with research-desk's citation-check?

### Takeaway
Most community verifiers check **existence and metadata only**: they match title, authors, year, venue and DOI against Crossref, OpenAlex, DataCite, Semantic Scholar, DBLP or arXiv.
- Metadata-only (strongest of this kind): Altman-conquer/bibtex-verifier (145 stars), Hylouis233/bibverify (98 stars, also an MCP server) and wp-a/nature-academic-search.
- Tools that also attempt **claim support**:
  - poemswe/co-researcher: quote, number, negation and direction checks. It admits it "cannot judge meaning".
  - Imbad0202/academic-research-skills: opt-in claim audit.
  - ARIS: `citation-audit` skill.
  - research-desk's own citation-check: per its description.

research-desk's reference-lookup checks against only **OpenAlex + arXiv**. For NLP that misses DBLP, Crossref, Semantic Scholar and ACL Anthology as independent second sources.

### Cited Findings

| Tool | Stars / last push / license | Sources checked | Output statuses | Claim support? | Interface |
|---|---|---|---|---|---|
| **research-desk** reference-lookup + citation-check (already installed) | n/a | OpenAlex, arXiv | `verified` / `mismatch` / `not_found` / `unchecked` | citation-check skill: "whether each citation supports the sentence it is attached to"; flags invented, mismatched and orphaned refs | MCP (`verify_reference`, `verify_bibtex`, `lookup_reference`, `search_works`, `citation_neighbours`) + skill |
| [poemswe/co-researcher](https://github.com/poemswe/co-researcher) | 139 / 2026-11-02 / MIT | OpenAlex, Europe PMC, Crossref (README); description also says arXiv | `mismatched`, `not_found`, `retracted`; reviews rated "valid", "valid with warnings", "INVALID EVIDENCE" after up to 3 repair rounds | Partial: `check_claims.py`/`validate_review.py` check quotes against the paper, and numbers, negation and direction in cited sentences. Cannot judge meaning ("proven" vs "suggested" passes). Abstract-only support is a warning | Claude Code plugin |
| [Altman-conquer/bibtex-verifier](https://github.com/Altman-conquer/bibtex-verifier) | 145 / 2026-10-23 / MIT | Crossref (DOI) → DataCite (DOI, incl. arXiv DOIs) → OpenAlex fuzzy title (rapidfuzz `token_sort_ratio`, title ≥82, author ≥72) | OK / WARNING / ERROR / NOT_FOUND / UNVERIFIED | No: "checks metadata only" | CLI `bibverify`, Python API, web tool, Claude Code and Codex skills |
| [Hylouis233/bibverify](https://github.com/Hylouis233/bibverify) | 98 / 2026-11-12 / MIT | Crossref, OpenAlex, Semantic Scholar, PubMed, Europe PMC, CORE, **DBLP**, arXiv, bioRxiv… | Identifier-first; `matched`, `no_match`, `ambiguous`, `identifier_conflict`, `rate_limited`…; exit codes 0–5 | No: "does not prove that research findings are true" | CLI + **MCP** (`verify_bib_file`, `doi_to_bibtex`, `explain_update_diff`, `rank_lookup_sources`) + skill export. Never overwrites the .bib by default |
| [wp-a/nature-academic-search](https://github.com/wp-a/nature-academic-search) | 407 / 2026-11-20 / MIT | DOI/PMID metadata | Per-field (title, first author, year, journal) status; conflicts flagged | No: "need to read the source" | Skill + MCP + CLI |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 58,490 / 2026-11-25 / CC BY-NC 4.0 | Semantic Scholar API; "deterministic four-index citation gate" (v3.11) | not detailed | Opt-in claim audit (`ARS_CLAIM_AUDIT=1`) fetches cited sources against citation anchors | Plugin |
| [szeider/mcp-dblp](https://github.com/szeider/mcp-dblp) | 48 / 2026-11-22 / MIT | Local DBLP index | n/a: prevention, not detection | No | MCP; server writes BibTeX so the model cannot alter fields |
| [Aryan-Pardeshi/CiteProof-AI-MCP](https://github.com/Aryan-Pardeshi/CiteProof-AI-MCP) | 111 / 2026-11-20 / MIT | not checked | "evidence and claim checks", PRISMA tracking (description only) | Claimed | MCP |
| [TMLlaboratory/cite-resolve](https://github.com/TMLlaboratory/cite-resolve) | 0 / 2026-11-16 / MIT | Crossref, DataCite, arXiv, **ACL Anthology**, Semantic Scholar | not checked | not checked | Agent skill |
| [hyderhusainarastu/hallucinated-citation-checker](https://github.com/hyderhusainarastu/hallucinated-citation-checker) | 0 / 2026-11-23 / MIT | Crossref, OpenAlex, arXiv, Open Library, doi.org | not checked | not checked | — |
| [arhancanli/citation-check-mcp](https://github.com/arhancanli/citation-check-mcp) | 1 / 2026-10-31 / MIT | not checked | fabricated, mismatched, **retractions**; returns clean BibTeX | not checked | MCP |
| [Ferry-Li/VeriBib](https://github.com/Ferry-Li/VeriBib) | 3 / 2026-03-27 / none | Google Scholar | — | — | **STALE** |

- research-desk row: from the reference-lookup MCP server's own instructions as loaded in this session ("verify_reference … returns verified / mismatch / not_found / unchecked"; "Check references against OpenAlex and arXiv") and the research-desk:citation-check skill description. There is no public URL for these; they are in-session observations. The hosted variant `reference-lookup-hosted` failed to connect in this session (proxy 403), while the local variant's tools were listed.
- co-researcher row: [co-researcher README](https://raw.githubusercontent.com/poemswe/co-researcher/main/README.md); stars from [GH-named](https://api.github.com/search/repositories?q=repo:K-Dense-AI/claude-scientific-skills+repo:Imbad0202/academic-research-skills+repo:poemswe/co-researcher+repo:aiming-lab/AutoResearchClaw+repo:wanshuiyin/Auto-claude-code-research-in-sleep+repo:huggingface/hf-mcp-server+repo:cyanheads/openalex-mcp-server+repo:cyanheads/arxiv-mcp-server+repo:FujishigeTemma/semantic-scholar-mcp+repo:kujenga/zotero-mcp+repo:LWaetzig/google-scholar-search-mcp+repo:Galaxy-Dawn/claude-scholar&per_page=20).
- bibtex-verifier row: [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md). bibverify row: [bibverify README](https://raw.githubusercontent.com/Hylouis233/bibverify/main/README.md). nature-academic-search row: [nature-academic-search README](https://raw.githubusercontent.com/wp-a/nature-academic-search/main/README.md). ARS row: [ARS README](https://raw.githubusercontent.com/Imbad0202/academic-research-skills/main/README.md). mcp-dblp row: [mcp-dblp README](https://raw.githubusercontent.com/szeider/mcp-dblp/main/README.md).
- Stars and dates for the remaining rows: [GH-cite](https://api.github.com/search/repositories?q=citation+hallucination+verify+references&sort=stars&order=desc&per_page=15), [GH-openalex](https://api.github.com/search/repositories?q=openalex+mcp&sort=stars&order=desc&per_page=8), [GH-acl](https://api.github.com/search/repositories?q=acl+anthology+mcp+OR+aclanthology+agent&sort=stars&order=desc&per_page=10).
- Shared caveat:
  - bibtex-verifier: "missing database records do not prove fabrication".
  - bibverify: "A missing database record is not evidence that a reference is fabricated".
  - bibverify's only evaluation is a small offline benchmark that "must not be interpreted as real-world performance ceilings".
  - bibtex-verifier warns that inconsistent venue naming lowers scores for conference papers, and that CJK author names can cause false positives.
  - Sources: [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md), [bibverify README](https://raw.githubusercontent.com/Hylouis233/bibverify/main/README.md).
- Skills seen only on marketplaces (repos not checked):
  - **cite-verify** (jonckr): Crossref-based. It warns not to use it on confidential or embargoed material, since Crossref sees every citation — [skillsmp cite-verify](https://skillsmp.com/creators/jonckr/cite-verify).
  - **check-citations**: Crossref, Semantic Scholar and OpenAlex. It detects fabricated, "chimeric" (real title, wrong authors) and modified entries, with JSON output for CI — [mcpmarket Citation Verification & Scholar Guide](https://mcpmarket.com/tools/skills/citation-verification-scholar-guide).
  - **Citation Check** (scholaraio): matches against a local knowledge base — [mcpmarket Citation Check](https://mcpmarket.com/tools/skills/citation-check).
  - **Citation Guard**: checks DOIs against local files — [mcpmarket Citation Guard](https://mcpmarket.com/tools/skills/citation-guard-2).
  - A citation-checker SKILL.md inside brycewang-stanford/Auto-Empirical-Research-Skills — [raw SKILL.md](https://raw.githubusercontent.com/brycewang-stanford/Auto-Empirical-Research-Skills/main/skills/62-PHY041-claude-skill-citation-checker/SKILL.md).
- Academic tools:
  - **clibib** (Rao & Callison-Burch, Apr 2026) fetches authoritative BibTeX from the Zotero Translation Server by deterministic identifier resolution — [arXiv 2604.03159](https://arxiv.org/html/2604.03159v1) (search snippet; page failed to load).
  - **web-researcher-mcp** checks DOIs against Crossref and treats `not_found` as strong evidence of fabrication — [DEV Community article](https://dev.to/zoharbabin/ai-assistants-lie-about-citations-heres-how-to-catch-them-5608) (search snippet).
  - **GPTZero** sells a commercial citation-verification product that it promoted alongside its NeurIPS analysis — [Fortune](https://fortune.com/2026/01/21/neurips-ai-conferences-research-papers-hallucinations/).

### Inferences
- **Where research-desk is ahead.** It is one of the few tools that claims to check *claim support*, not just existence. Among third-party tools, only co-researcher (shallow lexical checks of numbers, negation and direction), ARS (opt-in) and ARIS `citation-audit` attempt this. All of them still need human reading for meaning, which co-researcher's README states openly.
- **Where research-desk is weaker for CS/NLP.**
  - It checks only OpenAlex + arXiv. Many NLP references are ACL/EMNLP/NAACL, NeurIPS/ICLR (OpenReview) or proceedings entries whose best-curated records are in DBLP and Semantic Scholar.
  - A useful complement is a second, independent verifier with DBLP + Crossref + Semantic Scholar coverage: bibverify (has an MCP and DBLP) or bibtex-verifier (Crossref/DataCite/OpenAlex).
  - Using mcp-dblp to *generate* BibTeX in the first place prevents mismatched metadata.
  - "Chimeric" references (real title, wrong authors or year), the failure mode reported in the NeurIPS cases, are caught by field-level matching. They are not caught by a check that only asks "does a paper with this title exist".
- **Privacy.** Online verifiers send the bibliography to third-party APIs (cite-verify warns about this). That matters only for embargoed or confidential drafts.

### Gaps
- No independent benchmark compares these verifiers' precision and recall. Per-tool evaluations are absent or small, so accuracy claims cannot be ranked.
- The repos behind check-citations, cite-verify, Citation Check (scholaraio) and the ARIS citation-audit internals were not checked.
- research-desk's citation-check behaviour was not tested here (read-only constraint), so its real-world false-positive rate on NLP bibliographies is unknown.

---

## Q4. Are there skills that implement systematic review / PRISMA workflows, screening and literature matrices?

### Takeaway
Yes. The most complete Claude Code implementations are:
- **poemswe/co-researcher**'s `systematic-review` skill: `protocol.md`, deduplicating `build_corpus.py`, persistent screening decisions, and PRISMA 2020 counts from `corpus.json`.
- **Imbad0202/academic-research-skills**' **SR-Screener**: protocol / pilot / title-abstract / full-text / adjudicate / audit modes, dual decisions and PRISMA 2020 counts, parsing RIS, NBIB, WoS and CSV exports.

Smaller, newer PRISMA-specific MCP tools exist (Black-Lights/prisma-review-tool, CiteProof-AI-MCP) but have little adoption. Literature matrices appear as a feature of manuscript skills (kgraph57/paper-writer-skill), and research-desk's `paper-compare` already covers side-by-side comparison.

### Cited Findings
- **co-researcher (poemswe)**, 139 stars, MIT, last push 2026-11-02. Per its [README](https://raw.githubusercontent.com/poemswe/co-researcher/main/README.md):
  - Skills: `literature-review`, `systematic-review` ("PRISMA-standard systematic reviews"), `research-synthesis`, `critical-analysis`, `peer-review` and others.
  - Scripts: `prisma_counts.py` generates PRISMA 2020 flow counts from `corpus.json`; `build_corpus.py` deduplicates and "keeps screening decisions on re-runs"; `protocol.md` records the question, inclusion criteria and query log.
  - Install: `/plugin marketplace add poemswe/co-researcher` then `/plugin install co-researcher`. No keys required; optional OpenAlex key via `scripts/setup.sh`.
  - A registry page says the workspace lives in `review/{slug}/` and that corpus.json must never be hand-merged because PRISMA counts depend on its schema — [claudeskills.info co-researcher/systematic-review](https://claudeskills.info/skills/poemswe/co-researcher/systematic-review/).
- **SR-Screener (Imbad0202/academic-research-skills)**, v1.0.0, part of the 58,490-star ARS bundle (CC BY-NC 4.0). Per the [ARS README](https://raw.githubusercontent.com/Imbad0202/academic-research-skills/main/README.md):
  - Handles screening for systematic, scoping and rapid reviews. Modes: protocol, quick, pilot, ta-screen, ft-screen, adjudicate, audit, report.
  - Produces "PRISMA 2020 counts" and a `literature_corpus[]` handoff to `academic-paper`. Parses RIS, PubMed .nbib, Web of Science and CSV exports, and builds EndNote/Zotero RIS groups.
  - `deep-research` has a "systematic-review mode with PRISMA".
  - The skill registry describes its design as fixing criteria before any record is read, giving every record two independent decisions, and sending disagreements to a third reviewer — [skills.sh sr-screener](https://www.skills.sh/imbad0202/academic-research-skills/sr-screener).
- **AutoResearchClaw literature-search skill** (14,951-star repo, MIT): PICO and Boolean search strategy, a PRISMA workflow, two-pass title/abstract then full-text screening, and PRISMA-ScR for scoping reviews. It states it is adapted from K-Dense-AI's scientific skills — [raw SKILL.md](https://raw.githubusercontent.com/aiming-lab/AutoResearchClaw/main/.claude/skills/literature-search/SKILL.md) (search snippet; not fetched), [tessl systematic-review listing](https://tessl.io/registry/skills/github/aiming-lab/AutoResearchClaw/systematic-review/review).
- **Systematic Review Screener (aipoch, via openclaw/skills):** automated abstract screening with confidence scoring, conflict detection and PRISMA export, run from `scripts/main.py` — [openskillindex](https://openskillindex.com/skills/openclaw-skills-systematic-review-screener), [claudskills.com](https://claudskills.com/skills/systematic-review-screener/) (registry pages; repo not checked).
- **PRISMA-specific repos** (stars and dates from [GH-sr](https://api.github.com/search/repositories?q=systematic+review+PRISMA+screening+agent&sort=stars&order=desc&per_page=12) and [GH-openalex](https://api.github.com/search/repositories?q=openalex+mcp&sort=stars&order=desc&per_page=8)):
  - [Black-Lights/prisma-review-tool](https://github.com/Black-Lights/prisma-review-tool): 12 stars, 2026-11-20, MIT. "Automated PRISMA 2020 systematic literature review with AI-assisted screening via MCP".
  - [CaoMinhh/prisma-agent](https://github.com/CaoMinhh/prisma-agent): 2 stars, 2026-11-17, Apache-2.0. Agent skill for PRISMA 2020 screening, synthesis and flow diagrams.
  - [snova-digital/reviewhub](https://github.com/snova-digital/reviewhub): 0 stars, 2026-11-24, MIT. Local tool covering screening, inter-rater agreement, coding, appraisal, PRISMA and evidence maps, with LLM reviewers.
  - [Aryan-Pardeshi/CiteProof-AI-MCP](https://github.com/Aryan-Pardeshi/CiteProof-AI-MCP): 111 stars, 2026-11-20, MIT. "MCP audit toolkit for systematic reviews… PRISMA tracking, evidence and claim checks".
  - [Intersect-Collaborations-LLC/research-workflow-assistant](https://github.com/Intersect-Collaborations-LLC/research-workflow-assistant): 29 stars, 2026-09-23, MIT. VS Code + Copilot (not Claude) agents for systematic reviews over PubMed, OpenAlex, Semantic Scholar, Crossref and Zotero — [GH-s2](https://api.github.com/search/repositories?q=semantic+scholar+mcp&sort=stars&order=desc&per_page=10).
- **Literature matrices:**
  - [kgraph57/paper-writer-skill](https://github.com/kgraph57/paper-writer-skill): 66 stars, 2026-08-12, MIT. "IMRAD workflows, literature matrices, tables/figures" — [GH-skills](https://api.github.com/search/repositories?q=claude+skills+academic+research+literature&sort=stars&order=desc&per_page=15).
  - research-desk's `paper-compare` covers 2–5 papers side by side (skill description in this session).
- **Other "lit review" skills:** a scholarly-literature-review and a literature-review-agent skill are listed on mcpmarket (unverified) — [mcpmarket scholarly literature review](https://mcpmarket.com/tools/skills/scholarly-literature-review), [mcpmarket literature review agent](https://mcpmarket.com/tools/skills/literature-review-agent). [TaewoooPark/scholar-megasearch](https://github.com/TaewoooPark/scholar-megasearch) (31 stars) does deduplicated multi-database corpus building — [GH-s2](https://api.github.com/search/repositories?q=semantic+scholar+mcp&sort=stars&order=desc&per_page=10).

### Inferences
- **For a CS/NLP master's thesis,** a full PRISMA systematic review is often more than a related-work chapter needs, but a "systematic-ish" protocol makes the search reproducible: logged queries, inclusion criteria and counts.
- **co-researcher fits this user best.** Its sources (OpenAlex, arXiv, Europe PMC) are close to research-desk's, and it uses deterministic scripts with a single `corpus.json`. Note that its Europe PMC orientation is biomedical.
- **SR-Screener is stronger on screening rigor** (dual review, adjudication, audit). However, it works from exported RIS/CSV files rather than querying CS databases itself, and ARS is licensed CC BY-NC.
- **The user's existing research-superpowers `literature-review` skill** targets theology databases. Pairing paper-search-mcp or arXiv-MCP output with co-researcher or SR-Screener would give a CS-appropriate pipeline. This is an inference; the combination was not tested.

### Gaps
- No evidence was found on how well LLM screening agrees with human screeners for these specific skills. None of the READMEs read reports inter-rater statistics.
- The AutoResearchClaw and K-Dense systematic-review SKILL.md files were not fetched in full.
- Whether any skill exports a PRISMA flow diagram as an image or LaTeX (as opposed to counts only) was confirmed only for CaoMinhh/prisma-agent's description.

---

## Q5. What do users report about reliability, rate limits and hallucination problems?

### Takeaway
- **Hallucinated references are a documented, current problem in AI/NLP publishing.** GPTZero reported at least 100 fabricated citations in 51 NeurIPS 2025 accepted papers and 50+ in ICLR 2026 submissions. Academic papers report LLM fabrication rates from 18% to 95% depending on model and prompting.
- **The practical bottlenecks for agents are API access, not the MCP code:**
  - OpenAlex requires a (free) API key since 13 Feb 2026, with a daily budget.
  - Semantic Scholar keys give about 1 request/second and anonymous use often returns 429s.
  - arXiv expects about 3 seconds between requests.
  - dblp.org blocks automated clients.
  - Google Scholar CAPTCHAs and IP-blocks scrapers.
- **Zotero MCP users** report it "works great", with complaints about Claude Desktop config friction, context-window bloat and text-only PDF handling.

### Cited Findings

**Hallucination evidence**
- **NeurIPS 2025 (GPTZero):** GPTZero scanned 4,841 accepted papers and found at least 100 confirmed hallucinated citations across 51 papers. ICLR 2026 had 50+ hallucinated citations in submissions under review. ICLR reportedly hired GPTZero to screen future submissions, and both conferences treat hallucinated citations as grounds for rejection or retraction. Sources: [Fortune, 2026-01-21](https://fortune.com/2026/01/21/neurips-ai-conferences-research-papers-hallucinations/), [The Register, 2026-01-22](https://www.theregister.com/2026/01/22/neurips_papers_contaiminated_ai_hallucinations/), [GPTZero investigation](https://gptzero.me/news/neurips/), [The Decoder](https://the-decoder.com/over-100-fake-citations-slip-through-peer-review-at-top-ai-conference/).
  - Caveat: GPTZero has a commercial interest in this finding (Fortune).
- **Academic follow-up:** a Feb 2026 analysis counts about 53 published NeurIPS papers (~1% of accepted papers) and builds a failure-mode taxonomy from 100 of these citations — [arXiv 2602.05930](https://arxiv.org/html/2602.05930v1) (search snippet; arxiv.org failed to load).
- **Fabrication rates:** Rao & Callison-Burch (Apr 2026) cite rates "ranging from 18% to 95% depending on the model and elicitation method" and evaluate clibib — [arXiv 2604.03159](https://arxiv.org/html/2604.03159v1) (search snippet; page failed to load).
- **Vendor benchmark:** a DeSci blog post claims Claude Opus 4.6 hallucinated 62% of cited papers in its own ScholarQABench-style test. This is a vendor benchmark promoting its own product, so treat it with caution — [DeSci blog](https://www.desci.com/blog/zero-hallucinated-citations-sciweaves-scholarqabench-results).
- **MCP-DBLP paper:** argues that LLMs "generate fabricated (hallucinated) citations at substantial rates" and proposes separating the model from the bibliographic source — [arXiv 2602.01686](https://arxiv.org/abs/2602.01686) (search snippet).
- **Practitioner view:** a blog argues that hallucinated citations come from the model guessing from training data, and that grounding the model in the user's own notes removes the guesswork — [Hjarni blog](https://hjarni.com/blog/ai-literature-review-with-claude).

**Rate limits and API key requirements** (official doc pages for arXiv, OpenAlex and Semantic Scholar failed to load; figures come from READMEs and search snippets)

| Source | Key required? | Limits reported | Source(s) |
|---|---|---|---|
| arXiv API | No | "~3 seconds between requests"; wait ~60 s on rate-limit errors | [blazickjp README](https://raw.githubusercontent.com/blazickjp/arxiv-mcp-server/main/README.md) |
| Semantic Scholar | No; recommended | Key: ~1 request/second across endpoints. Anonymous shared pool: **conflicting figures** (1,000 req/s shared vs 5,000 per 5 min; a third-party crate says 100/min), "may be further throttled during heavy use". Anonymous requests often return 429 | [S2 API overview](https://semanticscholar.org/product/api), [S2 tutorial mirror](https://webflow.semanticscholar.org/product/api/tutorial), [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md) |
| OpenAlex | **Yes, since 13 Feb 2026** (free key) | Newer docs: $0.10/day without a key vs $1/day with a free key (≈1,000 searches); search = 10 credits. Older pages say 100,000 credits/day; **conflicting**. Usage-based pricing beyond that | [openalex-users: API keys required starting Feb 13](https://groups.google.com/g/openalex-users/c/rI1GIAySpVQ), [OpenAlex developers: authentication](https://developers.openalex.org/api-reference/authentication), [OpenAlex pricing](https://help.openalex.org/access/pricing/), [OpenAlex blog: usage-based pricing](https://blog.openalex.org/?p=3953) |
| DBLP | No | dblp.org "currently blocks automated clients", so mcp-dblp uses a local ~5.5 GB index | [mcp-dblp README](https://raw.githubusercontent.com/szeider/mcp-dblp/main/README.md) |
| Google Scholar | No official API | CAPTCHAs and bot detection; IP blocked "usually 24-48 hours" if limits are exceeded; paper-search-mcp cooldown grows from 60 s to 15 min | [PyPI google-scholar-search-mcp](https://pypi.org/project/google-scholar-search-mcp/), [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md) |
| Crossref | No | "free with no registration"; optional email | [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md) |
| OpenAlex inside verifiers | Key recommended | Without a key, OpenAlex "may return HTTP 429, leaving some entries UNVERIFIED" | [bibtex-verifier README](https://raw.githubusercontent.com/Altman-conquer/bibtex-verifier/main/README.md) |
| Hugging Face MCP | Login optional for public reads | — | [hf-mcp-server README](https://raw.githubusercontent.com/huggingface/hf-mcp-server/main/README.md) |

**Other source-specific reliability notes** (per the [paper-search-mcp README](https://raw.githubusercontent.com/openags/paper-search-mcp/main/README.md)):
- CORE returns 500 errors or timeouts.
- BASE returns empty results unless the IP is institutionally registered.
- OpenReview exact-note PDF lookups returned 403 in a live check.
- PMC and Europe PMC downloads can fail behind proxies.

**User reports on tools**
- **r/zotero thread on Zotero + MCP** (date unclear; the search tool judged it pre-2026), all from [r/zotero thread (redlib mirror)](https://redlib.ssps.io/r/zotero/comments/1lqjpl6/anyone_using_zotero_with_mcp_model_context):
  - One user says 54yyyu/zotero-mcp "works great" after `zotero-mcp setup`.
  - Another reports the context window filling immediately on a free account; later fixed after removing a conflicting MCP server.
  - Another notes MCP responses are text-only, so PDFs can't be passed through directly.
  - Another reports tool errors and raises security concerns.
- **Zotero forums:**
  - A user with a ~9k-entry library says Zotero-MCP works but is hard to use well. They built a Claude Code workflow that cut search output to about 582 tokens, which works only in Claude Code — [Zotero forum: Sharing my Zotero-MCP + Claude Skill setup](https://forums.zotero.org/discussion/127943/sharing-my-zotero-mcp-claude-skill-setup) (snippet; page failed to load).
  - Claude Desktop does not accept the remote SSE config, so the hosted service needs `mcp-remote` — [Zotero forum: MCP for Zotero](https://forums.zotero.org/discussion/130133/) (snippet).
- **Papers with Code migration:** users and critics note that HF Trending Papers lacks PwC's SOTA leaderboards and paper-to-code linkage. A Chinese developer post headline says users "didn't buy" HF's new section — [Codesota shutdown record](https://www.codesota.com/papers-with-code/shutdown), [juejin.cn post](https://juejin.cn/post/7537593417100492809), [HF forum](https://discuss.huggingface.co/t/missing-dataset-after-paperswithcode-migration/167174).
- **Hacker News:** a targeted search found no Hacker News thread specifically about Claude literature-review MCP tools — [search returned arXiv/blog results only](https://arxiv.org/abs/2602.01686).

**Session-level observations relevant to the user's Claude Code cloud environment** (observed in this research session, not from a published source):
- WebFetch could not resolve `arxiv.org`, `info.arxiv.org`, `docs.openalex.org`, `www.semanticscholar.org` or `forums.zotero.org`. The error said these hosts were "outside the session's allowed network domains".
- `api.github.com` and `raw.githubusercontent.com` worked.
- The `gh` CLI was refused for repos not attached to the session.
- The research-desk `reference-lookup-hosted` MCP failed to connect (proxy 403).

### Inferences
- **For a cloud Claude Code thesis workflow,** the network allowlist is likely the first reliability problem. MCP servers running in the container (arXiv, OpenAlex, S2, Zotero web API) will fail unless their API hosts are allowed: `export.arxiv.org`, `api.openalex.org`, `api.semanticscholar.org`, `api.crossref.org`, `api.zotero.org`. Keys (OpenAlex, S2, Zotero) should be stored as environment credentials. The exact hostnames each server calls were not verified.
- **OpenAlex's Feb 2026 key requirement** means older OpenAlex MCP servers or scripts that never send a key may now silently degrade on the anonymous budget. This applies to the STALE ones (drAbreu/alex-mcp, benedict2310) and possibly to research-desk's reference-lookup if it runs keyless; that was not checked.
- **Hallucination prevention works best structurally:** retrieve metadata from a database (mcp-dblp or arXiv `export_citations` writing BibTeX), then verify independently against at least two sources (research-desk + bibverify/bibtex-verifier), then check claim support by a human reading the cited passage. Even the best tools state they cannot judge meaning.
- **Google Scholar should be a manual, browser-side step** for a thesis, not an agent dependency, given the CAPTCHA and IP-block reports and the mostly STALE scrapers.

### Gaps
- **Pages that failed to load:**
  - www.semanticscholar.org/product/api (rate limits)
  - docs.openalex.org rate-limits page
  - info.arxiv.org/help/api/tou.html (arXiv API terms)
  - arxiv.org/abs/2604.03159 (Rao & Callison-Burch)
  - forums.zotero.org/discussion/133030 (hosted MCP for Zotero thread)
  - The figures from these sources come only from search snippets or third-party READMEs.
- **Not searched for lack of budget:** X/Twitter and YouTube write-ups. Only one Reddit thread (via a mirror) was found, with no 2026-dated Reddit discussion. No Hacker News discussion was found.
- **Semantic Scholar's anonymous rate limit** is reported inconsistently, and the official page could not be loaded to resolve it.
- **OpenAlex's current free daily budget** ($ model vs 100k credits) is inconsistent across OpenAlex's own pages; check it with the rate-limit endpoint.
- **No systematic user reports** on the reliability of blazickjp/arxiv-mcp-server or openags/paper-search-mcp were found beyond their own READMEs' known-issues lists.
