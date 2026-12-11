# Changelog

Lịch sử thay đổi của thesis agent (orchestrator `CLAUDE.md`, skill, subagent, hook, settings). Mỗi bản có một mục; mục mới nằm trên cùng. Phiên Claude ở repo dùng agent đọc các mục nằm giữa bản đã cài (`.claude/agent/VERSION`) và bản mới nhất (`VERSION` ở repo agent) để biết có gì mới.

Mỗi mục gồm:
- **Thêm / Đổi / Bỏ / Sửa lỗi**: thay đổi, kèm tên skill hoặc file.
- **Ảnh hưởng tới repo dùng agent**: việc phiên ở repo đó cần làm sau khi cập nhật (chạy lại installer, sửa file của dự án, hỏi người dùng...). Ghi "Không" nếu không có.

Số phiên bản theo [SemVer](https://semver.org/lang/vi/): MAJOR khi quy tắc nền hoặc cấu trúc thư mục đổi theo cách làm repo dùng agent phải sửa tay; MINOR khi thêm skill, subagent, tính năng; PATCH khi sửa lỗi hoặc sửa chữ.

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
