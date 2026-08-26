---
name: quan-ly-nong-nghiep-xa
description: "Hỗ trợ nghiệp vụ quản lý nông nghiệp tại UBND xã Nghĩa Lâm: theo dõi sản xuất nông nghiệp, chỉ đạo mùa vụ, phòng chống dịch bệnh cây trồng vật nuôi, thủy lợi, thiên tai, phát triển sản xuất. Dùng khi hỏi về: kế hoạch sản xuất nông nghiệp, chỉ đạo vụ Xuân/Hè Thu/Mùa, tiêm phòng gia súc gia cầm, xử lý ổ dịch chăn nuôi, dịch bệnh cây trồng, thiệt hại nông nghiệp do thiên tai, hỗ trợ khắc phục thiên tai nông nghiệp, hỗ trợ giống cây trồng vật nuôi, thủy lợi kênh mương, OCOP, liên kết tiêu thụ nông sản, tiêu chí NTM nông nghiệp. Kích hoạt với: KTNN, nông nghiệp, trồng trọt, chăn nuôi, thủy sản, thủy lợi, mùa vụ, giống, phân bón, thuốc BVTV, dịch bệnh vật nuôi, cây trồng, thiên tai nông nghiệp, thiệt hại, hỗ trợ nông dân, trang trại, kinh tế hộ, OCOP, minh chứng NTM nông nghiệp, Phòng Kinh tế nông nghiệp."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.0.0
  updated: 2026-06-14
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Quản Lý Nông Nghiệp — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Kinh tế xã Nghĩa Lâm (CC phụ trách nông nghiệp)
> **Căn cứ:** Luật Trồng trọt 2018 | Luật Chăn nuôi 2018 | Luật Thú y 2015 | Luật Thủy lợi 2017 | NĐ 151/2025 | Hướng dẫn Sở NN&MT Nghệ An

---

## 1. THEO DÕI VÀ CHỈ ĐẠO SẢN XUẤT NÔNG NGHIỆP

### 1.1 Lịch mùa vụ tại Nghĩa Lâm

| Vụ | Thời gian gieo cấy | Thời gian thu hoạch | Cây trồng chính |
|---|---|---|---|
| **Vụ Xuân** | Tháng 1–2 | Tháng 5–6 | Lúa, ngô, rau màu |
| **Vụ Hè Thu** | Tháng 4–5 | Tháng 7–8 | Lúa, ngô, lạc |
| **Vụ Mùa** | Tháng 6–7 | Tháng 10–11 | Lúa, ngô, sắn |
| **Vụ Đông** | Tháng 9–10 | Tháng 12–1 | Ngô, rau màu, cây vụ đông |

### 1.2 Quy trình chỉ đạo sản xuất đầu vụ

```
Trước vụ 30 ngày:
    Phòng Kinh tế tổng hợp tình hình vụ trước
    → Dự báo diện tích, giống, vật tư dự kiến
    → Trình CT UBND xã phê duyệt Kế hoạch sản xuất
        ↓
CT UBND xã ký Công văn chỉ đạo sản xuất [KTNN.03]
    → Gửi thôn trưởng, HTX nông nghiệp
    → Phát qua loa truyền thanh xã
        ↓
Trong vụ: Theo dõi tiến độ gieo trồng, chăm sóc [KTNN.04]
    → Báo cáo định kỳ lên Sở NN&MT
        ↓
Cuối vụ: Tổng hợp kết quả thu hoạch [KTNN.01 + KTNN.26]
```

### 1.3 Sản phẩm đầu ra chính

| Mã | Nhiệm vụ | Sản phẩm | Nhóm | Điểm |
|---|---|---|---|---|
| KTNN.01 | Theo dõi, tổng hợp tình hình sản xuất | Báo cáo/Bảng tổng hợp | N2 | 45 |
| KTNN.02 | Tham mưu kế hoạch sản xuất theo mùa vụ | Kế hoạch/Phương án sản xuất | N3 | 75 |
| KTNN.03 | Tham mưu văn bản chỉ đạo mùa vụ | Công văn/Thông báo chỉ đạo | N2 | 45 |
| KTNN.04 | Theo dõi tiến độ gieo trồng, thu hoạch | Bảng theo dõi/Báo cáo tiến độ | N2 | 45 |
| KTNN.05 | Tham mưu chuyển đổi cơ cấu cây trồng | Báo cáo/Đề xuất chuyển đổi | N3 | 80 |

---

## 2. PHÒNG CHỐNG DỊCH BỆNH CÂY TRỒNG, VẬT NUÔI

### 2.1 Tiêm phòng định kỳ cho đàn gia súc, gia cầm

**Lịch tiêm phòng bắt buộc tại Nghĩa Lâm:**
- **Đợt 1 (tháng 3–4):** Lở mồm long móng, Tụ huyết trùng trâu bò; Dịch tả lợn, Tụ dấu; Cúm gia cầm
- **Đợt 2 (tháng 9–10):** Lặp lại các vắc-xin trên + Viêm da nổi cục (trâu bò)

**Trách nhiệm UBND xã:**
- CC Phòng Kinh tế phối hợp TT CUDVC (thú y) lập danh sách đàn vật nuôi
- Thông báo đến từng thôn trước tiêm phòng ≥ 5 ngày
- Theo dõi tỷ lệ tiêm phòng, lập báo cáo kết quả [KTNN.08]

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTNN.07 | Tham mưu phòng chống dịch bệnh | Báo cáo/Phương án xử lý | 80 |
| KTNN.08 | Theo dõi tiêm phòng, tiêu độc khử trùng | Bảng theo dõi/Báo cáo kết quả | 50 |

### 2.2 Xử lý ổ dịch trong chăn nuôi

```
Phát hiện vật nuôi có triệu chứng dịch bệnh
    ↓
TT CUDVC (thú y xã) xác minh, lấy mẫu [trong 24h]
    ↓
Báo cáo CT UBND xã + Sở NN&MT ngay
    ↓
CT UBND xã ra Lệnh khẩn: cách ly vật nuôi bệnh,
    tiêu độc khử trùng bán kính ảnh hưởng
    ↓
Thực hiện tiêu hủy (nếu cần) — có biên bản đầy đủ
    ↓
Lập hồ sơ hỗ trợ thiệt hại [KTNN.09, KTNN.13]
    ↓
Báo cáo kết quả xử lý, công bố hết dịch khi đủ điều kiện
```

> ⚠️ **Bệnh phải báo cáo khẩn trong 24h:** Lở mồm long móng, Dịch tả lợn Châu Phi, Cúm gia cầm H5N1, Viêm da nổi cục, Dại.

### 2.3 Dịch bệnh cây trồng thường gặp

| Bệnh/Sâu | Cây trồng | Mùa cao điểm | Xử lý |
|---|---|---|---|
| Đạo ôn | Lúa | Vụ Xuân (tháng 3–4) | Phun thuốc, cắt giảm đạm |
| Rầy nâu, rầy lưng trắng | Lúa | Hè Thu (tháng 6–7) | Phun thuốc, thăm đồng sớm |
| Sâu keo mùa thu | Ngô | Tháng 5–9 | Phun thuốc, bẫy pheromone |
| Khô vằn, bạc lá | Lúa | Vụ Mùa (tháng 8–9) | Giảm đạm, phun phòng |

---

## 3. THỦY LỢI PHỤC VỤ SẢN XUẤT

### 3.1 Hệ thống thủy lợi tại Nghĩa Lâm

- Xã Nghĩa Lâm có mạng lưới kênh mương phục vụ tưới tiêu từ các hồ đập trên địa bàn và lân cận
- TT CUDVC phụ trách vận hành, duy tu kênh mương nội đồng
- Phòng Kinh tế tham mưu UBND xã giám sát, đề xuất sửa chữa lớn

### 3.2 Đầu vụ: Kiểm tra sẵn sàng thủy lợi

```
Trước vụ 2 tuần:
CC Phòng Kinh tế + TT CUDVC kiểm tra kênh mương, cống, trạm bơm
    → Xác định hư hỏng, tắc nghẽn
    → Lập phương án nạo vét, sửa chữa nhỏ [KTNN.16]
    → Trình CT UBND xã phê duyệt và bố trí kinh phí
```

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTNN.15 | Theo dõi thủy lợi phục vụ sản xuất | Bảng theo dõi/Báo cáo | 50 |
| KTNN.16 | Tham mưu duy tu, sửa chữa kênh mương nhỏ | Báo cáo/Tờ trình đề xuất | 80 |

---

## 4. THIỆT HẠI NÔNG NGHIỆP DO THIÊN TAI

### 4.1 Quy trình thống kê thiệt hại

```
Sau thiên tai (bão, lũ, hạn hán, sương muối):
    ↓ Trong 24-48 giờ
Thôn trưởng + CC Phòng Kinh tế kiểm tra, thống kê thiệt hại
→ Theo mẫu biểu Sở NN&MT (diện tích, năng suất thiệt hại, số hộ)
    ↓
Lập Biên bản thiệt hại có xác nhận thôn trưởng + UBND xã [KTNN.12]
    ↓
Tổng hợp toàn xã → Báo cáo Sở NN&MT trong 72 giờ
    ↓
Lập hồ sơ đề nghị hỗ trợ (nếu đủ điều kiện) [KTNN.13]
→ Gửi Sở NN&MT + UBND tỉnh xem xét
```

### 4.2 Điều kiện hỗ trợ khắc phục thiệt hại nông nghiệp

Theo NĐ 02/2017/NĐ-CP và hướng dẫn tỉnh Nghệ An:
- Diện tích thiệt hại ≥ 70%: hỗ trợ 100% định mức
- Diện tích thiệt hại 30–70%: hỗ trợ 50% định mức
- Ưu tiên hộ nghèo, hộ cận nghèo, hộ DTTS

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTNN.12 | Theo dõi, tổng hợp thiệt hại do thiên tai | Biên bản/Báo cáo thiệt hại | 85 |
| KTNN.13 | Tham mưu hồ sơ hỗ trợ khắc phục thiệt hại | Hồ sơ hỗ trợ/Báo cáo đề xuất | 110 |
| KTNN.14 | Tham mưu phòng chống thiên tai nông nghiệp | Phương án/Kế hoạch | 80 |

---

## 5. HỖ TRỢ PHÁT TRIỂN SẢN XUẤT

### 5.1 Hỗ trợ giống, vật tư nông nghiệp

Nguồn hỗ trợ có thể từ: ngân sách tỉnh, CTMTQG giảm nghèo, CTMTQG DTTS, NTM.

**Quy trình:**
```
Lập danh sách hộ đủ điều kiện (ưu tiên hộ nghèo, DTTS)
    ↓
UBND xã xác nhận → gửi Sở NN&MT đề nghị cấp hỗ trợ [KTNN.11]
    ↓
Tiếp nhận, phân phối đến hộ dân có biên bản giao nhận
    ↓
Báo cáo kết quả sử dụng hỗ trợ
```

### 5.2 OCOP và liên kết tiêu thụ nông sản

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTNN.19 | Tham mưu phát triển sản phẩm OCOP, nông nghiệp chủ lực | Báo cáo/Hồ sơ đề xuất | 85 |
| KTNN.20 | Theo dõi, hỗ trợ liên kết sản xuất, tiêu thụ nông sản | Báo cáo/Đề xuất liên kết | 80 |
| KTNN.21 | Tham mưu ứng dụng KHKT trong sản xuất | Báo cáo/Đề xuất mô hình | 75 |

---

## 6. TIÊU CHÍ NTM LIÊN QUAN NÔNG NGHIỆP

### 6.1 Tiêu chí cần theo dõi

| Tiêu chí | Nội dung | Chỉ tiêu xã nhóm 3 | Hồ sơ minh chứng |
|---|---|---|---|
| **TC 6 — Kinh tế** | Thu nhập bình quân đầu người | ≥ 58 triệu đ/người/năm | Số liệu thống kê |
| **TC 7 — Lao động** | Tỷ lệ người có việc làm | ≥ 95% | Danh sách lao động |
| **TC 13 — Tổ chức SX** | Tỷ lệ hộ tham gia tổ HT/HTX | ≥ 80% (vùng DTTS) | Danh sách thành viên HTX |
| **TC tiêu chí MT** | ATTP trong sản xuất NN | Đạt chuẩn | Biên bản kiểm tra |

### 6.2 Hồ sơ minh chứng nông nghiệp

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTNN.27 | Theo dõi tiêu chí tổ chức sản xuất trong NTM | Bảng theo dõi tiêu chí | 75 |
| KTNN.28 | Rà soát hồ sơ minh chứng tiêu chí nông nghiệp | Bộ hồ sơ minh chứng | 80 |
| KTNN.29 | Tham mưu giải pháp duy trì, nâng cao tiêu chí | Báo cáo/Đề xuất giải pháp | 80 |

---

## 7. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi trước | Gửi đến |
|---|---|---|---|
| Tình hình sản xuất nông nghiệp | Hàng tháng | Ngày 20 | Sở NN&MT |
| Kết quả tiêm phòng | Sau mỗi đợt | Trong 10 ngày | Sở NN&MT |
| Thiệt hại thiên tai | Đột xuất | Trong 72h | Sở NN&MT + UBND tỉnh |
| Tổng kết mùa vụ | 2 lần/năm (6, 12) | Ngày 15 | Sở NN&MT |
| Phần nông nghiệp trong BC KTXH | Tháng/quý/năm | Theo lịch | UBND tỉnh |

---

## 8. CÂU LỆNH MẪU

- "Soạn công văn chỉ đạo sản xuất vụ Hè Thu 2026 xã Nghĩa Lâm"
- "Phát hiện trâu bò có dấu hiệu lở mồm long móng — quy trình xử lý?"
- "Lập biên bản thiệt hại lúa do bão số 3 tại xóm Đồng Tân"
- "Hồ sơ đề nghị hỗ trợ giống lúa cho 20 hộ nghèo vụ Xuân 2027"
- "Tiêu chí 13 NTM về tổ chức sản xuất — Nghĩa Lâm đạt chưa?"
- "Kế hoạch tiêm phòng gia súc gia cầm đợt 2 năm 2026"
- "Báo cáo tổng kết sản xuất nông nghiệp 6 tháng đầu năm 2026"

---

## 9. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`quan-ly-lam-nghiep-xa`** — khi vụ việc liên quan đất lâm nghiệp giáp ranh đất nông nghiệp
- **`quan-ly-moi-truong-xa`** — khi thuốc BVTV, chất thải chăn nuôi gây ô nhiễm môi trường
- **`mtqg-giam-ngheo-xa`** — hỗ trợ phát triển sản xuất nông nghiệp cho hộ nghèo
- **`mtqg-dtts-xa`** — hỗ trợ nông nghiệp cho hộ DTTS (Dự án 3 CT 1719)
- **`mtqg-ntm-xa`** — tiêu chí 6, 7, 13 về kinh tế, lao động, tổ chức sản xuất
- **`bao-cao-kt-xh-xa`** — tổng hợp số liệu nông nghiệp vào báo cáo KTXH
- **`tai-chinh-ngan-sach-xa`** — khi cần bố trí ngân sách hỗ trợ thiên tai, giống
