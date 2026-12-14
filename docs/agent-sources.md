# Nguồn tham khảo khi dựng thesis agent

Tài liệu này liệt kê mọi repo và tài liệu đã dùng hoặc đã cân nhắc khi dựng agent luận văn NLP/LLM/RAG trong repo `agent-researcher-nlp` (agent bản 0.4.0). Nó dành cho người hoặc phiên Claude phát triển agent: biết phần nào lấy từ đâu, ở commit nào, giấy phép gì, phần nào cố ý bỏ, và vì sao.

Số sao và ngày hoạt động lấy từ khảo sát ngày 25/11/2026 trong `reports/Skill Claude nghiên cứu học thuật.md`; các con số có thể đã thay đổi.

## 1. Đã vendor (mã nằm trong repo)

Bốn repo, mỗi repo ghim ở một commit. Chi tiết từng skill (đường dẫn upstream, file bị bỏ) nằm trong `.claude/skills/.vendored.json`; các thay đổi và bước rà soát bảo mật nằm trong `.claude/skills/VENDORED.md`; giấy phép nằm trong `THIRD_PARTY_NOTICES.md`.

| Repo | Commit | Giấy phép | Skill gốc → tên trong repo |
|---|---|---|---|
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | `773a52944ba4747a18bd4ae9ade53fff041adcbc` | MIT | brainstorming-research-ideas → `thesis-orc-brainstorming`; ml-paper-writing → `thesis-orc-ml-paper-writing` (chỉ giữ template ACL); faiss → `thesis-orc-faiss`; chroma → `thesis-orc-chroma`; qdrant-vector-search → `thesis-orc-qdrant`; sentence-transformers → `thesis-orc-sentence-transformers`; evaluating-llms-harness → `thesis-orc-lm-eval`; dspy → `thesis-orc-dspy` |
| [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c7572ed9e9339937adbfd7240ffeb` | Apache-2.0 | evaluate-rag, error-discovery, validate-evaluator, eval-audit, write-judge-prompt → `thesis-evals-*` |
| [Calix-L/awesome-latex-skills](https://github.com/Calix-L/awesome-latex-skills) | `7c29d3cd47d58aee62a271625eb7a79940030732` | MIT | latex-rescue, latex-polish, latex-fmt → `thesis-latex-*` |
| [rlancemartin/claude-diary](https://github.com/rlancemartin/claude-diary) (392 sao ngày 14/12/2026) | `af5f652a5c66f23354f64b5a55a39428fb695e55` | MIT | lệnh diary, reflect → `thesis-diary`, `thesis-reflect`; hook pre-compact → `.claude/hooks/diary_precompact.sh`. Dựa trên Generative Agents (Park và cs., UIST 2023, arXiv 2304.03442). Lưu vào `docs/memory/`, quy tắc học được chỉ ghi sau một lần duyệt gộp |

### Tham khảo ý tưởng, không chép mã

Đọc qua raw.githubusercontent.com ngày 14/12/2026. Không có file nào được chép vào repo, nên không cần kèm LICENSE; ghi ở đây để ghi công và để lần sau so lại.

| Repo | Commit đã đọc | Giấy phép | Mượn gì, dùng ở đâu |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | `522986dabe61efd8bee711a6ffe30df679cf6195` | MIT | `writing-plans`, `executing-plans`: task nhỏ có output kiểm được, tự rà kế hoạch trước khi đưa người dùng, ledger sống sót qua mất ngữ cảnh, ghi "ruling" thay vì lặng lẽ đổi kế hoạch → `thesis-plan`, `docs/progress.md` |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) (ARIS) | `6feafd21b230fa8cac0f48470e98218e5c90776a` | MIT | `idea-discovery`: thứ tự khảo sát → sinh ý tưởng → kiểm tính mới → phản biện → pilot, một file báo cáo duy nhất giữ cả ý tưởng bị loại, stage chỉ xong khi có artifact, checkpoint chờ người dùng như `AUTO_PROCEED=false` → Phase 1 của `thesis-workflow`, `templates/topic-candidates.md`, `check_progress.py` |

## 2. Plugin đồng bộ từ claude.ai (dùng, nhưng không nằm trong repo)

Các plugin này được bật trên tài khoản claude.ai và tự nạp vào mọi phiên. Repo chỉ tham chiếu chúng trong bảng định tuyến của `CLAUDE.md`.

| Plugin | Repo nguồn | Giấy phép | Dùng cho |
|---|---|---|---|
| research-desk | najikay/claude-research-skills | Apache-2.0 | `citation-check`, `research-litnote`, `paper-compare`, `related-work`, `paper-critique`, `llm-council`, `decision-matrix`, MCP reference-lookup (OpenAlex, arXiv) |
| research-integrity | ChaseHendrick/Research-Integrity | Apache-2.0 | Kiểm tuyên bố tính mới, "state of the art", số liệu công bố |
| engineering | anthropics/knowledge-work-plugins | Apache-2.0 | `architecture`, `testing-strategy`, `debug`, `code-review` |
| anthropic-skills | Anthropic (claude.ai) | Source-available | `docx`, `pdf`, `pptx`, `xlsx`, `deep-research`, `skill-creator`. Không vendor vì giấy phép không cho phân phối lại |

Tắt trong repo qua `enabledPlugins` của `.claude/settings.json`:
- research-superpowers (leiverkus/research-superpowers): làm cho thần học và khảo cổ, tạo entry point cạnh tranh với `/thesis-workflow`.
- learning-framework, product-management: lệch chuyên ngành, tốn ngân sách mô tả skill.

## 3. Công cụ cài qua setup script của môi trường cloud

| Công cụ | Repo nguồn | Giấy phép | Ghi chú |
|---|---|---|---|
| bibverify 0.5.0 (PyPI) | [Hylouis233/bibverify](https://github.com/Hylouis233/bibverify) | MIT | Kiểm `refs/refs.bib` lần thứ hai. Cài vào venv `/opt/bibverify`, vì `setuptools` hệ thống không build được `bibtexparser`. Cấu hình `refs/bibverify.json` chỉ bật Crossref, OpenAlex, Semantic Scholar, arXiv. DBLP bị tắt vì dblp.org trả trang chống bot |

## 4. Đề xuất, chưa cài (người dùng tự bật khi cần)

| Thành phần | Repo nguồn | Giấy phép | Lý do chưa cài |
|---|---|---|---|
| HF skills và connector Hugging Face | huggingface/skills; huggingface/hf-mcp-server | Apache-2.0; MIT | Bật trên claude.ai khi cần datasets, mô hình, HF Jobs |
| arxiv-mcp-server | blazickjp/arxiv-mcp-server | Apache-2.0 | Đọc bài theo section; research-desk đã đủ cho tra cứu cơ bản |
| Theo dõi thí nghiệm | wandb/wandb-mcp-server, hoặc Trackio trong huggingface/skills | MIT; Apache-2.0 | Người dùng chưa chọn W&B hay Trackio |
| Zotero + Better BibTeX | Zotero; 54yyyu/zotero-mcp nếu cần truy vấn từ cloud | —; MIT | Chạy trên máy người dùng, tự xuất vào `refs/refs.bib` |

## 5. Ứng viên bổ sung sau (P2 trong báo cáo)

| Repo | Giấy phép | Có thể dùng cho |
|---|---|---|
| wanshuiyin/Auto-claude-code-research-in-sleep (ARIS) | MIT | `novelty-check`, `citation-audit`. Chỉ dùng với `AUTO_PROCEED=false`. Cấu trúc `idea-discovery` đã được mượn ý (mục 1) |
| Master-cai/Research-Paper-Writing-Skills | MIT | Viết bài báo tách ra từ luận văn |
| Spark-To-Paper-Skills/paperjury | MIT | Kiểm tra kỹ trước bảo vệ, tắt auto-patch |
| Gabberflast/academic-pptx-skill; zouchenzhen/thesis-defense-pptx-skill; Noi1r/beamer-skill | MIT; Apache-2.0; MIT | Slide bảo vệ |
| Mangluu/overleaf-comments-export; ghostiee-11/overleaf-mcp | MIT | Đồng bộ với Overleaf |
| openags/paper-search-mcp | MIT | Tìm bài trên hơn 20 nguồn, có dblp và OpenReview. Không bật connector Sci-Hub |
| poemswe/co-researcher (`systematic-review`) | MIT | Chỉ khi luận văn có chương tổng quan hệ thống |
| anthropics/life-sciences (`scientific-problem-selection`) | chưa kiểm | Chọn bài toán nghiên cứu |

## 6. Đã khảo sát, cố ý không dùng

| Repo | Lý do |
|---|---|
| Imbad0202/academic-research-skills (ARS) | CC BY-NC 4.0; trùng với research-desk và research-integrity; không chạy thí nghiệm |
| K-Dense-AI/scientific-agent-skills | 177 skill thiên về khoa học tự nhiên, không có NLP/RAG; vượt ngân sách mô tả skill |
| Orchestra `0-autoresearch-skill`, SakanaAI/AI-Scientist-v2, karpathy/autoresearch | Thiết kế tự động hoàn toàn, không hợp quy trình luận văn; Snyk xếp `autoresearch` mức "Critical" |
| Yuan1z0825/nature-skills, WUBING2023/PaperSpine, google-deepmind/science-skills | Lệch chuyên ngành (văn phong Nature, AI-for-science, sinh học) |
| Galaxy-Dawn/claude-scholar, aiming-lab/AutoResearchClaw | Chưa đọc kỹ; phần hữu ích trùng với những gì đã có |
| Công cụ cào Google Scholar, libgen-mcp, skill "humanizer" | Bị khóa IP, vi phạm quy định nguồn tài liệu, hoặc trái nghĩa vụ khai báo dùng AI |

### Khảo sát tích luỹ tri thức cho agent (14/12/2026)

Chọn claude-diary (mục 1). Số sao đọc từ trang GitHub, số trích dẫn từ OpenAlex, metadata paper từ arXiv, cùng ngày. Các phương án bị loại:

| Nguồn | Giấy phép | Lý do không dùng |
|---|---|---|
| ACE, Agentic Context Engineering (ICLR 2026, arXiv 2510.04618); repo ace-agent/ace `82709de050e1db6e6ef2f07bcb0393560b94992a` | Apache-2.0 | Chạy Reflector và Curator sau mỗi task, nạp cả playbook vào mọi phiên: tốn token với gói Pro; phải tự port prompt sang skill |
| BayramAnnakov/claude-reflect `b6c42326903af3dd2bf3772b979730a44d8548ca` (2,0k sao) | MIT | Lệnh `/reflect` dài 1.536 dòng, 4 hook chạy mỗi lượt; hàng đợi nằm ở `~/.claude`, mất khi container cloud bị thu hồi; không dựa trên paper |
| ARIS `/meta-optimize` + `/meta-apply` `676f77f0b4bb0d6e76a9188517f550d60fe4b1e6` | MIT | Cần reviewer Codex chéo mô hình và ít nhất 5 lượt chạy có log; quá nặng cho một người dùng |
| Reflexion (arXiv 2303.11366), ExpeL (arXiv 2308.10144), Voyager (arXiv 2305.16291) | — | Mã benchmark nghiên cứu, không cắm được vào Claude Code; ý tưởng insight của ExpeL đã có trong ACE |
| obra/superpowers | MIT | Không có cơ chế tích luỹ bài học giữa các phiên |

## 7. Chuẩn và phương pháp (không phải repo)

| Tài liệu | Dùng ở |
|---|---|
| ACL Responsible NLP Checklist, mục A–E (https://aclrollingreview.org/responsibleNLPresearch/) | `thesis-checklist`, `thesis-exp-auditor` |
| NeurIPS Paper Checklist (https://neurips.cc/public/guides/PaperChecklist) | `thesis-checklist` |
| REFORMS (arXiv 2308.07832, https://reforms.cs.princeton.edu/) | `thesis-checklist` |
| Design Science Research Methodology (DSRM) | Khung 7 giai đoạn của `thesis-workflow` |
| Agent Skills standard (frontmatter `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) | Mọi `SKILL.md` trong repo |

## 8. Phần tự viết (không có upstream)

- `CLAUDE.md`: orchestrator, 7 quy tắc nền, bảng định tuyến skill.
- Skill: `thesis-workflow` (kèm `templates/topic-memo.md`, `templates/topic-candidates.md`), `thesis-plan` (kèm `scripts/check_progress.py`), `thesis-checklist`, `thesis-significance` (kèm `scripts/paired_test.py`), `thesis-vi-nlp`.
- Subagent: `thesis-lit-scout`, `thesis-exp-auditor`, `thesis-chapter-reviewer`.
- Hook: `.claude/hooks/protect_frozen.py`.
- `scripts/install_agent.py`, `VERSION`, `CHANGELOG.md`, `RELEASING.md` (bản 0.4.0).
- `docs/memory/learned-rules.md` (file khung cho `thesis-reflect`).

## 9. Khi thêm hoặc cập nhật nguồn

1. Giấy phép: MIT và Apache-2.0 dùng được (Apache cần kèm LICENSE, giữ NOTICE, ghi rõ file đã sửa). Tránh CC BY-NC và AGPL. Không vendor skill source-available của Anthropic.
2. Rà soát bảo mật như mục "Review done before vendoring" trong `.claude/skills/VENDORED.md`: frontmatter, lệnh mạng, đường dẫn credential, `eval`/`exec`/`subprocess`, ký tự Unicode ẩn. Khi cập nhật, diff với commit cũ và đọc từng dòng thay đổi.
3. Đặt tên có tiền tố `thesis-`, ghim commit, cập nhật `.vendored.json`, `VENDORED.md` và `THIRD_PARTY_NOTICES.md`.
4. Tăng `VERSION` và ghi `CHANGELOG.md` theo `RELEASING.md`.
5. Chú ý ngân sách mô tả skill: mỗi skill thêm vào làm dài phần mô tả nạp sẵn ở mọi phiên. Skill ít dùng có thể để `name-only` trong `skillOverrides`.
