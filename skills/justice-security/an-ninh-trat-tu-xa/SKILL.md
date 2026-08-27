---
name: an-ninh-trat-tu-xa
description: "Hỗ trợ toàn bộ nghiệp vụ an ninh trật tự, quốc phòng địa phương, phòng cháy chữa cháy tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến: an ninh trật tự, báo cáo ANTT, điểm nóng ANTT, tụ tập đông người, phòng cháy chữa cháy, PCCC, quân sự địa phương, dân quân tự vệ, nghĩa vụ quân sự, tội phạm, tệ nạn xã hội, vi phạm TTATGT, xử lý vi phạm, cưỡng chế, trật tự xây dựng vi phạm, xử phạt VPHC, công an xã, đảm bảo ANTT dịp lễ tết, an ninh mạng, phòng chống tội phạm. Cũng kích hoạt với: AN-TT, ANCT, TTATXH, PCCC, QP-AN, dân quân, NVQS, thôn xóm mất trật tự, đơn tố cáo cán bộ, kiến nghị phản ánh phức tạp."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# An Ninh Trật Tự — Quốc Phòng Địa Phương Xã Nghĩa Lâm

> **Căn cứ:** Luật Công an nhân dân | Luật Quốc phòng | Luật PCCC | Pháp lệnh Dân quân tự vệ | NĐ 150/2025/NĐ-CP
> Kênh báo cáo AN-TT: **riêng biệt** với kênh báo cáo KT-XH — gửi qua hệ thống Công an tỉnh Nghệ An, không qua VP UBND tỉnh.

---

## A. CƠ CẤU LỰC LƯỢNG AN NINH CẤP XÃ

| Lực lượng | Phụ trách | Số lượng | Nhiệm vụ chính |
|---|---|---|---|
| **Công an xã** | Trưởng Công an xã | Theo biên chế | Đảm bảo ANTT, điều tra, xử lý vi phạm |
| **Dân quân tự vệ** | Chỉ huy trưởng BCHQS xã | Theo KH | Quốc phòng địa phương, phối hợp ANTT |
| **Bảo vệ dân phố / xóm** | Trưởng xóm | 1-2/xóm | Nắm tình hình cơ sở, báo cáo lên |
| **Phòng cháy chữa cháy** | Công an xã chủ trì | Đội PCCC xã | Phòng ngừa, chữa cháy khi xảy ra |

---

## B. BÁO CÁO AN NINH TRẬT TỰ ĐỊNH KỲ

### B1. Nội dung báo cáo ANTT tháng

```
I.  TÌNH HÌNH CHUNG
    - Nhận định tổng quát an ninh chính trị, TTATXH tháng
    - So sánh với tháng trước và cùng kỳ năm trước

II. KẾT QUẢ ĐẤU TRANH PHÒNG CHỐNG TỘI PHẠM
    - Số vụ phát hiện / khởi tố / xử lý hành chính
    - Loại tội phạm chính: cướp, trộm, ma túy, TTATGT...
    - Số vụ tệ nạn xã hội phát hiện, xử lý

III. TÌNH HÌNH TTATXH
    - Số vụ vi phạm TTATGT: phát hiện / xử lý
    - Số vụ cháy, nổ: thiệt hại, nguyên nhân
    - Tranh chấp, mâu thuẫn trong nhân dân: tình hình
    - Khiếu kiện, tập trung đông người: tình hình

IV. CÔNG TÁC QUỐC PHÒNG — DÂN QUÂN
    - Kết quả huấn luyện dân quân tháng
    - Công tác NVQS: tiến độ gọi nhập ngũ (nếu đang trong đợt)
    - Công tác thực hiện chính sách QP-AN

V.  KẾT QUẢ PCCC
    - Số cuộc kiểm tra PCCC: kết quả
    - Số vụ cháy (nếu có): địa điểm, nguyên nhân, thiệt hại, xử lý

VI. TỒN TẠI, HẠN CHẾ

VII. NHIỆM VỤ THÁNG SAU
```

### B2. Chỉ tiêu số liệu ANTT phải có

| Chỉ tiêu | Đơn vị | Nguồn số liệu |
|---|---|---|
| Số vụ vi phạm TTATXH phát hiện | vụ | Công an xã |
| Số vụ vi phạm đã xử lý | vụ | Công an xã |
| Số tiền phạt VPHC thu | đồng | Công an xã |
| Số vụ vi phạm TTATGT | vụ | Công an xã |
| Số vụ cháy, nổ | vụ | CA xã + PCCC |
| Số vụ tệ nạn xã hội | vụ | Công an xã |
| Số người vi phạm ma túy | người | Công an xã |
| Số vụ khiếu kiện, tập trung đông người | vụ | UBND xã + CA xã |

---

## C. XỬ LÝ TÌNH HUỐNG ĐẶC BIỆT

### C1. Tụ tập đông người, điểm nóng ANTT

```
Phát hiện tụ tập đông người (≥ 5 người) có dấu hiệu mất kiểm soát
        ↓
CT UBND xã / Trưởng CA xã có mặt ngay tại hiện trường
        ↓
        ├── Tình huống nhẹ → Đối thoại, giải thích, phân tán
        └── Tình huống nặng → Báo ngay Công an tỉnh (điện thoại)
                                + VP UBND tỉnh (trong 30 phút)
        ↓
Lập biên bản ghi nhận sự việc
        ↓
Báo cáo viết trong 24h gửi Công an tỉnh + VP UBND tỉnh
        ↓
Theo dõi tình hình, phòng ngừa tái phát
```

> ⚠️ **Không tự mình giải quyết** nếu đám đông kích động, có vũ khí hoặc vượt khả năng kiểm soát của lực lượng xã. Gọi Công an tỉnh ngay.

### C2. Vụ cháy, nổ

```
Nhận tin cháy
        ↓ (ngay lập tức)
Gọi 114 (PCCC tỉnh) + Công an xã triển khai lực lượng tại chỗ
        ↓
Thông báo cho người dân trong vùng lân cận sơ tán
        ↓
Phối hợp với PCCC tỉnh khi đến
        ↓
Báo cáo nhanh VP UBND tỉnh + Công an tỉnh (trong 1h)
        ↓
Lập biên bản hiện trường sau khi dập tắt
        ↓
Xác định nguyên nhân, thiệt hại — báo cáo đầy đủ trong 24h
```

### C3. Phát hiện người sử dụng / tàng trữ ma túy

```
Công an xã / người dân tố giác
        ↓
CA xã lập biên bản, bắt giữ (nếu đủ căn cứ)
        ↓
Báo cáo ngay Công an tỉnh Nghệ An
        ↓
Bàn giao cho Công an tỉnh xử lý theo thẩm quyền
        ↓
CT UBND xã theo dõi diễn biến, phối hợp khi được yêu cầu
```

### C4. Tai nạn giao thông nghiêm trọng

```
Nhận tin TNGT
        ↓
Gọi 113 (Công an) + 115 (cấp cứu)
        ↓
CA xã bảo vệ hiện trường, phân luồng giao thông
        ↓
Phối hợp Công an tỉnh điều tra, lập biên bản
        ↓
Báo cáo UBND tỉnh nếu có người chết (trong 24h)
```

---

## D. CÔNG TÁC QUỐC PHÒNG — DÂN QUÂN

### D1. Lịch công tác quốc phòng thường niên

| Thời điểm | Nhiệm vụ |
|---|---|
| Tháng 1-2 | Giao quân (nhập ngũ) — phối hợp huyện cũ (nay là đầu mối tỉnh) |
| Tháng 3-4 | Tổng hợp danh sách NVQS nam đủ tuổi năm sau |
| Tháng 5-6 | Huấn luyện dân quân đợt 1 theo kế hoạch |
| Tháng 8-9 | Kiểm tra thực hiện Luật NVQS; phúc tra sức khỏe |
| Tháng 10-12 | Huấn luyện dân quân đợt 2; tổng kết QP năm |

### D2. Hồ sơ quản lý NVQS phải có tại xã

- Danh sách thanh niên nam đủ điều kiện NVQS (cập nhật hàng năm)
- Danh sách đã nhập ngũ, xuất ngũ
- Hồ sơ miễn hoãn (có lý do hợp lệ)
- Sổ theo dõi huấn luyện dân quân
- Hợp đồng phục vụ dân quân cơ động (nếu có)

---

## E. PHÒNG CHÁY CHỮA CHÁY

### E1. Kiểm tra PCCC định kỳ tại xã

**Đối tượng phải kiểm tra định kỳ 6 tháng/lần:**
- Trụ sở UBND xã
- Trường học, trạm y tế
- Chợ xã (nếu có)
- Cơ sở kinh doanh có nguy cơ cháy cao (xưởng, kho, xăng dầu)
- Cơ sở tín ngưỡng (đền, chùa, nhà thờ)

**Nội dung kiểm tra:**
- Phương tiện chữa cháy (bình CO2, vòi, bể nước): còn hoạt động không?
- Lối thoát hiểm: thông thoáng, có chỉ dẫn không?
- Hệ thống điện: an toàn, không chắp vá không?
- Hành vi dễ gây cháy: sử dụng lửa trần, hút thuốc trong kho...
- Phương án PCCC của cơ sở: có, được diễn tập chưa?

### E2. Mùa cao điểm cháy rừng (tháng 3-5 và tháng 9-11 tại Nghệ An)

- Tăng cường tuần tra rừng (phối hợp Ban quản lý rừng nếu có)
- Thông báo cấm đốt nương rẫy, đốt thực bì trong mùa khô
- Báo ngay Kiểm lâm tỉnh và Sở NN&MT khi phát hiện cháy rừng

---

## F. XỬ PHẠT VI PHẠM HÀNH CHÍNH — THẨM QUYỀN CT UBND XÃ

Theo các NĐ xử phạt VPHC, CT UBND xã có thẩm quyền phạt tiền đến mức nhất định tùy lĩnh vực:

| Lĩnh vực | Mức phạt tối đa CT UBND xã | Căn cứ |
|---|---|---|
| TTATGT | 4.000.000 đồng | NĐ 100/2019 sửa đổi |
| Trật tự xây dựng | 5.000.000 đồng | NĐ 16/2022 |
| Môi trường | 5.000.000 đồng | NĐ 45/2022 |
| VSCN, VSATTP | 3.000.000 đồng | NĐ 117/2020 |
| ANTT xã hội | 2.500.000 đồng | NĐ 144/2021 |
| Đất đai | Theo quy định cụ thể | NĐ 91/2019 |

> ⚠️ Vượt mức trên: chuyển hồ sơ lên cơ quan cấp trên có thẩm quyền. KHÔNG tự ý phạt vượt thẩm quyền.

**Quy trình xử phạt VPHC chuẩn:**
```
① Phát hiện vi phạm → Lập biên bản vi phạm VPHC
② Xác định hành vi, mức phạt theo quy định
③ Nếu thuộc thẩm quyền CT UBND xã:
   Ra Quyết định xử phạt VPHC → Giao cho đối tượng
④ Theo dõi việc nộp phạt (tại Kho bạc hoặc CA xã)
⑤ Trường hợp không chấp hành: Cưỡng chế theo quy định
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** NĐ mới về xử phạt VPHC các lĩnh vực; thay đổi thẩm quyền CA xã; chỉ đạo của tỉnh về ANTT
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

*(Paste văn bản chỉ đạo ANTT mới từ Công an tỉnh Nghệ An / UBND tỉnh vào đây)*

