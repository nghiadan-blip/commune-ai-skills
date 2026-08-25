# BỘ ĐẶC TẢ TRIỂN KHAI — COMMUNE AI SKILLS PLATFORM
**Codex Execution Pack v1.1 — 24/08/2026**

## 1. Mục tiêu
Đóng gói thư viện skill nghiệp vụ cấp xã thành một sản phẩm có thể cài đặt, cấu hình, cập nhật, kiểm thử, sao lưu, rollback và nhân rộng. GitHub là nguồn sự thật duy nhất.

## 2. Nguyên tắc khóa
- Không sửa trực tiếp production.
- Mọi phiên bản phải test, commit, push GitHub, xác minh SHA, tag/release trước khi deploy.
- Không hard-code dữ liệu riêng từng xã vào lõi.
- Căn cứ pháp lý phải có registry và trạng thái xác minh.
- Không tự suy diễn văn bản thay thế.
- Mỗi skill phải có manifest, references, tests và changelog.

## 3. Thành phần bộ đặc tả
- `AGENTS.md`
- `ARCHITECTURE.md`
- `SKILL_STANDARD.md`
- `LEGAL_REGISTRY.md`
- `SCHEDULE_WEEKLY_LEGAL_AUDIT.md`
- `RELEASE_PROCESS.md`
- `IMPLEMENTATION_PLAN.md`
- `ACCEPTANCE_CHECKLIST.md`
- `FIRST_PROMPT_CODEX.md`

## 4. Skill quản trị nền
`quan-tri-bo-skill-xa` là thành phần nền, làm sớm. Chức năng tối thiểu:
- sổ đăng ký toàn bộ skill;
- phiên bản, đường dẫn, chủ sở hữu, trạng thái;
- registry căn cứ pháp lý;
- phát hiện văn bản hết hiệu lực/bị thay thế;
- xác định skill bị ảnh hưởng;
- quy trình nạp văn bản mới;
- backup/restore metadata;
- báo cáo kiểm toán định kỳ.

## 5. Tác vụ tuần bắt buộc
Bật scheduled task của Codex cho `quan-tri-bo-skill-xa`. Mặc định khuyến nghị: **Thứ Hai 07:30, Asia/Bangkok**.

Tác vụ phải quét toàn thư viện, liệt kê skill dẫn văn bản:
- hết hiệu lực;
- bị thay thế;
- chưa xác minh;
- thiếu trong Legal Registry;
- có chuỗi thay thế không nhất quán.

Đầu ra:
- `reports/legal-audit/YYYY-MM-DD.md`;
- một GitHub issue được tạo/cập nhật khi có phát hiện cần xử lý;
- tổng số skill/reference đã quét và phân loại mức độ.

Tác vụ tuần **không được tự sửa căn cứ pháp lý, không merge, không release, không deploy**.

## 6. Phân cấp mức độ
- CRITICAL: ảnh hưởng thẩm quyền, xử phạt, thủ tục bắt buộc, thẩm quyền ký hoặc hiệu lực quyết định.
- HIGH: có thể làm thay đổi quy trình hoặc tư vấn nghiệp vụ.
- MEDIUM: thiếu mapping, stale verification, hiệu lực một phần chưa rõ.
- LOW: lỗi metadata/tài liệu không ảnh hưởng kết luận hiện tại.

## 7. Quy trình xử lý phát hiện pháp lý
Audit -> GitHub issue -> xác minh văn bản thay thế -> branch sửa -> test -> commit -> push -> CI -> review/merge -> version/tag/release -> backup -> deploy -> smoke test.

## 8. Lộ trình
- v0.8.0 Foundation
- v0.9.0 Complete Skills
- v1.0.0 Deployable
- v1.1.0 Replication
- v2.0.0 Platform

## 9. Điểm kiểm soát phạm vi
Tài liệu nguồn ghi “27 skill mới” nhưng danh mục chi tiết hiện cộng được 24 mã (7+2+6+2+3+1+1+2). EPIC-00 phải xác minh và khóa scope trước khi công bố mục tiêu 79 skill; không tự tạo 3 mã để đủ số lượng.

## 10. Definition of Done
Một thay đổi chỉ hoàn thành khi có đủ: scope, test, validation, changelog, commit, push GitHub; nếu là release/deploy phải có tag/release, backup, deploy đúng SHA và smoke test.

## 11. Lệnh giao Codex lần đầu
Mở `FIRST_PROMPT_CODEX.md` và thực thi theo đúng thứ tự. Không được bỏ qua EPIC-00.
