# Workspace nghiên cứu luận văn thạc sĩ: NLP / LLM / RAG

Repo này là workspace Claude Code cho một luận văn thạc sĩ Khoa học máy tính về NLP, LLM và RAG. Mục tiêu là để mọi câu, mọi con số và mọi trích dẫn trong luận văn đều truy ngược được về một quyết định, một nguồn đã tra cứu, hoặc một lần chạy đã lưu.

File điều phối duy nhất là [`CLAUDE.md`](CLAUDE.md). Claude đọc file này đầu mỗi phiên. Khi một skill hay plugin nói khác `CLAUDE.md`, Claude làm theo `CLAUDE.md`.

## Bắt đầu

1. Mở một phiên Claude Code trong repo này, trên cloud hoặc trên máy.
2. Gõ `/thesis-workflow`. Skill này đọc trạng thái repo, cho biết bạn đang ở giai đoạn nào, cái gì chặn cổng ra, và 1–3 việc cụ thể tiếp theo.
3. Hỏi "lập kế hoạch giai đoạn này" hoặc "tuần này làm gì". Skill `thesis-plan` chia cổng ra thành task trong [`docs/progress.md`](docs/progress.md), đánh dấu `[~]` khi bắt đầu và `[x]` khi đã có output, và đọc lại file này đầu mỗi phiên.
4. Cứ hỏi bằng tiếng Việt như bình thường. Bảng định tuyến trong `CLAUDE.md` chọn skill phù hợp, nên bạn không cần nhớ tên skill.

## Dùng agent ở repo khác (ví dụ `lvts-research`)

Repo này vừa là workspace vừa là nơi phát triển agent. Một repo khác dùng agent bằng cách cài bản sao vào `.claude/` của nó:

```bash
# Từ thư mục repo dùng agent, khi cả hai repo nằm cạnh nhau
python3 ../agent-researcher-nlp/scripts/install_agent.py . --dry-run   # xem trước
python3 ../agent-researcher-nlp/scripts/install_agent.py .             # cài hoặc cập nhật
python3 ../agent-researcher-nlp/scripts/install_agent.py . --check     # so phiên bản
```

Installer chép skill, subagent, hook; đặt orchestrator ở `.claude/agent/CLAUDE.md` và thêm dòng `@.claude/agent/CLAUDE.md` vào `CLAUDE.md` của repo đích (phần còn lại của file đó là ghi chú riêng của dự án); gộp `.claude/settings.json` và `.gitignore`; tạo khung thư mục nếu chưa có. Danh sách file do agent quản lý nằm ở `.claude/agent/manifest.json`. File dự án tự tạo không bị ghi đè.

Phiên bản nằm ở [`VERSION`](VERSION), thay đổi từng bản ở [`CHANGELOG.md`](CHANGELOG.md). Đầu mỗi phiên ở repo dùng agent, Claude so bản đã cài với bản mới nhất, tóm tắt phần mới và hỏi trước khi cập nhật. Quy trình ra bản mới: [`RELEASING.md`](RELEASING.md).

## Bảy giai đoạn

| Giai đoạn | Cổng ra (tóm tắt) | Skill chính |
|---|---|---|
| 1. Chọn đề tài | `docs/topic-memo.md`, tuyên bố tính mới kèm danh sách tìm kiếm, pilot, ý kiến GVHD | khảo sát bối cảnh bằng `thesis-lit-scout`, `thesis-orc-brainstorming`, `research-desk:llm-council`, pilot, `research-desk:decision-matrix`; ghi vào `docs/topic-candidates.md` |
| 2. Tổng quan tài liệu | Log tìm kiếm, mỗi mục `refs.bib` được kiểm hai lần, chọn baseline có lý do | subagent `thesis-lit-scout`, `research-desk:research-litnote`, `research-desk:related-work` |
| 3. Đề cương | Giả thuyết kiểm chứng được, khai báo trước baseline, seed, phép kiểm định, compute; đóng băng `eval/` và `data/splits/` | `thesis-checklist`, `thesis-evals-*`, `thesis-significance` |
| 4. Thí nghiệm | Seed 42, mỗi cấu hình chạy một lần (quyết định tạm thời), kiểm định theo cặp, bảng sinh từ `exp/runs/`, auditor duyệt | `thesis-orc-*`, `thesis-vi-nlp`, subagent `thesis-exp-auditor` |
| 5. Viết | Mỗi chương qua `citation-check`, có mục Limitations, có bản nháp khai báo dùng AI | `thesis-orc-ml-paper-writing`, `thesis-latex-*` |
| 6. Phản biện | Bảng claim–evidence không còn dòng "unsupported" | subagent `thesis-chapter-reviewer`, `research-desk:paper-critique` |
| 7. Bảo vệ | Kiểm trích dẫn lần cuối, gói tái lập đã thử từ bản clone sạch | `anthropic-skills:pptx` |

Mỗi giai đoạn chạy thành task có checkpoint trong `docs/progress.md`; ở các checkpoint của giai đoạn 1, Claude dừng lại chờ bạn chọn. Chi tiết từng giai đoạn nằm ở [`.claude/skills/thesis-workflow/SKILL.md`](.claude/skills/thesis-workflow/SKILL.md). Bạn được phép bỏ qua một cổng; Claude sẽ ghi lý do vào `docs/decisions.md` thay vì chặn bạn.

## Bảy quy tắc nền

1. Quy trình là `/thesis-workflow`. Ba plugin `research-superpowers`, `learning-framework`, `product-management` bị tắt trong repo này.
2. Không trích dẫn theo trí nhớ. Mọi tài liệu tham khảo phải đến từ một lần tra cứu (arXiv, OpenAlex, Semantic Scholar, ACL Anthology) hoặc file bạn đưa.
3. Mọi con số báo cáo phải đến từ một lần chạy lưu trong `exp/runs/`. Số chưa chạy ghi là "chưa chạy".
4. Không tinh chỉnh trên tập test. `eval/` và `data/splits/` bị khóa ghi khi có file `FROZEN`.
5. Ghi lại mọi lần dùng AI tạo nội dung luận văn vào `docs/ai-use-log.md`.
6. Tuyên bố tính mới, "state of the art" và số liệu công bố đi qua `research-integrity`.
7. Công việc chạy theo kế hoạch trong `docs/progress.md`: đánh dấu task khi bắt đầu, và chỉ đánh dấu xong khi output đã có trong repo.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
|---|---|
| `CLAUDE.md` | File điều phối: quy tắc, bảng định tuyến skill |
| `.claude/skills/` | 5 skill tự viết (`thesis-workflow`, `thesis-plan`, `thesis-checklist`, `thesis-significance`, `thesis-vi-nlp`) và 16 skill vendor từ bên thứ ba |
| `.claude/agents/` | 3 subagent: `thesis-lit-scout`, `thesis-exp-auditor`, `thesis-chapter-reviewer` |
| `.claude/settings.json` | Tắt 3 plugin, ẩn bớt mô tả skill ít dùng, đăng ký hook khóa ghi |
| `.claude/hooks/protect_frozen.py` | Hook chặn sửa `eval/` và `data/splits/` khi đã đóng băng |
| `docs/` | Topic memo, `topic-candidates.md`, đề cương, `progress.md` (task và checkpoint), `decisions.md`, `ai-use-log.md` |
| `lit/` | `notes/<bibkey>.md` cho từng bài, `search-log.md` |
| `refs/refs.bib` | Thư mục tham khảo duy nhất |
| `exp/configs/`, `exp/runs/` | Cấu hình và kết quả từng lần chạy |
| `eval/`, `data/splits/` | Mã đánh giá và các split cố định |
| `thesis/` | Mã nguồn LaTeX của luận văn |
| `reports/`, `research_notes/` | Báo cáo khảo sát đã dùng để thiết kế workspace này (tài liệu nền, không phải nội dung luận văn) |

## Đóng băng tập đánh giá

Khi mã đánh giá và các split đã xong ở giai đoạn 3, tạo file `FROZEN`:

```bash
touch eval/FROZEN data/splits/FROZEN
```

Từ lúc đó Claude không sửa, xóa hay ghi đè được file nào trong hai thư mục này, kể cả qua `sed -i`, `rm`, `cp`, redirect `>`, `cd eval && ...` hay `git checkout`. Chạy mã đánh giá và ghi kết quả ra `exp/runs/` vẫn bình thường. Muốn mở khóa, chính bạn xóa file `FROZEN` và ghi lý do vào `docs/decisions.md`.

Hook này chặn sơ suất, không chặn người cố tình lách luật. Nó đọc lệnh shell theo heuristic, nên không thay được việc review.

## Kiểm định ý nghĩa thống kê

```bash
python3 .claude/skills/thesis-significance/scripts/paired_test.py \
  --a exp/runs/bm25/seed42.jsonl --b exp/runs/hybrid/seed42.jsonl --metric f1
```

Mỗi dòng JSONL có dạng `{"id": "q17", "f1": 0.83, "em": 1.0}`. Script trả về điểm trung bình hai hệ, chênh lệch, khoảng tin cậy 95% và p-value (approximate randomization hoặc paired bootstrap). Lệnh `paired_test.py holm 0.01 0.04 0.03` hiệu chỉnh Holm–Bonferroni khi so sánh nhiều cặp.

Script đã được kiểm trên dữ liệu tổng hợp: p-value khớp McNemar exact với metric nhị phân, và tỉ lệ bác bỏ dưới H0 là khoảng 5% như mong đợi. Hiện workspace chạy một seed (42) cho mỗi hệ, nên phần gộp nhiều seed (`aggregate_seeds()`) chưa dùng tới. Nếu sau này chạy nhiều seed, cần chọn cách gộp trước.

## Kiểm tra tài liệu tham khảo hai lớp

Lớp 1 là `research-desk:citation-check`, đối chiếu với OpenAlex và arXiv. Lớp 2 là `bibverify`, đối chiếu thêm Crossref và Semantic Scholar, so từng trường để bắt các tham chiếu "ghép" (tên bài có thật nhưng sai tác giả hoặc năm):

```bash
bibverify check refs/refs.bib -c refs/bibverify.json --dry-run
```

`--dry-run` không ghi file nào. Kết quả "ambiguous" nghĩa là bạn tự quyết, không cho tool tự sửa. `refs/bibverify.json` chỉ bật các nguồn hợp với NLP. DBLP bị tắt vì dblp.org chặn client tự động; PubMed và các nguồn y sinh cũng bị tắt.

## Skill bên thứ ba

16 skill vendor từ ba repo, mỗi repo ghim ở một commit, có tiền tố `thesis-` và kèm LICENSE:

| Nguồn | Giấy phép | Skill |
|---|---|---|
| Orchestra-Research/AI-Research-SKILLs | MIT | `thesis-orc-brainstorming`, `-ml-paper-writing`, `-faiss`, `-chroma`, `-qdrant`, `-sentence-transformers`, `-lm-eval`, `-dspy` |
| ai-evals-course/evals-skills | Apache-2.0 | `thesis-evals-evaluate-rag`, `-error-discovery`, `-validate-evaluator`, `-eval-audit`, `-write-judge-prompt` |
| Calix-L/awesome-latex-skills | MIT | `thesis-latex-rescue`, `-polish`, `-fmt` |

Chi tiết commit, phần đã sửa và cách cập nhật nằm ở [`.claude/skills/VENDORED.md`](.claude/skills/VENDORED.md); giấy phép ở [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Các plugin đồng bộ từ claude.ai (research-desk, research-integrity, engineering, anthropic-skills) không nằm trong repo. Danh sách đầy đủ mọi repo đã dùng, đã cân nhắc hoặc cố ý bỏ, kèm lý do, nằm ở [`docs/agent-sources.md`](docs/agent-sources.md).

## Việc chỉ bạn làm được

- **Hugging Face:** bật plugin `huggingface-skills` và connector Hugging Face trên claude.ai nếu cần datasets, mô hình hoặc HF Jobs.
- **arXiv MCP:** thêm `blazickjp/arxiv-mcp-server` trên claude.ai nếu muốn đọc bài theo section. Nếu không, research-desk vẫn tra được arXiv và OpenAlex.
- **Theo dõi thí nghiệm:** chọn W&B hoặc Trackio. Chưa có skill nào được vendor cho phần này.
- **Zotero:** cài Better BibTeX trên máy và cho nó tự xuất vào `refs/refs.bib`.
- **Khóa API:** khi chưa có khóa, Semantic Scholar hay trả lỗi 429 (quá giới hạn), nên nên xin một khóa miễn phí. Khóa OpenAlex và Semantic Scholar được lưu thành network secret của môi trường cloud qua form bảo mật khi Claude hỏi. Không bao giờ dán khóa vào chat hay commit vào repo, vì repo này public.
- **Môi trường cloud:** repo này có môi trường riêng `agent-researcher-nlp`, cho phép arXiv, OpenAlex, Semantic Scholar và Crossref; setup script cài `bibverify`. Muốn dùng Hugging Face hay Kaggle thì thêm host và khóa vào môi trường này khi cần.
- **GPU:** phiên cloud không có GPU. Job nặng chạy trên Kaggle hoặc GPU bạn chỉ định.

## Bảo mật

- Repo public: không commit khóa API, token, hay dữ liệu có giấy phép cấm phân phối lại.
- Skill bên thứ ba đã được quét trước khi vendor (không có `allowed-tools`, hook, lệnh shell nhúng hay ký tự Unicode ẩn). Khi cập nhật, làm lại bước quét này theo `VENDORED.md`.
