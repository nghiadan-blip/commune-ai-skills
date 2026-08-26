---
name: bao-cao-kt-xh-xa
description: "Hỗ trợ soạn thảo, tổng hợp và nộp toàn bộ báo cáo định kỳ của UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến: báo cáo kinh tế xã hội tháng, báo cáo quý, báo cáo năm, báo cáo KT-XH, tổng hợp số liệu báo cáo, cấu trúc báo cáo tháng, báo cáo gửi tỉnh, báo cáo đột xuất, báo cáo thiên tai, báo cáo dịch bệnh, báo cáo an ninh trật tự định kỳ, số liệu thống kê xã, tổng hợp thu chi, báo cáo kết quả thực hiện nhiệm vụ, sơ kết 6 tháng, tổng kết năm. Cũng kích hoạt với: BC tháng, BC quý, BC năm, số liệu KT-XH, thống kê xã, nộp báo cáo tỉnh, báo cáo chuyên đề, sơ kết tổng kết, BC đột xuất, tình hình KT-XH, kết quả thực hiện NQ, tiến độ MTQG."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Báo Cáo Kinh Tế — Xã Hội UBND Xã Nghĩa Lâm

> **Căn cứ:** Luật TCCQĐP 72/2025/QH15 | NĐ 315/2025/NĐ-CP | TT 56/2025/TT-BTC | TT 26/2026/TT-BTC
> Đầu mối tổng hợp: Văn phòng HĐND-UBND xã (CC Văn phòng-Thống kê chủ trì)

---

## A. LỊCH BÁO CÁO BẮT BUỘC

### A1. Báo cáo định kỳ lên UBND tỉnh Nghệ An

| Loại | Thời hạn nộp | Nơi nhận | Ghi chú |
|---|---|---|---|
| Báo cáo KT-XH **tháng** | Ngày **18** hằng tháng | VP UBND tỉnh (qua iOffice) | Kèm số liệu thống kê |
| Báo cáo KT-XH **quý** | Ngày **15** tháng cuối quý | VP UBND tỉnh + Sở liên quan | Có đánh giá, so sánh cùng kỳ |
| Sơ kết **6 tháng** | Ngày **15/6** | VP UBND tỉnh | Họp UBND xã thông qua trước |
| Báo cáo KT-XH **năm** | Ngày **10/12** | VP UBND tỉnh | HĐND xã phê chuẩn trước khi gửi |
| Báo cáo **tài chính** năm | Sau khi HĐND phê chuẩn quyết toán | Sở Tài chính + Kho bạc | Theo TT 26/2026/TT-BTC |
| Báo cáo **tiếp công dân** | Ngày **20** tháng cuối quý | Ban TCD tỉnh + Sở NV | Kèm tổng hợp đơn thư |
| Báo cáo **đất đai** (thống kê) | **01/01** năm sau | Sở NN&MT | Theo biểu mẫu Sở |
| Báo cáo **ANTT** | Ngày **20** hằng tháng | Công an tỉnh | Qua hệ thống Công an |
| Báo cáo **quân sự địa phương** | Ngày **20** hằng tháng | Ban CHQS tỉnh | Riêng theo kênh quân sự |
| Báo cáo **MTQG** (tiến độ) | Theo tiến độ dự án | Sở NN&MT + Sở TC | Kèm thanh quyết toán vốn |
| Báo cáo **CCHC** | Ngày **15** tháng cuối quý | Sở Nội vụ | Theo biểu chấm điểm PAR |

> ⚠️ **Báo cáo đột xuất:** Trong 24h kể từ khi phát sinh sự việc (thiên tai, dịch bệnh, điểm nóng ANTT, vụ việc nghiêm trọng). Gửi ngay VP UBND tỉnh + Sở chuyên ngành.

---

## B. CẤU TRÚC BÁO CÁO KT-XH THÁNG

### B1. Bố cục chuẩn (7 phần)

```
I.   TÌNH HÌNH KINH TẾ
     1. Sản xuất nông nghiệp
     2. Tiểu thủ công nghiệp, thương mại, dịch vụ
     3. Thu chi ngân sách

II.  VĂN HÓA — XÃ HỘI
     1. Giáo dục
     2. Y tế, dân số
     3. Văn hóa, thể thao, thông tin truyền thông
     4. Lao động, việc làm
     5. Thực hiện chính sách xã hội (hộ nghèo, NCC, BTXH)

III. AN NINH — QUỐC PHÒNG
     1. An ninh chính trị, TTATXH
     2. Quân sự địa phương

IV.  XÂY DỰNG CHÍNH QUYỀN — CCHC
     1. Công tác xây dựng Đảng, chính quyền
     2. Tiếp công dân, giải quyết KNTC
     3. Cải cách hành chính

V.   KẾT QUẢ THỰC HIỆN CHƯƠNG TRÌNH MTQG
     (NTM, giảm nghèo, DTTS — nếu có phát sinh)

VI.  TỒN TẠI, HẠN CHẾ VÀ NGUYÊN NHÂN

VII. NHIỆM VỤ TRỌNG TÂM THÁNG SAU
```

### B2. Số liệu bắt buộc phải có trong báo cáo tháng

**Nông nghiệp:**
- Diện tích gieo trồng (ha), sản lượng ước tính
- Tình hình sâu bệnh, dịch bệnh gia súc gia cầm
- Diện tích rừng trồng mới / bảo vệ rừng (nếu phát sinh)

**Thu chi ngân sách:**
- Tổng thu thực hiện / dự toán (triệu đồng, %)
- Tổng chi thực hiện / dự toán (triệu đồng, %)
- Tiến độ giải ngân vốn đầu tư công (%)

**Xã hội:**
- Số hộ nghèo, cận nghèo (cập nhật nếu có biến động)
- Số người được hỗ trợ chính sách (NCC, BTXH)
- Số trẻ em đến trường (Tiểu học, THCS)
- Số ca khám chữa bệnh tại Trạm y tế

**AN-TT:**
- Số vụ vi phạm TTATXH phát hiện / xử lý
- Số vụ TNGT (nếu có)
- Số vụ cháy nổ (nếu có)
- Tình hình khiếu nại tố cáo phát sinh mới

**Xây dựng chính quyền:**
- Số văn bản ban hành trong tháng
- Số hồ sơ TTHC tiếp nhận / giải quyết / tồn đọng
- Số buổi tiếp công dân

---

## C. CẤU TRÚC BÁO CÁO QUÝ VÀ NĂM

### C1. Báo cáo quý — bổ sung so với báo cáo tháng

- **Đánh giá kết quả 3 tháng so với kế hoạch:** tỷ lệ hoàn thành từng chỉ tiêu
- **So sánh cùng kỳ năm trước:** tăng/giảm (%), nguyên nhân
- **Tiến độ các chương trình MTQG:** giải ngân, khối lượng hoàn thành
- **Đánh giá chất lượng CB-CC:** kết quả thực hiện nhiệm vụ
- **Kiến nghị, đề xuất** với UBND tỉnh (nếu có)
- **Nhiệm vụ trọng tâm quý tiếp theo** (5-7 nhiệm vụ cụ thể)

### C2. Báo cáo năm / Tổng kết năm — phần tăng thêm

- **Bảng so sánh:** Chỉ tiêu NQ Đại hội Đảng bộ xã / Nghị quyết HĐND — kết quả đạt được
- **Đánh giá 12 lĩnh vực:** (nông nghiệp, công thương, văn hóa-xã hội, y tế, giáo dục, đất đai, xây dựng, tài chính, nội vụ, tư pháp, ANTT, quân sự)
- **Kết quả thực hiện CCHC:** chỉ số PAR Index, mức độ hài lòng
- **Kiểm điểm chỉ đạo điều hành** UBND xã
- **Phương hướng, nhiệm vụ năm sau** (gắn với NQ HĐND xã)

---

## D. MẪU PHẦN MỞ ĐẦU VÀ KẾT LUẬN

### D1. Phần mở đầu chuẩn

```
Thực hiện chương trình công tác [tháng/quý/năm] và chỉ đạo của
UBND tỉnh Nghệ An, UBND xã Nghĩa Lâm báo cáo tình hình kinh tế —
xã hội, quốc phòng — an ninh [tháng/quý/năm] như sau:

I. NHẬN XÉT CHUNG
Trong [tháng/quý/năm], dưới sự lãnh đạo của Đảng ủy xã, sự
giám sát của HĐND xã, UBND xã đã bám sát các nghị quyết, chỉ tiêu
kế hoạch, tập trung chỉ đạo thực hiện toàn diện các lĩnh vực. [Nêu
đánh giá tổng quát — tích cực là chính, thẳng thắn về tồn tại].
```

### D2. Phần kết luận / Nhiệm vụ tháng tiếp theo

```
II. NHIỆM VỤ TRỌNG TÂM THÁNG [X+1]/[NĂM]

1. [Lĩnh vực nông nghiệp]: ...
2. [Lĩnh vực tài chính — ngân sách]: ...
3. [Lĩnh vực ANTT]: ...
4. [Xây dựng chính quyền — CCHC]: ...
5. [Nhiệm vụ đột xuất phát sinh]: ...

                           TM. ỦY BAN NHÂN DÂN
Nơi nhận:                       CHỦ TỊCH
- VP UBND tỉnh NA (b/c);
- Sở [liên quan] (b/c);
- Lưu VT.                  Nguyễn Hùng Cường
```

---

## E. BÁO CÁO ĐỘT XUẤT — QUY TRÌNH KHẨN

### E1. Các trường hợp phải báo cáo đột xuất (trong 24h)

| Tình huống | Nơi báo cáo đầu tiên | Hình thức |
|---|---|---|
| Thiên tai, lũ lụt, sạt lở | VP UBND tỉnh + Sở NN&MT | Điện thoại → Văn bản sau |
| Cháy nổ lớn, tai nạn nghiêm trọng | VP UBND tỉnh + Công an tỉnh | Điện thoại → Công văn khẩn |
| Dịch bệnh trên người | VP UBND tỉnh + Sở Y tế | Báo cáo nhanh qua iOffice |
| Dịch bệnh gia súc gia cầm | Sở NN&MT | Báo cáo qua iOffice |
| Điểm nóng ANTT, tụ tập đông người | VP UBND tỉnh + Công an tỉnh | Điện thoại ngay |
| Vụ việc tham nhũng, tiêu cực nghiêm trọng | VP UBND tỉnh + Thanh tra tỉnh | Văn bản mật |
| Tử vong do tai nạn lao động | VP UBND tỉnh + Sở LĐTBXH | Trong 24h |

### E2. Mẫu báo cáo đột xuất nhanh

```
UBND XÃ NGHĨA LÂM                    Nghĩa Lâm, ngày ... tháng ... năm ...
Số:  /BC-UBND                              KHẨN

BÁO CÁO NHANH
Về tình hình [tên sự việc]

Kính gửi: [UBND tỉnh Nghệ An / Sở ...]

1. DIỄN BIẾN SỰ VIỆC:
   - Thời gian phát sinh: [giờ, ngày]
   - Địa điểm: [xóm/khu vực cụ thể]
   - Diễn biến: [mô tả ngắn gọn, thực tế]

2. HẬU QUẢ THIỆT HẠI (nếu có):
   - Người: [số người chết, bị thương]
   - Tài sản: [ước tính giá trị]
   - Cơ sở hạ tầng: [mô tả]

3. BIỆN PHÁP ĐÃ XỬ LÝ:
   - [UBND xã đã làm gì ngay sau khi phát sinh]
   - [Lực lượng huy động]
   - [Kết quả bước đầu]

4. ĐỀ NGHỊ HỖ TRỢ:
   - [Nêu cụ thể nhu cầu nếu vượt khả năng xã]

                              TM. ỦY BAN NHÂN DÂN
                                    CHỦ TỊCH
                              Nguyễn Hùng Cường
```

---

## F. CÔNG KHAI NGÂN SÁCH (Theo TT 26/2026/TT-BTC)

Bắt buộc công khai định kỳ trên Trang TTĐT xã và tại trụ sở UBND:

| Nội dung công khai | Thời điểm | Hình thức |
|---|---|---|
| Dự toán ngân sách năm | Sau khi HĐND thông qua | Niêm yết + Trang TTĐT |
| Tình hình thực hiện dự toán | Định kỳ **3/6/9 tháng và cả năm** | Trang TTĐT xã |
| Quyết toán ngân sách | Sau khi HĐND phê chuẩn | Niêm yết + Trang TTĐT |
| Hỗ trợ trực tiếp cho dân | Khi phát sinh | Niêm yết tại trụ sở |

> Hỗ trợ trực tiếp phải công khai: trợ cấp NCC, người nghèo, cứu trợ XH, hỗ trợ thiên tai, thăm hỏi lễ tết.

---

## G. SỐ LIỆU NỀN XÃ NGHĨA LÂM (Tham chiếu khi viết báo cáo)

```
Tổng diện tích tự nhiên:  [cập nhật theo số liệu địa chính]
Dân số:                   [số hộ] hộ / [số khẩu] khẩu — 26 xóm/làng
Hộ nghèo 2025:            87 hộ / 269 khẩu (1,62%)
Hộ cận nghèo 2025:        174 hộ / 669 khẩu (3,25%)
Diện tích đất nông nghiệp: [cập nhật]
Diện tích đất lâm nghiệp:  [cập nhật]
Trường học:               [số trường Mầm non, TH, THCS]
Trạm y tế:                01 trạm
UBND xã thành lập:        01/7/2025 (từ 4 xã cũ)
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực:** Biểu mẫu báo cáo mới từ tỉnh Nghệ An; thay đổi thời hạn nộp; hướng dẫn mới của VP UBND tỉnh
> **Format:** `[Ngày] | [Số VB] | [Nội dung thay đổi] | [Cần làm gì]`

### Cập nhật mới nhất:

*(Paste hướng dẫn báo cáo mới từ VP UBND tỉnh Nghệ An vào đây)*

