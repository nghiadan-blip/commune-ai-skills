---
name: dau-tu-cong-xa
description: "Hỗ trợ toàn bộ nghiệp vụ đầu tư công tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: kế hoạch đầu tư công, phân bổ vốn đầu tư công, danh mục dự án đầu tư công, quyết định đầu tư, phê duyệt chủ trương đầu tư, vốn đầu tư công xã, giải ngân vốn đầu tư, thanh toán vốn ĐTC, quyết toán vốn ĐTC, kiểm soát chi ĐTC, vượt tổng mức đầu tư, điều chỉnh dự án, nguồn vốn chương trình MTQG, vốn ngân sách xã, vốn tỉnh bổ sung có mục tiêu, nợ xây dựng cơ bản. Cũng kích hoạt với: ĐTC, vốn ĐTC, kế hoạch ĐTC, danh mục ĐTC, phê duyệt dự án, QĐ đầu tư, nguồn vốn, giải ngân, thanh toán khối lượng, quyết toán công trình, Luật ĐTC 2024, NĐ 127/2025, NĐ 85/2025, NĐ 275/2025, Luật 90/2025/QH15, Kho bạc NN, kiểm soát chi, tỷ lệ giải ngân, nợ đọng XDCB."
---


## v0.8 Migration Guard

- Purpose: operate only within đầu tư công, kế hoạch vốn và chủ trương đầu tư workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Đầu Tư Công — Xã Nghĩa Lâm

> **Căn cứ:** Luật Đầu tư công 2024 (sửa đổi bởi Luật 90/2025/QH15) | NĐ 85/2025/NĐ-CP (sửa đổi bởi NĐ 275/2025) | NĐ 127/2025/NĐ-CP | TT 133/2025/TT-BTC
> **Ngưỡng quan trọng:** Dự án nhóm C ≤ 15 tỷ đồng — CT UBND xã quyết định chủ trương đầu tư, không cần trình tỉnh phê duyệt.

---

## A. PHÂN CẤP THẨM QUYỀN ĐẦU TƯ CÔNG

### A1. Thẩm quyền CT UBND xã trong đầu tư công

| Nội dung | Thẩm quyền | Căn cứ |
|---|---|---|
| Quyết định chủ trương đầu tư dự án nhóm C (≤ 15 tỷ, vốn xã quản lý) | CT UBND xã | Điều 18 Luật ĐTC + Luật 90/2025 |
| Quyết định đầu tư dự án nhóm C (≤ 15 tỷ) | CT UBND xã | Điều 39 Luật ĐTC |
| Phê duyệt kế hoạch lựa chọn nhà thầu | CT UBND xã | Luật Đấu thầu 22/2023 |
| Phê duyệt hồ sơ mời thầu, kết quả lựa chọn nhà thầu (trong phân cấp) | CT UBND xã | Theo QĐ phân cấp tỉnh |
| Lập, phê duyệt kế hoạch đầu tư công trung hạn và hàng năm của xã | HĐND xã thông qua, CT UBND xã ban hành | Điều 51 Luật ĐTC |

### A2. Ngưỡng phân loại dự án (theo Luật ĐTC 2024)

| Nhóm | Tổng mức đầu tư | Thẩm quyền quyết định đầu tư |
|---|---|---|
| Dự án **quan trọng quốc gia** | > 30.000 tỷ | Quốc hội |
| Dự án **nhóm A** | > 2.300 tỷ (Đồng bằng) | Thủ tướng |
| Dự án **nhóm B** | > 120 tỷ đến ≤ 2.300 tỷ | UBND tỉnh |
| Dự án **nhóm C** | ≤ 120 tỷ — xã quản lý ≤ **15 tỷ** | CT UBND xã |

> Với xã Nghĩa Lâm: mọi dự án > 15 tỷ đồng phải trình UBND tỉnh quyết định chủ trương.

---

## B. QUY TRÌNH ĐẦU TƯ DỰ ÁN NHÓM C CẤP XÃ

### B1. Sơ đồ quy trình tổng thể

```
GIAI ĐOẠN 1 — CHUẨN BỊ ĐẦU TƯ
  ① Xác định nhu cầu đầu tư (UBND xã đề xuất / dân kiến nghị)
  ② Lập Báo cáo đề xuất chủ trương đầu tư
  ③ CT UBND xã phê duyệt chủ trương đầu tư (dự án nhóm C ≤ 15 tỷ)
     → HĐND xã thông qua nếu dùng vốn ngân sách xã

GIAI ĐOẠN 2 — THỰC HIỆN ĐẦU TƯ
  ④ Lập báo cáo kinh tế kỹ thuật / thiết kế bản vẽ thi công + dự toán
  ⑤ CT UBND xã phê duyệt Báo cáo KTKT / thiết kế + dự toán
  ⑥ Lập và phê duyệt Kế hoạch lựa chọn nhà thầu (KHLCNT)
  ⑦ Tổ chức lựa chọn nhà thầu (đấu thầu / chỉ định thầu / mua sắm trực tiếp)
  ⑧ Ký hợp đồng thi công với nhà thầu được chọn
  ⑨ Triển khai thi công — giám sát thi công
  ⑩ Nghiệm thu từng giai đoạn, thanh toán khối lượng hoàn thành
  ⑪ Nghiệm thu bàn giao công trình hoàn thành

GIAI ĐOẠN 3 — KẾT THÚC ĐẦU TƯ
  ⑫ Quyết toán vốn đầu tư (trong 9 tháng sau khi bàn giao)
  ⑬ CT UBND xã phê duyệt quyết toán vốn ĐTC
  ⑭ Đưa vào quản lý, sử dụng tài sản công
```

### B2. Hình thức lựa chọn nhà thầu theo giá trị gói thầu

| Giá trị gói thầu | Hình thức | Ghi chú |
|---|---|---|
| Dịch vụ tư vấn ≤ 500 triệu | Chỉ định thầu | Theo Luật ĐT 22/2023 + NĐ 24/2024 |
| Hàng hóa, XL ≤ 100 triệu | Mua sắm trực tiếp | Theo Luật ĐT 22/2023 |
| XL từ 100 tr đến 20 tỷ | Chỉ định thầu rút gọn | Nếu đủ điều kiện cấp bách |
| XL > 20 tỷ | Đấu thầu rộng rãi | Bắt buộc |
| Mua sắm thường xuyên ≤ 200 triệu | Mua sắm trực tiếp | Không cần đăng trên Hệ thống ĐTQG |

---

## C. KẾ HOẠCH ĐẦU TƯ CÔNG HÀNG NĂM

### C1. Quy trình lập kế hoạch ĐTC hàng năm

```
Tháng 6-7: UBND xã rà soát nhu cầu đầu tư, đề xuất danh mục dự án mới
Tháng 8:   Xây dựng dự thảo KH ĐTC năm tiếp theo
Tháng 9:   Lấy ý kiến Thường trực HĐND xã + UBMTTQ
Tháng 10:  Trình HĐND xã thông qua tại kỳ họp cuối năm
Tháng 11-12: UBND tỉnh giao kế hoạch → CT UBND xã ra QĐ giao KH ĐTC
Tháng 1 năm sau: Triển khai thực hiện
```

### C2. Nguyên tắc bố trí vốn ĐTC

```
✅ Ưu tiên thanh toán nợ đọng XDCB trước khi bố trí cho dự án mới
✅ Không bố trí vốn cho dự án chưa được phê duyệt chủ trương đầu tư
✅ Bố trí đủ vốn hoàn thành dự án chuyển tiếp trước khi khởi công mới
✅ Không để dự án dở dang kéo dài gây lãng phí, nợ đọng
✅ Tỷ lệ giải ngân: mục tiêu ≥ 95% KH vốn được giao trong năm
```

---

## D. THANH TOÁN VÀ KIỂM SOÁT CHI VỐN ĐTC

### D1. Quy trình thanh toán vốn ĐTC tại Kho bạc

```
① Nhà thầu thi công xong khối lượng → lập hồ sơ đề nghị thanh toán
② Chủ đầu tư (UBND xã) nghiệm thu khối lượng → ký Biên bản nghiệm thu
③ UBND xã lập hồ sơ đề nghị thanh toán gửi Kho bạc NN tỉnh Nghệ An:
   - Hợp đồng kinh tế
   - Biên bản nghiệm thu khối lượng hoàn thành
   - Bảng tính giá trị đề nghị thanh toán
   - Hóa đơn của nhà thầu
④ Kho bạc kiểm soát hồ sơ (trong 7 ngày làm việc)
⑤ Kho bạc thanh toán vào tài khoản nhà thầu
```

### D2. Các lỗi thường gặp khi thanh toán

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Kho bạc trả hồ sơ | Biên bản nghiệm thu thiếu chữ ký | Bổ sung đầy đủ chữ ký các bên |
| Từ chối thanh toán vượt dự toán | Khối lượng phát sinh chưa được phê duyệt bổ sung | Điều chỉnh dự toán trước khi thanh toán |
| Chậm thanh toán | Hồ sơ thiếu hoặc sai | Kiểm tra checklist trước khi nộp |
| Vượt kế hoạch vốn năm | Giải ngân quá nhanh | Theo dõi tiến độ giải ngân hàng tháng |

---

## E. QUYẾT TOÁN VỐN ĐẦU TƯ HOÀN THÀNH

### E1. Thời hạn quyết toán

| Loại dự án | Thời hạn nộp quyết toán | Thẩm quyền phê duyệt |
|---|---|---|
| Dự án nhóm C (≤ 15 tỷ, xã quản lý) | 9 tháng sau bàn giao | CT UBND xã |
| Dự án nhóm C (vốn tỉnh hỗ trợ) | 12 tháng sau bàn giao | Theo phân cấp |

### E2. Hồ sơ quyết toán gồm

```
✅ Tờ trình đề nghị phê duyệt quyết toán
✅ Báo cáo quyết toán vốn đầu tư (theo mẫu TT 133/2025/TT-BTC)
✅ Hồ sơ hoàn công (bản vẽ hoàn công + lý lịch công trình)
✅ Biên bản nghiệm thu hoàn thành công trình đưa vào sử dụng
✅ Thanh lý hợp đồng
✅ Bảng đối chiếu xác nhận số liệu với Kho bạc
✅ Báo cáo kiểm toán (nếu bắt buộc kiểm toán)
✅ Văn bản phê duyệt điều chỉnh dự toán (nếu có phát sinh)
```

---

## F. XỬ LÝ NỢ ĐỌNG XÂY DỰNG CƠ BẢN

Nghĩa Lâm được hình thành từ 4 xã cũ — có thể kế thừa nợ XDCB từ giai đoạn trước 01/7/2025.

```
① Rà soát toàn bộ nợ XDCB kế thừa từ 4 xã cũ
② Lập danh sách: tên công trình | giá trị nợ | nhà thầu | nguyên nhân tồn đọng
③ Báo cáo UBND tỉnh (qua Sở TC + Sở KH&ĐT) xin nguồn bố trí trả nợ
④ Ưu tiên bố trí vốn ĐTC hàng năm để trả nợ trước khi khởi công dự án mới
⑤ Không khởi công dự án mới khi còn nợ đọng chưa có phương án xử lý
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** Luật 90/2025/QH15 (sửa đổi Luật ĐTC); NĐ 275/2025 (sửa đổi NĐ 85); hướng dẫn Sở KH&ĐT Nghệ An về kế hoạch ĐTC năm 2026.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | Luật 90/2025/QH15 | Sửa đổi Luật ĐTC | Đang hiệu lực**
- CT UBND xã quyết định chủ trương đầu tư dự án nhóm C, B dùng vốn ngân sách địa phương thuộc cấp xã quản lý
- Mở rộng phân cấp mạnh hơn cho cấp xã

**09/05/2026 | NĐ 275/2025/NĐ-CP | Sửa đổi NĐ 85 hướng dẫn Luật ĐTC | Đang hiệu lực**
- Điều chỉnh một số thủ tục chuẩn bị đầu tư
- Cần: cập nhật quy trình thẩm định dự án nội bộ của xã theo NĐ mới

**09/05/2026 | NQ 28/2025/NQ-HĐND Nghệ An ngày 12/12/2025 | Phân chia nguồn thu ngân sách các cấp Nghệ An**
- Tỷ lệ phân chia nguồn thu giữa NS tỉnh và NS xã từ năm 2026
- Tiền cấp quyền khai thác KS, tài nguyên nước — điều tiết theo NQ này
- → Xã Nghĩa Lâm cần nắm tỷ lệ chia để lập dự toán NS 2026 đúng

**09/05/2026 | NQ 15/2025/NQ-HĐND Nghệ An | Thẩm quyền phê duyệt chi TX mua sắm sửa chữa**
- Ngưỡng thẩm quyền phê duyệt dự toán mua sắm, sửa chữa, cải tạo tài sản từ chi thường xuyên
- → Tra cứu mức cụ thể trước khi ký phê duyệt mua sắm, sửa chữa tài sản công

**09/05/2026 | Luật 90/2025/QH15 | Sửa đổi Luật ĐTC | Đang hiệu lực**
- CT UBND xã quyết định chủ trương đầu tư dự án nhóm C ≤ 15 tỷ vốn xã quản lý
- HĐND xã thông qua với dự án dùng vốn NS xã
- Mục tiêu giải ngân: ≥ 95% kế hoạch vốn giao trong năm

**09/05/2026 | NĐ 275/2025 sửa đổi NĐ 85/2025 | Hướng dẫn Luật ĐTC | Đang hiệu lực**
- Điều chỉnh thủ tục chuẩn bị đầu tư và điều chỉnh dự án
- NQ tháng 2/2026: Chính phủ yêu cầu ưu tiên phân bổ vốn cho dự án chuyển tiếp trước

**01/07/2025 | Quy chế 01-QC/ĐU Đảng ủy xã Nghĩa Lâm | Cơ chế kiểm soát đầu tư bởi Đảng ủy**

NGƯỠNG BẮT BUỘC XIN Ý KIẾN ĐẢNG ỦY TRƯỚC KHI PHÊ DUYỆT ĐẦU TƯ:

BTV Đảng ủy (Điều 2, khoản 10.2) → họp cho chủ trương:
  - Dự án NSNN từ 5 tỷ đồng trở lên
  - Dự án có di dời, tái định cư (mọi mức vốn)
  - Dự án ngoài ngân sách từ 5 ha đất trở lên

Thường trực Đảng ủy (Điều 3, khoản i) → xem xét, cho ý kiến:
  - Dự án NSNN từ 3 tỷ đến dưới 5 tỷ
  - Dự án liên quan khoáng sản, môi trường, nhiều hộ dân

CT UBND xã quyết độc lập (Điều 3, khoản i):
  - Dự án dưới 3 tỷ đồng
  - Thiên tai khẩn cấp: CT quyết → báo cáo Thường trực Đảng ủy sau

→ LƯU Ý: Dự án 15 tỷ thuộc thẩm quyền CT UBND xã theo Luật ĐTC (Luật 90/2025)
  nhưng VẪN PHẢI XIN Ý KIẾN BTV Đảng ủy vì ≥ 5 tỷ theo QC 01-QC/ĐU.
  Đây là cơ chế song song: pháp luật Nhà nước + lãnh đạo của Đảng.
