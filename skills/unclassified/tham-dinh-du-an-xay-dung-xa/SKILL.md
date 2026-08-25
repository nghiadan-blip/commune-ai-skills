---
name: tham-dinh-du-an-xay-dung-xa
description: "Hỗ trợ CT UBND xã Nghĩa Lâm thẩm định, rà soát và phê duyệt báo cáo kinh tế kỹ thuật (BCKTKT), thiết kế bản vẽ thi công, dự toán xây dựng trước khi ký quyết định phê duyệt. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: thẩm định báo cáo kinh tế kỹ thuật, thẩm định dự toán xây dựng, phê duyệt BCKTKT, phê duyệt thiết kế bản vẽ thi công, rà soát dự toán, kiểm tra dự toán tư vấn lập, cơ cấu chi phí xây dựng, tổng mức đầu tư, chi phí xây lắp, chi phí thiết bị, chi phí quản lý dự án, chi phí tư vấn, chi phí khác, chi phí dự phòng, bóc tách khối lượng, đơn giá xây dựng, định mức xây dựng, thẩm tra dự toán, điều chỉnh dự toán. Cũng kích hoạt với: BCKTKT, báo cáo KTKT, dự toán XD, tổng mức ĐT, TMĐT, thiết kế BVTC, chi phí GXL, chi phí QLDA, chi phí TV, dự phòng phí, NĐ 175/2024, TT 12/2021/TT-BXD, TT 13/2021, định mức, đơn giá Nghệ An, Sở Xây dựng thẩm định, phê duyệt dự toán, điều chỉnh TMĐT."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.0.0
  updated: 2026-06-13
---

# Thẩm Định Dự Án — BCKTKT — Dự Toán Xây Dựng

> **Vai trò:** CT UBND xã là người ký phê duyệt — cần đủ căn cứ để kiểm tra trước khi ký.
> Căn cứ: **NĐ 175/2024/NĐ-CP** (quản lý dự án ĐT XD) | **NĐ 85/2025/NĐ-CP** | **TT 12/2021/TT-BXD** (định mức, dự toán) | **Luật XD 135/2025** | **Luật ĐTC 2024 + Luật 90/2025**

> 💡 **Phân biệt với các skill khác:**
> - `dau-tu-cong-xa` → vốn, kế hoạch, quyết toán tổng thể
> - `quan-ly-du-an-xay-dung-xa` → hợp đồng, thi công, nghiệm thu
> - **Skill này** → thẩm định hồ sơ thiết kế + dự toán **trước khi ký phê duyệt**

---

## 1. PHÂN LOẠI DỰ ÁN — XÁC ĐỊNH HỒ SƠ CẦN LẬP

### 1.1 Dự án đầu tư công cấp xã thường gặp

| Loại | Tổng mức ĐT | Hồ sơ phải lập | Ai phê duyệt |
|---|---|---|---|
| **Dự án nhóm C** (phổ biến nhất) | ≤ 15 tỷ | BCKTKT + Thiết kế BVTC + Dự toán | CT UBND xã |
| **Dự án nhóm B** | 15–45 tỷ | Dự án đầu tư + Thiết kế cơ sở + TKBVTC + Dự toán | UBND tỉnh (xã trình) |
| **Mua sắm, sửa chữa nhỏ** | < 500 triệu | Dự toán chi phí | CT UBND xã |

> ⚠️ **Phần lớn dự án xã tự phê duyệt** là nhóm C (≤ 15 tỷ) — dùng BCKTKT thay cho Dự án đầu tư đầy đủ. Đây là trọng tâm của skill này.

### 1.2 Cấu trúc hồ sơ BCKTKT (dự án nhóm C)

```
HỒ SƠ BCKTKT GỒM 3 PHẦN:
┌─────────────────────────────────────────────────┐
│ PHẦN 1 — THUYẾT MINH                           │
│  • Sự cần thiết đầu tư                         │
│  • Mục tiêu, quy mô, địa điểm                  │
│  • Phương án kỹ thuật, công nghệ               │
│  • Giải pháp tổ chức thực hiện                  │
│  • Tổng mức đầu tư và nguồn vốn                │
│  • Hiệu quả đầu tư                             │
├─────────────────────────────────────────────────┤
│ PHẦN 2 — THIẾT KẾ BẢN VẼ THI CÔNG             │
│  • Bản vẽ mặt bằng, mặt đứng, mặt cắt         │
│  • Bản vẽ kết cấu (móng, sàn, mái...)          │
│  • Bản vẽ hạ tầng kỹ thuật (điện, nước, thoát) │
├─────────────────────────────────────────────────┤
│ PHẦN 3 — DỰ TOÁN XÂY DỰNG                     │
│  • Bóc tách khối lượng từng hạng mục            │
│  • Đơn giá, định mức áp dụng                   │
│  • Tổng hợp chi phí                            │
└─────────────────────────────────────────────────┘
```

---

## 2. CƠ CẤU CHI PHÍ DỰ ÁN XÂY DỰNG

### 2.1 Các khoản mục chi phí trong tổng mức đầu tư

| Khoản mục | Ký hiệu | Nội dung | Tỷ lệ tham khảo |
|---|---|---|---|
| **Chi phí xây dựng** | GXL | Vật liệu + nhân công + máy thi công | 60–80% TMĐT |
| **Chi phí thiết bị** | GTB | Thiết bị lắp đặt vào công trình | Tùy loại công trình |
| **Chi phí quản lý dự án** | GQLDA | Lương Ban QLDA, văn phòng phẩm... | 1,5–2% GXL+GTB |
| **Chi phí tư vấn đầu tư XD** | GTV | Thiết kế, giám sát, thẩm tra... | 3–7% GXL |
| **Chi phí khác** | GK | Đền bù GPMB, kiểm định, bảo hiểm... | Tùy thực tế |
| **Chi phí dự phòng** | GDP | Dự phòng khối lượng phát sinh + trượt giá | 5–10% các khoản trên |

**Công thức tổng mức đầu tư:**
```
TMĐT = GXL + GTB + GQLDA + GTV + GK + GDP
```

### 2.2 Chi tiết chi phí xây dựng (GXL)

```
GXL = Chi phí vật liệu + Chi phí nhân công + Chi phí máy thi công
    + Chi phí trực tiếp khác (1,5% chi phí trực tiếp)
    + Chi phí chung (6,5% chi phí nhân công)
    + Thu nhập chịu thuế tính trước (5,5% × [trực tiếp + chung])
    + Thuế GTGT (8% hoặc 10% tùy thời điểm)
```

### 2.3 Chi phí tư vấn — các khoản thường có

| Loại tư vấn | Cơ sở tính | Ghi chú |
|---|---|---|
| Lập BCKTKT / thiết kế BVTC | % theo GXL, tra bảng TT 12/2021 | Tùy cấp công trình và loại |
| Thẩm tra thiết kế + dự toán | 30–50% chi phí thiết kế | Bắt buộc với dự án nhóm C |
| Lập hồ sơ mời thầu | % theo giá gói thầu | Tra bảng TT 12/2021 |
| Giám sát thi công | % theo GXL, tra bảng TT 12/2021 | |
| Kiểm toán quyết toán | % theo TMĐT | |

---

## 3. QUY TRÌNH THẨM ĐỊNH BCKTKT TẠI XÃ

### 3.1 Ai thẩm định, ai phê duyệt

```
Đơn vị tư vấn lập BCKTKT + Thiết kế BVTC + Dự toán
    ↓
Đơn vị thẩm tra độc lập thẩm tra thiết kế + dự toán
(Bắt buộc thuê thẩm tra độc lập — không được tự thẩm tra)
    ↓
CC Địa chính-XD / Ban QLDA rà soát hồ sơ tổng thể
    ↓
Trình CT UBND xã — CT UBND xã thẩm định và ký phê duyệt
(CT UBND xã là cấp phê duyệt — không cần trình tỉnh với dự án nhóm C ≤ 15 tỷ)
```

> ⚠️ **Bắt buộc có kết quả thẩm tra độc lập** trước khi CT UBND xã ký phê duyệt. Nếu thiếu → không ký, yêu cầu bổ sung.

### 3.2 Checklist rà soát hồ sơ trước khi trình CT UBND xã

**Nhóm A — Tính hợp lệ hồ sơ:**
- [ ] Đủ 3 phần: Thuyết minh + Bản vẽ + Dự toán
- [ ] Có chữ ký chủ nhiệm thiết kế, chủ trì thiết kế từng bộ môn
- [ ] Có đóng dấu đơn vị tư vấn
- [ ] Có Báo cáo thẩm tra độc lập (đơn vị thẩm tra ký + đóng dấu)
- [ ] Báo cáo thẩm tra đã được tiếp thu, chỉnh sửa (có văn bản phúc đáp)

**Nhóm B — Tính phù hợp chủ trương:**
- [ ] Dự án đã được phê duyệt chủ trương đầu tư chưa?
- [ ] Quy mô, địa điểm có đúng chủ trương không?
- [ ] Nguồn vốn có trong kế hoạch ĐTC đã duyệt không?
- [ ] TMĐT có vượt mức chủ trương đã phê duyệt không? (nếu vượt > 10% → phải điều chỉnh chủ trương trước)

**Nhóm C — Tính hợp lý kỹ thuật (mức độ rà soát cơ bản):**
- [ ] Địa điểm, mặt bằng có phù hợp quy hoạch không?
- [ ] Quy mô, số tầng, diện tích có hợp lý với nhu cầu không?
- [ ] Vật liệu chủ yếu có phù hợp điều kiện địa phương không?

**Nhóm D — Tính hợp lý dự toán (các điểm cần kiểm tra):**
- [ ] Đơn giá vật liệu có dùng bảng giá công bố của Sở XD Nghệ An không?
- [ ] Định mức nhân công có dùng bảng lương vùng đúng không? (Nghĩa Lâm — vùng IV)
- [ ] Chi phí QLDA, chi phí TV có tính đúng tỷ lệ không?
- [ ] Chi phí dự phòng có vượt 10% không?
- [ ] Tổng cộng có khớp giữa dự toán chi tiết và tổng hợp không?

**Nhóm E — Rủi ro pháp lý:**
- [ ] Đất có sạch (không tranh chấp, không phong tỏa) không?
- [ ] Nếu cần GPMB — đã có phương án bồi thường chưa?
- [ ] Công trình có thuộc loại phải xin GPXD không? Đã xin chưa?

---

## 4. NHỮNG DẤU HIỆU DỰ TOÁN CÓ VẤN ĐỀ

### 4.1 Dấu hiệu dự toán bị thổi phồng

```
⚠️ Đơn giá vật liệu cao hơn thị trường > 20%
   → Yêu cầu đính kèm báo giá tối thiểu 3 nhà cung cấp

⚠️ Khối lượng bóc tách vượt quá kích thước thực tế trên bản vẽ
   → Yêu cầu đơn vị thẩm tra tính lại và đối chiếu bản vẽ

⚠️ Áp dụng định mức cũ (trước TT 12/2021) hoặc định mức không phù hợp
   → Kiểm tra số hiệu định mức, yêu cầu chỉnh sửa

⚠️ Chi phí dự phòng tính trên cả chi phí QLDA, TV, GK
   → Dự phòng chỉ tính trên GXL + GTB + phần GK trực tiếp liên quan

⚠️ Trùng lắp hạng mục (cùng 1 việc tính 2 lần)
   → Đối chiếu từng hạng mục trong bảng bóc tách

⚠️ Thiếu VAT hoặc tính VAT sai (nhầm 8% và 10%)
   → Kiểm tra thời điểm áp dụng VAT ưu đãi
```

### 4.2 Dấu hiệu dự toán bị thiếu (gây vượt dự toán sau này)

```
⚠️ Không tính chi phí san lấp mặt bằng, phá dỡ công trình cũ
⚠️ Không tính chi phí kết nối hạ tầng (đường vào, điện, nước)
⚠️ Không tính chi phí kiểm định, thí nghiệm vật liệu
⚠️ Thiếu hạng mục thiết bị nội thất, thiết bị vệ sinh
⚠️ Không tính chi phí bảo hiểm công trình (bắt buộc với công trình ≥ cấp IV)
⚠️ Dự phòng quá thấp (< 5%) với công trình có địa chất phức tạp
```

### 4.3 Nguyên tắc xử lý khi phát hiện vấn đề

```
Phát hiện bất thường → KHÔNG ký ngay
    ↓
Ghi rõ điểm cần làm rõ bằng văn bản
    ↓
Yêu cầu đơn vị tư vấn giải trình + chỉnh sửa
    ↓
Đơn vị thẩm tra xác nhận đã chỉnh sửa đạt yêu cầu
    ↓
CT UBND xã ký phê duyệt
```

---

## 5. PHÂN TÍCH DỰ TOÁN — HƯỚNG DẪN ĐỌC HIỂU

### 5.1 Cấu trúc bảng dự toán tổng hợp

```
BẢNG TỔNG HỢP DỰ TOÁN CÔNG TRÌNH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
I. Chi phí xây dựng (GXL)              xxx.xxx.xxx đ
   1.1 Phần nền móng                    xxx.xxx.xxx đ
   1.2 Phần thân, mái                   xxx.xxx.xxx đ
   1.3 Hoàn thiện                       xxx.xxx.xxx đ
   1.4 Hạ tầng kỹ thuật                 xxx.xxx.xxx đ
II. Chi phí thiết bị (GTB)             xxx.xxx.xxx đ
III. Chi phí QLDA (GQLDA)              xxx.xxx.xxx đ
     = x% × (GXL + GTB)
IV. Chi phí tư vấn (GTV)              xxx.xxx.xxx đ
     4.1 Lập BCKTKT/thiết kế           xxx.xxx.xxx đ
     4.2 Thẩm tra thiết kế + DT        xxx.xxx.xxx đ
     4.3 Lập HSMT                      xxx.xxx.xxx đ
     4.4 Giám sát thi công             xxx.xxx.xxx đ
V. Chi phí khác (GK)                   xxx.xxx.xxx đ
     5.1 Bảo hiểm công trình            xxx.xxx.xxx đ
     5.2 Kiểm định, thí nghiệm         xxx.xxx.xxx đ
VI. Chi phí dự phòng (GDP)             xxx.xxx.xxx đ
     = 10% × (I + II + III + IV + V)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TỔNG MỨC ĐẦU TƯ                        xxx.xxx.xxx đ
```

### 5.2 Đơn giá vật liệu — cách kiểm tra nhanh

Sở Xây dựng Nghệ An công bố **bảng giá vật liệu xây dựng hàng quý**. Khi rà soát dự toán:
- Yêu cầu tư vấn ghi rõ **nguồn đơn giá**: bảng công bố quý mấy, năm nào
- Đối chiếu với bảng giá **hiện hành** tại thời điểm lập dự toán
- Vật liệu đặc chủng (chưa có trong bảng công bố): phải có **báo giá của ≥ 3 nhà cung cấp**

### 5.3 Vùng lương và nhân công tại Nghĩa Lâm

- Nghĩa Lâm thuộc huyện Nghĩa Đàn → **Vùng IV** (mức lương tối thiểu vùng thấp nhất)
- Đơn giá nhân công trong dự toán phải áp dụng **bảng nhân công vùng IV** của Sở XD Nghệ An
- Nếu thấy đơn giá nhân công cao bất thường → kiểm tra có nhầm sang vùng I/II/III không

---

## 6. QUYẾT ĐỊNH PHÊ DUYỆT BCKTKT — NỘI DUNG BẮT BUỘC

### 6.1 Nội dung Quyết định phê duyệt

Quyết định phê duyệt BCKTKT của CT UBND xã phải ghi đầy đủ:

```
1. Tên công trình
2. Địa điểm xây dựng (thôn, xã)
3. Chủ đầu tư: UBND xã Nghĩa Lâm
4. Hình thức quản lý dự án (chủ đầu tư trực tiếp / thuê BQLDA)
5. Tổng mức đầu tư: [số tiền] đồng, trong đó:
   - Chi phí xây dựng: ...
   - Chi phí tư vấn: ...
   - Chi phí QLDA: ...
   - Chi phí khác: ...
   - Chi phí dự phòng: ...
6. Nguồn vốn: [ngân sách xã / tỉnh bổ sung / MTQG ...]
7. Thời gian thực hiện: từ ... đến ...
8. Hình thức lựa chọn nhà thầu: [chỉ định thầu / đấu thầu]
9. Yêu cầu thực hiện: Phòng Kinh tế phối hợp, HĐND xã giám sát...
```

### 6.2 Các sai sót phổ biến trong Quyết định phê duyệt

| Sai sót | Hậu quả | Cách tránh |
|---|---|---|
| Không ghi rõ nguồn vốn | Kho bạc từ chối thanh toán | Ghi đúng tên nguồn, năm kế hoạch |
| Tổng mức không khớp dự toán | Rủi ro sai số liệu thanh quyết toán | Đối chiếu kỹ trước khi ký |
| Thiếu hình thức lựa chọn nhà thầu | Phải ban hành thêm QĐ phê duyệt KHLCNT riêng | Ghi rõ trong QĐ phê duyệt BCKTKT |
| Không ghi thời gian thực hiện | Không có căn cứ xử lý chậm tiến độ | Ghi rõ năm bắt đầu — năm hoàn thành |

---

## 7. ĐIỀU CHỈNH BCKTKT VÀ DỰ TOÁN

### 7.1 Khi nào phải điều chỉnh

| Tình huống | Mức điều chỉnh | Thủ tục |
|---|---|---|
| Phát sinh khối lượng ≤ 10% dự toán được duyệt | Trong phạm vi dự phòng | CT UBND xã phê duyệt điều chỉnh dự toán |
| Phát sinh khối lượng > 10% nhưng ≤ TMĐT | Vẫn trong TMĐT | CT UBND xã phê duyệt điều chỉnh dự toán |
| Vượt TMĐT được duyệt | Vượt TMĐT | Phải điều chỉnh TMĐT — CT UBND xã phê duyệt lại BCKTKT |
| Vượt TMĐT + vượt chủ trương | Vượt chủ trương | Phải điều chỉnh chủ trương → HĐND xã thông qua lại |

### 7.2 Nguyên tắc điều chỉnh an toàn

```
✅ Ưu tiên dùng dự phòng trong phạm vi TMĐT được duyệt
✅ Phải có văn bản phê duyệt TRƯỚC KHI phát sinh
✅ Lập lại dự toán điều chỉnh — có thẩm tra lại
✅ Báo cáo Sở Tài chính khi vượt TMĐT
✅ Ghi rõ lý do điều chỉnh trong Quyết định
⛔ Không ký thanh toán phần phát sinh khi chưa có phê duyệt
```

---

## 8. ĐẶC THÙ THẨM ĐỊNH DỰ ÁN MTQG TẠI NGHĨA LÂM

Dự án từ vốn MTQG (NTM, giảm nghèo, DTTS) có thêm yêu cầu:

| Yêu cầu thêm | Nội dung |
|---|---|
| **Phù hợp danh mục phân bổ vốn** | Hạng mục trong dự án phải khớp danh mục được HĐND/UBND phê duyệt phân bổ |
| **Đúng đối tượng thụ hưởng** | Vùng DTTS, thôn đặc biệt khó khăn, hộ nghèo... phải đúng với QĐ phân bổ |
| **Không trùng vốn** | Cùng hạng mục không được dùng 2 nguồn vốn chi |
| **Cơ chế đặc thù cộng đồng** | Một số dự án MTQG cho phép dân tự làm — dự toán tính theo cơ chế riêng |
| **Báo cáo định kỳ** | Tiến độ giải ngân theo yêu cầu báo cáo MTQG |

> Khi thẩm định dự án MTQG → kích hoạt thêm skill `mtqg-dieu-phoi-xa` để rà soát nguồn vốn và đối tượng.

---

## 9. CẢNH BÁO PHÁP LÝ KHI KÝ PHÊ DUYỆT

```
⛔ KHÔNG ký phê duyệt khi:
   • Chưa có quyết định phê duyệt chủ trương đầu tư
   • Dự án chưa có trong kế hoạch ĐTC đã duyệt
   • Thiếu kết quả thẩm tra độc lập thiết kế + dự toán
   • TMĐT vượt chủ trương > 10% mà chưa điều chỉnh chủ trương
   • Nguồn vốn chưa được bố trí trong kế hoạch

⚠️ CẨN TRỌNG khi:
   • Dự án có GPMB — phải có phương án bồi thường trước
   • Địa điểm chưa xác định rõ (đất công/đất dân)
   • Tư vấn thiết kế chưa có chứng chỉ hành nghề phù hợp
   • Dự toán chênh lệch lớn (> 30%) so với suất đầu tư thông thường

✅ AN TOÀN khi:
   • Đủ hồ sơ theo checklist mục 3.2
   • Đơn vị thẩm tra độc lập đã xác nhận đạt yêu cầu
   • TMĐT trong phạm vi chủ trương được duyệt
   • Nguồn vốn rõ ràng, đã có trong kế hoạch
```

---

## 10. SUẤT VỐN ĐẦU TƯ THAM KHẢO

Dùng để kiểm tra nhanh tính hợp lý của TMĐT (đơn vị: triệu đồng):

| Loại công trình | Suất vốn tham khảo | Ghi chú |
|---|---|---|
| Đường giao thông nông thôn (bê tông) | 800–1.200 tr/100m (rộng 3,5m) | Tùy địa hình |
| Nhà văn hóa thôn cấp IV | 500–800 tr/căn | Tùy quy mô |
| Phòng học (1 phòng, cấp IV) | 600–900 tr/phòng | Tùy khu vực |
| Công trình nước sạch nhỏ | 200–500 tr/công trình | Tùy công suất |
| Kênh mương thủy lợi (bê tông) | 800–1.500 tr/100m | Tùy tiết diện |
| Nhà bia tưởng niệm, công trình tưởng niệm | 300–600 tr | |
| Sân thể thao thôn | 200–400 tr | |

> ⚠️ **Đây chỉ là tham khảo** — không dùng thay thế dự toán chi tiết. Nếu dự toán chênh lệch > 30% suất vốn → yêu cầu tư vấn giải trình.

---

## 11. CÂU LỆNH MẪU

- "Rà soát dự toán công trình đường giao thông nông thôn 500m trị giá 800 triệu — có hợp lý không?"
- "Hồ sơ BCKTKT nhà văn hóa thôn cần những thành phần gì?"
- "Tôi nhận được dự toán, cần kiểm tra những điểm gì trước khi ký phê duyệt?"
- "Chi phí QLDA tính bao nhiêu % là đúng?"
- "Dự toán có phát sinh thêm 15% — thủ tục điều chỉnh như thế nào?"
- "Soạn Quyết định phê duyệt BCKTKT công trình [tên]"

---

## 12. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung áp dụng |
|---|---|
| **NĐ 175/2024/NĐ-CP** | Quản lý dự án ĐT XD — phân loại, thẩm định, phê duyệt |
| **TT 12/2021/TT-BXD** | Định mức chi phí tư vấn, QLDA, chi phí khác |
| **TT 13/2021/TT-BXD** | Định mức xây dựng |
| **NĐ 85/2025/NĐ-CP** | Quản lý chất lượng, thẩm tra, nghiệm thu |
| **Luật XD 135/2025** | Thẩm quyền phê duyệt, điều kiện năng lực tư vấn |
| **Sở XD Nghệ An — Bảng giá vật liệu** | Công bố hàng quý — bắt buộc áp dụng |
| **Sở XD Nghệ An — Đơn giá nhân công** | Theo vùng (Nghĩa Lâm = vùng IV) |

---

## 13. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`dau-tu-cong-xa`** → phê duyệt chủ trương, kế hoạch ĐTC, thanh quyết toán tổng thể
- **`quan-ly-du-an-xay-dung-xa`** → sau khi có dự toán phê duyệt: hợp đồng, thi công, nghiệm thu
- **`tai-chinh-ngan-sach-xa`** → khi dự án dùng chi thường xuyên (sửa chữa nhỏ < 500 triệu)
- **`mtqg-dieu-phoi-xa`** → khi dự án dùng vốn MTQG: rà soát nguồn vốn, đối tượng
- **`tham-dinh-van-ban-ubnd-xa`** → khi soạn thảo Quyết định phê duyệt BCKTKT cần thẩm định thể thức
