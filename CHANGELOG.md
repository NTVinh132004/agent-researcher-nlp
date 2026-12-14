# Changelog

Lịch sử thay đổi của thesis agent (orchestrator `CLAUDE.md`, skill, subagent, hook, settings). Mỗi bản có một mục; mục mới nằm trên cùng. Phiên Claude ở repo dùng agent đọc các mục nằm giữa bản đã cài (`.claude/agent/VERSION`) và bản mới nhất (`VERSION` ở repo agent) để biết có gì mới.

Mỗi mục gồm:
- **Thêm / Đổi / Bỏ / Sửa lỗi**: thay đổi, kèm tên skill hoặc file.
- **Ảnh hưởng tới repo dùng agent**: việc phiên ở repo đó cần làm sau khi cập nhật (chạy lại installer, sửa file của dự án, hỏi người dùng...). Ghi "Không" nếu không có.

Số phiên bản theo [SemVer](https://semver.org/lang/vi/): MAJOR khi quy tắc nền hoặc cấu trúc thư mục đổi theo cách làm repo dùng agent phải sửa tay; MINOR khi thêm skill, subagent, tính năng; PATCH khi sửa lỗi hoặc sửa chữ.

## [0.4.0] - 2026-12-14

### Thêm
- Skill `thesis-diary` (`/thesis-diary`): ghi nhật ký một phiên vào `docs/memory/diary/YYYY-MM-DD-session-N.md`, không hỏi người dùng gì. Vendor từ rlancemartin/claude-diary (MIT, commit `af5f652`), dựa trên Generative Agents (arXiv 2304.03442).
- Skill `thesis-reflect` (`/thesis-reflect`): đọc các nhật ký chưa xử lý, tìm mẫu lặp từ 2 phiên trở lên, đề xuất quy tắc ngắn cho `docs/memory/learned-rules.md`, người dùng duyệt gộp một lần. Không bao giờ sửa `CLAUDE.md` của agent.
- Hook `.claude/hooks/diary_precompact.sh` (PreCompact, `auto`): dặn bản tóm tắt khi nén ngữ cảnh giữ lại tư liệu cho nhật ký.
- `docs/memory/learned-rules.md`, `docs/memory/diary/`, `docs/memory/reflections/`: file khung, installer tạo nếu chưa có.
- Mục "Learning across sessions" và dòng định tuyến trong `CLAUDE.md`.

### Đổi
- `install_agent.py`: thêm dòng `@docs/memory/learned-rules.md` vào `CLAUDE.md` của repo đích cùng dòng nạp agent.
- `docs/agent-sources.md`: thêm claude-diary và bảng các phương án đã khảo sát rồi loại (ACE, claude-reflect, ARIS meta-optimize, Reflexion/ExpeL/Voyager).

### Ảnh hưởng tới repo dùng agent
- Chạy lại `install_agent.py`. Installer tạo `docs/memory/` và thêm dòng import vào `CLAUDE.md`; `learned-rules.md` thuộc dự án, không bị ghi đè lần sau.
- Cuối phiên có việc đáng kể, gõ `/thesis-diary`; vài tuần một lần gõ `/thesis-reflect`.

## [0.3.0] - 2026-12-14

### Thêm
- Skill `thesis-plan`: chia cổng ra của giai đoạn hiện tại thành task trong `docs/progress.md` (mỗi task có output và dòng "xong khi"), lập kế hoạch tuần, đánh dấu `[~]` khi bắt đầu, `[x]` chỉ khi output đã có, `[!]` bị chặn, `[-]` bỏ (kèm dòng trong `docs/decisions.md`). Có nhật ký chỉ ghi thêm và quy tắc đọc lại file đầu mỗi phiên.
- `thesis-plan/scripts/check_progress.py`: liệt kê task theo trạng thái và báo task đánh dấu xong mà file output không tồn tại (thư viện chuẩn, không mạng).
- `docs/progress.md`: file khung, installer tạo nếu repo đích chưa có.
- `thesis-workflow/templates/topic-candidates.md` và `templates/topic-memo.md`: mẫu cho giai đoạn 1.
- Quy tắc nền 7 trong `CLAUDE.md` và dòng định tuyến cho `thesis-plan`.

### Đổi
- `thesis-workflow` giai đoạn 1: khảo sát bối cảnh bằng `thesis-lit-scout` trước khi brainstorm, rồi shortlist kèm tìm công trình gần nhất, `llm-council`, pilot, `decision-matrix`. Có 3 checkpoint dừng chờ người dùng. Mọi ứng viên, kể cả bị loại, ghi trong `docs/topic-candidates.md`.
- `thesis-workflow`: đọc `docs/progress.md` khi xác định giai đoạn; mục mới "Planning and checkpoints".
- `docs/agent-sources.md`: thêm obra/superpowers và ARIS ở dạng tham khảo ý tưởng, ghim commit đã đọc.

### Sửa lỗi
- `thesis-orc-brainstorming` trỏ tới `scientific-skills:literature-review` (không tồn tại); nay trỏ tới `thesis-lit-scout`. Ghi trong `VENDORED.md`.

### Ảnh hưởng tới repo dùng agent
- Chạy lại `install_agent.py`. Installer tạo `docs/progress.md` nếu chưa có; file này thuộc dự án, không bị ghi đè lần sau.
- Nếu dự án đang ở giữa một giai đoạn, nhờ Claude "lập kế hoạch giai đoạn này" để chuyển việc đang làm vào `docs/progress.md`.

## [0.2.0] - 2026-12-11

### Thêm
- `VERSION` và `CHANGELOG.md`: agent có số phiên bản và lịch sử thay đổi.
- `scripts/install_agent.py`: cài hoặc cập nhật agent vào repo khác (ví dụ `lvts-research`). Chép skill, subagent, hook vào `.claude/`, đặt orchestrator ở `.claude/agent/CLAUDE.md` và nạp nó vào `CLAUDE.md` của repo đích bằng dòng `@.claude/agent/CLAUDE.md`, gộp `.claude/settings.json` và `.gitignore`, tạo khung thư mục (`docs/`, `lit/`, `refs/`, `exp/`, `eval/`, `data/splits/`, `thesis/`) nếu chưa có. `--check` so phiên bản, `--dry-run` chỉ in kế hoạch.
- `.claude/agent/manifest.json` ở repo đích: phiên bản, commit, ngày cài và danh sách file do agent quản lý. Khi cập nhật, file agent không còn dùng được xóa; file do dự án tự tạo không bao giờ bị ghi đè nếu không có `--force`.
- Mục "Agent version" trong `CLAUDE.md`: đầu phiên, Claude so phiên bản đã cài với bản mới nhất, tóm tắt CHANGELOG cho người dùng và hỏi trước khi cập nhật.
- `RELEASING.md`: quy trình ra bản mới.

### Đổi
- Ghi chú môi trường trong `CLAUDE.md` không còn gắn cứng với môi trường `agent-researcher-nlp`, để dùng được ở repo khác.

### Ảnh hưởng tới repo dùng agent
- Lần đầu: chạy `python3 ../agent-researcher-nlp/scripts/install_agent.py .` từ thư mục repo dùng agent, rồi commit.

## [0.1.0] - 2026-12-10

Bản đầu tiên, trước khi có cơ chế phiên bản (commit `a1c8d2e`).

### Thêm
- Orchestrator `CLAUDE.md`: 6 quy tắc nền, bảng định tuyến skill, mặc định thí nghiệm, cấu trúc thư mục.
- 4 skill tự viết: `thesis-workflow` (7 giai đoạn và cổng), `thesis-checklist`, `thesis-significance` (kèm `paired_test.py`), `thesis-vi-nlp`.
- 16 skill vendor có tiền tố `thesis-orc-`, `thesis-evals-`, `thesis-latex-` (xem `.claude/skills/VENDORED.md`).
- 3 subagent: `thesis-lit-scout`, `thesis-exp-auditor`, `thesis-chapter-reviewer`.
- Hook `protect_frozen.py`: khóa ghi `eval/` và `data/splits/` khi có file `FROZEN`.
- `refs/bibverify.json`: lớp kiểm tra tài liệu tham khảo thứ hai.
- Quyết định 2026-12-10: seed 42, mỗi cấu hình chạy một lần.

### Ảnh hưởng tới repo dùng agent
- Không (chưa có installer).
