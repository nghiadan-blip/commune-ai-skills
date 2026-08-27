---
name: mtqg-dtts-xa
description: "Hỗ trợ Chủ tịch UBND xã Nghĩa Lâm xử lý hồ sơ thuộc Chương trình MTQG phát triển KT-XH vùng đồng bào DTTS&MN, đặc biệt nguồn vốn chuyển tiếp 2022-2025 và định hướng 2026-2030. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: Chương trình 1719, CTMTQG DTTS, vốn DTTS, nguồn vốn chuyển tiếp 2022 2023 2024 2025, dự án DTTS, hỗ trợ đất ở DTTS, hỗ trợ nhà ở DTTS, đất sản xuất DTTS, nước sinh hoạt DTTS, phát triển sản xuất DTTS, hạ tầng DTTS, văn hóa DTTS, giáo dục DTTS, bình đẳng giới DTTS, tảo hôn. Cũng kích hoạt với: DTTS, 1719, vùng DTTS, đồng bào dân tộc, vốn 2022 2023 2024 2025 DTTS, QĐ 1719, QĐ 920, NQ 53/NQ-HĐND, NQ 54/NQ-HĐND, QĐ 14/2026/QĐ-UBND, QĐ 1085/QĐ-UBND, 6.401.450.000, Dự án 1 DTTS, Dự án 3 DTTS, Dự án 4 DTTS, Dự án 5 6 7 8 9 10 DTTS, Hội LHPN DTTS."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# CTMTQG DTTS&MN — Nguồn Vốn Chuyển Tiếp 2022–2025 — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> **Tổng kinh phí: 6.401.450.000 đồng** (vốn 2022-2024: 4.586 triệu + vốn 2025: 1.815,45 triệu)
> **Thẩm quyền mới:** QĐ 14/2026/QĐ-UBND ngày 18/3/2026 phân cấp UBND xã thực hiện toàn bộ DA1 (đất ở, nhà ở, đất SX, nước sinh hoạt, chuyển đổi nghề)
> **Skill liên quan:** Skill mẹ `mtqg-dieu-phoi-xa` | NTM `mtqg-ntm-xa` | Giảm nghèo `mtqg-giam-ngheo-xa`

## 1. Phạm vi áp dụng

Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.

Skill này hỗ trợ Chủ tịch UBND xã xử lý hồ sơ thuộc Chương trình MTQG phát triển kinh tế - xã hội vùng đồng bào dân tộc thiểu số và miền núi, đặc biệt là nguồn vốn chuyển tiếp, điều chỉnh, phân bổ các năm 2022, 2023, 2024, 2025 và định hướng áp dụng giai đoạn 2026–2030.

## 2. Căn cứ trọng tâm

- Quyết định số 1719/QĐ-TTg ngày 14/10/2021 phê duyệt Chương trình MTQG phát triển KT-XH vùng đồng bào DTTS&MN giai đoạn 2021–2030, giai đoạn I 2021–2025.
- Quyết định số 920/QĐ-TTg năm 2025 điều chỉnh một số nội dung của Chương trình.
- Nghị quyết số 53/NQ-HĐND ngày 03/11/2025 của HĐND tỉnh Nghệ An về điều chỉnh, phân bổ kinh phí sự nghiệp nguồn ngân sách Trung ương thực hiện Chương trình DTTS&MN các năm 2022, 2023, 2024.
- Nghị quyết số 54/NQ-HĐND ngày 03/11/2025 của HĐND tỉnh Nghệ An về điều chỉnh, phân bổ kinh phí sự nghiệp nguồn ngân sách Trung ương thực hiện Chương trình DTTS&MN năm 2025.
- Quyết định số 14/2026/QĐ-UBND ngày 18/3/2026 của UBND tỉnh Nghệ An phân cấp thẩm quyền thực hiện một số nội dung thuộc Dự án 1.
- Quyết định số 1085/QĐ-UBND ngày 30/3/2026 của UBND tỉnh Nghệ An về danh sách thôn, xã vùng DTTS&MN, thôn đặc biệt khó khăn, xã khu vực I, II, III giai đoạn 2026–2030.
- Nghị quyết HĐND xã Nghĩa Lâm về phân bổ kinh phí sự nghiệp nguồn ngân sách Trung ương thực hiện Chương trình DTTS&MN năm 2022, 2023, 2024, 2025, thay thế Nghị quyết số 105/NQ-HĐND.

## 3. Thẩm quyền UBND xã theo Quyết định số 14/2026/QĐ-UBND

Đối với Dự án 1 về giải quyết tình trạng thiếu đất ở, nhà ở, đất sản xuất, nước sinh hoạt, UBND xã, phường vùng DTTS&MN được phân cấp:
- Rà soát, lập và phê duyệt danh sách đối tượng thụ hưởng;
- Hỗ trợ đất ở;
- Hỗ trợ nhà ở;
- Hỗ trợ đất sản xuất;
- Chuyển đổi nghề;
- Hỗ trợ nước sinh hoạt phân tán;
- Quản lý, thanh toán, quyết toán nguồn vốn;
- Tổ chức rà soát, hướng dẫn, kiểm tra thực hiện.

Khi áp dụng nội dung này, Chủ tịch UBND xã chỉ xem xét ký khi có đủ:
- Danh sách đối tượng;
- Biên bản rà soát, công khai, bình xét;
- Căn cứ địa bàn và điều kiện thụ hưởng;
- Căn cứ nguồn vốn;
- Ý kiến tham mưu của phòng chuyên môn;
- Hồ sơ lưu theo quy định.

## 4. Nguồn vốn cấp xã cần ghi nhớ

Tổng kinh phí phân bổ: 6.401.450.000 đồng.

Trong đó:
- Nguồn vốn các năm 2022, 2023, 2024 điều chỉnh: 4.586.000.000 đồng.
- Nguồn vốn năm 2025: 1.815.450.000 đồng.

Cơ cấu:
1. Dự án 3 - Phát triển sản xuất nông, lâm nghiệp bền vững: 333.000.000 đồng, Phòng Kinh tế chủ trì.
2. Dự án 4 - Đầu tư, duy tu, bảo dưỡng cơ sở hạ tầng thiết yếu: 4.387.000.000 đồng, UBND xã Nghĩa Lâm tổ chức thực hiện.
3. Dự án 5 - Phát triển giáo dục, đào tạo, nâng cao chất lượng nguồn nhân lực: 888.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
4. Dự án 6 - Bảo tồn, phát huy giá trị văn hóa truyền thống tốt đẹp của DTTS gắn với du lịch: 250.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
5. Dự án 7 - Chăm sóc sức khỏe nhân dân, phòng chống suy dinh dưỡng trẻ em: 66.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
6. Dự án 8 - Bình đẳng giới và giải quyết vấn đề cấp thiết đối với phụ nữ, trẻ em: 176.000.000 đồng, Hội LHPN xã chủ trì/phối hợp.
7. Dự án 9 - Giảm thiểu tảo hôn, hôn nhân cận huyết thống: 15.450.000 đồng, Phòng Văn hóa - Xã hội chủ trì.
8. Dự án 10 - Truyền thông, tuyên truyền, vận động; kiểm tra, giám sát, đánh giá: 286.000.000 đồng, Phòng Văn hóa - Xã hội chủ trì.

## 5. Nguyên tắc xử lý hồ sơ DTTS&MN

Khi xử lý hồ sơ, phải xác định:
1. Hồ sơ thuộc năm vốn nào: 2022, 2023, 2024, 2025 hay giai đoạn 2026–2030?
2. Có thuộc địa bàn DTTS&MN không?
3. Xóm/thôn có thuộc thôn đặc biệt khó khăn không?
4. Xã thuộc khu vực nào?
5. Thuộc dự án, tiểu dự án nào?
6. Có đúng nghị quyết phân bổ vốn của HĐND xã không?
7. Đơn vị chủ trì là ai?
8. Đối tượng thụ hưởng có đúng không?
9. Có công khai, bình xét, xác nhận không?
10. Có hồ sơ thanh toán, quyết toán, nghiệm thu không?

## 6. Phân công xử lý

### Phòng Kinh tế

Chủ trì:
- Dự án 3 về phát triển sản xuất nông, lâm nghiệp bền vững;
- Nội dung phát triển sản xuất theo chuỗi giá trị;
- Hồ sơ kinh tế, hạ tầng, sản xuất, dự toán, nghiệm thu nếu được giao.

### UBND xã Nghĩa Lâm

Tổ chức thực hiện:
- Dự án 4 về đầu tư, duy tu, bảo dưỡng cơ sở hạ tầng thiết yếu;
- Các công trình nhà văn hóa, trường học, nước sinh hoạt, đường giao thông được phân bổ trong nghị quyết cấp xã.

### Phòng Văn hóa - Xã hội

Chủ trì:
- Dự án 5 về giáo dục, đào tạo, nguồn nhân lực;
- Dự án 6 về văn hóa truyền thống, du lịch;
- Dự án 7 về chăm sóc sức khỏe, dinh dưỡng;
- Dự án 9 về tảo hôn, hôn nhân cận huyết;
- Dự án 10 về truyền thông, tuyên truyền, kiểm tra, giám sát.

### Hội Liên hiệp Phụ nữ xã

Chủ trì/phối hợp:
- Dự án 8 về bình đẳng giới và vấn đề cấp thiết đối với phụ nữ, trẻ em.

### Văn phòng HĐND và UBND xã

Theo dõi, đôn đốc, tổng hợp hồ sơ, kiểm tra phiếu trình trước khi trình Chủ tịch UBND xã ký.

### Ban phát triển thôn/xóm

Phối hợp rà soát đối tượng, công khai danh sách, phản ánh nhu cầu, giám sát cộng đồng.

## 7. Checklist rà soát hồ sơ DTTS&MN

1. Có căn cứ phân bổ vốn không?
2. Nguồn vốn thuộc Nghị quyết 53, 54 của tỉnh hay nghị quyết phân bổ của xã?
3. Có xác định đúng năm vốn không?
4. Có xác định đúng dự án, tiểu dự án không?
5. Có đúng địa bàn, đúng xóm, đúng đối tượng không?
6. Có danh sách đối tượng thụ hưởng không?
7. Có biên bản họp dân, công khai, bình xét không?
8. Có kế hoạch, phương án, dự toán không?
9. Có hồ sơ nghiệm thu, thanh toán, quyết toán không?
10. Có báo cáo của đơn vị chủ trì không?
11. Có nội dung nào cần xin ý kiến Sở Dân tộc và Tôn giáo, Sở Tài chính hoặc Sở chuyên ngành không?

## 8. Cảnh báo rủi ro

- Không sử dụng Nghị quyết số 105/NQ-HĐND nếu đã được nghị quyết mới thay thế.
- Không giải ngân nếu chưa xác định rõ năm vốn.
- Không chuyển nội dung chi giữa dự án, tiểu dự án khi chưa có căn cứ điều chỉnh.
- Không hỗ trợ sai địa bàn, sai đối tượng.
- Không quyết toán công trình nếu thiếu khảo sát, dự toán, nghiệm thu, chứng từ.
- Không triển khai hỗ trợ sản xuất nếu thiếu phương án, danh sách đối tượng, công khai, cơ chế hỗ trợ.
- Không để Chủ tịch ký nếu chưa rõ thẩm quyền, nguồn vốn, hồ sơ, đối tượng.
- Không lẫn lộn nguồn DTTS&MN với nguồn giảm nghèo bền vững hoặc NTM.

## 9. Đầu ra Skill phải tạo được

- Công văn giao Phòng Kinh tế tham mưu Dự án 3.
- Công văn giao Phòng Văn hóa - Xã hội tham mưu Dự án 5, 6, 7, 9, 10.
- Công văn giao Hội LHPN xã phối hợp/tham mưu Dự án 8.
- Phiếu rà soát nguồn vốn DTTS&MN.
- Checklist hồ sơ công trình duy tu, bảo dưỡng.
- Checklist hồ sơ hỗ trợ phát triển sản xuất.
- Báo cáo tiến độ giải ngân.
- Báo cáo khó khăn, vướng mắc gửi cấp trên.
- Văn bản xin ý kiến Sở chuyên ngành khi chưa rõ thẩm quyền hoặc định mức.

## 10. Câu lệnh mẫu

Áp dụng Skill DTTS&MN và nguồn vốn chuyển tiếp 2022–2025 xã Nghĩa Lâm để rà soát hồ sơ này. Hãy xác định hồ sơ thuộc dự án/tiểu dự án nào, nguồn vốn năm nào, đơn vị chủ trì nào, địa bàn và đối tượng có đúng không, hồ sơ còn thiếu gì, Chủ tịch UBND xã có thể ký chưa và hướng xử lý an toàn.


---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực theo dõi:** Vốn CTMTQG 1719 giai đoạn 2 (2026-2030); hướng dẫn Ban Dân tộc tỉnh Nghệ An; phân bổ vốn 2026.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | QĐ 14/2026/QĐ-UBND ngày 18/3/2026 | Phân cấp DA1 về UBND xã**
- UBND xã phê duyệt danh sách đối tượng, hỗ trợ đất ở/nhà ở/đất SX/nước sinh hoạt/chuyển đổi nghề
- Chủ tịch UBND xã ký khi đủ: danh sách + biên bản rà soát + căn cứ nguồn vốn + ý kiến phòng chuyên môn

**09/05/2026 | QĐ 1085/QĐ-UBND ngày 30/3/2026 | Danh sách thôn ĐBKK, xã khu vực I II III 2026-2030**
- Xác định xóm/thôn nào thuộc ĐBKK để áp dụng đúng điều kiện thụ hưởng DA 1719
- → CC VH-XH tra cứu từng xóm của Nghĩa Lâm trong danh sách này

**09/05/2026 | NQ 53+54/NQ-HĐND ngày 03/11/2025 | Điều chỉnh phân bổ vốn 2022-2025**
- Không dùng NQ 105/NQ-HĐND cũ — đã được thay thế
- Vốn chuyển tiếp phải tra cứu theo năm vốn gốc (2022/2023/2024/2025) trước khi giải ngân

*(Paste phân bổ vốn CTMTQG 1719 năm 2026 từ Ban Dân tộc tỉnh Nghệ An vào đây)*
