---
name: thi-dua-khen-thuong-xa
description: "Hỗ trợ toàn bộ nghiệp vụ thi đua, khen thưởng tại UBND xã Nghĩa Lâm theo Luật TĐKT 2022, NĐ 152/2025, QĐ 01/2026/QĐ-TTg, TT 15/2025/TT-BNV, QĐ 81/2025 Nghệ An (sửa đổi 2026), TT 07/2026/TT-BGDĐT. Dùng khi hỏi về: TĐKT, danh hiệu thi đua, LĐTT, CSTĐCS, TLĐTT, TLĐXS, Giấy khen CT xã, Bằng khen CT tỉnh, Cờ thi đua, phong trào thi đua, khen thường xuyên/chuyên đề/đột xuất, sáng kiến cơ sở, HĐ TĐKT xã, HĐ sáng kiến, quỹ TĐKT, tiền thưởng, khen thôn xóm, gia đình văn hóa, xét khen cuối năm, hồ sơ khen, tổng kết phong trào, khen NTM, khen PCTT, TĐKT giáo dục, Kỷ niệm chương GD, Bằng khen Bộ trưởng GDĐT, cụm thi đua Sở GDĐT. Kích hoạt: VHXH.TDKT, thi đua, khen thưởng, NĐ 152/2025, QĐ 81/2025, Sở Nội vụ TĐKT, cụm khối thi đua, khen giáo viên, khen trường học."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.1.0
  updated: 2026-06-30
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Thi Đua, Khen Thưởng — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, huyện Nghĩa Đàn, tỉnh Nghệ An.**
> **Phụ trách:** Phòng Văn hóa-Xã hội (CC VH-XH phụ trách TĐKT) | **Phối hợp:** Văn phòng HĐND-UBND, Phòng Kinh tế, các đơn vị sự nghiệp, MTTQ và đoàn thể
> **Căn cứ pháp lý chính:**
> - Luật Thi đua, khen thưởng số 06/2022/QH15 (hiệu lực 01/01/2024)
> - NĐ 152/2025/NĐ-CP ngày 14/6/2025 — phân cấp, phân quyền TĐKT; hướng dẫn Luật TĐKT (hiệu lực 01/7/2025)
> - QĐ 01/2026/QĐ-TTg ngày 01/01/2026 — quy định chi tiết thi hành Luật TĐKT
> - TT 15/2025/TT-BNV ngày 04/8/2025 — hướng dẫn tổ chức, thi hành Luật TĐKT và NĐ 152/2025
> - QĐ 81/2025/QĐ-UBND ngày 31/10/2025 tỉnh Nghệ An — Quy chế TĐKT trên địa bàn tỉnh (hiệu lực 11/11/2025)
> - Dự thảo QĐ sửa đổi QĐ 81/2025 (Tờ trình 597/TTr-SNV ngày 01/6/2026 — chưa có hiệu lực, theo dõi)

> ⚠️ **Lưu ý chuyển tiếp:** Từ 01/7/2025 (mô hình 2 cấp), cơ quan tham mưu TĐKT cấp tỉnh là **Sở Nội vụ** (Ban/Phòng Thi đua-Khen thưởng). Xã gửi hồ sơ trực tiếp lên tỉnh, không qua huyện.

---

## 1. THẨM QUYỀN KHEN THƯỞNG CỦA CHỦ TỊCH UBND XÃ

### 1.1 Quyết định khen thưởng (Điều 78, 83 Luật TĐKT; NĐ 152/2025)

| Nội dung | Thẩm quyền CT xã | Ghi chú |
|---|---|---|
| **Giấy khen CT UBND xã** | ✅ Ký quyết định tặng | Cho tập thể, cá nhân, hộ gia đình có thành tích |
| **Danh hiệu "Lao động tiên tiến" (LĐTT)** | ✅ Quyết định công nhận | Cho CC, VC, NLĐ thuộc quyền quản lý |
| **Danh hiệu "Chiến sĩ thi đua cơ sở" (CSTĐCS)** | ✅ Quyết định công nhận | Phải có sáng kiến/đề tài được HĐ sáng kiến xã công nhận |
| **Danh hiệu "Tập thể lao động tiên tiến" (TLĐTT)** | ✅ Quyết định công nhận | Cho phòng, đơn vị thuộc xã |
| **Danh hiệu thôn, tổ dân phố văn hóa** | ✅ Quyết định công nhận | Theo tiêu chí TDKT + văn hóa |
| **Danh hiệu "Gia đình văn hóa"** | ✅ Quyết định công nhận | Bình xét tại thôn, xã phê duyệt |
| Công nhận sáng kiến cơ sở | ✅ Quyết định công nhận | HĐ sáng kiến xã tham mưu |
| Công nhận mức hoàn thành nhiệm vụ | ✅ Quyết định | Gắn với NĐ 335/2025 |

### 1.2 Đề nghị cấp trên khen thưởng

| Nội dung đề nghị | Cơ quan quyết định | Căn cứ |
|---|---|---|
| **Bằng khen CT UBND tỉnh** | CT UBND tỉnh | QĐ 81/2025 Điều 13 |
| **Cờ thi đua UBND tỉnh** | CT UBND tỉnh | Xã dẫn đầu cụm/khối thi đua |
| **Tập thể lao động xuất sắc** | CT UBND tỉnh | TLĐTT + thành tích nổi bật |
| **Chiến sĩ thi đua tỉnh** | CT UBND tỉnh | CSTĐCS 3 năm liên tục + sáng kiến tỉnh |
| **Xã, phường tiêu biểu** | CT UBND tỉnh | NĐ 152/2025 Điều 8 |
| **Bằng khen Thủ tướng, Huân chương** | Trung ương | Qua Sở Nội vụ → Bộ Nội vụ |

> ⚠️ **Quy tắc "không trùng":** Trong 1 năm, không xét đồng thời Bằng khen CT tỉnh với Bằng khen Bộ, ngành hoặc Cờ thi đua cùng cấp cho cùng 1 đối tượng (Điều 13 khoản 4 QĐ 81/2025 sửa đổi). Không xét đồng thời danh hiệu TLĐXS và Bằng khen CT tỉnh cho cùng 1 tập thể.

### 1.3 Số lượng đề nghị Bằng khen CT tỉnh (QĐ 81/2025 sửa đổi)

| Quy mô đơn vị (số CBCCVC + NLĐ) | Số lượng cá nhân tối đa |
|---|---|
| Dưới 50 người | 02 |
| 50 – dưới 100 | 03 |
| 100 – dưới 200 | 05 |
| 200 – dưới 300 | 07 |
| 300 – dưới 400 | 09 |
| 400+ | Xem chi tiết QĐ sửa đổi |

> Với xã Nghĩa Lâm (khoảng 40–50 CBCCVC + NLĐ), số lượng cá nhân đề nghị Bằng khen CT tỉnh thường xuyên tối đa **02 người/năm**.

---

## 2. HỘI ĐỒNG THI ĐUA - KHEN THƯỞNG XÃ

### 2.1 Thành phần

| Chức danh | Vai trò trong HĐ TĐKT |
|---|---|
| **Chủ tịch UBND xã** | Chủ tịch Hội đồng |
| PCT UBND xã phụ trách VH-XH | Phó Chủ tịch HĐ |
| Chủ tịch MTTQ xã | Ủy viên |
| Trưởng các phòng chuyên môn | Ủy viên |
| Trưởng các đoàn thể (Hội PN, Đoàn TN, Hội Nông dân, Hội CCB) | Ủy viên |
| CC VH-XH phụ trách TĐKT | **Thư ký Hội đồng** |

### 2.2 Nhiệm vụ HĐ TĐKT xã

- Tham mưu CT UBND xã phát động, chỉ đạo phong trào thi đua
- Xét chọn danh hiệu thi đua, hình thức khen thưởng
- Rà soát tiêu chuẩn, điều kiện trước khi trình CT xã ký
- Bình xét suy tôn thi đua hàng năm
- Tham mưu đề nghị cấp trên khen thưởng

### 2.3 Nguyên tắc bỏ phiếu

| Danh hiệu | Tỷ lệ phiếu đồng ý tối thiểu |
|---|---|
| CSTĐCS | ≥ **80%** tổng số thành viên HĐ |
| Chiến sĩ thi đua tỉnh (đề nghị) | ≥ **90%** tổng số thành viên HĐ |
| Các danh hiệu, hình thức khen khác | ≥ **50%** + 1 |

> Thành viên vắng mặt phải lấy ý kiến bằng văn bản và thể hiện trong Biên bản bình xét.

---

## 3. HỘI ĐỒNG SÁNG KIẾN XÃ

### 3.1 Thành phần

CT UBND xã thành lập HĐ sáng kiến xã, gồm: CT hoặc PCT làm Chủ tịch HĐ, các thành viên am hiểu lĩnh vực chuyên môn. CC VH-XH làm thư ký.

### 3.2 Điều kiện công nhận sáng kiến cơ sở

| Tiêu chí | Yêu cầu |
|---|---|
| **Tính mới** | Giải pháp mới chưa được áp dụng hoặc cải tiến đáng kể |
| **Tính áp dụng** | Đã áp dụng thực tế tại đơn vị (không phải ý tưởng) |
| **Hiệu quả** | Mang lại lợi ích, tiết kiệm chi phí, nâng cao chất lượng, hiệu quả công việc |
| **Phạm vi** | Phạm vi cơ sở (đơn vị, xã) — đủ để xét CSTĐCS |

### 3.3 Quy trình công nhận sáng kiến

```
Cá nhân viết Báo cáo sáng kiến (mô tả nội dung, điều kiện, hiệu quả)
    ↓
Trưởng phòng xác nhận áp dụng → trình HĐ sáng kiến xã
    ↓
HĐ sáng kiến xã họp đánh giá, biểu quyết
    ↓
CT UBND xã ký QĐ công nhận sáng kiến cơ sở
    ↓
Sáng kiến được công nhận → dùng làm căn cứ xét CSTĐCS
```

> ⚠️ **Sáng kiến/đề tài đã dùng xét CSTĐCS thì không được dùng lại để xét Bằng khen CT tỉnh.** Muốn đề nghị Bằng khen CT tỉnh phải có sáng kiến khác hoặc thành tích xuất sắc rõ rệt.

---

## 4. CÁC DANH HIỆU THI ĐUA

### 4.1 Danh hiệu cá nhân

#### a) Lao động tiên tiến (LĐTT)

| Tiêu chuẩn | Chi tiết |
|---|---|
| Hoàn thành nhiệm vụ | Hoàn thành tốt nhiệm vụ trở lên (NĐ 335/2025) |
| Chấp hành | Chấp hành tốt chủ trương, chính sách, pháp luật |
| Đạo đức, lối sống | Có tinh thần tự lực, tự cường, không vi phạm |
| Tích cực tham gia | Phong trào thi đua do cơ quan, đơn vị phát động |

> Không xét LĐTT cho cá nhân: mới tuyển dụng dưới 10 tháng; nghỉ từ 40 ngày làm việc trở lên (trừ nghỉ thai sản); bị kỷ luật từ khiển trách trở lên.

#### b) Chiến sĩ thi đua cơ sở (CSTĐCS)

| Tiêu chuẩn | Chi tiết |
|---|---|
| Danh hiệu LĐTT | Đạt danh hiệu LĐTT trong năm xét |
| Hoàn thành xuất sắc | Hoàn thành xuất sắc nhiệm vụ (NĐ 335/2025) |
| Sáng kiến | Có ít nhất 01 sáng kiến cơ sở được HĐ sáng kiến xã công nhận, hoặc đề tài nghiên cứu áp dụng hiệu quả |
| Phiếu bầu | ≥ 80% phiếu đồng ý HĐ TĐKT xã |

### 4.2 Danh hiệu tập thể

#### a) Tập thể lao động tiên tiến (TLĐTT)

| Tiêu chuẩn | Chi tiết |
|---|---|
| Hoàn thành nhiệm vụ | Hoàn thành tốt nhiệm vụ trở lên theo kế hoạch giao |
| Nội bộ | Đoàn kết, chấp hành chủ trương, chính sách |
| Tỷ lệ LĐTT | Có ≥ 70% cá nhân đạt LĐTT |
| Không vi phạm | Không có cá nhân bị kỷ luật từ cảnh cáo trở lên |

#### b) Tập thể lao động xuất sắc (TLĐXS) — đề nghị CT tỉnh

| Tiêu chuẩn | Chi tiết |
|---|---|
| TLĐTT | Đạt danh hiệu TLĐTT |
| Hoàn thành xuất sắc | Thành tích nổi bật, tiêu biểu trong năm |
| CSTĐCS | Có ít nhất 01 cá nhân đạt CSTĐCS |
| Nội bộ | Đoàn kết, thực hiện tốt dân chủ cơ sở |

### 4.3 Danh hiệu Gia đình văn hóa, Thôn văn hóa

| Danh hiệu | Thẩm quyền | Quy trình |
|---|---|---|
| Gia đình văn hóa | CT UBND xã công nhận | Bình xét tại thôn → tổng hợp lên xã → CT ký QĐ |
| Thôn văn hóa | CT UBND xã công nhận | Thôn tự đánh giá → HĐ TĐKT xã xem xét → CT ký QĐ |

---

## 5. CÁC HÌNH THỨC KHEN THƯỞNG

### 5.1 Giấy khen Chủ tịch UBND xã

| Loại | Đối tượng | Thành tích |
|---|---|---|
| **Khen thường xuyên** | CBCCVC, NLĐ, thôn, đoàn thể, hộ gia đình | Hoàn thành xuất sắc nhiệm vụ năm |
| **Khen chuyên đề** | Tập thể, cá nhân có thành tích trong phong trào | Phong trào do xã phát động (từ 1 năm trở lên) |
| **Khen đột xuất** | Bất kỳ | Thành tích xuất sắc đột xuất: cứu người, PCTT, phát hiện tội phạm... |

### 5.2 Khen thưởng theo thủ tục đơn giản (QĐ 01/2026/QĐ-TTg Điều 4)

Áp dụng khi cá nhân, tập thể lập thành tích xuất sắc đột xuất. Hồ sơ gọn:
- Tờ trình đề nghị khen thưởng
- Báo cáo tóm tắt thành tích (Mẫu 06, 07, 08 Phụ lục NĐ 152/2025)
- Khen ngay sau khi có thành tích — không cần chờ cuối năm

### 5.3 Khen thưởng chuyên đề (QĐ 81/2025 Điều 13 khoản 6 sửa đổi)

| Thời gian chuyên đề | Số lượng đề nghị tối đa (cấp tỉnh) |
|---|---|
| Từ 05 năm trở lên | 07 tập thể + 07 cá nhân/chuyên đề |
| 03 – dưới 05 năm | 05 tập thể + 05 cá nhân/chuyên đề |
| 01 – dưới 03 năm | 03 tập thể + 03 cá nhân/chuyên đề |

---

## 6. QUY TRÌNH XÉT KHEN THƯỞNG THƯỜNG XUYÊN CUỐI NĂM

```
[Tháng 10–11]
Bước 1: CT UBND xã ban hành Hướng dẫn tổng kết TĐKT năm
    ↓
Bước 2: Các phòng, đơn vị, thôn tổ chức bình xét nội bộ
    → Cá nhân tự nhận danh hiệu thi đua
    → Tập thể tổng hợp thành tích, bỏ phiếu tín nhiệm
    → Lập danh sách đề nghị khen thưởng
    ↓
Bước 3: CC VH-XH (Thư ký HĐ TĐKT) rà soát [VHXH.TDKT.05]
    → Kiểm tra tiêu chuẩn, điều kiện từng trường hợp
    → Loại trừ: bị kỷ luật, đang thanh tra/kiểm tra
    → Loại trừ: đang xem xét kỷ luật, có đơn thư tố cáo đang xác minh
    ↓
Bước 4: HĐ sáng kiến xã họp xét sáng kiến (nếu có đề nghị CSTĐCS)
    ↓
Bước 5: HĐ TĐKT xã họp xét [VHXH.TDKT.07]
    → Bỏ phiếu kín cho CSTĐCS (≥80%), cho Chiến sĩ TĐ tỉnh (≥90%)
    → Biên bản họp, kết quả phiếu bầu
    ↓
[Tháng 12]
Bước 6: CT UBND xã ký QĐ khen thưởng trong thẩm quyền
    → QĐ công nhận LĐTT, CSTĐCS, TLĐTT, Giấy khen
    → Tổ chức trao tặng tại Hội nghị tổng kết năm
    ↓
Bước 7: Lập hồ sơ đề nghị cấp trên khen [VHXH.TDKT.06]
    → Bằng khen CT tỉnh, TLĐXS, Cờ thi đua tỉnh, CSTĐ tỉnh
    → Gửi Sở Nội vụ (Ban/Phòng TĐKT)
```

---

## 7. HỒ SƠ ĐỀ NGHỊ KHEN THƯỞNG

### 7.1 Hồ sơ khen thưởng trong thẩm quyền xã

| TT | Thành phần hồ sơ | Số lượng |
|---|---|---|
| 1 | Biên bản họp bình xét tại phòng/đơn vị/thôn | 01 bản |
| 2 | Biên bản họp HĐ TĐKT xã (kèm phiếu bầu) | 01 bản |
| 3 | Biên bản họp HĐ sáng kiến xã (nếu xét CSTĐCS) | 01 bản |
| 4 | Quyết định công nhận sáng kiến (nếu xét CSTĐCS) | 01 bản |
| 5 | Tờ trình đề nghị khen thưởng | 01 bản |
| 6 | Quyết định khen thưởng của CT UBND xã | 01 bản |

### 7.2 Hồ sơ đề nghị cấp trên khen thưởng (NĐ 152/2025 Điều 33–37)

| TT | Thành phần | Số lượng | Ghi chú |
|---|---|---|---|
| 1 | Tờ trình đề nghị khen thưởng của CT xã | 01 bản chính | Ký, đóng dấu |
| 2 | Biên bản họp HĐ TĐKT xã | 01 bản chính | Có phiếu bầu |
| 3 | Báo cáo thành tích (Mẫu 04 — tập thể; Mẫu 05 — cá nhân theo NĐ 152/2025) | 01 bản chính/đối tượng | CT xã ký xác nhận |
| 4 | QĐ công nhận sáng kiến (nếu xét CSTĐCS/CSTĐ tỉnh) | Bản sao y | |
| 5 | Các minh chứng kèm theo | Bản sao y | Bằng khen cũ, QĐ khen năm trước... |

> ⚠️ **Thời hạn gửi hồ sơ lên tỉnh (QĐ 81/2025 Nghệ An):**
> - Khen thưởng thường xuyên: gửi Sở Nội vụ trước **31/3** năm sau
> - Chiến sĩ thi đua tỉnh: gửi trước **31/8** hàng năm
> - Cờ thi đua Chính phủ: gửi trước **30/4** hàng năm

---

## 8. TIỀN THƯỞNG VÀ QUỸ THI ĐUA KHEN THƯỞNG

### 8.1 Mức tiền thưởng (Luật TĐKT 2022 Điều 73–76; mức lương cơ sở)

| Danh hiệu / Hình thức khen | Mức thưởng | Nguồn |
|---|---|---|
| Giấy khen CT xã — cá nhân | 0,3 × mức lương cơ sở | NS xã |
| Giấy khen CT xã — tập thể | 0,6 × mức lương cơ sở | NS xã |
| LĐTT | 0,3 × mức lương cơ sở | NS xã |
| CSTĐCS | 1,0 × mức lương cơ sở | NS xã |
| TLĐTT | 0,5 × mức lương cơ sở | NS xã |
| TLĐXS | 1,5 × mức lương cơ sở | NS tỉnh |
| Bằng khen CT tỉnh — cá nhân | 1,0 × mức lương cơ sở | NS tỉnh |
| Bằng khen CT tỉnh — tập thể | 2,0 × mức lương cơ sở | NS tỉnh |
| Cờ thi đua UBND tỉnh | 12,0 × mức lương cơ sở | NS tỉnh |

> **Quy tắc nhận thưởng (QĐ 81/2025 sửa đổi Điều 10 khoản 6):** Tập thể đồng thời được Cờ thi đua tỉnh và TLĐXS thì chỉ nhận tiền thưởng của danh hiệu cao nhất (Cờ thi đua tỉnh).

### 8.2 Quỹ thi đua khen thưởng xã

- **Nguồn:** Trích từ ngân sách xã theo dự toán hàng năm (mục chi thường xuyên)
- **Quy mô:** Tùy dự toán HĐND xã phê duyệt (thường 15–30 triệu đồng/năm)
- **Sử dụng:** Chi tiền thưởng, hiện vật khen thưởng (khung, giấy khen), tổ chức lễ trao thưởng, hoạt động phong trào thi đua
- **Thanh quyết toán:** Quyết toán cùng ngân sách xã cuối năm

---

## 9. PHÁT ĐỘNG PHONG TRÀO THI ĐUA

### 9.1 Phong trào thường xuyên

| Phong trào | Cơ quan chủ trì | Nội dung |
|---|---|---|
| **Thi đua yêu nước** | CT UBND xã | Phong trào chung toàn xã, gắn với thực hiện nhiệm vụ KT-XH |
| **Thi đua xây dựng NTM** | BCĐ NTM xã | Phấn đấu đạt chuẩn NTM, NTM nâng cao |
| **Toàn dân đoàn kết xây dựng đời sống văn hóa** | MTTQ xã | Gia đình văn hóa, thôn văn hóa |
| **Thi đua dân vận khéo** | Khối dân vận | Thi đua vận động nhân dân |

### 9.2 Phong trào theo chuyên đề / theo đợt

CT UBND xã ban hành Kế hoạch phát động thi đua chuyên đề khi có:
- Nhiệm vụ đột xuất (PCTT, chống dịch, GPMB...)
- Kỷ niệm ngày lễ lớn (Quốc khánh, ngày thành lập Đảng...)
- Chủ đề do tỉnh phát động

> **Lưu ý:** Kết quả khen thưởng thi đua chuyên đề **không** dùng làm căn cứ đề nghị cấp trên khen thưởng công trạng (NĐ 152/2025 Điều 4 khoản 3).

### 9.3 Cụm, Khối thi đua

Xã Nghĩa Lâm tham gia Cụm thi đua các xã do UBND tỉnh/Sở Nội vụ tổ chức. Hoạt động:
- Ký kết giao ước thi đua đầu năm
- Kiểm tra, chấm điểm chéo giữa năm/cuối năm
- Bình xét, suy tôn xã dẫn đầu → đề nghị Cờ thi đua UBND tỉnh/Cờ Chính phủ

---

## 10. CÁC TRƯỜNG HỢP KHÔNG XÉT KHEN THƯỞNG

### 10.1 Không xét khen hoặc đề nghị khen

- Cá nhân bị **kỷ luật từ khiển trách trở lên** trong năm xét (Giấy khen, LĐTT, CSTĐCS)
- Tập thể có cá nhân bị kỷ luật từ **cảnh cáo trở lên** (TLĐTT)
- Cơ quan đang **thanh tra, kiểm tra** khi có dấu hiệu vi phạm
- Cá nhân, tập thể đang có **đơn thư khiếu nại, tố cáo** được xác minh
- Có vấn đề **tham nhũng, tiêu cực** được báo chí nêu đang xác minh (NĐ 152/2025 Điều 4 khoản 4)

### 10.2 Thu hồi, hủy bỏ khen thưởng

CT UBND xã có thẩm quyền thu hồi, hủy bỏ quyết định khen thưởng đã ký khi phát hiện:
- Gian dối, khai man thành tích
- Hồ sơ giả mạo
- Có kết luận vi phạm của cơ quan có thẩm quyền

---

## 11. MÃ NHIỆM VỤ ĐÁNH GIÁ CBCC (NĐ 335/2025)

| Mã | Nhiệm vụ | Sản phẩm | Điểm (Cấp/Hệ số) |
|---|---|---|---|
| VHXH.TDKT.01 | Tham mưu kế hoạch phát động phong trào thi đua | Kế hoạch | N3 — 80 |
| VHXH.TDKT.02 | Tham mưu tổ chức ký giao ước thi đua | Hồ sơ giao ước | N3 — 80 |
| VHXH.TDKT.03 | Tham mưu Hướng dẫn tổng kết TĐKT năm | Hướng dẫn | N3 — 80 |
| VHXH.TDKT.04 | Tham mưu HĐ sáng kiến họp xét sáng kiến | Biên bản, QĐ | N3 — 85 |
| VHXH.TDKT.05 | Rà soát tiêu chuẩn, điều kiện khen thưởng | Phiếu rà soát | N3 — 80 |
| VHXH.TDKT.06 | Tham mưu hồ sơ đề nghị cấp trên khen thưởng | Bộ hồ sơ | N4 — 120 |
| VHXH.TDKT.07 | Tham mưu họp HĐ TĐKT xã | Hồ sơ họp xét | N3 — 85 |
| VHXH.TDKT.08 | Soạn QĐ khen thưởng, chuẩn bị hiện vật khen | QĐ + hiện vật | N3 — 80 |
| VHXH.TDKT.09 | Tổng hợp đánh giá, xếp loại CBCC theo phân công | Bảng tổng hợp | N4 — 120 |
| VHXH.TDKT.10 | Rà soát hồ sơ minh chứng đánh giá xếp loại | Báo cáo rà soát | N4 — 110 |
| VHXH.TDKT.11 | Tham mưu báo cáo tổng kết phong trào thi đua | Báo cáo tổng kết | N4 — 110 |
| VHXH.TDKT.12 | Quản lý hồ sơ TĐKT, lưu trữ QĐ khen | Hồ sơ lưu | N2 — 40 |

---

## 12. LỊCH TRÌNH CÔNG TÁC TĐKT HÀNG NĂM

| Thời gian | Nhiệm vụ | Chủ trì |
|---|---|---|
| **Tháng 1** | Phát động phong trào thi đua năm mới; ký giao ước thi đua cụm/khối | CT xã |
| **Tháng 6** | Sơ kết phong trào thi đua 6 tháng | CC VH-XH |
| **Tháng 9–10** | Bình xét Gia đình văn hóa, Thôn văn hóa tại thôn | Thôn trưởng |
| **Tháng 10** | Xét sáng kiến cơ sở (HĐ sáng kiến xã) | CT xã |
| **Tháng 11** | HĐ TĐKT xã họp xét danh hiệu, khen thưởng cuối năm | CT xã (Chủ tịch HĐ) |
| **Cuối tháng 11** | Tham gia chấm điểm cụm/khối thi đua tỉnh | CT xã + CC VH-XH |
| **Tháng 12** | Tổng kết, trao thưởng tại Hội nghị tổng kết | CT xã |
| **Trước 31/3 năm sau** | Gửi hồ sơ đề nghị khen thường xuyên lên Sở Nội vụ | CC VH-XH |

---

## 13. TÌNH HUỐNG THƯỜNG GẶP VÀ PHƯƠNG ÁN XỬ LÝ

### 13.1 Cá nhân có sáng kiến nhưng chưa được HĐ sáng kiến họp xét

**Xử lý:** Không đủ điều kiện xét CSTĐCS. Phải tổ chức họp HĐ sáng kiến trước khi HĐ TĐKT họp xét. CT xã chỉ ký QĐ công nhận CSTĐCS khi có QĐ công nhận sáng kiến trước đó.

### 13.2 Đề nghị Bằng khen CT tỉnh nhưng quá số lượng

**Xử lý:** Xã dưới 50 người chỉ được đề nghị tối đa 02 cá nhân. Nếu nhiều hơn → HĐ TĐKT xã phải bỏ phiếu lựa chọn, lấy người có số phiếu cao nhất. Biên bản phải ghi rõ kết quả bỏ phiếu.

### 13.3 Tập thể vừa đề nghị TLĐXS vừa đề nghị Bằng khen CT tỉnh

**Xử lý:** Từ QĐ sửa đổi QĐ 81/2025 (dự thảo): trong 1 năm không xét đồng thời TLĐXS và Bằng khen CT tỉnh cho cùng 1 tập thể. **Phương án an toàn:** chỉ chọn 1 trong 2.

### 13.4 Khen thưởng thành tích PCTT, chống dịch

**Xử lý:** Áp dụng khen thưởng **đột xuất** hoặc khen theo **thủ tục đơn giản**. Hồ sơ gọn (Tờ trình + Báo cáo tóm tắt). CT xã ký Giấy khen ngay, hoặc lập hồ sơ trình CT tỉnh Bằng khen đột xuất.

### 13.5 Cá nhân nghỉ thai sản 6 tháng — có xét LĐTT không?

**Xử lý:** Nghỉ thai sản theo chế độ được **loại trừ** khỏi điều kiện "nghỉ từ 40 ngày" → vẫn xét LĐTT nếu đủ tiêu chuẩn khác. (Điều 24 khoản 6 Luật TĐKT 2022)

---

## 14. THI ĐUA, KHEN THƯỞNG NGÀNH GIÁO DỤC (LIÊN QUAN XÃ)

> **Căn cứ:** TT 07/2026/TT-BGDĐT ngày 15/02/2026 (thay thế TT 29/2023/TT-BGDĐT) | CV 3987/BGDĐT-TCCB tháng 6/2026 | NĐ 152/2025/NĐ-CP
> **Liên quan xã:** Từ 01/7/2025 (mô hình 2 cấp), xã quản lý trực tiếp trường MN và TH → xã có trách nhiệm TĐKT đối với giáo viên, nhân viên, tập thể trường thuộc quyền quản lý.

### 14.1 Thẩm quyền xã đối với TĐKT trường học

| Nội dung | Thẩm quyền | Ghi chú |
|---|---|---|
| Giấy khen CT xã cho giáo viên, nhân viên, tập thể trường | CT xã ký | Trường thuộc xã quản lý |
| LĐTT cho giáo viên, nhân viên trường | Hiệu trưởng ký (nếu trường có pháp nhân) hoặc CT xã | Tùy cơ cấu quản lý |
| CSTĐCS cho giáo viên | HĐ TĐKT xã xét → CT xã ký | Sáng kiến phải được HĐ sáng kiến xã công nhận |
| TLĐTT cho trường | CT xã ký | Trường thuộc quyền quản lý |
| Đề nghị Bằng khen Bộ trưởng GDĐT | Qua Sở GDĐT hoặc CT tỉnh | Xã lập hồ sơ → Sở GDĐT trình Bộ |
| Kỷ niệm chương "Vì sự nghiệp giáo dục" | Qua Sở GDĐT | Xem điều kiện tại mục 14.3 |

### 14.2 Đề nghị Bằng khen Bộ trưởng GDĐT (TT 07/2026 Điều 9)

**Đối tượng:** Giáo viên, cán bộ quản lý, tập thể trường thuộc phạm vi quản lý của xã, có thành tích tiêu biểu xuất sắc.

**Tuyến trình:** CT UBND xã → Sở GDĐT tỉnh Nghệ An → Bộ GDĐT (qua Vụ Tổ chức cán bộ).

**Tiêu chuẩn cá nhân** (đạt 1 trong các tiêu chuẩn):
- Có thành tích tiêu biểu, xuất sắc khi tổng kết phong trào thi đua do Thủ tướng/Bộ GDĐT phát động
- Lập thành tích xuất sắc đột xuất có phạm vi ảnh hưởng ngành GD
- 02 lần liên tục được CSTĐCS hoặc liên tục từ 02 năm hoàn thành xuất sắc nhiệm vụ kèm sáng kiến/đề tài
- Cá nhân hoàn thành tốt nhiệm vụ 05 năm trước khi nghỉ hưu, chưa được Bằng khen Bộ trưởng

**Thời hạn gửi hồ sơ:** Trước ngày **31/01** hàng năm (khen thường xuyên); khen đột xuất gửi ngay sau khi lập thành tích.

### 14.3 Kỷ niệm chương "Vì sự nghiệp giáo dục" (TT 07/2026 Điều 8)

**Đối tượng tại xã:** Nhà giáo, cán bộ quản lý giáo dục tại trường MN, TH thuộc xã.

| Điều kiện | Thời gian công tác |
|---|---|
| Giáo viên vùng bình thường | ≥ 20 năm (nam) / ≥ 15 năm (nữ) |
| Giáo viên vùng ĐBKK (xã Nghĩa Lâm là vùng DTTS) | Xét sớm hơn 05 năm so với quy định trên |
| Cá nhân ngoài ngành GD có đóng góp cho GD | ≥ 05 năm lãnh đạo, nhiều đóng góp |

**Tuyến trình:** CT xã xác nhận thành tích → Sở GDĐT tổng hợp → Bộ GDĐT (Vụ TCCB).

### 14.4 Cụm thi đua Sở GDĐT — Nghệ An

Theo CV 3987/BGDĐT-TCCB tháng 6/2026:
- **Nghệ An thuộc Cụm thi đua số 4** (9 Sở: Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi, Gia Lai, Đắk Lắk, Khánh Hòa, Lâm Đồng)
- Năm học 2025–2026: Nghệ An là **Phó Trưởng cụm** (Trưởng cụm: Quảng Ngãi)
- **Chỉ tiêu:** Cụm 4 được xét tối đa 01 Cờ thi đua + 03 Bằng khen Bộ trưởng

**Ý nghĩa với xã:** Khi xã đề nghị khen thưởng trong lĩnh vực GD, cần biết Sở GDĐT Nghệ An đang ở vai trò Phó trưởng cụm → có áp lực thi đua → xã cần chuẩn bị tốt hồ sơ minh chứng cho các trường thuộc xã quản lý.

### 14.5 Khung tiêu chí chấm điểm thi đua Sở GDĐT (CV 3987)

Các lĩnh vực liên quan xã quản lý trường (tổng 750 điểm + 50 điểm thưởng):

| TT | Lĩnh vực | Điểm tối đa | Nội dung liên quan xã |
|---|---|---|---|
| I | Lãnh đạo, chỉ đạo, quản lý | 100 | Phương châm "6 rõ"; giải pháp đột phá mô hình 2 cấp; tạo động lực CCVC |
| II | Chất lượng GD mầm non | 100 | Phổ cập GDMN 3–5 tuổi; tỷ lệ trẻ 5 tuổi ra lớp; an toàn trẻ; dinh dưỡng |
| III | Chất lượng GD phổ thông | 100 | Tỷ lệ huy động HS vào lớp 1 (100%); CĐS, kỹ năng sống, STEM |
| IV | GDTX và GDNN | 100 | Xóa mù chữ; TTHTCĐ hoạt động ≥4 chuyên đề/năm |
| V | Quản lý HS và chất lượng | 100 | An toàn trường học; VSATTP; tư vấn tâm lý; trường đạt chuẩn QG |
| VI | Đội ngũ và CSVC | 100 | Tuyển dụng nhà giáo; kiên cố hóa phòng học ≥95%; thiết bị DH |
| VII | CĐS, CCHC, hội nhập | 100 | Chuyển đổi số giáo dục; CCHC; hội nhập quốc tế |

> **Lưu ý cho CT xã:** Khi xã bình xét TĐKT cho các trường thuộc quản lý, nên đối chiếu thành tích với các tiêu chí này để hồ sơ đề nghị khen thưởng lên Sở GDĐT có tính thuyết phục.

---

## 15. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ hạn | Gửi | Nội dung chính |
|---|---|---|---|
| Kết quả phong trào thi đua | 6 tháng + năm | Sở Nội vụ | Phong trào, kết quả, khó khăn |
| Tổng kết công tác TĐKT | Hàng năm | Sở Nội vụ | Danh hiệu đã công nhận, khen thưởng đã thực hiện |
| Hồ sơ đề nghị khen cấp trên | Theo mốc thời hạn | Sở Nội vụ | Theo quy định tại Mục 7 |

---

## 16. CÂU LỆNH MẪU

- "Hồ sơ đề nghị Bằng khen CT tỉnh cho cá nhân tiêu biểu gồm những gì?"
- "Xã dưới 50 người được đề nghị bao nhiêu Bằng khen CT tỉnh?"
- "Soạn QĐ công nhận Chiến sĩ thi đua cơ sở năm 2026"
- "Soạn Hướng dẫn tổng kết phong trào thi đua, công tác khen thưởng năm 2026"
- "Điều kiện xét sáng kiến cơ sở cho công chức xã?"
- "Tỷ lệ phiếu bầu tối thiểu để công nhận CSTĐCS?"
- "Ai không được xét khen thưởng cuối năm?"
- "Soạn Tờ trình đề nghị khen thưởng đột xuất về thành tích PCTT"
- "Mức tiền thưởng khi được Giấy khen CT xã?"
- "Quy trình bình xét Gia đình văn hóa tại thôn?"
- "Soạn báo cáo tổng kết phong trào thi đua năm 2026 xã Nghĩa Lâm"
- "Giáo viên mầm non 18 năm công tác — đủ điều kiện Kỷ niệm chương GD chưa?"
- "Hồ sơ đề nghị Bằng khen Bộ trưởng GDĐT cho giáo viên tiểu học xuất sắc?"
- "Nghệ An thuộc cụm thi đua nào của Sở GDĐT? Chỉ tiêu bao nhiêu?"

---

## 17. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`danh-gia-cong-chuc-xa`** — NĐ 335/2025 đánh giá CBCC → kết quả xếp loại là căn cứ xét danh hiệu thi đua
- **`quan-ly-can-bo-cong-chuc-xa`** — nâng lương, kỷ luật → ảnh hưởng điều kiện khen thưởng
- **`lao-dong-viec-lam-xa`** — phần BHXH, lao động (đã tách TĐKT sang skill này)
- **`van-hoa-the-thao-xa`** — bình xét Gia đình văn hóa, Thôn văn hóa
- **`tai-chinh-ngan-sach-xa`** — quỹ thi đua khen thưởng, chi tiền thưởng
- **`dieu-hanh-ubnd-xa`** — tổ chức hội nghị tổng kết, phiên họp UBND xét TĐKT
- **`mtqg-ntm-xa`** — phong trào thi đua xây dựng NTM, khen thưởng NTM
- **`phong-chong-tham-nhung-xa`** — điều kiện không khen khi có tham nhũng, tiêu cực
- **`quan-ly-giao-duc-xa`** — quản lý trường MN, TH thuộc xã → TĐKT ngành GD liên quan mục 14
