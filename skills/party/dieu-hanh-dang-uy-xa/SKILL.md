---
name: dieu-hanh-dang-uy-xa
description: "Hỗ trợ toàn bộ nghiệp vụ điều hành nội bộ Đảng ủy xã Nghĩa Lâm theo Quy chế làm việc BCH Đảng bộ số 01-QC/ĐU ngày 01/7/2025. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến bất kỳ nội dung nào liên quan hoạt động của Đảng ủy xã: hội nghị Đảng ủy, họp Ban Thường vụ, họp Thường trực Đảng ủy, nghị quyết Đảng ủy, chỉ thị, kết luận, văn bản Đảng, phân công ủy viên BCH, thẩm quyền Bí thư/Phó Bí thư/Ban Thường vụ, xin ý kiến Đảng ủy trước khi UBND triển khai, báo cáo Đảng ủy, xin chủ trương đầu tư, cho ý kiến ngân sách, chương trình kiểm tra giám sát, tự phê bình phê bình, lấy phiếu tín nhiệm trong Đảng. Cũng kích hoạt với: BCH Đảng bộ, BTV Đảng ủy, Thường trực Đảng ủy, Quy chế 01-QC/ĐU, QĐ 294-QĐ/TW, QĐ 298-QĐ/TW, QĐ 299-QĐ/TW, QĐ 302-QĐ/TW, Bí thư Phan Văn Hiển, mối quan hệ Đảng-chính quyền, chủ trương Đảng ủy, xin ý kiến BTV, xin ý kiến Thường trực, ủy quyền Thường trực."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Điều Hành Đảng Ủy Xã Nghĩa Lâm

> **Căn cứ gốc:** Quy chế làm việc BCH Đảng bộ, Ban Thường vụ, Thường trực Đảng ủy xã Nghĩa Lâm Khóa I, nhiệm kỳ 2025–2030, ban hành theo Số **01-QC/ĐU** ngày 01/7/2025.
> Bí thư Đảng ủy xã: **Phan Văn Hiển** | Phó BT Thường trực: (theo QĐ 3758-QĐ/TU ngày 18/6/2025) | Phó BT – Chủ tịch UBND: **Nguyễn Hùng Cường**

---

## 1. CẤU TRÚC LÃNH ĐẠO ĐẢNG ỦY XÃ

### 1.1 Ba tầng ra quyết định

```
BAN CHẤP HÀNH ĐẢNG BỘ (Đảng ủy) — Khóa I, nhiệm kỳ 2025-2030
│  Họp định kỳ: 3 tháng/lần | Đột xuất khi BTV thấy cần hoặc >½ ủy viên đề nghị
│  Điều kiện họp: ≥ 2/3 tổng số ủy viên tham dự
│  Thông qua NQ: >½ tổng số ủy viên đương nhiệm tán thành
│
├── BAN THƯỜNG VỤ ĐẢNG ỦY
│   │  Họp định kỳ: ít nhất 1 tháng/lần | Họp đột xuất khi cần
│   │  Điều kiện họp: ≥ 2/3 tổng số thành viên
│   │  Có thể lấy ý kiến bằng văn bản thay họp (trừ công tác cán bộ)
│   │
│   └── THƯỜNG TRỰC ĐẢNG ỦY (Bí thư + các Phó Bí thư)
│       Họp định kỳ: 1 tuần/lần
│       Giải quyết công việc hằng ngày; thực hiện các việc được BTV ủy quyền
```

### 1.2 Phân công trong Thường trực Đảng ủy

| Chức danh | Họ tên | Chức năng chính |
|---|---|---|
| **Bí thư Đảng ủy** | Phan Văn Hiển | Chủ trì toàn bộ; lãnh đạo Đảng bộ; kiêm Chủ tịch HĐND |
| **Phó BT Thường trực** | (theo QĐ tỉnh) | Điều hành hằng ngày; thay BT khi vắng; phụ trách Văn phòng ĐU |
| **Phó BT – Chủ tịch UBND** | Nguyễn Hùng Cường | Lãnh đạo chính quyền xã; báo cáo, xin ý kiến Thường trực về UBND |

---

## 2. THẨM QUYỀN TỪNG CẤP

### 2.1 Thẩm quyền riêng của BCH Đảng bộ (Điều 1 QC)

- Quyết định Quy chế làm việc của Đảng ủy
- Chương trình công tác toàn khóa và hằng năm; chương trình kiểm tra, giám sát
- Các vấn đề về xây dựng Đảng lớn; tổ chức bộ máy toàn hệ thống chính trị
- Chủ trương đầu tư dự án **từ 05 tỷ đồng trở lên**
- Kiểm điểm công tác lãnh đạo cuối năm, cuối nhiệm kỳ

### 2.2 Thẩm quyền riêng của Ban Thường vụ (Điều 2 QC)

- Quyết định chương trình công tác năm, quý, tháng của BTV
- Toàn bộ công tác cán bộ (nhận xét, đánh giá, quy hoạch, bổ nhiệm, kỷ luật)
- Chủ trương đầu tư dự án **từ 03 tỷ đến dưới 05 tỷ đồng**
- Cho ý kiến dự toán, quyết toán ngân sách xã hằng năm
- Phê duyệt đại hội MTTQ, các đoàn thể; nhân sự đại hội trực thuộc
- Kết nạp, kết nạp lại đảng viên; xóa tên đảng viên

### 2.3 Các việc BTV ủy quyền Thường trực giải quyết (Điều 3 QC)

| Nhóm việc | Nội dung cụ thể |
|---|---|
| **Công tác cán bộ** | Thẩm tra chính trị nội bộ; cho ý kiến chủ trương tiếp nhận, điều động CC; chuẩn y kết quả bầu cử cấp ủy trực thuộc |
| **Đầu tư – Ngân sách** | Dự án đầu tư từ 03 tỷ đến dưới 05 tỷ; dự án ngoài ngân sách ≥ 05 ha; nguồn kinh phí phòng chống thiên tai cấp bách; bổ sung ngân sách Đảng ngoài dự toán |
| **Vận hành** | Chế độ đi học, công tác; tang lễ cán bộ BTV quản lý; thi đua khen thưởng trình BTV; xử lý đơn thư phức tạp |
| **Đối ngoại** | Chương trình, kế hoạch đối ngoại theo quy định |

> ⚠️ **Ghi chú:** Việc được ủy quyền nếu phức tạp → Thường trực xin ý kiến BTV trước khi quyết định. Kết quả phải báo cáo BTV ở phiên họp gần nhất.

---

## 3. MỐI QUAN HỆ ĐẢNG — CHÍNH QUYỀN (Cốt lõi điều hành)

### 3.1 Nguyên tắc chung

**Đảng ủy lãnh đạo toàn diện** → UBND tổ chức thực hiện → báo cáo, xin ý kiến Đảng ủy khi cần.

```
Đảng ủy / BTV / Thường trực
        ↓ Ra chủ trương, cho ý kiến
UBND xã (Chủ tịch Nguyễn Hùng Cường)
        ↓ Triển khai, tổ chức thực hiện
        ↓ Báo cáo định kỳ + khi có vấn đề phức tạp
Thường trực / BTV Đảng ủy
```

### 3.2 Những việc UBND PHẢI xin ý kiến Đảng ủy trước khi quyết định

**Xin ý kiến BTV Đảng ủy (Điều 2 QC):**
- Dự toán và đề xuất phân bổ dự toán thu, chi ngân sách xã hằng năm
- Điều chỉnh tổng thể dự toán ngân sách khi có biến động lớn
- Chủ trương đầu tư dự án **≥ 05 tỷ đồng** (trình BCH)
- Chủ trương đầu tư dự án **03 tỷ – dưới 05 tỷ đồng** (BTV hoặc ủy quyền Thường trực)
- Quy hoạch chung xây dựng xã; quy hoạch sử dụng đất; các quy hoạch chi tiết quan trọng
- Sử dụng nguồn vượt thu, tăng thu ngân sách; nguồn hỗ trợ ngoài kế hoạch
- Điều chỉnh kế hoạch đầu tư công trung hạn và hằng năm

**Xin ý kiến Thường trực Đảng ủy (Điều 3 QC):**
- Dự án đầu tư ngoài ngân sách có quy mô ≥ 05 ha
- Nguồn kinh phí hỗ trợ phòng chống thiên tai, cứu trợ khẩn cấp
- Xử lý vấn đề đột xuất quan trọng về KT-XH, thiên tai, dịch bệnh
- Bổ sung ngân sách Đảng ngoài dự toán; sử dụng nguồn dự phòng của xã
- Cấp phép thăm dò khai thác khoáng sản trên địa bàn (trước khi trình UBND tỉnh)

### 3.3 Chế độ báo cáo của UBND lên Đảng ủy

| Chu kỳ | Nội dung | Hình thức |
|---|---|---|
| Hằng tháng | Tình hình KT-XH, ngân sách, QP-AN, công việc chỉ đạo điều hành chủ yếu | Văn bản |
| Hằng quý | Đánh giá kết quả thực hiện NQ, nhiệm vụ trọng tâm | Văn bản |
| 6 tháng / năm | Báo cáo tổng hợp theo yêu cầu | Hội nghị + Văn bản |
| Đột xuất | Vấn đề phức tạp, vượt thẩm quyền, an ninh trật tự | Ngay khi phát sinh |

> Theo Điều 8.3 QC: Chủ tịch UBND "trực tiếp phụ trách chi bộ công an" và phải "chỉ đạo thực hiện chế độ báo cáo thường trực, BTV và Đảng ủy theo định kỳ hoặc khi có yêu cầu".

---

## 4. HỘI NGHỊ ĐẢNG ỦY VÀ BAN THƯỜNG VỤ

### 4.1 Lịch họp định kỳ

| Cấp | Tần suất | Điều kiện tiến hành |
|---|---|---|
| **BCH Đảng bộ (Đảng ủy)** | 3 tháng/lần | ≥ 2/3 ủy viên |
| **Ban Thường vụ** | ≥ 1 tháng/lần | ≥ 2/3 thành viên |
| **Thường trực** | 1 tuần/lần | — |

### 4.2 Chuẩn bị hội nghị (Điều 12 QC)

| Thời điểm | Việc cần làm |
|---|---|
| T - 5 ngày | Các đơn vị gửi tài liệu về Văn phòng ĐU để thẩm định |
| T - 3 ngày | VP ĐU gửi giấy mời + tài liệu đến thành viên (hội nghị Đảng ủy) |
| T - 2 ngày | VP ĐU gửi giấy mời + tài liệu (hội nghị Ban Thường vụ) |
| Trường hợp đột xuất | Thời hạn gửi tài liệu rút ngắn theo chỉ đạo BT/Thường trực |

### 4.3 Lấy ý kiến bằng văn bản thay họp BTV

Áp dụng khi nội dung không phức tạp hoặc không tổ chức họp được:
- **Trừ** công tác cán bộ — phải họp trực tiếp.
- Thông qua khi **>½** ủy viên BTV đương nhiệm tán thành.
- Nếu có ý kiến khác nhau về vấn đề quan trọng → phải đưa ra họp BTV để thống nhất.

---

## 5. CHƯƠNG TRÌNH CÔNG TÁC ĐẢNG ỦY

### 5.1 Cấu trúc chương trình công tác (Điều 11 QC)

| Cấp | Chu kỳ |
|---|---|
| BCH Đảng bộ | Toàn khóa + Hằng năm |
| BTV Đảng ủy | Toàn khóa + Năm + 6 tháng + Quý + Tháng |
| Thường trực | Tuần |

**Xây dựng CTCT:** Văn phòng ĐU phối hợp với các cơ quan tham mưu, HĐND, UBND xây dựng theo từng giai đoạn cụ thể.

### 5.2 Quy định đi cơ sở của ủy viên BCH (Điều 17 QC)

> Ủy viên BCH Đảng bộ dành **ít nhất 1/3 thời gian** đi cơ sở tại các cơ quan, đơn vị, tổ chức thuộc phạm vi lãnh đạo của Đảng ủy.

---

## 6. BAN HÀNH VĂN BẢN ĐẢNG

### 6.1 Thẩm quyền ký văn bản Đảng ủy

| Văn bản | Người ký |
|---|---|
| Nghị quyết, chỉ thị, văn bản của Đảng ủy, Ban Thường vụ | **Bí thư** (Phan Văn Hiển) thay mặt |
| Văn bản theo phân công của Bí thư | Phó BT được ủy quyền |
| Thông báo kết luận Thường trực | Phó BT Thường trực hoặc theo phân công |

### 6.2 Yêu cầu văn bản hóa (Điều 14 QC)

- **Mọi** kết luận và quyết định xử lý công việc của Thường trực (được BTV ủy quyền) → phải văn bản hóa, gửi đến các cơ quan có trách nhiệm thực hiện.
- Ý kiến chỉ đạo tại cuộc họp hoặc làm việc → Văn phòng ĐU thông báo bằng văn bản (trừ khi Thường trực trực tiếp chỉ đạo và không yêu cầu ra văn bản).
- Văn bản phải đúng **thể thức văn bản Đảng**, ký ban hành đúng thẩm quyền, phát hành và lưu trữ theo quy định.

---

## 7. KIỂM TRA, GIÁM SÁT (Điều 16 QC)

- BCH, BTV có kế hoạch kiểm tra, giám sát **hằng năm** hoặc theo chuyên đề.
- Từng ủy viên BCH, BTV kiểm tra đơn vị được phân công phụ trách.
- Sau kiểm tra → báo cáo BTV + thông báo kết quả cho đơn vị.
- UBKT Đảng ủy tham mưu giúp BTV kiểm tra, giám sát các tổ chức đảng và đảng viên.

---

## 8. TỰ PHÊ BÌNH VÀ PHÊ BÌNH (Điều 15 QC)

| Chu kỳ | Đối tượng | Hình thức |
|---|---|---|
| **Hằng năm** | BTV, Thường trực tập thể; từng Bí thư, Phó BT, ủy viên BTV | Kiểm điểm TPBPB → báo cáo hội nghị ĐU → gửi cấp trên |
| **Hằng năm** | Ủy viên BCH Đảng bộ | TPBPB cá nhân; gương mẫu, chấp hành NQ |
| **Cuối nhiệm kỳ** | Toàn BCH, BTV, Thường trực | Kiểm điểm + TPBPB gắn kết quả NQ ĐH |

---

## 9. MỐI QUAN HỆ CÔNG TÁC (Điều 19-23 QC)

### 9.1 Với Tỉnh ủy

- Chấp hành nghiêm sự lãnh đạo toàn diện của Ban Thường vụ, Thường trực Tỉnh ủy.
- Thực hiện chế độ thông tin, báo cáo theo quy định.
- Kịp thời báo cáo, xin ý kiến BTV Tỉnh ủy về vấn đề phức tạp, đột xuất, đặc biệt là QP-AN, dân tộc, tôn giáo, vấn đề vượt thẩm quyền.

### 9.2 Với HĐND, UBND, MTTQ, các đoàn thể

- Đảng ủy, BTV **lãnh đạo, chỉ đạo trực tiếp và toàn diện**.
- HĐND, UBND, MTTQ và các đoàn thể **chấp hành, tổ chức thực hiện nghiêm túc** các chủ trương, NQ, chỉ thị, kết luận của Đảng ủy, BTV.

---

## 10. XỬ LÝ TÌNH HUỐNG THƯỜNG GẶP

### TH1: UBND cần quyết định một dự án đầu tư — xác định thẩm quyền cho ý kiến Đảng

| Quy mô dự án | Cấp cho ý kiến |
|---|---|
| ≥ 05 tỷ đồng | **BCH Đảng bộ** |
| 03 tỷ – dưới 05 tỷ đồng | **BTV Đảng ủy** (hoặc Thường trực nếu được ủy quyền) |
| Dưới 03 tỷ đồng | UBND tự quyết trong thẩm quyền |
| Dự án ngoài NS, ≥ 05 ha | **BTV hoặc Thường trực** |

### TH2: Vấn đề phát sinh ngoài chương trình — cách xử lý

- Đủ thời gian → Thường trực gửi xin ý kiến BTV bằng văn bản (nếu không phức tạp)
- Cấp bách, không họp được → Thường trực quyết định trong phạm vi ủy quyền → báo cáo BTV phiên gần nhất
- Phức tạp, vượt thẩm quyền → báo cáo ngay BTV hoặc Tỉnh ủy

### TH3: UBND triển khai chính sách mới có tác động lớn

→ **Phải xin ý kiến chủ trương** Thường trực (nếu thuộc danh mục ủy quyền) hoặc BTV trước khi ban hành văn bản thực hiện.
→ Chủ tịch UBND báo cáo Bí thư về nội dung, phạm vi tác động và đề xuất hướng xử lý.

### TH4: Cuộc họp Đảng ủy/BTV không đủ 2/3 thành viên

→ Không được tiến hành biểu quyết.
→ Bí thư/Thường trực quyết định hoãn hoặc lấy ý kiến bằng văn bản nếu nội dung phù hợp.

### TH5: Bí thư vắng mặt

→ Phó BT Thường trực điều hành công việc lãnh đạo của Đảng ủy thay Bí thư (Điều 7.2 QC).

---

## 11. PHÂN BIỆT VĂN BẢN ĐẢNG VỀ CÁC VẤN ĐỀ CHUNG

| Loại quyết định | Cơ quan ban hành | Hình thức văn bản |
|---|---|---|
| Chủ trương lớn, đường lối | BCH Đảng bộ | Nghị quyết Đảng ủy |
| Chỉ đạo triển khai, chuyên đề | BTV Đảng ủy | Nghị quyết / Chỉ thị / Kết luận |
| Xử lý hằng ngày, ủy quyền | Thường trực | Thông báo kết luận / Công văn |
| Triển khai chính quyền | UBND | Quyết định / Kế hoạch / Công văn |

> **Lưu ý quan trọng:** Chủ trương của Đảng ủy → UBND mới được ban hành văn bản pháp quy để thực hiện. Không làm ngược chiều.

---

## 12. TÀI LIỆU THAM CHIẾU

Đọc thêm: `references/so-do-quan-he-dang-chinh-quyen.md` — Sơ đồ mối quan hệ toàn hệ thống chính trị xã
Đọc thêm: `references/danh-muc-viec-xin-y-kien-dang.md` — Danh mục đầy đủ các việc UBND cần xin ý kiến Đảng ủy

---

## 13. LỊCH CÔNG TÁC ĐẢNG ỦY — CẤU TRÚC NĂM

Hệ thống lịch công tác Đảng ủy xã Nghĩa Lâm:

Hằng tháng — Thường trực Đảng ủy họp:
- Tuần 1: Họp Thường trực (Bí thư + Phó BT) — đánh giá tháng trước, triển khai tháng tới
- Tuần 2-3: Xử lý công việc thường xuyên
- Tuần 4: Chuẩn bị hội nghị BTV hoặc BCH (nếu có)

Hằng quý — BTV Đảng ủy họp:
- Thời điểm: Tháng đầu quý tiếp theo (tháng 1, 4, 7, 10)
- Nội dung: Đánh giá quý trước + triển khai quý tới + các vấn đề phát sinh

Hằng năm — BCH Đảng bộ họp ít nhất 2 lần:
- Kỳ 1 (tháng 6-7): Sơ kết 6 tháng, kiểm điểm giữa năm
- Kỳ 2 (tháng 12): Tổng kết năm, đánh giá xếp loại đảng viên, đề ra phương hướng năm tới

---

## 14. QUY TRÌNH XỬ LÝ VẤN ĐỀ CẦN ĐẢNG ỦY CHO Ý KIẾN

Bước 1: UBND xã phát sinh vấn đề cần xin ý kiến Đảng ủy
Bước 2: CT UBND xã (= Phó BT ĐU) báo cáo Bí thư Đảng ủy
Bước 3: Bí thư quyết định hình thức cho ý kiến:
  - Vấn đề đơn giản, rõ ràng → Bí thư đồng ý miệng + xác nhận văn bản
  - Vấn đề quan trọng → Thường trực họp
  - Vấn đề rất quan trọng → BTV họp
  - Vấn đề đặc biệt quan trọng → BCH họp
Bước 4: Đảng ủy ban hành Thông báo kết luận / Nghị quyết / Kết luận của BTV
Bước 5: UBND xã thực hiện theo ý kiến Đảng ủy

Thời hạn xử lý: Thường trực cho ý kiến trong vòng 5 ngày làm việc kể từ khi nhận văn bản xin ý kiến.

---

## 15. PHÂN LOẠI NHANH — VIỆC NÀY CẦN AI CHO Ý KIẾN?

Bảng tra cứu nhanh:

| Vấn đề phát sinh | Cần xin ý kiến | Hình thức |
|---|---|---|
| Dự án đầu tư xây dựng > 3 tỷ | BTV Đảng ủy | Tờ trình → Thông báo KL BTV |
| Dự án đầu tư < 3 tỷ | Thường trực ĐU (hoặc CT UBND tự quyết theo phân cấp) | Báo cáo miệng + xác nhận |
| Phân bổ ngân sách, vượt thu | BTV Đảng ủy | Tờ trình → Thông báo KL BTV |
| Tuyển dụng CC, bổ nhiệm | CT UBND xã (theo QĐ 86, 87/2025) | Quyết định của CT UBND |
| Kỷ luật đảng viên | UBKT Đảng ủy + BCH | Nghị quyết BCH |
| Điều động CB nội bộ giữa các phòng | CT UBND xã | QĐ điều động |
| Phương án giải quyết vụ khiếu nại phức tạp | Thường trực ĐU + CT UBND | Thống nhất trước khi ban hành QĐ |
| Chính sách địa phương mới (NTM, hỗ trợ...) | BCH Đảng bộ | Nghị quyết BCH |
| Văn bản thông thường, TTHC hành chính | CT UBND tự quyết | QĐ/CV/TB của CT UBND |
| Vụ việc đông người, phức tạp | Thường trực ĐU + CT UBND + báo cáo tỉnh | Ngay lập tức |

---

## 16. VĂN BẢN ĐẢNG ỦY XÃ — CẤU TRÚC VÀ THỂ THỨC

Các loại văn bản Đảng ủy thường dùng:

1. Nghị quyết BCH Đảng bộ xã:
   - Ký: TM. BAN CHẤP HÀNH / BÍ THƯ / Phan Văn Hiển
   - Dùng cho: quyết định các vấn đề lớn, chương trình công tác năm, tổng kết năm

2. Kết luận của Ban Thường vụ:
   - Ký: TM. BAN THƯỜNG VỤ / BÍ THƯ / Phan Văn Hiển
   - Dùng cho: các vấn đề trong thẩm quyền BTV

3. Thông báo kết luận của Thường trực:
   - Ký: THƯỜNG TRỰC ĐẢNG ỦY / BÍ THƯ / Phan Văn Hiển
   - Dùng cho: kết luận các cuộc họp Thường trực

4. Công văn Đảng ủy xã:
   - Ký: T/M ĐẢNG ỦY / BÍ THƯ / Phan Văn Hiển
   - Số hiệu: [số thứ tự]-CV/ĐU

5. Kế hoạch Đảng ủy:
   - Ký: T/M ĐẢNG ỦY / BÍ THƯ / Phan Văn Hiển
   - Số hiệu: [số thứ tự]-KH/ĐU

---

## 17. CHỈ SỐ ĐÁNH GIÁ HOẠT ĐỘNG ĐẢNG ỦY CUỐI NĂM

Các tiêu chí đánh giá Ban Chấp hành Đảng bộ xã:
- Tỷ lệ đảng viên hoàn thành tốt và xuất sắc nhiệm vụ
- Tỷ lệ chi bộ hoàn thành tốt và xuất sắc nhiệm vụ
- Tỷ lệ kết nạp đảng viên mới (so với chỉ tiêu)
- Số cuộc kiểm tra, giám sát theo kế hoạch (đạt/không đạt)
- Số vụ vi phạm kỷ luật đảng được xử lý
- Mức độ thực hiện Nghị quyết BCH đề ra đầu năm (% hoàn thành)
- Đánh giá xếp loại: Hoàn thành xuất sắc / Hoàn thành tốt / Hoàn thành / Không hoàn thành

---

## 18. PHÂN CÔNG TRONG BAN THƯỜNG VỤ ĐẢNG ỦY

Bí thư Đảng ủy — Phan Văn Hiển:
- Lãnh đạo toàn diện hoạt động BCH, BTV, Thường trực
- Chủ trì hội nghị BCH và BTV
- Ký các văn bản quan trọng của Đảng ủy
- Phụ trách công tác tổ chức, cán bộ, kiểm tra, kỷ luật Đảng
- Phụ trách mối quan hệ với Tỉnh ủy

Phó Bí thư — Chủ tịch UBND Nguyễn Hùng Cường:
- Phụ trách lĩnh vực kinh tế, ngân sách, đầu tư công, đất đai
- Thay mặt Bí thư khi Bí thư vắng mặt (nếu được ủy quyền)
- Chịu trách nhiệm báo cáo hoạt động UBND lên Đảng ủy
- Đề xuất các vấn đề kinh tế — xã hội cần Đảng ủy cho ý kiến

Ủy viên Thường trực:
- Phụ trách công tác dân vận, MTTQ, các đoàn thể chính trị
- Thay mặt Thường trực khi Bí thư và Phó BT cùng vắng mặt


---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực theo dõi:** QĐ TW mới về tổ chức cơ sở Đảng, hướng dẫn Tỉnh ủy Nghệ An
> **Format:** `[Ngày] | [Số VB] | [Tên] | [Nội dung thay đổi] | [Cần làm gì ở xã]`

### Cập nhật mới nhất (mới nhất trên đầu):

**01/07/2025 | Quy chế 01-QC/ĐU Đảng ủy xã Nghĩa Lâm | Quy chế làm việc BCH Đảng bộ khóa I, NKỳ 2025-2030**

NGƯỠNG PHÊ DUYỆT ĐẦU TƯ — Cơ chế xin ý kiến Đảng ủy (Điều 2, khoản 10 + Điều 3, khoản i):
- BTV Đảng ủy: Dự án NSNN ≥ 5 tỷ đ; Dự án di dời TĐC; Dự án ngoài NS từ 5 ha trở lên
- Thường trực Đảng ủy (được BTV ủy quyền): Dự án NSNN 3-5 tỷ đ; Dự án liên quan KS, MT, nhiều hộ
- CT UBND xã tự quyết: Dự án < 3 tỷ đ (thiên tai khẩn cấp < 3 tỷ → CT quyết, báo cáo Thường trực sau)

CHẾ ĐỘ HỘI NGHỊ (Điều 12):
- BCH Đảng bộ: định kỳ 3 tháng/lần | BTV: 1 tháng/lần | Thường trực: 1 tuần/lần
- Điều kiện hợp lệ: ≥ 2/3 tổng số thành viên tham dự
- NQ thông qua: > 1/2 tổng số ủy viên đương nhiệm tán thành

NHÂN SỰ THƯỜNG TRỰC (Điều 6, 7, 8):
- Bí thư: Phan Văn Hiển (kiêm Chủ tịch HĐND xã)
- Phó Bí thư — Chủ tịch UBND: Nguyễn Hùng Cường

NHỮNG VẤN ĐỀ UBND BẮT BUỘC XIN Ý KIẾN ĐẢNG ỦY (Điều 9, khoản a+b):
- Dự toán và phân bổ ngân sách hàng năm
- Quy hoạch chung xây dựng xã, quy hoạch SDĐ, quy hoạch chi tiết
- Dự án ĐTC ≥ 3 tỷ; dự án ngoài NS từ 5 ha đất trở lên
- Vấn đề đất đai, khoáng sản, AN-QP, dân tộc, tôn giáo phức tạp
- Kế hoạch ĐTC trung hạn và hàng năm (điều chỉnh tổng thể)
- Nguồn vượt thu, tăng thu, dự phòng NS

*(Chưa có — paste văn bản pháp lý mới vào đây)*
