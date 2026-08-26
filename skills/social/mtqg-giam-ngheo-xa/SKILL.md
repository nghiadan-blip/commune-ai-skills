---
name: mtqg-giam-ngheo-xa
description: "Hỗ trợ Chủ tịch UBND xã Nghĩa Lâm xử lý hồ sơ, nguồn vốn, dự án, đối tượng thụ hưởng, giải ngân, thanh quyết toán và báo cáo Chương trình MTQG giảm nghèo bền vững tại xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: giảm nghèo bền vững, CTMTQG giảm nghèo, dự án giảm nghèo, vốn giảm nghèo, đa dạng sinh kế, mô hình giảm nghèo, hỗ trợ phát triển sản xuất giảm nghèo, cải thiện dinh dưỡng, giáo dục nghề nghiệp giảm nghèo, truyền thông giảm nghèo, giải ngân giảm nghèo, thanh quyết toán giảm nghèo. Cũng kích hoạt với: CTMTQG GP, giảm nghèo, sinh kế, mô hình giảm nghèo, 1.933.200.000, Dự án 2 giảm nghèo, Dự án 3 giảm nghèo, Dự án 4 giảm nghèo, Dự án 6 giảm nghèo, Dự án 7 giảm nghèo, NQ 24/2021/QH15, QĐ 90/QĐ-TTg, NQ 51/NQ-HĐND, QĐ 3645/QĐ-UBND, NQ HĐND xã 08/12/2025 giảm nghèo."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# CTMTQG Giảm Nghèo Bền Vững — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> **Tổng kinh phí phân bổ: 1.933.200.000 đồng** (NQ HĐND xã ngày 08/12/2025)
> **Skill liên quan:** Skill mẹ `mtqg-dieu-phoi-xa` | NTM `mtqg-ntm-xa` | DTTS `mtqg-dtts-xa`

## 1. Phạm vi áp dụng

Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.

Skill này hỗ trợ Chủ tịch UBND xã xử lý hồ sơ, nguồn vốn, dự án, tiểu dự án, đối tượng thụ hưởng, giải ngân, thanh quyết toán và báo cáo thuộc Chương trình MTQG giảm nghèo bền vững.

## 2. Căn cứ trọng tâm

- Nghị quyết số 24/2021/QH15 của Quốc hội phê duyệt chủ trương đầu tư Chương trình MTQG giảm nghèo bền vững giai đoạn 2021–2025.
- Quyết định số 90/QĐ-TTg phê duyệt Chương trình MTQG giảm nghèo bền vững giai đoạn 2021–2025.
- Nghị quyết số 04/2022/NQ-HĐND của HĐND tỉnh Nghệ An về nguyên tắc, tiêu chí, định mức phân bổ vốn ngân sách Trung ương và tỷ lệ vốn đối ứng ngân sách địa phương thực hiện Chương trình.
- Nghị quyết số 51/NQ-HĐND ngày 03/11/2025 của HĐND tỉnh Nghệ An về điều chỉnh kinh phí chi thường xuyên nguồn ngân sách Trung ương thực hiện Chương trình MTQG giảm nghèo bền vững năm 2025.
- Quyết định số 3645/QĐ-UBND ngày 14/11/2025 của UBND tỉnh Nghệ An về điều chỉnh giao kinh phí chi thường xuyên nguồn ngân sách Trung ương thực hiện Chương trình.
- Nghị quyết HĐND xã Nghĩa Lâm ngày 08/12/2025 về phân bổ kinh phí Chương trình MTQG giảm nghèo bền vững giai đoạn 2021–2025.

## 3. Nguồn vốn cấp xã cần ghi nhớ

Tổng kinh phí phân bổ: 1.933.200.000 đồng.

Cơ cấu:
1. Dự án 2 - Đa dạng sinh kế, phát triển mô hình giảm nghèo: 718.000.000 đồng, Phòng Kinh tế chủ trì.
2. Dự án 3 - Hỗ trợ phát triển sản xuất, cải thiện dinh dưỡng: 440.000.000 đồng.
   - Tiểu dự án 1: Hỗ trợ phát triển sản xuất trong lĩnh vực nông nghiệp: 322.000.000 đồng, Phòng Kinh tế chủ trì.
   - Tiểu dự án 2: Cải thiện dinh dưỡng: 118.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
3. Dự án 4 - Phát triển giáo dục nghề nghiệp, việc làm ổn định: 561.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
   - Tiểu dự án 1: Phát triển giáo dục vùng nghèo: 426.000.000 đồng.
   - Tiểu dự án 3: Phát triển giáo dục nghề nghiệp và giải quyết việc làm: 135.000.000 đồng.
4. Dự án 6 - Truyền thông và giảm nghèo về thông tin: 54.800.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
   - Tiểu dự án 1: Giảm nghèo về thông tin: 20.400.000 đồng.
   - Tiểu dự án 2: Truyền thông về giảm nghèo đa chiều: 34.400.000 đồng.
5. Dự án 7 - Nâng cao năng lực và giám sát đánh giá Chương trình: 159.400.000 đồng, Phòng Kinh tế chủ trì.
   - Tiểu dự án 1: Nâng cao năng lực thực hiện Chương trình: 111.600.000 đồng.
   - Tiểu dự án 2: Giám sát, đánh giá: 47.800.000 đồng.

## 4. Nguyên tắc xử lý hồ sơ giảm nghèo

Khi xử lý hồ sơ giảm nghèo, phải xác định:
1. Thuộc dự án, tiểu dự án nào?
2. Nguồn vốn có nằm trong Nghị quyết HĐND xã không?
3. Đơn vị chủ trì là Phòng Kinh tế hay Phòng Văn hóa - Xã hội?
4. Đối tượng thụ hưởng là ai?
5. Có danh sách hộ nghèo, hộ cận nghèo, hộ mới thoát nghèo hoặc đối tượng phù hợp không?
6. Có biên bản rà soát, công khai, bình xét không?
7. Có kế hoạch, phương án, dự toán, chứng từ, nghiệm thu không?
8. Có đúng mục tiêu giảm nghèo bền vững không?
9. Có nguy cơ trùng với nguồn DTTS&MN hoặc NTM không?
10. Chủ tịch UBND xã có thẩm quyền ký văn bản này không?

## 5. Phân công xử lý

### Phòng Kinh tế

Chủ trì:
- Dự án 2: Đa dạng sinh kế, phát triển mô hình giảm nghèo.
- Dự án 3, Tiểu dự án 1: Hỗ trợ phát triển sản xuất trong lĩnh vực nông nghiệp.
- Dự án 7: Nâng cao năng lực và giám sát đánh giá Chương trình.

### Phòng Văn hóa - Xã hội

Chủ trì:
- Dự án 3, Tiểu dự án 2: Cải thiện dinh dưỡng.
- Dự án 4: Phát triển giáo dục nghề nghiệp, việc làm ổn định.
- Dự án 6: Truyền thông và giảm nghèo về thông tin.

### Văn phòng HĐND và UBND xã

Theo dõi, đôn đốc, tổng hợp hồ sơ trình Chủ tịch UBND xã.

### Ban phát triển thôn, xóm

Phối hợp:
- Rà soát đối tượng;
- Tổ chức họp dân, công khai;
- Phản ánh nhu cầu, khó khăn;
- Giám sát thực hiện tại cơ sở.

## 6. Checklist trước khi giải ngân/thanh toán/quyết toán

1. Có nghị quyết phân bổ kinh phí không?
2. Có kế hoạch triển khai không?
3. Có quyết định giao nhiệm vụ không?
4. Có đối tượng thụ hưởng cụ thể không?
5. Có biên bản công khai/bình xét không?
6. Có phương án/dự án/dự toán không?
7. Có hồ sơ nghiệm thu không?
8. Có chứng từ hợp pháp không?
9. Có báo cáo kết quả không?
10. Có xác nhận của phòng chủ trì không?
11. Có phiếu trình và ý kiến kiểm tra của phòng chuyên môn trước khi trình Chủ tịch ký không?

## 7. Cảnh báo rủi ro

- Không dùng nguồn giảm nghèo cho nội dung không thuộc Chương trình giảm nghèo.
- Không lẫn nguồn giảm nghèo với nguồn DTTS&MN hoặc NTM.
- Không giao sai đơn vị chủ trì.
- Không triển khai mô hình sinh kế nếu thiếu phương án, đối tượng, công khai, cơ chế hỗ trợ.
- Không thanh toán nếu thiếu nghiệm thu, chứng từ, sản phẩm đầu ra.
- Không báo cáo hoàn thành nếu chưa có hồ sơ minh chứng.
- Không để Chủ tịch ký khi chưa rõ đối tượng, nguồn vốn, hồ sơ và thẩm quyền.
- Không chuyển nội dung chi giữa dự án, tiểu dự án nếu chưa có căn cứ điều chỉnh hợp pháp.

## 8. Đầu ra Skill phải tạo được

- Công văn giao Phòng Kinh tế tham mưu mô hình sinh kế/hỗ trợ sản xuất.
- Công văn giao Phòng Văn hóa - Xã hội tham mưu cải thiện dinh dưỡng, giáo dục nghề nghiệp, giảm nghèo thông tin.
- Phiếu rà soát đối tượng thụ hưởng.
- Checklist hồ sơ giải ngân.
- Báo cáo thẩm định nội bộ trước khi trình Chủ tịch ký.
- Báo cáo tiến độ, báo cáo kết quả, báo cáo khó khăn vướng mắc.
- Văn bản xin ý kiến cấp trên nếu hồ sơ vượt thẩm quyền hoặc chưa rõ định mức.

## 9. Câu lệnh mẫu

Áp dụng Skill Giảm nghèo bền vững xã Nghĩa Lâm để rà soát hồ sơ này. Hãy xác định thuộc dự án/tiểu dự án nào, nguồn vốn nào, phòng nào chủ trì, hồ sơ còn thiếu gì, có đúng nghị quyết phân bổ không, Chủ tịch UBND xã có thể ký chưa và hướng xử lý an toàn.


---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực theo dõi:** Gia hạn CTMTQG Giảm nghèo (NQ 111/2024/QH15 — hết 2026); hướng dẫn Sở Nội vụ Nghệ An; phân bổ vốn giảm nghèo năm 2026.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | NQ 111/2024/QH15 | Gia hạn CTMTQG Giảm nghèo đến hết 2026**
- Vốn chưa giải ngân 2021-2025 được tiếp tục sử dụng đến 31/12/2026
- → Đẩy nhanh giải ngân, không để vốn tồn đọng

**09/05/2026 | NQ HĐND xã ngày 08/12/2025 | Phân bổ 1.933.200.000 đồng**
- Dự án 2 (sinh kế): 718 triệu — Phòng Kinh tế
- Dự án 3 (sản xuất NN + dinh dưỡng): 440 triệu — PK + PVH-XH
- Dự án 4 (GD nghề nghiệp, việc làm): 561 triệu — Phòng VH-XH
- Dự án 6 (truyền thông): 54,8 triệu — Phòng VH-XH
- Dự án 7 (nâng cao năng lực, giám sát): 159,4 triệu — Phòng Kinh tế

*(Paste phân bổ vốn giảm nghèo năm 2026 từ Sở Nội vụ Nghệ An vào đây)*
