---
name: danh-gia-cong-chuc-xa
description: "Hỗ trợ toàn bộ nghiệp vụ đánh giá, xếp loại chất lượng cán bộ, công chức tại UBND xã Nghĩa Lâm theo NĐ 335/2025/NĐ-CP (hiệu lực 01/01/2026). Sử dụng skill này BẮT BUỘC khi hỏi về: đánh giá công chức, xếp loại công chức, tiêu chí đánh giá, KPI công chức, giao nhiệm vụ hằng tháng, theo dõi tiến độ, danh mục sản phẩm công việc, hệ số quy đổi, sản phẩm chuẩn, tính điểm tiêu chí chung, điểm kết quả thực hiện nhiệm vụ, hoàn thành xuất sắc, hoàn thành tốt, không hoàn thành, xếp loại cuối năm, tự đánh giá, biểu mẫu đánh giá, phần mềm đánh giá. Cũng kích hoạt với: NĐ 335/2025, NĐ 361/2025, Luật CBCC 80/2025, QĐ 366-QĐ/TW, QĐ 2027/QĐ-UBND tỉnh Nghệ An, KH 151/KH-UBND tỉnh, Sở Nội vụ thẩm định danh mục, sản phẩm chuẩn, hệ số, quy đổi, chấm điểm CC, phần mềm đánh giá, biểu mẫu đánh giá xã Nghĩa Lâm, deadline 31/5/2026, thực hiện từ 01/6/2026."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Đánh Giá, Xếp Loại Chất Lượng Công Chức — Xã Nghĩa Lâm

> **Khung pháp lý:**
> - NĐ 335/2025/NĐ-CP ngày 21/12/2025 — Đánh giá, xếp loại CL cơ quan HCNN và công chức (hiệu lực 01/01/2026, thay NĐ 90/2020)
> - NĐ 361/2025/NĐ-CP — Đánh giá, xếp loại CL cán bộ (hiệu lực 01/01/2026)
> - Luật CBCC số 80/2025/QH15 (Điều 25–27)
> - QĐ 366-QĐ/TW ngày 30/8/2025 của Bộ Chính trị
> - Sổ tay hướng dẫn xây dựng Bộ tiêu chí — Bộ Nội vụ năm 2026
> - **QĐ 2027/QĐ-UBND ngày 15/5/2026** của UBND tỉnh Nghệ An — Ủy quyền CT UBND xã ban hành tiêu chí chung và tiêu chí kết quả thực hiện nhiệm vụ (hiệu lực đến 31/12/2026)
> - **KH 151/KH-UBND ngày 06/3/2026** của UBND tỉnh — Kế hoạch triển khai NĐ 335/2025
> - Công văn thẩm định của Sở Nội vụ (SNV-CCVC tháng 5/2026) về danh mục SP/CV xã Nghĩa Lâm

---

## A. BỐI CẢNH TRIỂN KHAI TẠI XÃ NGHĨA LÂM

- Xã có **37/39 công chức** đang đảm nhận vị trí
- Tờ trình 40/TTr-UBND ngày 17/4/2026 đã bị **Sở Nội vụ trả lại** yêu cầu hoàn thiện
- **Deadline hoàn thiện và ban hành QĐ: 31/5/2026** → thực hiện từ **01/6/2026**
- Sở Nội vụ đã thống nhất **sản phẩm chuẩn**: Soạn thảo văn bản hành chính đơn giản = **5 điểm = hệ số 1,00**
- Căn cứ ủy quyền: **QĐ 2027/QĐ-UBND tỉnh** — CT UBND xã có thẩm quyền ban hành QĐ tiêu chí (phải lấy ý kiến Sở Nội vụ trước)

---

## B. KIẾN TRÚC HỆ THỐNG ĐÁNH GIÁ

### B1. Hai nhóm tiêu chí

| Nhóm | Tỷ trọng | Nội dung |
|---|---|---|
| **Tiêu chí chung** | 30 điểm | Chính trị tư tưởng, phẩm chất, năng lực, tinh thần trách nhiệm |
| **Tiêu chí kết quả thực hiện nhiệm vụ** | 70 điểm | Số lượng + Chất lượng + Tiến độ sản phẩm/công việc |

**Công thức tính tổng điểm tháng/quý:**
```
Tổng điểm = Điểm tiêu chí chung + (Điểm kết quả nhiệm vụ% × 70)
```

### B2. Công thức tính điểm kết quả nhiệm vụ

**CC không giữ chức vụ lãnh đạo:**
```
Điểm kết quả = (a + b + c) / 3
```
Trong đó: a = % số lượng, b = % chất lượng, c = % tiến độ

**CC giữ chức vụ lãnh đạo, quản lý (Trưởng phòng, PCT):**
```
Điểm kết quả = (a + b + c + d + đ + e) / 6
```
Thêm: d = % kết quả hoạt động đơn vị; đ = % tổ chức thực hiện; e = % đoàn kết nội bộ

### B3. Ngưỡng xếp loại cuối năm

| Mức xếp loại | Điểm trung bình | Lưu ý |
|---|---|---|
| Hoàn thành xuất sắc | ≥ 90 điểm | Không quá 20–25% tổng số CC xếp loại "Hoàn thành tốt" |
| Hoàn thành tốt | 70 – 89 điểm | |
| Hoàn thành nhiệm vụ | 50 – 69 điểm | |
| Không hoàn thành | < 50 điểm hoặc vi phạm kỷ luật | |

---

## C. CẤU TRÚC DANH MỤC SẢN PHẨM/CÔNG VIỆC (theo yêu cầu Sở NV)

Sở Nội vụ yêu cầu cấu trúc bắt buộc gồm 2 phần:

### Phần A — Nhóm nhiệm vụ lãnh đạo, quản lý
*(Chỉ dành cho Trưởng phòng, Phó Chủ tịch UBND)*
- Chỉ đạo, điều hành, tổ chức thực hiện nhiệm vụ phòng
- Hướng dẫn, kiểm tra, giám sát công chức phụ trách
- Giải quyết vướng mắc phát sinh trong lĩnh vực phụ trách
- **Không** đưa công việc chuyên môn nghiệp vụ vào phần này

### Phần B — Nhóm nhiệm vụ chuyên môn nghiệp vụ

**Mục I. Nhiệm vụ chuyên môn dùng chung** *(áp dụng cho tất cả phòng)*
- Soạn thảo văn bản hành chính
- Báo cáo thống kê định kỳ, đột xuất
- Tổ chức hội nghị, sơ kết, tổng kết
- Tham mưu ban hành văn bản QPPL
- Tổ chức các hoạt động kiểm tra
- Văn bản hướng dẫn, trao đổi nghiệp vụ
- Xử lý đơn thư khiếu nại, tố cáo, phản ánh, kiến nghị

**Mục II. Nhiệm vụ chuyên môn riêng từng phòng**
- II.1 — Văn phòng HĐND-UBND
- II.2 — Phòng Kinh tế-Địa chính
- II.3 — Phòng Kinh tế-Tài chính
- II.4 — Phòng Văn hóa-Xã hội
- II.5 — Trung tâm PVHCC

---

## D. PHÂN NHÓM SẢN PHẨM/CÔNG VIỆC (áp dụng cho cấp xã: 3–4 nhóm)

| Nhóm | Tính chất công việc | Đặc điểm sản phẩm | Khung điểm tối đa |
|---|---|---|---|
| **N1** | Đơn giản, lặp lại, có biểu mẫu sẵn | Văn bản nội bộ, mẫu đơn, thông báo đơn giản | 1–10 điểm |
| **N2** | Chuyên môn thường xuyên, có quy trình | Báo cáo tổng hợp, văn bản trả lời, hướng dẫn nghiệp vụ | 11–50 điểm |
| **N3** | Nghiên cứu, tổng hợp, tình huống phức tạp | Kế hoạch, đề án nội bộ, báo cáo chuyên đề, quyết định | 51–100 điểm |
| **N4** | Xây dựng chính sách, văn bản QPPL cấp xã | Nghị quyết HĐND, quyết định UBND quy phạm, đề án lớn | 101–200 điểm |

> **Lưu ý Sở NV:** Một số nhiệm vụ xã Nghĩa Lâm đang xếp nhầm nhóm — cần đẩy lên N3/N4 (ví dụ nội dung 7 Phụ lục IV cũ nên để N4)

---

## E. SẢN PHẨM CHUẨN VÀ HỆ SỐ QUY ĐỔI

**Sản phẩm chuẩn đã được Sở NV thống nhất:**
> **Soạn thảo văn bản hành chính đơn giản = 5 điểm = hệ số 1,00**

**Công thức quy đổi:**
```
Hệ số quy đổi SP(i) = Điểm SP(i) / Điểm SP chuẩn (5)
```

**Ví dụ hệ số tham khảo cho xã:**

| Sản phẩm/công việc | Nhóm | Điểm | Hệ số |
|---|---|---|---|
| Soạn thảo văn bản hành chính đơn giản | N1 | 5 | **1,00** *(chuẩn)* |
| Phát hành văn bản | N1 | 1 | 0,20 |
| Lưu trữ hồ sơ, tài liệu | N1 | 2 | 0,40 |
| Hậu cần phục vụ cuộc họp | N1 | 8 | 1,60 |
| Báo cáo tổng hợp thông tin, số liệu | N2 | 40 | 8,00 |
| Biên bản xét duyệt quyết toán ngân sách | N2 | 50 | 10,00 |
| Lập dự toán ngân sách năm | N2 | 100 | 20,00 |
| Văn bản tham mưu xử lý đơn thư | N3 | 80 | 16,00 |
| Báo cáo chuyên đề | N3 | 80 | 16,00 |
| Xây dựng kế hoạch phát triển KT-XH | N4 | 150 | 30,00 |
| Dự thảo Nghị quyết HĐND xã | N4 | 180 | 36,00 |

---

## F. QUY TRÌNH TRIỂN KHAI TẠI XÃ NGHĨA LÂM

### Bước 1: Thống kê danh mục SP/CV (từng phòng)
- Căn cứ: sổ công văn đi-đến, iOffice, hồ sơ lưu trữ từ 01/7/2025
- Phương pháp: Từ trên xuống (lãnh đạo phòng thống kê → CC rà soát) hoặc từ dưới lên
- Phân chia nhiệm vụ lớn thành sản phẩm nhỏ có đầu ra cụ thể

### Bước 2: Lấy ý kiến chuyên gia chọn sản phẩm chuẩn
- **Đã chốt:** SP chuẩn = Soạn thảo văn bản hành chính đơn giản (hệ số 1,00)
- Sử dụng Phiếu lấy ý kiến chuyên gia (Phụ lục II Sổ tay BNV)

### Bước 3: Xác định hệ số quy đổi
- Phân nhóm N1–N4, xác định khung điểm từng nhóm
- Chấm điểm từng SP/CV trong danh mục
- Tính hệ số = Điểm SP(i) / 5

### Bước 4: Tổng hợp → gửi Sở Nội vụ lấy ý kiến trước khi ban hành
- Lập Phụ lục IV tổng hợp toàn xã (theo mẫu QĐ Sở gửi kèm)
- **Bắt buộc lấy ý kiến Sở NV** trước khi CT UBND xã ký QĐ (theo Điều 2.2 QĐ 2027)

### Bước 5: CT UBND xã ban hành QĐ
- Căn cứ: QĐ 2027/QĐ-UBND tỉnh (ủy quyền), NĐ 335/2025, KH 151/KH-UBND tỉnh
- **Deadline: 31/5/2026** → **Thực hiện từ 01/6/2026**
- Gửi 01 bản về Sở NV để theo dõi, đưa vào phần mềm đánh giá

---

## G. GIAO VIỆC VÀ THEO DÕI HÀNG THÁNG

### G1. Nguyên tắc giao việc
- Giao từng CC, gắn với VTVL, có: tên nhiệm vụ, sản phẩm đầu ra, hệ số quy đổi, số lượng, ngày hết hạn
- Nhiệm vụ lớn tách thành sản phẩm nhỏ có tiến độ từng tuần/tháng
- Nhiệm vụ nhiều người: phân tách tỷ trọng hệ số cho từng người

### G2. Trừ điểm tự động
- **Chậm tiến độ:** Mỗi lần chậm trừ 25% điểm tiến độ của SP/CV đó
- **Sai sót chất lượng:** Mỗi lần làm lại trừ 25% điểm chất lượng của SP/CV đó
- Trừ điểm không áp dụng nếu có nguyên nhân khách quan được CT UBND xác nhận

### G3. Lưu ý tính điểm lãnh đạo phòng (d, đ, e)
- **d = 100%** nếu 100% CC thuộc phòng đạt ≥ 50 điểm; **d = 50%** nếu có CC < 50 điểm
- **đ = 100%** nếu hoàn thành đầy đủ kế hoạch đúng hạn, đúng chất lượng; **đ = 50%** nếu có tồn tại, chậm trễ kéo dài
- **e = 100%** nếu nội bộ đoàn kết, phối hợp tốt; **e = 50%** nếu có mâu thuẫn nội bộ kéo dài

---

## H. TỔNG HỢP VÀ XẾP LOẠI CUỐI NĂM

- Xếp loại trước **15/12** hằng năm
- Nhiệm vụ có deadline sau 15/12 → chuyển đánh giá sang năm sau
- Tổng điểm = Trung bình cộng điểm 12 tháng
- CC vắng mặt có lý do → tính trên số tháng thực tế công tác

**Lưu ý đặc biệt: CC bị xếp "Không hoàn thành" khi:**
- Tổng điểm < 50
- Bị kết luận suy thoái tư tưởng, đạo đức
- Bị kỷ luật từ khiển trách trở lên trong năm
- Đơn vị phụ trách có tham nhũng, lãng phí bị xử lý (đối với lãnh đạo)

---

## I. SẢN PHẨM ĐẦU RA CẦN HOÀN THIỆN (Deadline 31/5/2026)

1. **Danh mục SP/CV từng phòng** (Phụ lục II từng phòng theo mẫu Sở)
2. **Phụ lục IV tổng hợp toàn xã** (sau khi loại trùng, phân nhóm, chấm điểm, tính hệ số)
3. **Quyết định của CT UBND xã** ban hành tiêu chí chung và tiêu chí kết quả thực hiện nhiệm vụ
4. **Gửi 01 bản** về Sở Nội vụ Nghệ An

---

## J. MẪU CẤU TRÚC PHỤ LỤC IV TỔNG HỢP

| STT | Nhiệm vụ | Công việc chi tiết | Sản phẩm đầu ra | Nhóm | Khung điểm tối đa | Điểm chấm | Hệ số quy đổi | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| **A. NHIỆM VỤ LÃNH ĐẠO, QUẢN LÝ** | | | | | | | | |
| 1 | Chỉ đạo, điều hành phòng | ... | Kết quả chỉ đạo | N2 | 50 | ... | ... | |
| **B. NHIỆM VỤ CHUYÊN MÔN** | | | | | | | | |
| **I. Dùng chung** | | | | | | | | |
| 1 | Soạn thảo VB hành chính đơn giản | Soạn nội dung theo mẫu | Văn bản | N1 | 10 | 5 | **1,00** | SP chuẩn |
| 2 | Báo cáo thống kê định kỳ | Tổng hợp số liệu, lập BC | Báo cáo | N2 | 200 | 40 | 8,00 | |
| ... | | | | | | | | |
| **II. Riêng từng phòng** | | | | | | | | |
| II.1 VP HĐND-UBND | | | | | | | | |
| II.2 Phòng KT-ĐC | | | | | | | | |
| ... | | | | | | | | |
