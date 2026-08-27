---
name: chuong-trinh-mtqg-xa
description: "Hỗ trợ điều phối, lập kế hoạch, quản lý nguồn vốn và báo cáo tổng hợp 3 Chương trình Mục tiêu Quốc gia tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: 3 chương trình MTQG, phân bổ vốn MTQG, lồng ghép vốn 3 chương trình, kế hoạch thực hiện MTQG, báo cáo MTQG, giải ngân MTQG, Ban chỉ đạo MTQG, điều phối 3 chương trình, vốn NTM + giảm nghèo + 1719 cùng lúc. Cũng kích hoạt với: 3 CTMTQG, MTQG tổng hợp, lồng ghép vốn, BCĐ các CTMTQG, kế hoạch vốn MTQG năm, giải ngân 3 chương trình, báo cáo tổng hợp MTQG, tránh chồng chéo MTQG, phân công PCT theo MTQG, Nghị quyết số 111/2024/QH15, NĐ 38/2023, gia hạn CTMTQG 2026."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Điều Phối 3 Chương Trình MTQG — Xã Nghĩa Lâm

> **3 Chương trình MTQG đang thực hiện tại Nghĩa Lâm:**
> 1. **NTM** — Xây dựng Nông thôn mới (QĐ 263/2022/QĐ-TTg, gia hạn đến 2025 + QĐ 51/2025/QĐ-TTg giai đoạn 2026-2030)
> 2. **Giảm nghèo** — Giảm nghèo bền vững 2021-2025 (NQ 24/2021/QH15, gia hạn đến hết 2026 theo NQ 111/2024/QH15)
> 3. **DTTS-1719** — Phát triển KT-XH vùng DTTS&MN 2021-2030 (QĐ 1719/QĐ-TTg, giai đoạn 2 từ 2026)
>
> **Skill riêng cho từng chương trình:** `nong-thon-moi-xa` | `ho-ngheo-can-ngheo-xa` | `dan-toc-ton-giao-xa`

---

## A. PHÂN CÔNG PHỤ TRÁCH 3 CTMTQG TẠI XÃ NGHĨA LÂM

### A1. Phân công theo QĐ phân công nhiệm vụ

| Chương trình | Trưởng BCĐ | PCT chủ trì | PCT phối hợp |
|---|---|---|---|
| **NTM** | CT Nguyễn Hùng Cường | **Lô Xuân Du** (kinh tế-hạ tầng) | Nguyễn Huy Anh (VH-XH) |
| **Giảm nghèo** | CT Nguyễn Hùng Cường | **Nguyễn Huy Anh** (VH-XH) | Lô Xuân Du (hạ tầng) |
| **DTTS 1719** | CT Nguyễn Hùng Cường | **Nguyễn Huy Anh** (VH, dân tộc) | Lô Xuân Du (đất, hạ tầng, SX) |

> CT UBND xã Nguyễn Hùng Cường là Trưởng BCĐ cả 3 CTMTQG → ký toàn bộ QĐ, kế hoạch, báo cáo cấp xã.

### A2. Phòng/bộ phận chủ trì từng chương trình

| Chương trình | Phòng chủ trì | CC đầu mối |
|---|---|---|
| NTM | Phòng Kinh tế | CC Địa chính-NN-XD |
| Giảm nghèo | Phòng VH-XH | CC Văn hóa-Xã hội |
| DTTS 1719 | Phòng VH-XH (DA VH-XH) + Phòng Kinh tế (DA hạ tầng-đất-SX) | Phối hợp 2 phòng |

---

## B. NGUỒN VỐN VÀ NGUYÊN TẮC LỒNG GHÉP

### B1. Nguồn vốn từng chương trình

| Nguồn | NTM | Giảm nghèo | DTTS 1719 |
|---|---|---|---|
| Ngân sách TW | ✅ | ✅ | ✅ |
| NS tỉnh Nghệ An | ✅ | ✅ | ✅ |
| NS xã đối ứng | ✅ (tỷ lệ do tỉnh quy định) | ✅ | ✅ |
| Huy động cộng đồng | ✅ (dân đóng góp tự nguyện) | ✅ | ✅ |
| Doanh nghiệp, XHH | ✅ | ✅ | ❌ (ít) |

### B2. Nguyên tắc lồng ghép — TRÁNH CHỒNG CHÉO

```
QUY TẮC VÀNG: 1 hạng mục công trình chỉ được dùng VỐN CỦA 1 CHƯƠNG TRÌNH

VÍ DỤ ĐÚNG:
  Đường xóm vùng DTTS → DTTS 1719 (DA4)
  Nhà ở hộ nghèo không phải DTTS → CTMTQG Giảm nghèo
  Nhà văn hóa xóm → NTM (TC2 hạ tầng)
  Vay vốn sinh kế hộ nghèo → CTMTQG Giảm nghèo

VÍ DỤ SAI (chồng chéo, bị xuất toán):
  Xây đường xóm vùng DTTS, dùng cả tiền 1719 + tiền NTM → SAI
  Hỗ trợ nhà ở hộ nghèo DTTS, dùng cả tiền 1719 + tiền GP → SAI

TRƯỜNG HỢP ĐỘC LẬP HỢP PHÁP:
  Công trình A dùng vốn NTM + công trình B dùng vốn 1719 → ĐÚNG
  (miễn là mỗi công trình chỉ dùng 1 nguồn)
```

### B3. Ưu tiên phân bổ vốn hàng năm

```
Bước 1: Lập danh sách nhu cầu toàn xã
   → Tổng hợp từ 3 chương trình (qua báo cáo CC đầu mối)

Bước 2: Xác định nguồn phù hợp cho từng hạng mục
   - Hạ tầng vùng DTTS → ưu tiên 1719
   - Nhà ở, sinh kế người nghèo → ưu tiên CTMTQG GP
   - Hạ tầng chung toàn xã → NTM

Bước 3: Bố trí vốn đối ứng xã tương ứng từng chương trình

Bước 4: Lập kế hoạch đầu tư 3 chương trình tổng hợp
   → PCT Lô Xuân Du (NTM/hạ tầng) + PCT Nguyễn Huy Anh (GP/1719-VH)
   → CT UBND xã phê duyệt

Bước 5: Trình BCĐ CTMTQG xã thông qua
Bước 6: Gửi Sở NN&MT + Sở TC + Ban Dân tộc tỉnh
```

---

## C. LỊCH TRIỂN KHAI 3 CTMTQG HÀNG NĂM

| Tháng | NTM | Giảm nghèo | DTTS 1719 |
|---|---|---|---|
| **1-2** | Họp BCĐ NTM đầu năm; phát động phong trào | Tổng kết kết quả rà soát hộ nghèo năm trước | Triển khai KH vốn năm mới từ tỉnh |
| **3-4** | Rà soát tiêu chí NTM; lên KH hạng mục năm | Lập KH giảm nghèo năm; hội nghị TK | Lập KH DA thành phần; phân bổ vốn |
| **5-6** | Khởi công công trình NTM đầu tiên | Sơ kết giảm nghèo 6 tháng | Sơ kết 1719 6 tháng; báo cáo Ban DT tỉnh |
| **7-8** | Giám sát tiến độ công trình; kiểm tra tiêu chí | Rà soát hộ nghèo phát sinh giữa năm | Đẩy nhanh giải ngân DA hạ tầng 1719 |
| **9-11** | Rà soát toàn diện tiêu chí NTM; nghiệm thu | Rà soát hộ nghèo cuối năm (tháng 9-11) | Nghiệm thu công trình; thanh quyết toán |
| **12** | Tổng kết NTM năm; báo cáo Sở NN&MT | Công nhận thoát nghèo; BC quyết toán GP | Tổng kết 1719; quyết toán gửi Ban DT tỉnh |

---

## D. BÁO CÁO TỔNG HỢP 3 CTMTQG

### D1. Báo cáo định kỳ

| Loại | Tần suất | Nơi gửi | Hạn nộp |
|---|---|---|---|
| BC tiến độ NTM | Hàng quý | Sở NN&MT Nghệ An | 15 cuối quý |
| BC tiến độ Giảm nghèo | 6 tháng + năm | Sở Nội vụ Nghệ An | 15/6 và 15/12 |
| BC tiến độ 1719 | 6 tháng + năm | Ban Dân tộc tỉnh NA | 15/6 và 15/12 |
| BC giải ngân vốn ĐTC | Hàng tháng | Sở TC + Kho bạc | 18 hàng tháng |
| BC tổng hợp 3 CTMTQG | Năm | VP UBND tỉnh | 10/12 |

### D2. Mẫu BC tổng hợp giải ngân 3 CTMTQG

```
UBND XÃ NGHĨA LÂM
BC kết quả thực hiện và giải ngân 3 CTMTQG — [Tháng/Quý/Năm]

I. KẾT QUẢ CTMTQG NTM
   - KH vốn được giao: ........... triệu đồng
   - Vốn đã giải ngân: ........... triệu đồng (....%)
   - Tiêu chí đạt mới: .../10 tiêu chí
   - Tồn tại, vướng mắc: ...

II. KẾT QUẢ CTMTQG GIẢM NGHÈO
   - KH vốn được giao: ........... triệu đồng
   - Vốn đã giải ngân: ........... triệu đồng (....%)
   - Số hộ thoát nghèo/cận nghèo: .../....hộ (....%)
   - Tồn tại, vướng mắc: ...

III. KẾT QUẢ CTMTQG DTTS 1719
   - KH vốn được giao: ........... triệu đồng
   - Vốn đã giải ngân: ........... triệu đồng (....%)
   - Số hộ DTTS được hỗ trợ: .......hộ
   - DA hoàn thành/DA đang triển khai: .../...
   - Tồn tại, vướng mắc: ...

IV. TỔNG GIẢI NGÂN 3 CTMTQG
   - Tổng KH vốn: ........... triệu
   - Tổng giải ngân: ........... triệu (....%)
   - So kế hoạch: Đạt/Không đạt → lý do

V. KIẾN NGHỊ ĐỀ XUẤT (nếu có)
```

---

## E. XỬ LÝ TÌNH HUỐNG PHỨC TẠP

### E1. Hộ nghèo đồng thời là DTTS — dùng chương trình nào?

```
Hộ nghèo người Thái, Thổ tại Nghĩa Lâm → thuộc CẢ 2 chương trình

Nguyên tắc xử lý:
1. Hỗ trợ về ĐẤT ở, đất SX → CTMTQG DTTS 1719 (DA1)
2. Hỗ trợ về NHÀ Ở → 1719 (DA3) NẾU còn nguồn; nếu hết → GP
3. Hỗ trợ VỐN VAY sinh kế → NHCSXH (chương trình GP)
4. Hỗ trợ ĐÀO TẠO NGHỀ → GP hoặc 1719 (DA6, DA10)
5. Hỗ trợ Y TẾ (BHYT) → Chính sách nhà nước thường xuyên
   (không phải từ CTMTQG)

Không được dùng 2 nguồn cho CÙNG 1 loại hỗ trợ!
```

### E2. Vốn chưa giải ngân hết năm — xử lý thế nào?

```
Nếu đến 31/10 giải ngân < 70% KH vốn năm:
  → CT UBND xã họp BCĐ khẩn, xác định nguyên nhân
  → Đề xuất điều chỉnh KH vốn (chuyển sang hạng mục khác)
  → Báo cáo Sở TC + Sở NN&MT + Ban DT tỉnh
  → Xin gia hạn giải ngân (nếu được phép)

Vốn không giải ngân hết → bị thu hồi về ngân sách tỉnh
  → Năm sau có thể bị cắt giảm KH vốn
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** Gia hạn CTMTQG Giảm nghèo và NTM; KH vốn năm 2026 từ tỉnh Nghệ An; hướng dẫn lồng ghép vốn 3 CTMTQG; NĐ 38/2023 sửa đổi.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | NQ 111/2024/QH15 | Gia hạn CTMTQG Giảm nghèo và NTM đến hết 2026**
- CTMTQG Giảm nghèo bền vững và NTM được gia hạn thực hiện hết năm 2026
- Vốn chưa giải ngân của 2 CTMTQG này được tiếp tục sử dụng đến 31/12/2026
- → Đẩy nhanh giải ngân trong năm 2026, không để tồn vốn

**09/05/2026 | QĐ 51/2025/QĐ-TTg | Bộ tiêu chí NTM giai đoạn 2026-2030 | HLực 15/2/2026**
- Thay thế bộ tiêu chí cũ; 10 tiêu chí 47 chỉ tiêu nhóm 2 do tỉnh NA quy định
- Các tiêu chí NTM từ 2026 tích hợp mạnh hơn với 2 CTMTQG còn lại

**09/05/2026 | CTMTQG DTTS 1719 giai đoạn 2 từ 2026**
- Giai đoạn 2 (2026-2030): tập trung phát triển bền vững, giảm dần hỗ trợ trực tiếp
- Nghĩa Lâm cần lập KH giai đoạn 2 gửi Ban Dân tộc tỉnh Nghệ An

*(Paste phân bổ vốn 3 CTMTQG năm 2026 cho xã Nghĩa Lâm từ Sở TC + Sở NN&MT + Ban DT vào đây)*

