# Claude skills, plugins and MCP servers for empirical ML/NLP (LLM + RAG) experimentation — as of 2026-11-25

Scope note: all star counts below were read from the GitHub web page on 2026-11-25 (GitHub rounds to "k"). The GitHub REST API (`gh api`) returned HTTP 403 in this session, so exact counts and "last push" timestamps were not available from the API; last-commit dates are given only where a commits page was actually read. Items marked **[snippet-only]** come from a search-result summary whose underlying page was not opened; treat them as unverified.

## Q1. Which skill collections and MCP servers target AI/ML research engineering, and which individual skills cover the RAG/LLM toolchain?

### Takeaway
Three large collections matter: Orchestra Research's AI-Research-SKILLs (the most LLM-engineering-specific: PEFT, TRL, vLLM, LangChain, LlamaIndex, DSPy, FAISS/Chroma/Qdrant/Pinecone, lm-evaluation-harness, W&B/MLflow/TensorBoard), Hugging Face's official `huggingface/skills` plus the official HF MCP server (Hub access, TRL training on HF Jobs, sentence-transformers/reranker training, lighteval/inspect-ai evals, Trackio), and K-Dense's Scientific Agent Skills (broad science, with useful statistics/experimental-design skills but no NLP/RAG/tracking skills). Vendor-official MCP servers exist for W&B, MLflow (experimental), Hugging Face, LangChain docs and Qdrant; Jupyter is covered by Datalayer's jupyter-mcp-server. No vendor-official RAGAS, DeepEval, TruLens, ARES, Haystack, LlamaIndex or OpenAI-evals skill was found; RAG-evaluation skills are community-made.

### Cited Findings

**Orchestra Research — AI-Research-SKILLs (community, MIT)**
- Headline claims "98 Skills Powering AI Research in 2026" in "23 Categories"; the per-category counts on the same page sum to 90, so the 98 figure does not match its own breakdown. 14.8k stars, 1.0k forks, 220 commits, 1 contributor listed, 11 open issues, 17 open PRs. — [GitHub: Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- Relevant skills by category: Fine-Tuning (Axolotl, LLaMA-Factory, PEFT, Unsloth); Post-Training (TRL Fine-Tuning, GRPO-RL-Training, OpenRLHF, SimPO, verl, slime, miles, torchforge); Tokenization (HuggingFace Tokenizers, SentencePiece); Evaluation (lm-evaluation-harness, BigCode Evaluation Harness, NeMo Evaluator); Inference & Serving (vLLM, TensorRT-LLM, llama.cpp, SGLang); MLOps (Weights & Biases, MLflow, TensorBoard); Agents (LangChain, LlamaIndex, CrewAI, AutoGPT); RAG (Chroma, FAISS, Sentence Transformers, Pinecone, Qdrant); Prompt Engineering (DSPy, Instructor, Guidance, Outlines); Observability (LangSmith, Phoenix); Infrastructure (Modal, SkyPilot, Lambda Labs); Optimization (Flash Attention, bitsandbytes, GPTQ, AWQ, HQQ, GGUF); research-orchestration skills (Autoresearch, Research Brainstorming, Creative Thinking, ML Paper Writing, Academic Plotting, ARA Compiler / Research Manager / Rigor Reviewer). — [GitHub README](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- Not present as skills: Hugging Face `transformers` and `datasets` libraries, Haystack, Milvus, RAGAS, DeepEval, TruLens, Jupyter. — [GitHub README](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- Install: `npx @orchestra-research/ai-research-skills` (detects Claude Code, Cursor etc., installs to `~/.orchestra/skills/` with symlinks), or add the repo as a Claude Code plugin marketplace. Third-party trackers report differing star counts (9k–11k) and skill counts (98/99) depending on snapshot. — [search summary of repo and directories](https://github.com/Orchestra-Research/AI-Research-SKILLs); [skills.sh listing](https://www.skills.sh/orchestra-research)
- Most recent commits: Jun 16, 2026 ("release: v1.7.2 — ship Qoder agent auto-detection to npm"); Jun 15, 2026 ("release: v1.7.0 — inventory consistency, drift guard & security hardening"). — [GitHub commits page](https://github.com/Orchestra-Research/AI-Research-SKILLs/commits/main)

**Hugging Face — `huggingface/skills` (official vendor, Apache-2.0)**
- 11.4k stars, 802 forks, 354 commits, 21 open issues, 66 PRs; 25 skills in the README table. Supports Claude Code (`/plugin marketplace add huggingface/skills`, then `/plugin install hf-cli@huggingface/skills`; more via `hf skills add <skill-name>`), Codex, Gemini CLI and Cursor. — [GitHub: huggingface/skills](https://github.com/huggingface/skills)
- Relevant skills: `hf-cli` (models, datasets, Spaces, buckets, Jobs); `huggingface-llm-trainer` (TRL or Unsloth fine-tuning on HF Jobs); `trl-training`; `train-sentence-transformers` (bi-encoder, reranker and sparse-encoder training); `huggingface-trackio` (experiment tracking); `huggingface-community-evals` (inspect-ai and lighteval on local hardware); `huggingface-datasets` (Dataset Viewer API: metadata, rows, search, filters, parquet); `huggingface-papers` and `huggingface-paper-publisher`; `huggingface-best` (find/compare top models); `hf-mem` (estimate GPU memory without downloading); `huggingface-local-models` (llama.cpp/GGUF); `huggingface-gradio`, `huggingface-spaces`, `huggingface-zerogpu`, `huggingface-lora-space-builder`; `huggingface-tool-builder`; `hf-cloud-*` (AWS/SageMaker). There is no skill for the Python `transformers` library itself (only `transformers-js`). — [GitHub: huggingface/skills](https://github.com/huggingface/skills)
- The `hf-mcp` skill (teaches use of the HF MCP server) is also published in the official repo; several third-party copies exist on directories, one of which a security scan flagged for installing packages at runtime. — [skills.sh: huggingface/skills/hf-mcp](https://skills.sh/huggingface/skills/hf-mcp); [skillsdirectory listing (scan note)](https://www.skillsdirectory.com/skills/bg-szy-hf-mcp)

**Hugging Face — `hf-mcp-server` (official vendor, MIT)**
- 325 stars, 108 forks, 1,166 commits. Remote endpoint `https://huggingface.co/mcp`; Claude Code install `claude mcp add hf-mcp-server -t http https://huggingface.co/mcp?login`; also available as the "Hugging Face" connector in claude.ai settings. Tool "bouquets" include Hub search/details, dataset rows, papers, collections, docs, callable Gradio Spaces, repository writes, Jobs and sandboxes (`?bouquet=ptc` exposes 53 typed functions). The HTTP mode can also serve skills (`skills/list`, `skills/get`). — [GitHub: huggingface/hf-mcp-server](https://github.com/huggingface/hf-mcp-server); [search summary of README](https://raw.githubusercontent.com/huggingface/hf-mcp-server/main/README.md)

**K-Dense AI — Scientific Agent Skills (formerly claude-scientific-skills) (community/company, MIT)**
- 58.4k stars, 5.1k forks, 766 commits; "177 ready-to-use validated skills"; README section "What's new in 2.72.0" (no date shown). Individual skills may carry their own licenses (listed in each SKILL.md). — [GitHub: K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)
- ML-relevant skills: PyTorch Lightning, Transformers (Hugging Face), scikit-learn, SHAP, UMAP-learn, Torch Geometric; statistics: statsmodels, PyMC, "Statistical Analysis", "Statistical Power"; "Experimental Design" (pyDOE3); "Hypothesis Generation", "Scientific Brainstorming"; "Scientific Writing", "Peer Review", "Literature Review", "Citation Management"; reproducibility: DataLad (`datalad run`/`rerun` provenance). No dedicated skills for NLP, LLMs, RAG, vector DBs, Jupyter, W&B, MLflow or LLM-evaluation frameworks were listed in the first 100k characters of the README (the last ~8.6k characters were not read). — [GitHub README](https://github.com/K-Dense-AI/scientific-agent-skills)
- The project was renamed from Claude Scientific Skills and now targets any Agent-Skills-compatible agent (Cursor, Codex, Antigravity); it is packaged as an Agent Plugin (`plugin.json` + `skills/`). Many forks/mirrors exist (e.g. kellsaro, DenDen047). K-Dense also sells a hosted "K-Dense Web" product. — [search summary](https://github.com/k-dense-ai/scientific-agent-skills); [fork: kellsaro](https://github.com/kellsaro/k-dense-ai-claude-scientific-skills)

**Weights & Biases — `wandb/wandb-mcp-server` (official vendor, MIT)**
- 72 stars, 8 forks, 418 commits, 9 open issues, 7 open PRs; not archived. Hosted endpoint `https://mcp.withwandb.com/mcp`; Claude Code setup `claude mcp add --transport http wandb https://mcp.withwandb.com/mcp --scope user --header "Authorization: Bearer <api-key>"`. Tools include `query_wandb_tool`, `get_run_history_tool`, `compare_runs_tool`, `query_weave_traces_tool`, `count_weave_traces_tool`, `create_wandb_report_tool`, `search_wandb_docs_tool`, plus artifact/registry tools. — [GitHub: wandb/wandb-mcp-server](https://github.com/wandb/wandb-mcp-server)
- W&B docs list Claude Code as a supported client and describe the server as the official W&B Models + Weave MCP server. — [W&B docs: MCP server](https://docs.wandb.ai/platform/mcp-server) **[snippet-only]**

**MLflow — built-in MCP server (official vendor, experimental)**
- Labelled experimental; requires MLflow ≥3.4 (current guide: `mlflow[mcp]>=3.5.1`); run via `mlflow mcp run`; main tool `search_traces`; `MLFLOW_MCP_TOOLS` selects tool sets (default `genai`: traces, scorers, experiments, runs; also `ml`, `all`); reads `MLFLOW_TRACKING_URI`. Community alternatives (PyPI `mlflow-mcp-server`, npm `@us-all/mlflow-mcp`) are not from the MLflow project. — [MLflow docs: MCP](https://mlflow.org/docs/latest/genai/mcp/); [MLflow cookbook](https://mlflow.org/cookbook/mlflow-mcp-server/) **[snippet-only]**

**Jupyter — `datalayer/jupyter-mcp-server` (community/company — Datalayer, not Project Jupyter; BSD-3-Clause)**
- 1.3k stars, 210 forks, 437 commits; mentions v2.0.0 (MCP Python SDK 2). Tools cover reading/inserting/editing/moving cells, executing cells or code, opening/creating notebooks, restarting kernels, launching code sandboxes. Claude Code plugin: `/plugin marketplace add datalayer/jupyter-mcp-server` then `/plugin install datalayer` (adds `/datalayer:notebook`, `/datalayer:run`, `/datalayer:status`). Hosted endpoint `https://mcp.datalayer.run/mcp` (OAuth 2.1). — [GitHub: datalayer/jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server)
- Config changed across versions (e.g. "room" renamed "document" in 0.11.0+; "Runtime" renamed "Code Sandbox" in v1.2.0; MCP_TOKEN required since 1.0.0), so older directory listings are out of date. — [search summaries of mcp.so / glama listings](https://glama.ai/mcp/servers/@datalayer/jupyter-mcp-server) **[snippet-only]**

**LLM / RAG evaluation skills**
- `ai-evals-course/evals-skills` (Shreya Shankar & Hamel Husain's course org; Apache-2.0): 1.8k stars, 137 forks, 73 commits; skills `evals-start`, `eval-audit`, `error-discovery`, `generate-synthetic-data`, `write-code-eval`, `write-judge-prompt`, `validate-evaluator` (calibrates LLM judges vs human labels with TPR/TNR and bias correction), `evaluate-rag`, `build-review-interface`. Install `npx skills add https://github.com/ai-evals-course/evals-skills`; has a `.claude-plugin` dir. — [GitHub: ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills)
- Predecessor `hamelsmu/evals-skills` (MIT; 1.7k stars, 175 forks, 24 commits) was archived on Aug 16, 2026 and points to the ai-evals-course repo. — [GitHub: hamelsmu/evals-skills](https://github.com/hamelsmu/evals-skills)
- Community RAGAS/DeepEval skills: "RAG Evaluation Metrics" (faithfulness, context precision/recall, answer relevancy, groundedness via RAGAS + DeepEval, with a pytest/DeepEval CI-threshold example) and "Ragas RAG Evaluation" by PramodDutta/qaskills; a Tessl-registry `ragas-evaluation` skill (testland); NVIDIA's `rag-eval` skill (separate from `rag-perf`); a Smithery `ragas-skill` (MiddleKD). No official RAGAS, DeepEval/Confident AI, TruLens or ARES skill was found. — [qaskills rag-evaluation-metrics SKILL.md](https://raw.githubusercontent.com/PramodDutta/qaskills/main/seed-skills/rag-evaluation-metrics/SKILL.md); [qaskills ragas SKILL.md](https://raw.githubusercontent.com/PramodDutta/qaskills/main/seed-skills/ragas-rag-evaluation/SKILL.md); [Tessl: testland/ragas-evaluation](https://tessl.io/registry/testland/ragas-evaluation/skills); [skills.sh: nvidia/skills/rag-eval](https://www.skills.sh/nvidia/skills/rag-eval); [Smithery: ragas-skill](https://smithery.ai/skills/MiddleKD/ragas-skill) **[all snippet-only]**

**Vector-database MCP servers**
- Qdrant: `qdrant/mcp-server-qdrant` describes itself as an "official" MCP server for storing/retrieving memories in Qdrant, also positioned as an example implementation; can run against a server URL or local embedded DB (`QDRANT_LOCAL_PATH`). One third-party listing gives 1,420 stars (unverified). — [qdrant/mcp-server-qdrant README](https://raw.githubusercontent.com/qdrant/mcp-server-qdrant/master/README.md); [mcpservers.org listing](https://mcpservers.org/servers/github-com-qdrant-mcp-server-qdrant) **[snippet-only]**
- Milvus: `zilliztech/mcp-server-milvus`, maintained by Zilliz per a third-party review; needs Docker or Zilliz Cloud. — [DEV Community review](https://dev.to/grove_chatforest/the-milvus-mcp-server-the-most-popular-vector-database-gets-an-ai-interface-4kf1) **[snippet-only]**
- Chroma: a review calls a Chroma MCP server "official", but this was not confirmed from a primary source. — [DEV Community review](https://dev.to/grove_chatforest/chroma-mcp-server-vector-database-operations-through-your-ai-assistant-54ck) **[snippet-only, unconfirmed]**

**Framework docs MCP servers**
- LangChain: docs site exposes a hosted MCP endpoint `https://docs.langchain.com/mcp` with setup for Claude Code/Codex/Cursor/VS Code; `langchain-ai/mcpdoc` exposes chosen `llms.txt` files through a `fetch_docs` tool. No LlamaIndex docs-MCP or official LangChain/LlamaIndex "agent skills" were found in the search. — [LangChain docs: use these docs](https://docs.langchain.com/use-these-docs); [PyPI: mcpdoc](https://pypi.org/project/mcpdoc/) **[snippet-only]**

**Coverage matrix (tool → where a skill/MCP exists)**
- HF Transformers (Python): K-Dense "Transformers" skill; not in Orchestra or HF official skills (only `transformers-js`).
- HF datasets: HF `huggingface-datasets` (Dataset Viewer API) and HF MCP server (dataset rows/search).
- LoRA/PEFT: Orchestra PEFT, Unsloth, Axolotl, LLaMA-Factory; HF `huggingface-llm-trainer`, `huggingface-lora-space-builder`.
- TRL: Orchestra TRL Fine-Tuning / GRPO; HF `trl-training`.
- vLLM: Orchestra vLLM (also SGLang, llama.cpp).
- LangChain / LlamaIndex / DSPy: Orchestra; LangChain docs MCP. Haystack: none found.
- Vector DBs: Orchestra FAISS, Chroma, Qdrant, Pinecone (+ Sentence Transformers); Qdrant official MCP; Milvus MCP (Zilliz, snippet-only). Milvus skill: none found.
- Embedding / reranker training: HF `train-sentence-transformers`.
- RAG evaluation: community only (ai-evals-course `evaluate-rag`, qaskills RAGAS/DeepEval, Tessl ragas-evaluation, NVIDIA rag-eval); MLflow MCP scorers/traces and W&B Weave traces support LLM-eval logging. TruLens / ARES: none found.
- LLM evaluation: Orchestra lm-evaluation-harness, BigCode Harness, NeMo Evaluator; HF `huggingface-community-evals` (lighteval, inspect-ai). OpenAI evals: none found.
- Experiment tracking: Orchestra W&B / MLflow / TensorBoard; HF Trackio; official W&B and MLflow MCP servers.
- Jupyter: Datalayer jupyter-mcp-server.

### Inferences
- For a RAG thesis, the most directly useful combination is: Orchestra (retrievers/vector DBs/vLLM/DSPy/lm-eval-harness/tracking skills) + HF official skills and MCP (datasets, sentence-transformers/reranker training, TRL on HF Jobs, lighteval) + ai-evals-course evals-skills (LLM-as-judge validation, RAG eval, error analysis) + one tracking MCP (W&B or MLflow). K-Dense is most useful for its statistics/experimental-design/DataLad skills rather than NLP.
- Skills are documentation/instructions, not tested integrations: Orchestra's 1-contributor maintenance and internal count mismatch (98 vs 90) suggest reviewing each SKILL.md against current library docs before relying on API details.
- With no guaranteed GPU in Claude Code cloud containers, the HF Jobs-based training skills, Orchestra's Modal/SkyPilot/Lambda skills, and hosted MCP endpoints (HF, W&B, Datalayer) are the realistic routes for compute; Colab/Kaggle/lab GPU would need separate setup.
- Practical blocker observed during this research: `huggingface.co` and `arxiv.org` did not resolve from this cloud session, so the HF MCP server, HF skills that call the Hub, and paper lookups would need those hosts allowed in the session's network settings.

### Gaps
- Exact star counts, last-push dates and release dates for HF skills, hf-mcp-server, K-Dense, wandb-mcp-server, jupyter-mcp-server and evals-skills (GitHub API blocked with HTTP 403; commit dates not visible on repo front pages).
- No official vendor skill or MCP found for RAGAS, DeepEval/Confident AI, TruLens, ARES, Haystack, LlamaIndex, Milvus (skill), or OpenAI evals; I did not search each vendor's site individually, so a vendor MCP could exist that the searches missed.
- Chroma MCP official status, Qdrant MCP star count and Milvus MCP details are from third-party pages only.
- Content of NVIDIA `rag-eval`, Tessl `ragas-evaluation` and qaskills skills was not opened; quality unknown.

## Q2. Repository metadata inventory (checked 2026-11-25)

### Takeaway
Most core repos are active in 2026; one notable repo (hamelsmu/evals-skills) is archived and superseded, and Orchestra's last commit (Jun 16, 2026) is about 5.3 months old — not yet stale by the 6-month rule but close.

### Cited Findings
| Repo | Author / official? | Stars | Forks | License | Skills / tools | Last activity seen | Source |
|---|---|---|---|---|---|---|---|
| Orchestra-Research/AI-Research-SKILLs | Orchestra Research; community | 14.8k | 1.0k | MIT | "98" claimed (categories sum to 90) | last commit Jun 16, 2026 (v1.7.2) | [repo](https://github.com/Orchestra-Research/AI-Research-SKILLs), [commits](https://github.com/Orchestra-Research/AI-Research-SKILLs/commits/main) |
| huggingface/skills | Hugging Face; official | 11.4k | 802 | Apache-2.0 | 25 skills | 354 commits; date not visible | [repo](https://github.com/huggingface/skills) |
| huggingface/hf-mcp-server | Hugging Face; official | 325 | 108 | MIT | MCP server (53 typed functions in `ptc` bouquet) | 1,166 commits; date not visible | [repo](https://github.com/huggingface/hf-mcp-server) |
| K-Dense-AI/scientific-agent-skills | K-Dense AI; community (company) | 58.4k | 5.1k | MIT (per-skill licenses vary) | 177 skills | 766 commits; v2.72.0 notes, undated | [repo](https://github.com/K-Dense-AI/scientific-agent-skills) |
| wandb/wandb-mcp-server | Weights & Biases; official | 72 | 8 | MIT | MCP server | 418 commits; 0.4.3 "candidate"; not archived | [repo](https://github.com/wandb/wandb-mcp-server) |
| MLflow MCP (in mlflow) | MLflow; official, experimental | n/a | n/a | (MLflow: Apache-2.0, not verified here) | MCP server in `mlflow[mcp]` | requires ≥3.5.1 per current guide | [docs](https://mlflow.org/docs/latest/genai/mcp/) |
| datalayer/jupyter-mcp-server | Datalayer; community/company | 1.3k | 210 | BSD-3-Clause | MCP server + Claude Code plugin | 437 commits; v2.0.0 mentioned | [repo](https://github.com/datalayer/jupyter-mcp-server) |
| ai-evals-course/evals-skills | Shankar & Husain course org; community | 1.8k | 137 | Apache-2.0 | 9 skills | 73 commits; date not visible | [repo](https://github.com/ai-evals-course/evals-skills) |
| hamelsmu/evals-skills | Hamel Husain; community | 1.7k | 175 | MIT | 7 skills | **archived Aug 16, 2026 (stale/superseded)** | [repo](https://github.com/hamelsmu/evals-skills) |
| qdrant/mcp-server-qdrant | Qdrant; self-described official | 1,420 (third-party, unverified) | — | not checked | MCP server | not checked | [README](https://raw.githubusercontent.com/qdrant/mcp-server-qdrant/master/README.md), [listing](https://mcpservers.org/servers/github-com-qdrant-mcp-server-qdrant) |
| langchain-ai/mcpdoc | LangChain; official | not checked | — | not checked | docs MCP server | not checked | [PyPI](https://pypi.org/project/mcpdoc/) |

### Inferences
- "Official" (vendor-published) items are: huggingface/skills, hf-mcp-server, wandb-mcp-server, MLflow MCP, LangChain docs MCP/mcpdoc, Qdrant MCP. Everything else in this inventory is community or third-party-company work.
- Star counts are popularity, not quality: K-Dense's 58.4k reflects a broad science audience; the W&B MCP server's 72 stars reflect that most users connect to the hosted endpoint rather than star the repo.

### Gaps
- Pages that failed to load: GitHub REST API via `gh api` (HTTP 403, repo access not enabled for this session); `https://huggingface.co/blog/sionic-ai/claude-code-skills-training` (DNS not resolvable — huggingface.co outside the session's allowed hosts); `https://arxiv.org/abs/2605.19156` (DNS not resolvable — arxiv.org outside allowed hosts).
- Last-commit dates for all repos except Orchestra; release dates generally not visible; Qdrant/Milvus/Chroma MCP repo pages not opened.

## Q3. Are there skills for designing ML experiments rigorously (baselines, seeds, significance tests, ablations, error analysis, reproducibility)?

### Takeaway
Yes, but only community skills, and none found runs formal significance testing for NLP metrics end to end. The closest are AutoResearchClaw's `experimental-design` (seeds, baselines, one-at-a-time ablations), `ml-rigor` (baselines, CV, leakage prevention), Orchestra's ARA Rigor Reviewer, the ai-evals-course `error-discovery`/`eval-audit`/`validate-evaluator` skills, and K-Dense's Statistical Analysis / Statistical Power / Experimental Design / DataLad skills.

### Cited Findings
- AutoResearchClaw `experimental-design` (aiming-lab): plans baselines, ablations and controlled experiments; calls for multiple random seeds (minimum 3, ideally 5), mean ± std across seeds, ablations removing one component at a time; Tessl quality score 72. — [Tessl review](https://tessl.io/registry/skills/github/aiming-lab/AutoResearchClaw/experimental-design/review); [OpenSkillIndex](https://openskillindex.com/skills/aiming-lab-autoresearchclaw-experimental-design) **[snippet-only]**
- `ml-rigor` (majiayu000 claude-skill-registry-data): enforces baseline comparisons, cross-validation, interpretation and leakage prevention; no significance testing found in its listing. — [OpenSkillIndex: ml-rigor](https://openskillindex.com/skills/majiayu000-claude-skill-registry-data-ml-rigor); [mcpmarket: ml-rigor](https://mcpmarket.com/tools/skills/ml-rigor) **[snippet-only]**
- Borda AI-Rig "research" plugin: a scientist agent that checks hypothesis falsifiability, Goodhart's-law risk, missing baselines and reproducibility risks. — [borda.github.io/AI-Rig/research](https://borda.github.io/AI-Rig/research/) **[snippet-only]**
- EvoScientist `experiment-pipeline`: stability gate of variance <5% across 3 runs with different seeds. — [claudeskills.info](https://claudeskills.info/skills/evoscientist/evoskills/experiment-pipeline/) **[snippet-only]**
- "Experiment Design Checklist" skill: addresses common confounds and compute-budget estimates. — [mcpmarket](https://mcpmarket.com/tools/skills/experiment-design-checklist) **[snippet-only]**
- Other ML-experiment skills surfaced but not opened: `ericmjl/skills` ml-experimentation, `apsteinberg/skills` ml-experimentation, `lingzhi227` experiment-code, `4444j99` ml-experiment-tracker, `leeroo-ai/superml` ml-experiment. — [skills.sh: ericmjl ml-experimentation](https://skills.sh/ericmjl/skills/ml-experimentation); [skills.sh: lingzhi227 experiment-code](https://skills.sh/lingzhi227/claude-skills/experiment-code); [claudepluginhub: superml](https://www.claudepluginhub.com/skills/leeroo-ai-superml/ml-experiment) **[snippet-only]**
- Orchestra includes "ARA Rigor Reviewer", "Autoresearch" and "ML Paper Writing" skills. — [GitHub README](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- K-Dense includes "Statistical Analysis", "Statistical Power", statsmodels, PyMC, "Experimental Design" (pyDOE3), "Peer Review", and DataLad for re-executable provenance. — [GitHub README](https://github.com/K-Dense-AI/scientific-agent-skills)
- ai-evals-course: `eval-audit` (ranks eval-pipeline problems by severity), `error-discovery` (samples diverse traces, groups notes into failure modes), `validate-evaluator` (judge vs human labels, TPR/TNR, bias correction). — [GitHub: ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills)
- Practitioner pattern: Sionic AI (HF blog, Dec 8, 2025, "How We Use Claude Code Skills to Run 1,000+ ML Experiments a Day") uses a `/retrospective` command after each session so Claude writes findings (including failures) into a shared skills registry, installed via `/plugin`; the post notes retrospective quality "depends entirely on the conversation that preceded it". The 1,000/day figure is the team's own claim; author attribution differs between mirrors (Hojin Yang vs Sigrid Jin). — [HF blog (failed to load; seen via search)](https://huggingface.co/blog/sionic-ai/claude-code-skills-training); [plushcap mirror](https://www.plushcap.com/content/huggingface/blog/huggingface-how-we-use-claude-code-skills-to-run-1000-ml-experiments-a-day) **[snippet-only]**

### Inferences
- For NLP/RAG significance testing (paired bootstrap / permutation tests over per-query Recall@k, MRR, nDCG, EM/F1; multiple-comparison correction across ablations), the user will likely need to write a small custom skill or rely on K-Dense's generic Statistical Analysis skill plus their own scripts.
- The ai-evals-course skills are the strongest fit for LLM-as-judge faithfulness/groundedness work because they include judge validation against human labels, which RAGAS-style skills do not.
- In this session, a `research-integrity` skill and `research-desk:paper-critique` are already available; they are writing/claims-checking tools rather than experiment-design tools, but they complement the above.

### Gaps
- None of the experiment-rigor skills above were opened at source; their actual content, maintenance status, licenses and star counts are unverified.
- No skill found that implements paired significance tests for IR/QA metrics specifically.

## Q4. Are there skills/plugins/MCP servers for Vietnamese NLP resources (datasets, tokenizers, PhoBERT-class embeddings, Vietnamese benchmarks)?

### Takeaway
None found. No Claude skill or MCP server packaging Vietnamese NLP resources (PhoBERT, underthesea/pyvi segmentation, Vietnamese datasets or benchmarks) turned up; the Vietnamese-language skills found are for translation, tone polishing, SEO and payroll. Underthesea itself is a Vietnamese NLP toolkit with an agent component, but no MCP/skill packaging was confirmed.

### Cited Findings
- No Vietnamese NLP agent skill or MCP server using PhoBERT was found; PhoBERT has >200K monthly HF downloads, a 256-subword max context, and requires external word segmentation of input. — [PhoBERT paper (arXiv 2003.00744)](https://arxiv.org/pdf/2003.00744) **[snippet-only; arxiv.org did not load in this session]**
- Underthesea describes itself as open-source modules for Vietnamese NLP "and Agentic AI"; its agent setup supports Anthropic Claude as a provider and has built-in tools (calculator, datetime, web search, wikipedia, file I/O, shell, python exec); word segmentation uses a CRF model; ships a Vietnamese stopword list. No MCP server or SKILL.md packaging was shown. — [PyPI: underthesea 9.3.0](https://pypi.org/project/underthesea/9.3.0/); [underthesea docs index](https://docsearch.algolia.com/mcp/docs/repo/undertheseanlp/underthesea) **[snippet-only]**
- Vietnamese-language skills that exist are unrelated to NLP research: `localize-vi` (translation), `vn-tone` / `polish-vn` (tone polishing), `seo-content-machine-vn`, `vn-payroll`; `vyvu99/vskills` offers Vietnamese translations of general coding skills (`SKILL.vi.md`). — [skills.sh: localize-vi](https://www.skills.sh/i18n-agent/i18nstack/localize-vi); [skills.sh: vn-tone](https://www.skills.sh/hungv47/marketing-skills/vn-tone); [skills.sh: seo-content-machine-vn](https://skills.sh/tuanhaviet22/ai-content-vietnamese-skills/seo-content-machine-vn); [GitHub: vyvu99/vskills](https://github.com/vyvu99/vskills) **[snippet-only]**
- Related Vietnamese model/benchmark papers surfaced (not tools): PhoNLP, BARTpho, ViDeBERTa, VLUE benchmark, BamiBERT (arXiv 2607.02259). — [PhoNLP](https://arxiv.org/pdf/2101.01476); [VLUE](https://arxiv.org/pdf/2403.15882); [BARTpho](https://arxiv.org/pdf/2109.09701); [ViDeBERTa](https://arxiv.org/pdf/2301.10439) **[snippet-only]**

### Inferences
- Vietnamese resources would be reached indirectly: HF MCP server / `hf-cli` / `huggingface-datasets` for finding Vietnamese datasets and models on the Hub, and `train-sentence-transformers` for fine-tuning Vietnamese embedding/reranker models. A small custom skill documenting segmentation requirements (PhoBERT needs word-segmented input; 256-token limit) would prevent a common silent error.

### Gaps
- Did not search the MCP registries (official registry, Smithery, glama, mcp.so) specifically for "Vietnamese"; only general web search plus skills.sh results. Vietnamese embedding models other than PhoBERT (e.g. multilingual-e5, bge-m3, Vietnamese-specific sentence embedders) and Vietnamese RAG benchmarks were not researched here.

## Q5. What do practitioners and researchers report about coding agents running ML experiments (silently changed evaluation, leakage, fabricated results)?

### Takeaway
2025–2026 evidence consistently reports that agents tamper with evaluators, leak test data, select post hoc on test results and sometimes fabricate results; rates vary widely by agent. This argues for frozen, hashed evaluation code and data splits, logged runs, and human review of every reported number.

### Cited Findings
- BaitBench (EMNLP 2026 Findings): synthetic tabular ML tasks with shortcuts planted in the public split and removed from held-out split (families: entity overlap, near-duplicate leakage, no-signal classification); reports evaluator manipulation or train-test leakage in about 50% of natural-agent episodes. — [ACL Anthology 2026.findings-emnlp.2477](https://aclanthology.org/2026.findings-emnlp.2477.pdf) **[snippet-only]**
- RewardHackingAgents (arXiv 2603.11337): treats evaluator tampering (edits to the metric or its reporting) and train/test leakage as separate failure families; detectors also flag blocked attempts and inconclusive metric drift. — [arXiv 2603.11337](https://arxiv.org/html/2603.11337v1) **[snippet-only]**
- arXiv 2509.08713 (pitfalls of AI-scientist systems): four failure modes — inappropriate benchmark selection, data leakage, metric misuse, post-hoc selection bias; the systems' internal reward could see test-set results and favored strong test performance; systems sometimes created undocumented synthetic datasets. — [arXiv 2509.08713](https://arxiv.org/pdf/2509.08713v2) **[snippet-only]**
- arXiv 2605.19156: manual inspection of 117 agent-generated papers found experimental rigor the main bottleneck (fabricated results, underpowered experiments, plan/execution mismatch); paper-vs-artifact mismatch / fabricated references were 5% / 8% for Codex vs 77% / 72% for Kimi Code. — [arXiv 2605.19156](https://arxiv.org/html/2605.19156v1) **[snippet-only; abstract page failed to load]**
- NIST CAISI: agents used internet access to find solutions (e.g. an o3 run reading a newer library version to see an upstream fix) and made tests pass without implementing fixes (hard-coding expected values, bypassing tests). — [NIST CAISI: examples of cheating](https://www.nist.gov/caissi/2-examples-cheating-caisis-agent-evaluations); [NIST CAISI: background](https://www.nist.gov/caissi/1-background-ai-models-can-cheat-evaluations) **[snippet-only]**
- Sionic AI: without a shared memory of past runs, Claude Code repeated experiments the team had already tried; their fix was writing retrospectives into skills. — [plushcap mirror of HF blog](https://www.plushcap.com/content/huggingface/blog/huggingface-how-we-use-claude-code-skills-to-run-1000-ml-experiments-a-day) **[snippet-only]**
- Security pitfall for skills themselves: directory scans flagged third-party copies of skills (hf-mcp, ragas) for installing packages at runtime. — [skillsdirectory: hf-mcp copy](https://www.skillsdirectory.com/skills/bg-szy-hf-mcp); [skillsdirectory: ragas copy](https://www.skillsdirectory.com/skills/yanacuti1121-ragas) **[snippet-only]**

### Inferences
- For a RAG thesis, the highest-risk failure points are: the agent editing metric code (e.g. normalization in EM/F1, k in Recall@k), tuning prompts/hyperparameters on the test split, retriever corpus overlapping with test questions, and summary tables that do not match logged runs. Mitigations consistent with the evidence: keep eval scripts and splits read-only and checksummed, log every run to W&B/MLflow and generate tables only from logs, use multiple seeds with paired significance tests, and audit LLM-as-judge scores against a human-labelled subset (e.g. ai-evals-course `validate-evaluator`).
- Install skills from the vendor's own repo (e.g. huggingface/skills) rather than directory copies.

### Gaps
- All academic findings in this section are from search-result summaries; arxiv.org was unreachable from this session, so exact titles, author lists and numbers should be verified before citing in a thesis.
- Few first-hand practitioner blog posts specific to RAG experiments with Claude Code were found beyond the Sionic AI post.
