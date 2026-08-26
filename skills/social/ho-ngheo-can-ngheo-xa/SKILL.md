---
name: ho-ngheo-can-ngheo-xa
description: "Hỗ trợ nghiệp vụ quản lý hộ nghèo, hộ cận nghèo, hộ mức sống trung bình (MSTB) tại UBND xã Nghĩa Lâm theo chuẩn nghèo đa chiều 2026–2030 (NĐ 351/2025/NĐ-CP). Dùng khi hỏi về: rà soát hộ nghèo định kỳ tháng 9–12, xét đưa vào/ra danh sách hộ nghèo, hộ thoát nghèo bền vững, hộ tái nghèo, phát sinh giữa năm, chuẩn nghèo đa chiều, 6 chiều thiếu hụt dịch vụ xã hội cơ bản, thu nhập bình quân đầu người vùng nông thôn, lập danh sách hộ nghèo, biên bản họp xóm rà soát, phiếu rà soát từng hộ, quyết định công nhận hộ nghèo, chính sách hỗ trợ hộ nghèo, BHYT hộ nghèo, miễn giảm học phí, hỗ trợ nhà ở hộ nghèo, vay vốn ưu đãi NHCSXH, xét duyệt hộ MSTB 2–3 triệu đồng/người/tháng, khiếu nại danh sách hộ nghèo, checklist trước khi ký quyết định, tình huống hộ không chịu kê khai, hộ DTTS thu nhập khó xác định. Kích hoạt với: NĐ 351/2025, chuẩn nghèo 2026, thiếu hụt đa chiều, VBHN 24/BNNMT, Sở NN&MT, hộ nông lâm ngư nghiệp, 87 hộ nghèo Nghĩa Lâm, danh sách 174 hộ cận nghèo."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 2.0.0
  updated: 2026-06-13
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Quản Lý Hộ Nghèo — Cận Nghèo Xã Nghĩa Lâm

## Dữ liệu nền xã Nghĩa Lâm (cập nhật cuối năm 2025)

```
Tổng số hộ:        5.360 hộ | 26 xóm/làng
Hộ nghèo:          87 hộ / 269 khẩu  → tỷ lệ 1,62%
Hộ cận nghèo:     174 hộ / 669 khẩu  → tỷ lệ 3,25%
Hộ thoát nghèo:    10 hộ / 37 khẩu  (trong năm 2025)
Hộ thoát cận nghèo: 18 hộ / 75 khẩu (trong năm 2025)
Tỷ lệ nghèo toàn tỉnh Nghệ An: 3,71% | Cận nghèo: 5,36%
```

---

## Khung pháp lý (từ 01/01/2026)

| Văn bản | Nội dung | Hiệu lực |
|---|---|---|
| NĐ 351/2025/NĐ-CP ngày 30/12/2025 | Chuẩn nghèo đa chiều QG giai đoạn 2026-2030 | 01/01/2026 |
| QĐ 24/2021/QĐ-TTg | Quy trình rà soát hộ nghèo, hộ cận nghèo hằng năm | Còn hiệu lực |
| VBHN 24/BNNMT ngày 30/7/2025 | Hợp nhất TT 13/2025 + TT 07/2021 — phương pháp rà soát | Còn hiệu lực |
| NĐ 07/2021/NĐ-CP (sửa đổi NĐ 30/2025) | Chuẩn nghèo 2021-2025 (tham chiếu chuyển tiếp) | Hết hiệu lực 31/12/2025 |
| KH 752/KH-UBND tỉnh Nghệ An | Kế hoạch rà soát hàng năm của tỉnh | Áp dụng theo năm |
| KH 55/KH-UBND xã ngày 23/9/2025 | Kế hoạch rà soát xã Nghĩa Lâm năm 2025 | Tham chiếu mẫu |

### ⚠️ Thay đổi quan trọng từ 01/7/2025
**Cơ quan quản lý hộ nghèo đã chuyển:**
- Trước: Sở Lao động - Thương binh & Xã hội
- Từ 01/7/2025: **Sở Nông nghiệp & Môi trường tỉnh Nghệ An**

→ Tất cả báo cáo, công văn, tờ trình liên quan hộ nghèo đều gửi **Sở Nông nghiệp & Môi trường**, không gửi Sở LĐTBXH.

---

## Chuẩn nghèo đa chiều 2026-2030 (NĐ 351/2025)

### Ngưỡng thu nhập

| Khu vực | Hộ nghèo | Hộ cận nghèo |
|---|---|---|
| Nông thôn | < 1.500.000 đ/người/tháng | 1.500.000 – 2.000.000 đ/người/tháng |
| Thành thị | < 2.000.000 đ/người/tháng | 2.000.000 – 2.600.000 đ/người/tháng |

> Xã Nghĩa Lâm áp dụng mức **nông thôn**.

### 6 chiều thiếu hụt dịch vụ xã hội cơ bản

| Chiều | Chỉ số đánh giá |
|---|---|
| 1. Việc làm | Có người trong độ tuổi lao động không có việc làm ổn định |
| 2. Y tế | Không có thẻ BHYT; thiếu tiếp cận dịch vụ y tế |
| 3. Giáo dục | Trẻ em trong độ tuổi không đi học; thành viên chưa tốt nghiệp THCS |
| 4. Nhà ở | Nhà tạm, dột nát; diện tích < 8m²/người |
| 5. Nước sạch & vệ sinh | Thiếu nước sạch; không có nhà tiêu hợp vệ sinh |
| 6. Thông tin | Không có phương tiện tiếp cận thông tin |

**Nguyên tắc xác định:**
- **Hộ nghèo:** Thu nhập dưới ngưỡng **VÀ** thiếu hụt từ **3 chiều** trở lên
- **Hộ cận nghèo:** Thu nhập dưới ngưỡng **HOẶC** thiếu hụt từ **3 chiều** trở lên (nhưng không đủ điều kiện hộ nghèo)
- **Hộ mức sống trung bình (nông lâm ngư nghiệp):** Thu nhập từ 2.000.000 – 3.000.000 đ/người/tháng (nông thôn)

---

## Hộ Mức Sống Trung Bình — Quy Trình Xét Riêng

### Tiêu chí xác định (NĐ 351/2025)

| Nhóm hộ | Thu nhập BQ/người/tháng (nông thôn) | Chiều thiếu hụt |
|---|---|---|
| **Hộ nghèo** | < 1.500.000 đ | Thiếu hụt ≥ 3 chiều |
| **Hộ cận nghèo** | 1.500.000 – 2.000.000 đ | Thiếu hụt < 3 chiều hoặc thu nhập thấp |
| **Hộ mức sống trung bình** (nông lâm ngư nghiệp) | 2.000.000 – 3.000.000 đ | Không phân loại theo chiều thiếu hụt |
| **Hộ bình thường** | > 3.000.000 đ | — |

> ⚠️ **Tại Nghĩa Lâm:** Hộ MSTB chủ yếu là hộ làm nông lâm nghiệp, chăn nuôi trâu bò. Thu nhập thực tế thường khó đo chính xác — áp dụng phương pháp tính thu nhập theo VBHN 24/BNNMT.

### Xét hộ MSTB — điểm khác so với hộ nghèo/CN

| | Hộ nghèo / Cận nghèo | Hộ MSTB |
|---|---|---|
| Quy trình | Xét tại xóm + UBND xã phê duyệt | Xét tại xóm + ghi nhận (không cần QĐ riêng) |
| Niêm yết | Bắt buộc ≥ 3 ngày | Bắt buộc ≥ 3 ngày |
| Chính sách đi kèm | Nhiều chính sách ưu đãi | **Không** được hưởng chính sách hộ nghèo |
| Báo cáo | Báo cáo Sở NN&MT, vào số liệu tỉnh | Tổng hợp vào báo cáo chung |
| Mục đích chính | Xác định đối tượng thụ hưởng chính sách | Phân tầng xã hội, phục vụ thống kê |

### Lưu ý thực tiễn xét MSTB tại Nghĩa Lâm

- Hộ MSTB **không được nhận** hỗ trợ BHYT, tiền điện, vay vốn ưu đãi hộ nghèo
- Hộ MSTB vẫn có thể tiếp cận vay vốn NHCSXH theo các chương trình riêng (không phải diện hộ nghèo)
- Khi hộ MSTB gặp rủi ro (thiên tai, ốm nặng...) → có thể xét bổ sung vào danh sách **hộ cận nghèo** theo quy trình phát sinh giữa năm

---

## Quy trình rà soát định kỳ hằng năm (Tháng 9–12)

### Giai đoạn 1: Chuẩn bị (Tháng 9)

**UBND xã thực hiện:**
1. Ban hành **Kế hoạch rà soát** (mẫu theo KH 55/KH-UBND xã)
   - Căn cứ: QĐ 24/2021/QĐ-TTg; KH tỉnh (năm tương ứng)
   - Nội dung: thành lập Ban chỉ đạo, phân công xóm, thời gian, biểu mẫu
2. Thành lập hoặc kiện toàn **Ban chỉ đạo rà soát** xã
3. Tổ chức tập huấn trưởng xóm, thành viên BCĐ về:
   - Chuẩn nghèo mới NĐ 351/2025
   - Phương pháp tính thu nhập theo VBHN 24/BNNMT
   - Cách ghi phiếu rà soát

### Giai đoạn 2: Rà soát tại xóm (Tháng 10–11)

**Trình tự tại mỗi xóm:**

```
Bước 1: Trưởng xóm lập danh sách sơ bộ
         → Hộ nghèo/cận nghèo năm trước
         → Hộ có nguy cơ (ốm đau, tai nạn, mất việc, thiên tai...)
         → Hộ mới phát sinh

Bước 2: Tổ rà soát xóm điều tra từng hộ
         → Phỏng vấn chủ hộ
         → Ghi Phiếu thu thập thông tin hộ gia đình
         → Tính thu nhập bình quân đầu người/tháng
         → Đánh giá 6 chiều thiếu hụt

Bước 3: Họp toàn thể cử tri xóm
         → Thông qua danh sách đề nghị
         → Lập Biên bản họp xóm (ký đủ thành phần)
         → Niêm yết công khai tại nhà văn hóa xóm (tối thiểu 3 ngày)

Bước 4: Tổng hợp gửi UBND xã
         → Danh sách đề nghị công nhận
         → Biên bản họp
         → Phiếu rà soát từng hộ
```

### Giai đoạn 3: Thẩm định và ban hành QĐ (Tháng 11–12)

**UBND xã thực hiện:**
1. Công chức Văn hóa-Xã hội tổng hợp kết quả 26 xóm
2. Kiểm tra tính hợp lệ hồ sơ từng xóm
3. Lấy ý kiến Ban chỉ đạo xã
4. **Gửi kết quả lên UBND tỉnh** xin ý kiến (theo CV 13509/UBND-VX hoặc tương đương năm mới)
5. Sau khi có ý kiến tỉnh: **Chủ tịch UBND xã ký Quyết định công nhận**
6. Gửi báo cáo → Sở Nông nghiệp & Môi trường tổng hợp

---

## Xử lý phát sinh giữa năm

### Các trường hợp đưa vào danh sách bổ sung
- Hộ gặp rủi ro đột xuất: ốm nặng, tai nạn, hỏa hoạn, thiên tai
- Hộ mới chia tách/nhập khẩu có hoàn cảnh khó khăn
- Hộ phát hiện sai sót trong rà soát định kỳ

### Quy trình xét bổ sung
```
1. Hộ dân nộp đơn đề nghị → UBND xã
2. Công chức XH xác minh thực tế tại hộ
3. Lấy ý kiến xóm (họp hoặc lấy chữ ký)
4. Trưởng xóm xác nhận
5. UBND xã tổng hợp → báo cáo Sở NN&MT xin hướng dẫn
6. Chủ tịch UBND xã ký QĐ bổ sung (sau khi có ý kiến tỉnh)
```

### Các trường hợp đưa ra khỏi danh sách
- Hộ thoát nghèo/cận nghèo do cải thiện thu nhập
- Hộ chết không còn thành viên
- Hộ chuyển đi nơi khác
- Phát hiện khai báo sai

---

## Mẫu văn bản thường dùng

### 0. Biên bản họp xóm rà soát hộ nghèo

```
CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc

BIÊN BẢN HỌP XÓM
Về việc rà soát hộ nghèo, hộ cận nghèo, hộ mức sống trung bình
năm 20...

Hồi ... giờ ngày ... tháng ... năm ...,
tại Nhà văn hóa xóm [tên xóm], xã Nghĩa Lâm.

I. THÀNH PHẦN THAM DỰ
- Chủ trì: Ông/Bà [Trưởng xóm]
- Tổ rà soát xóm: [họ tên các thành viên]
- Đại diện Mặt trận, Hội phụ nữ, Cựu chiến binh: [họ tên]
- Số hộ dân dự họp: ... hộ / tổng số ... hộ (tỷ lệ ...%)

II. NỘI DUNG HỌP
1. Thông qua tiêu chí rà soát theo NĐ 351/2025/NĐ-CP
2. Thông qua kết quả điều tra, đánh giá từng hộ
3. Biểu quyết danh sách đề nghị:

   Hộ nghèo: ... hộ (tăng/giảm ... hộ so với năm trước)
   Hộ cận nghèo: ... hộ (tăng/giảm ... hộ)
   Hộ mức sống trung bình: ... hộ
   Hộ thoát nghèo: ... hộ
   Hộ thoát cận nghèo: ... hộ

4. Kết quả biểu quyết:
   - Số phiếu đồng ý: .../...
   - Ý kiến không đồng ý (nếu có): [ghi rõ]

III. KẾT LUẬN
Cuộc họp thống nhất danh sách đính kèm.
Kết quả được niêm yết công khai từ ngày ... đến ngày ...

Trưởng xóm              Tổ rà soát              Đại diện MTTQ
(Ký, họ tên)           (Ký, họ tên)            (Ký, họ tên)
```

### 0b. Checklist Chủ tịch UBND xã trước khi ký QĐ công nhận hộ nghèo

**Hồ sơ từ các xóm:**
- [ ] Đủ 26 xóm đã nộp kết quả (không sót xóm nào)
- [ ] Mỗi xóm có: Biên bản họp xóm + Danh sách đề nghị + Phiếu rà soát từng hộ
- [ ] Biên bản họp xóm có đủ chữ ký trưởng xóm + tổ rà soát + MTTQ
- [ ] Đã niêm yết công khai tối thiểu 3 ngày tại xóm
- [ ] Không còn khiếu nại, phản đối chưa giải quyết

**Kiểm tra số liệu tổng hợp:**
- [ ] Tổng số hộ nghèo + cận nghèo + MSTB khớp với số liệu từng xóm
- [ ] Danh sách kèm QĐ ghi đủ: STT, họ tên chủ hộ, số CCCD, xóm, số khẩu, phân loại
- [ ] Có ý kiến của UBND tỉnh / Sở NN&MT về kết quả rà soát trước khi ký

**Nội dung QĐ:**
- [ ] Căn cứ pháp lý đủ (NĐ 351/2025 + QĐ 24/2021 + VBHN 24 + KH tỉnh)
- [ ] Số liệu trong QĐ khớp với danh sách đính kèm
- [ ] Nơi nhận đầy đủ (Sở NN&MT, TT Đảng ủy, TT HĐND, các đoàn thể, 26 xóm)

### 1. Kế hoạch rà soát hộ nghèo hằng năm

```
ỦY BAN NHÂN DÂN                CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
XÃ NGHĨA LÂM                       Độc lập - Tự do - Hạnh phúc
─────────────────                   ──────────────────────────────
Số: .../KH-UBND              Nghĩa Lâm, ngày ... tháng 9 năm 20...

KẾ HOẠCH
Rà soát hộ nghèo, hộ cận nghèo năm 20...
theo chuẩn nghèo đa chiều giai đoạn 2026-2030

Căn cứ Nghị định số 351/2025/NĐ-CP ngày 30/12/2025 của Chính phủ;
Căn cứ Quyết định số 24/2021/QĐ-TTg ngày 16/7/2021 của Thủ tướng CP;
Căn cứ Văn bản hợp nhất số 24/VBHN-BNNMT ngày 30/7/2025;
Căn cứ Kế hoạch số .../KH-UBND ngày ... của UBND tỉnh Nghệ An;
UBND xã Nghĩa Lâm ban hành Kế hoạch rà soát như sau:
...
```

### 2. Quyết định công nhận hộ nghèo, hộ cận nghèo

```
Căn cứ Nghị định số 351/2025/NĐ-CP ngày 30/12/2025 của Chính phủ 
quy định chuẩn nghèo đa chiều quốc gia giai đoạn 2026-2030;
Căn cứ Quyết định số 24/2021/QĐ-TTg ngày 16/7/2021 của Thủ tướng 
Chính phủ quy định quy trình rà soát hộ nghèo, hộ cận nghèo hằng năm;
Căn cứ Văn bản hợp nhất số 24/VBHN-BNNMT ngày 30/7/2025 của Bộ 
Nông nghiệp và Môi trường về phương pháp rà soát, phân loại hộ nghèo;
Căn cứ Kế hoạch số .../KH-UBND ngày ... của UBND tỉnh Nghệ An về rà 
soát hộ nghèo năm 20...;
Căn cứ Kết quả rà soát và Biên bản họp xóm các xóm trên địa bàn xã;
Xét đề nghị của Ban chỉ đạo rà soát hộ nghèo xã Nghĩa Lâm;
Theo Công văn số .../UBND-VX ngày ... của UBND tỉnh Nghệ An về kết 
quả rà soát hộ nghèo (đợt ...);

QUYẾT ĐỊNH:
Điều 1. Công nhận danh sách hộ nghèo, hộ cận nghèo, hộ thoát nghèo, 
hộ thoát cận nghèo cuối năm 20... trên địa bàn xã Nghĩa Lâm như sau:
  - Tổng số hộ trên địa bàn: ... hộ
  - Hộ nghèo: ... hộ / ... khẩu; tỷ lệ ...%
  - Hộ thoát nghèo: ... hộ / ... khẩu
  - Hộ cận nghèo: ... hộ / ... khẩu; tỷ lệ ...%
  - Hộ thoát cận nghèo: ... hộ / ... khẩu
(Có biểu chi tiết và danh sách kèm theo)

Điều 2. Quyết định này có hiệu lực kể từ ngày ký.
Chánh Văn phòng HĐND&UBND xã, Trưởng phòng Kinh tế, Trưởng phòng 
Văn hóa - Xã hội và các cơ quan, tổ chức liên quan căn cứ Quyết định 
thi hành.

Nơi nhận:                    TM. ỦY BAN NHÂN DÂN
- Như Điều 2;                CHỦ TỊCH
- UBND tỉnh Nghệ An;
- Sở Nông nghiệp & MT tỉnh;
- TT Đảng ủy, TT HĐND xã;   Nguyễn Hùng Cường
- Chủ tịch, các PCT UBND xã;
- UB MTTQ và các đoàn thể xã;
- Ban cán sự 26 xóm, làng;
- Lưu: VT.
```

### 3. Báo cáo kết quả rà soát gửi Sở NN&MT

```
V/v Báo cáo kết quả rà soát hộ nghèo, hộ cận nghèo năm 20...
trên địa bàn xã Nghĩa Lâm

Kính gửi: Sở Nông nghiệp và Môi trường tỉnh Nghệ An

Thực hiện Kế hoạch số .../KH-UBND ngày ... của UBND tỉnh Nghệ An,
UBND xã Nghĩa Lâm báo cáo kết quả rà soát như sau:

I. KẾT QUẢ RÀ SOÁT
1. Tổng số hộ trên địa bàn: ... hộ (26 xóm, làng)
2. Hộ nghèo: ... hộ / ... khẩu (tỷ lệ ...%)
   - Tăng so với năm trước: ... hộ
   - Giảm so với năm trước: ... hộ
3. Hộ cận nghèo: ... hộ / ... khẩu (tỷ lệ ...%)
4. Hộ mức sống trung bình: ... hộ

II. NGUYÊN NHÂN CHỦ YẾU
[Phân tích ngắn gọn lý do tăng/giảm]

III. KIẾN NGHỊ
[Đề xuất hỗ trợ nếu có]
```

---

## Chính sách hỗ trợ hộ nghèo, cận nghèo áp dụng

| Chính sách | Hộ nghèo | Hộ cận nghèo |
|---|---|---|
| BHYT | Ngân sách đóng 100% | Ngân sách hỗ trợ 70% |
| Miễn giảm học phí | Miễn 100% | Giảm theo quy định |
| Vay vốn NHCSXH | Lãi suất ưu đãi cao nhất | Lãi suất ưu đãi |
| Hỗ trợ nhà ở | Theo Chương trình MTQG | Xem xét theo điều kiện |
| Tiền điện | Hỗ trợ 56.000đ/hộ/tháng | Không hỗ trợ |
| Trợ cấp xã hội | Theo NĐ 76/2024 (nhóm đặc thù) | Không |

---

---

## Tình Huống Khó Thường Gặp

### TH1 — Hộ không chịu kê khai hoặc không hợp tác

```
Bước 1: Trưởng xóm đến nhà giải thích, mời tham dự họp xóm
Bước 2: Nếu vẫn từ chối → lập biên bản ghi nhận việc từ chối kê khai
         (có chữ ký nhân chứng: tổ trưởng dân phố hoặc hàng xóm)
Bước 3: Tổ rà soát xóm đánh giá dựa trên quan sát thực tế
         + thông tin từ hàng xóm, đoàn thể
Bước 4: Trình UBND xã xem xét → báo cáo Sở NN&MT xin hướng dẫn
⛔ Không bỏ sót hộ vì họ không hợp tác — phải có đánh giá dù hộ từ chối
```

### TH2 — Hộ khiếu nại về kết quả rà soát

| Khiếu nại | Hướng xử lý |
|---|---|
| Muốn vào danh sách HN nhưng không được xét | CC VH-XH xác minh lại thực tế; nếu đủ điều kiện → bổ sung qua quy trình phát sinh |
| Phản đối hộ khác được xét HN (cho rằng không đúng) | Xác minh lại; nếu sai → ra QĐ điều chỉnh; nếu đúng → giải thích bằng văn bản |
| Phản đối tại họp xóm, không ký biên bản | Ghi nhận ý kiến phản đối vào biên bản; vẫn tiến hành xét theo đa số; báo UBND xã |
| Khiếu nại chính thức lên UBND xã | Xử lý theo Luật KN; thời hạn GQ 30 ngày |

### TH3 — Hộ thoát nghèo không muốn ra khỏi danh sách

```
Giải thích rõ:
• Thoát nghèo = thành công, không phải mất quyền lợi toàn bộ
• Vẫn được vay vốn NHCSXH (theo chương trình hộ mới thoát nghèo)
• Vẫn được hỗ trợ BHYT trong năm tiếp theo (chính sách chuyển tiếp)
• Nếu tái nghèo → được xét lại ngay trong đợt rà soát tiếp theo
⛔ Không giữ tên trong danh sách nếu không còn đủ điều kiện
```

### TH4 — Hộ DTTS có thu nhập khó xác định

Tại Nghĩa Lâm, nhiều hộ đồng bào Thái, Thổ có thu nhập từ rừng, sản xuất tự cung tự cấp — khó định lượng chính xác. Áp dụng theo VBHN 24/BNNMT:
- Thu nhập từ nông nghiệp: tính theo diện tích, năng suất, đơn giá bình quân địa phương
- Thu nhập từ lâm nghiệp (khai thác hợp pháp): tính theo khối lượng × đơn giá
- Tự sản tự tiêu: tính theo giá thị trường tại địa phương × số lượng tiêu dùng ước tính
- Khi không xác định được chính xác → tham khảo ý kiến cộng đồng thôn

---

## Liên Kết Với Chương Trình MTQG Giảm Nghèo

Kết quả rà soát hộ nghèo là **đầu vào bắt buộc** cho nhiều nội dung MTQG:

| Nội dung MTQG | Phụ thuộc vào danh sách HN |
|---|---|
| Hỗ trợ nhà ở hộ nghèo | Phải có tên trong QĐ công nhận HN |
| Sinh kế cho hộ nghèo | Danh sách thụ hưởng = danh sách HN/CN |
| Hỗ trợ giảm nghèo DTTS (CT 1719) | Hộ nghèo là DTTS |
| Tiêu chí NTM số 11 (HN ≤ mức tỉnh) | Tỷ lệ HN/tổng hộ phải đạt chuẩn |
| Báo cáo giảm nghèo hằng năm | Căn cứ QĐ công nhận HN cuối năm |

> → Khi xử lý các hồ sơ MTQG giảm nghèo: kích hoạt thêm skill `mtqg-giam-ngheo-xa`

---

## Câu Lệnh Mẫu

- "Lập kế hoạch rà soát hộ nghèo năm 2026 tại xã Nghĩa Lâm"
- "Soạn biên bản họp xóm rà soát hộ nghèo xóm Đồng Tân"
- "Hộ ông A thu nhập 1.800.000đ/người/tháng, thiếu hụt 2 chiều — xếp loại nào?"
- "Soạn quyết định công nhận hộ nghèo cuối năm 2026"
- "Hộ không chịu kê khai thu nhập — xử lý thế nào?"
- "Báo cáo kết quả rà soát hộ nghèo gửi Sở NN&MT"
- "Chuẩn bị checklist hồ sơ từ 26 xóm trước khi trình Chủ tịch ký"
- "Hộ thoát nghèo còn được hưởng chính sách gì?"

---

## Lưu ý đặc biệt giai đoạn chuyển tiếp 2025–2026

- **Danh sách cuối 2025** (87 hộ nghèo, 174 hộ cận nghèo) được xác lập theo chuẩn NĐ 07/2021 sửa đổi NĐ 30/2025 — là cơ sở thực hiện chính sách năm 2026
- **Từ rà soát năm 2026** (tháng 9-12/2026): áp dụng hoàn toàn chuẩn mới NĐ 351/2025
- Chuẩn mới có thể khiến một số hộ không còn đủ điều kiện → cần tuyên truyền, giải thích trước cho dân
- Chờ hướng dẫn chi tiết của Sở NN&MT về biểu mẫu rà soát theo NĐ 351/2025

> **Xem thêm:** `references/chuan-ngheo-chi-tiet.md` — Hướng dẫn tính thu nhập bình quân cho hộ nông lâm ngư nghiệp theo VBHN 24/BNNMT
