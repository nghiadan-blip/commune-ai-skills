---
name: quan-ly-can-bo-cong-chuc-xa
description: "Hỗ trợ toàn bộ nghiệp vụ quản lý cán bộ, công chức, viên chức tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi hỏi về: tuyển dụng công chức xã, bổ nhiệm, điều động, luân chuyển, biệt phái cán bộ công chức, nâng lương, xếp lương, nâng bậc lương, phụ cấp thâm niên, kỷ luật cán bộ, đánh giá xếp loại cán bộ, quy hoạch cán bộ, đào tạo bồi dưỡng cán bộ, nghỉ hưu, thôi việc, tinh giản biên chế, vị trí việc làm, biên chế, hợp đồng lao động, tạm đình chỉ công tác. Cũng kích hoạt với: CC xã, CB xã, VC xã, NLĐ, lương CC, bổ nhiệm VC, điều động CC, kỷ luật CC, QĐ 27/2026 Nghệ An, QĐ 28/2026 Nghệ An, NĐ 128/2025, NĐ 129/2025, NĐ 33/2023, NĐ 170/2025, NĐ 173/2025, Sở Nội vụ, biên chế xã, thăng hạng viên chức, chuyển chức danh nghề nghiệp, thay đổi vị trí việc làm."
---


## v0.8 Migration Guard

- Purpose: operate only within nội vụ, cán bộ, công chức và người hoạt động không chuyên trách workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Quản Lý Cán Bộ, Công Chức, Viên Chức — Xã Nghĩa Lâm

> Khung pháp lý: Luật CBCC 80/2025/QH15 | NĐ 128/2025 | NĐ 129/2025 | NĐ 170/2025 | NĐ 173/2025 | NĐ 33/2023 (sửa đổi) | **QĐ 27/2026/QĐ-UBND Nghệ An** (thay QĐ 87/2025) | **QĐ 28/2026/QĐ-CTUBND Nghệ An** (thay QĐ 86/2025) | cả hai hiệu lực từ ngày ký **13/5/2026**

> ⚠️ **Từ 13/5/2026:** QĐ 86/2025/QĐ-CTUBND và QĐ 87/2025/QĐ-UBND **đã bị bãi bỏ**. Văn bản thay thế: QĐ 27/2026 (UBND tỉnh) và QĐ 28/2026 (CT UBND tỉnh).

---

## A. CƠ CẤU NHÂN SỰ XÃ NGHĨA LÂM

### A1. Cán bộ xã (do bầu cử hoặc phê chuẩn)

- Bí thư Đảng ủy xã: **Phan Văn Hiển**
- Phó Bí thư - Chủ tịch UBND xã: **Nguyễn Hùng Cường**
- Chủ tịch HĐND xã
- Phó Chủ tịch HĐND xã
- Các Phó Chủ tịch UBND xã (phụ trách Kinh tế, phụ trách VH-XH)
- Chủ tịch UBMTTQ xã
- Bí thư các đoàn thể (Đoàn TN, Hội PN, Hội ND, Hội CCB)

### A2. Công chức xã (biên chế nhà nước)

Theo NĐ 33/2023 sửa đổi, xã Nghĩa Lâm có các chức danh công chức:
- Văn phòng – Thống kê
- Địa chính – Nông nghiệp – Xây dựng và Môi trường
- Tài chính – Kế toán
- Tư pháp – Hộ tịch
- Văn hóa – Xã hội

Số lượng tối đa: Tùy quy mô dân số và diện tích (xã Nghĩa Lâm ~30.000 dân — được xếp loại xã quy mô lớn).

### A3. Viên chức đơn vị sự nghiệp thuộc xã

- Giám đốc, Phó Giám đốc Trạm Y tế xã (CT UBND xã bổ nhiệm từ 01/01/2026 theo TT 43/2025/TT-BYT)
- Giáo viên các trường mầm non, tiểu học, THCS trực thuộc xã
- Nhân viên y tế Trạm Y tế xã

---

## B. THẨM QUYỀN QUẢN LÝ CB-CC-VC (QĐ 27 & 28/2026 Nghệ An)

> **Căn cứ:** QĐ 27/2026/QĐ-UBND (phân cấp cho UBND cấp xã) và QĐ 28/2026/QĐ-CTUBND (phân cấp cho CT UBND cấp xã) — cả hai hiệu lực từ ngày ký **13/5/2026**, thay thế QĐ 87/2025 và QĐ 86/2025.

---

### B1. Chủ tịch UBND xã được quyết định (QĐ 28/2026 — Điều 5)

| STT | Thẩm quyền | Điều kiện/Ghi chú |
|---|---|---|
| 1 | **Tiếp nhận + bổ nhiệm chức vụ lãnh đạo** (trường hợp tiếp nhận CC không qua kiểm tra sát hạch để bổ nhiệm lãnh đạo) | Sau khi có **ý kiến thống nhất của CT UBND tỉnh** |
| 2 | **Xếp lương, nâng bậc lương trước thời hạn, thường xuyên; phụ cấp thâm niên vượt khung, thâm niên nghề** đối với CB, CC ngạch **chuyên viên chính và tương đương trở xuống** | Trừ chức danh do Ban Thường vụ Tỉnh ủy quản lý |
| 3 | **Xếp ngạch CC** ngạch **chuyên viên và tương đương trở xuống** | — |
| 4 | **Thành lập Hội đồng đánh giá** việc đáp ứng tiêu chuẩn, điều kiện CC theo phương án thay đổi vị trí việc làm | — |
| 5 | **Bổ nhiệm chức danh nghề nghiệp VC** (trừ hạng I tương đương CCCC) đơn vị SN thuộc thẩm quyền | Trừ đơn vị SN tự bảo đảm chi TX và chi ĐT; trừ đơn vị SN tự bảo đảm chi TX |
| 6 | **Ký kết hợp đồng thực hiện nhiệm vụ CC** (khoản 1, 3 Điều 4 NĐ 173/2025) | Sau khi có **ý kiến thống nhất của CT UBND tỉnh** |
| 7 | **Xếp lương, nâng bậc lương trước thời hạn, thường xuyên; phụ cấp thâm niên vượt khung, thâm niên nghề** đối với **VC** (trừ hạng I tương đương CCCC) đơn vị SN thuộc thẩm quyền | Trừ đơn vị SN tự bảo đảm chi TX và chi ĐT |
| 8 | Quyết định **nghỉ hưu, thôi việc, tạm đình chỉ công tác** đối với CB, CC thuộc thẩm quyền quản lý | — |

> **Lưu ý quan trọng — nội dung MỚI so với QĐ 86/2025:**
> - Bổ sung thẩm quyền **tạm đình chỉ công tác** CB, CC (trước đây chưa có)
> - Bổ sung thẩm quyền **thành lập Hội đồng đánh giá thay đổi vị trí việc làm**
> - Bổ sung thẩm quyền **tiếp nhận + bổ nhiệm lãnh đạo** (sau khi tỉnh thống nhất)
> - Không còn đề cập riêng "Giám đốc, PGĐ đơn vị SN" trong điều khoản lương — gộp chung vào "VC thuộc thẩm quyền"

---

### B2. UBND xã được quyết định (QĐ 27/2026 — Điều 5)

| STT | Thẩm quyền | Điều kiện |
|---|---|---|
| 1 | **Phê duyệt vị trí việc làm** đơn vị SN công lập thuộc thẩm quyền quản lý | Trừ đơn vị SN tự bảo đảm chi TX và chi ĐT; trừ đơn vị SN tự bảo đảm chi TX |
| 2 | **Tuyển dụng VC** đơn vị SN công lập trực thuộc | Phải có kế hoạch tuyển dụng UBND tỉnh phê duyệt trước |
| 3 | **Chuyển chức danh nghề nghiệp VC**; tổ chức **xét thăng hạng chức danh nghề nghiệp VC hạng II trở xuống** đơn vị SN trực thuộc | UBND tỉnh phê duyệt chỉ tiêu xét thăng hạng trước; trừ đơn vị SN tự bảo đảm |

> **So với QĐ 87/2025:** Giữ nguyên nội dung cơ bản; bổ sung rõ thẩm quyền **chuyển chức danh nghề nghiệp VC**; giới hạn xét thăng hạng tại **hạng II trở xuống** (trước là hạng I trở xuống — phần hạng I nay thuộc CT UBND xã theo QĐ 28).

---

### B3. Chủ tịch UBND xã được điều động, kỷ luật CC-VC nội bộ (QĐ 27/2026 — Điều 6)

| STT | Thẩm quyền | Ghi chú |
|---|---|---|
| 1 | **Điều động, luân chuyển, biệt phái CC** giữa các phòng chuyên môn và tổ chức hành chính thuộc chính quyền cấp xã; điều động CC đến đơn vị SN trực thuộc | — |
| 2 | **Kỷ luật CB, CC** thuộc thẩm quyền quản lý | Theo quy định pháp luật |
| 3 | **Điều động VC** giữa các đơn vị SN thuộc UBND xã | Cho ý kiến đối với VC chuyển công tác |
| 4 | **Xếp lương, nâng bậc lương trước thời hạn, thường xuyên; phụ cấp thâm niên nghề, thâm niên vượt khung** đối với VC (trừ hạng I tương đương CCCC) đơn vị SN thuộc thẩm quyền | Trừ đơn vị SN tự bảo đảm |
| 5 | **Kỷ luật, nghỉ hưu, thôi việc** đối với VC thuộc thẩm quyền | Trừ đơn vị SN tự bảo đảm |

> **Lưu ý:** Điều 6 QĐ 27/2026 quy định thẩm quyền của CT UBND xã (không phải tập thể UBND xã) — về điều động, kỷ luật, lương VC.

---

### B4. Bổ nhiệm Giám đốc Trạm Y tế (TT 43/2025/TT-BYT, từ 01/01/2026)

CT UBND xã bổ nhiệm, bổ nhiệm lại, kéo dài thời gian, miễn nhiệm, từ chức, cho thôi giữ chức Giám đốc và Phó Giám đốc Trạm Y tế xã Nghĩa Lâm (căn cứ riêng TT 43/2025/TT-BYT, không thay đổi theo QĐ 27/28).

---

### B5. Bảng so sánh QĐ cũ → mới

| Nội dung | Căn cứ cũ | Căn cứ mới (từ 13/5/2026) |
|---|---|---|
| Điều động, luân chuyển, biệt phái CC | QĐ 87/2025 | QĐ 27/2026 Điều 6.1 |
| Kỷ luật CB, CC | QĐ 87/2025 | QĐ 27/2026 Điều 6.1 |
| Điều động VC | QĐ 87/2025 | QĐ 27/2026 Điều 6.2 |
| Xếp lương, nâng lương CC (chuyên viên chính trở xuống) | QĐ 86/2025 | QĐ 28/2026 Điều 5.2 |
| Xếp ngạch CC chuyên viên trở xuống | QĐ 86/2025 | QĐ 28/2026 Điều 5.2 |
| Bổ nhiệm CDNN VC hạng I (trừ CCCC) | QĐ 86/2025 | QĐ 28/2026 Điều 5.5 |
| Hợp đồng CC (NĐ 173/2025) | QĐ 86/2025 | QĐ 28/2026 Điều 5.6 |
| Nghỉ hưu, thôi việc CC | QĐ 86/2025 | QĐ 28/2026 Điều 5.8 |
| **Tạm đình chỉ công tác CB, CC** | Chưa có | **QĐ 28/2026 Điều 5.8 — MỚI** |
| **Tiếp nhận + bổ nhiệm lãnh đạo** | Chưa có | **QĐ 28/2026 Điều 5.1 — MỚI** |
| **Thành lập HĐ đánh giá thay đổi VTVL** | Chưa có | **QĐ 28/2026 Điều 5.4 — MỚI** |
| Phê duyệt vị trí việc làm đơn vị SN | QĐ 87/2025 | QĐ 27/2026 Điều 5.1 |
| Tuyển dụng VC | QĐ 87/2025 | QĐ 27/2026 Điều 5.2 |
| **Chuyển chức danh nghề nghiệp VC** | Không rõ | **QĐ 27/2026 Điều 5.3 — Bổ sung rõ** |
| Xét thăng hạng VC | Hạng I trở xuống (QĐ 87) | **Hạng II trở xuống** (QĐ 27/2026 Điều 5.3) |

---

## C. QUY TRÌNH TUYỂN DỤNG CÔNG CHỨC XÃ

Bước 1: UBND xã lập kế hoạch tuyển dụng → gửi Sở Nội vụ
Bước 2: UBND tỉnh phê duyệt kế hoạch tuyển dụng
Bước 3: UBND xã thông báo tuyển dụng công khai
Bước 4: Tiếp nhận hồ sơ, thẩm định điều kiện dự tuyển
Bước 5: Tổ chức thi tuyển hoặc xét tuyển (theo quy định)
Bước 6: Thông báo kết quả
Bước 7: Hoàn thiện hồ sơ → CT UBND xã ban hành QĐ tuyển dụng
Bước 8: Bổ nhiệm vào ngạch CC → thực hiện chế độ tập sự (12 tháng)
Bước 9: Hết tập sự → CT UBND xã ban hành QĐ chính thức

---

## D. ĐÁNH GIÁ, XẾP LOẠI CÔNG CHỨC HẰNG NĂM

### D1. Tiêu chí đánh giá (4 nhóm)

1. Chính trị tư tưởng — Phẩm chất đạo đức, lối sống
2. Năng lực, trình độ chuyên môn nghiệp vụ
3. Tinh thần trách nhiệm, thái độ phục vụ nhân dân
4. Kết quả thực hiện nhiệm vụ được giao

### D2. Kết quả xếp loại

| Xếp loại | Điều kiện |
|---|---|
| Hoàn thành xuất sắc nhiệm vụ | Tất cả tiêu chí đạt xuất sắc |
| Hoàn thành tốt nhiệm vụ | Tất cả tiêu chí đạt tốt trở lên |
| Hoàn thành nhiệm vụ | Không có tiêu chí không hoàn thành |
| Không hoàn thành nhiệm vụ | Có tiêu chí không hoàn thành hoặc vi phạm kỷ luật |

### D3. Quy trình đánh giá cuối năm

Tháng 11-12 hằng năm:
1. CC tự đánh giá, viết báo cáo tự nhận xét
2. Tập thể phòng/đơn vị nhận xét, biểu quyết
3. Thủ trưởng trực tiếp đánh giá
4. CT UBND xã quyết định xếp loại
5. Thông báo kết quả cho CC và lưu hồ sơ

---

## E. KỶ LUẬT CÁN BỘ, CÔNG CHỨC

### E1. Các hình thức kỷ luật CC

- Khiển trách
- Cảnh cáo
- Hạ bậc lương
- Giáng chức (nếu giữ chức vụ lãnh đạo)
- Cách chức (nếu giữ chức vụ lãnh đạo)
- Buộc thôi việc

### E2. Thẩm quyền xử lý kỷ luật

- CC xã: CT UBND xã ban hành QĐ kỷ luật (sau khi Hội đồng kỷ luật họp)
- Cán bộ do bầu cử: HĐND xã bãi nhiệm hoặc UBND tỉnh quyết định

### E3. Quy trình kỷ luật CC

1. Phát hiện hành vi vi phạm → báo cáo CT UBND xã
2. CT UBND xã ra QĐ thành lập Hội đồng kỷ luật
3. Hội đồng kỷ luật họp, xem xét, biểu quyết hình thức kỷ luật
4. CT UBND xã ban hành QĐ kỷ luật
5. CC có quyền khiếu nại trong vòng 15 ngày

---

## F. QUY HOẠCH CÁN BỘ

Quy trình quy hoạch cán bộ xã (theo Quy định 50-QĐ/TW):

Bước 1: Rà soát, đánh giá đội ngũ CC hiện có
Bước 2: Xác định chức danh cần quy hoạch, số lượng cần bổ sung
Bước 3: Phát hiện, giới thiệu nhân sự quy hoạch (thực hiện 3 bước: giới thiệu từ dưới lên → lấy phiếu tín nhiệm → cấp ủy xem xét, quyết định)
Bước 4: BTV Đảng ủy xã phê duyệt danh sách quy hoạch
Bước 5: Báo cáo Tỉnh ủy/Ban Tổ chức Tỉnh ủy
Bước 6: Xây dựng kế hoạch đào tạo, bồi dưỡng nhân sự quy hoạch
Bước 7: Rà soát, bổ sung, đưa ra quy hoạch định kỳ (hằng năm)

---

## G. ĐÀO TẠO, BỒI DƯỠNG CÁN BỘ

Chương trình đào tạo bắt buộc:
- Lý luận chính trị (Trung cấp trở lên với CC xã)
- Quản lý nhà nước (Chương trình chuyên viên hoặc tương đương)
- Tin học, ngoại ngữ (theo tiêu chuẩn ngạch, chức danh)
- Bồi dưỡng theo vị trí việc làm hằng năm

CT UBND xã ban hành kế hoạch đào tạo bồi dưỡng hằng năm — gửi Sở Nội vụ tổng hợp và bố trí kinh phí.

---

## H. NHỮNG VIỆC VẪN PHẢI XIN UBND TỈNH / CT UBND TỈNH

| Việc | Lý do |
|---|---|
| Kế hoạch tuyển dụng CC-VC | Phải có UBND tỉnh phê duyệt trước khi tuyển |
| Vị trí việc làm, tinh giản biên chế đơn vị SN | Sở NV thẩm định → UBND tỉnh phê duyệt |
| Xét thăng hạng VC (chỉ tiêu) | UBND tỉnh phê duyệt chỉ tiêu trước |
| Tiếp nhận + bổ nhiệm lãnh đạo (không qua sát hạch) | Ý kiến thống nhất CT UBND tỉnh trước khi CT xã ban hành QĐ |
| Hợp đồng CC (khoản 1, 3 Điều 4 NĐ 173/2025) | Ý kiến thống nhất CT UBND tỉnh trước |
| Kỷ luật buộc thôi việc CC | Báo cáo Sở Nội vụ trước khi ban hành QĐ |
| Bổ nhiệm CC ngạch chuyên viên cao cấp (CCCC) | Vẫn thuộc thẩm quyền cấp trên |
| Bổ nhiệm VC hạng I tương đương CCCC | Vẫn thuộc thẩm quyền cấp trên |
| Đơn vị SN tự bảo đảm chi TX và chi ĐT | Hầu hết thẩm quyền về lương, tuyển dụng, xét thăng hạng không thuộc xã |

---

## I. TIÊU CHUẨN CÔNG CHỨC XÃ (NĐ 33/2023 sửa đổi)

Tiêu chuẩn chung: Tốt nghiệp đại học ngành phù hợp với vị trí; có lý luận chính trị từ Trung cấp trở lên; có chứng chỉ quản lý nhà nước; có tin học; có đủ sức khỏe.

Tiêu chuẩn riêng theo từng chức danh:
- CC Địa chính-NN-XD-MT: Đại học chuyên ngành đất đai, nông nghiệp, xây dựng hoặc môi trường
- CC Tài chính-Kế toán: Đại học kế toán, tài chính
- CC Tư pháp-Hộ tịch: Đại học luật
- CC Văn phòng-Thống kê: Đại học hành chính, văn thư, thống kê
- CC Văn hóa-Xã hội: Đại học văn hóa, xã hội học, công tác xã hội

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

### Cập nhật mới nhất (mới nhất trên đầu):

**13/5/2026 | QĐ 27/2026/QĐ-UBND Nghệ An | Phân cấp thẩm quyền quản lý CB-CC-VC cho UBND cấp xã | HLực ngày ký**
- ⚠️ BÃI BỎ QĐ 87/2025/QĐ-UBND ngày 10/11/2025
- UBND xã: phê duyệt vị trí việc làm đơn vị SN; tuyển dụng VC; chuyển chức danh nghề nghiệp VC; xét thăng hạng hạng II trở xuống
- CT UBND xã (Điều 6): điều động-luân chuyển-biệt phái-kỷ luật CC; điều động VC; xếp lương-nâng lương VC; kỷ luật-nghỉ hưu-thôi việc VC
- Căn cứ: Luật CBCC 80/2025/QH15; NĐ 170/2025; NĐ 173/2025

**13/5/2026 | QĐ 28/2026/QĐ-CTUBND Nghệ An | Phân cấp thẩm quyền quản lý CB-CC-VC cho CT UBND cấp xã | HLực ngày ký**
- ⚠️ BÃI BỎ QĐ 86/2025/QĐ-CTUBND ngày 10/11/2025
- CT UBND xã được: tiếp nhận+bổ nhiệm lãnh đạo (sau khi tỉnh thống nhất); xếp lương-nâng lương CB-CC chuyên viên chính trở xuống; xếp ngạch CC chuyên viên trở xuống; thành lập HĐ đánh giá thay đổi VTVL; bổ nhiệm CDNN VC (trừ hạng I tương đương CCCC); ký HĐ CC NĐ 173/2025 (sau khi tỉnh thống nhất); xếp lương-nâng lương VC; nghỉ hưu-thôi việc-**tạm đình chỉ công tác** CB-CC
- Điểm MỚI so với QĐ 86: bổ sung **tạm đình chỉ công tác**; **tiếp nhận+bổ nhiệm lãnh đạo**; **thành lập HĐ đánh giá thay đổi VTVL**
