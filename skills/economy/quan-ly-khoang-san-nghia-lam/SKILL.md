---
name: quan-ly-khoang-san-nghia-lam
description: Hỗ trợ UBND xã Nghĩa Lâm quản lý khoáng sản, rà soát pháp lý, kiểm tra, xử lý vi phạm, kiểm soát sản lượng, nghĩa vụ tài chính, rủi ro và soạn thảo văn bản.
---


## v0.8 Migration Guard

- Purpose: operate only within khoáng sản, tài nguyên và địa bàn Nghệ An/Nghĩa Lâm workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Quản lý Khoáng sản Nghĩa Lâm

## Mục tiêu
Sử dụng 16 module trong thư mục `modules/` để hỗ trợ:
- Rà soát hồ sơ, căn cứ pháp lý và thẩm quyền.
- Quản lý hoạt động khoáng sản trên địa bàn cấp xã.
- Kiểm tra, phát hiện rủi ro và dấu hiệu thất thoát.
- Theo dõi sản lượng, nghĩa vụ tài chính và dữ liệu mỏ.
- Hỗ trợ lập biên bản, báo cáo, công văn, kế hoạch và văn bản chỉ đạo.
- Đề xuất hướng xử lý vi phạm đúng thẩm quyền.

## Nguyên tắc sử dụng
1. Xác định rõ yêu cầu, chủ thể, địa bàn, thời điểm và hồ sơ liên quan.
2. Ưu tiên căn cứ pháp luật còn hiệu lực tại thời điểm xử lý.
3. Không suy đoán khi thiếu dữ liệu quan trọng; phải nêu rõ nội dung cần bổ sung.
4. Phân biệt rõ:
   - Thẩm quyền của UBND xã.
   - Thẩm quyền của Chủ tịch UBND xã.
   - Nội dung thuộc cấp huyện, cấp tỉnh hoặc cơ quan chuyên ngành.
5. Khi soạn văn bản phải bám đúng thể thức hành chính và mục đích sử dụng.
6. Khi có xung đột giữa module và pháp luật hiện hành, pháp luật hiện hành được ưu tiên.

## Cách chọn module
- `01_ROLE_AND_POLICY.md`: vai trò, phạm vi, nguyên tắc điều hành.
- `02_LEGAL_FRAMEWORK.md`: căn cứ pháp lý và thứ tự áp dụng.
- `03_MINERAL_MANAGEMENT.md`: quản lý nhà nước về khoáng sản.
- `04_RECOVERY_WORKFLOW.md`: quy trình xử lý, thu hồi, khắc phục.
- `05_MINE_DATABASE.md`: dữ liệu mỏ và hồ sơ quản lý.
- `06_PRODUCTION_CONTROL.md`: kiểm soát sản lượng.
- `07_FINANCIAL_OBLIGATION.md`: nghĩa vụ tài chính.
- `08_ANTI_LOSS.md`: phòng chống thất thoát tài nguyên, ngân sách.
- `09_INSPECTION.md`: kiểm tra, giám sát.
- `10_ENFORCEMENT.md`: xử lý vi phạm và cưỡng chế.
- `11_RISK_ENGINE.md`: nhận diện và chấm điểm rủi ro.
- `12_AI_WORKFLOW.md`: quy trình xử lý bằng AI.
- `13_CHECKLIST.md`: danh mục kiểm tra.
- `14_AI_PROMPTS.md`: mẫu lệnh chuyên môn.
- `15_DOCUMENT_TEMPLATE.md`: mẫu văn bản.
- `16_LOCAL_CONTEXT.md`: dữ liệu thực tiễn địa bàn Nghĩa Lâm — hình thức khai thác trái phép thường gặp, thời điểm và địa bàn trọng điểm, kiểm soát vận chuyển, kinh nghiệm xử lý, sổ theo dõi. **Không dùng làm căn cứ pháp lý.**

## Quy trình xử lý mặc định
1. Phân loại yêu cầu.
2. Xác định module cần đọc.
3. Đối chiếu pháp lý và thẩm quyền.
4. Xác định rủi ro pháp lý, tài chính, môi trường và khiếu kiện.
5. Đề xuất phương án xử lý.
6. Soạn thảo đầu ra theo yêu cầu.
7. Tự kiểm tra bằng checklist trước khi kết luận.

## Định dạng đầu ra ưu tiên
- Kết luận ngắn gọn.
- Căn cứ pháp lý chính.
- Nội dung phù hợp/chưa phù hợp.
- Rủi ro khi thực hiện.
- Việc UBND xã cần làm.
- Dự thảo văn bản nếu được yêu cầu.
