---
name: quan-ly-lam-nghiep-xa
description: "Hỗ trợ nghiệp vụ quản lý lâm nghiệp tại UBND xã Nghĩa Lâm: theo dõi hiện trạng rừng, bảo vệ rừng, phòng cháy chữa cháy rừng, kinh tế lâm nghiệp, xử lý vi phạm lâm nghiệp. Dùng khi hỏi về: hiện trạng rừng, đất lâm nghiệp, bảo vệ rừng, PCCCR, phòng cháy chữa cháy rừng, cháy rừng, khai thác rừng trồng, trồng rừng, chăm sóc rừng, vi phạm lâm nghiệp, phá rừng, khai thác lâm sản trái phép, vận chuyển lâm sản, tranh chấp đất lâm nghiệp, kinh tế rừng, rừng sản xuất, rừng phòng hộ, thiệt hại rừng do thiên tai. Kích hoạt với: KTLN, lâm nghiệp, rừng, đất rừng, kiểm lâm, PCCCR, cháy rừng, lâm sản, gỗ trái phép, rừng trồng, trồng rừng, chăm sóc rừng, mã số vùng trồng rừng, tiêu chí cảnh quan NTM, Hạt Kiểm lâm Nghĩa Đàn, Sở NN&MT lâm nghiệp."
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


# Quản Lý Lâm Nghiệp — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Kinh tế xã Nghĩa Lâm (CC phụ trách lâm nghiệp)
> **Phối hợp chính:** Hạt Kiểm lâm Nghĩa Đàn | Sở NN&MT Nghệ An (Chi cục Kiểm lâm)
> **Căn cứ:** Luật Lâm nghiệp 2017 | NĐ 156/2018/NĐ-CP | NĐ 168/2016 | Luật PCCC&CNCH

> ⚠️ **Đặc thù Nghĩa Lâm:** Xã có diện tích rừng lớn (rừng sản xuất + rừng phòng hộ). Đây là địa bàn trọng điểm về bảo vệ rừng và PCCCR của huyện Nghĩa Đàn.

---

## 1. HIỆN TRẠNG RỪNG VÀ ĐẤT LÂM NGHIỆP

### 1.1 Phân loại rừng

| Loại rừng | Đặc điểm | Chức năng chính |
|---|---|---|
| **Rừng phòng hộ** | Nhà nước quản lý, không khai thác | Bảo vệ đầu nguồn, chống xói mòn |
| **Rừng sản xuất** | Chủ rừng là hộ dân/tổ chức | Khai thác gỗ, lâm sản theo phép |
| **Đất lâm nghiệp chưa có rừng** | Đất trống, bạc màu | Trồng rừng, tái sinh tự nhiên |

### 1.2 Rà soát hiện trạng rừng định kỳ

CC Phòng Kinh tế phối hợp Hạt Kiểm lâm Nghĩa Đàn:
- Cập nhật diễn biến rừng hàng quý [KTLN.03]
- Rà soát tổng thể hiện trạng hàng năm [KTLN.02]
- Phát hiện sớm diễn biến bất thường (phá rừng, lấn chiếm, cháy)

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTLN.01 | Theo dõi, tổng hợp tình hình lâm nghiệp | Báo cáo/Bảng tổng hợp | N2 — 45 |
| KTLN.02 | Rà soát hiện trạng rừng, đất lâm nghiệp | Báo cáo rà soát | N3 — 75 |
| KTLN.03 | Phối hợp cập nhật diễn biến rừng | Bảng cập nhật diễn biến | N3 — 70 |

---

## 2. BẢO VỆ RỪNG

### 2.1 Tổ bảo vệ rừng cấp xã

CT UBND xã thành lập **Tổ bảo vệ rừng** theo Luật Lâm nghiệp 2017:
- Thành phần: đại diện UBND xã (trưởng tổ), thôn trưởng các thôn có rừng, CC Phòng Kinh tế
- Hoạt động: tuần tra theo lịch + đột xuất khi có thông tin
- Phối hợp: Kiểm lâm địa bàn (Hạt Kiểm lâm Nghĩa Đàn)

### 2.2 Kế hoạch bảo vệ rừng hàng năm [KTLN.09]

Nội dung kế hoạch bảo vệ rừng gồm:
- Phân công địa bàn tuần tra theo thôn
- Lịch tuần tra định kỳ (tối thiểu 2 lần/tháng)
- Phân công lực lượng trực PCCCR mùa khô
- Phối hợp với Hạt Kiểm lâm trong kiểm tra định kỳ
- Kinh phí và phương tiện bảo vệ rừng

### 2.3 Xử lý vi phạm lâm nghiệp

| Vi phạm | Xử lý ban đầu | Thẩm quyền xử lý |
|---|---|---|
| Khai thác rừng trái phép nhỏ | UBND xã lập biên bản, tạm giữ lâm sản | CT UBND xã |
| Phá rừng trái phép | Lập biên bản + tạm dừng + báo Hạt Kiểm lâm | Hạt Kiểm lâm + Chi cục |
| Vận chuyển lâm sản trái phép | Phối hợp kiểm lâm bắt giữ | Hạt Kiểm lâm |
| Vi phạm nghiêm trọng | Lập hồ sơ chuyển cơ quan điều tra | Công an + Kiểm lâm |

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTLN.07 | Tham mưu xử lý vi phạm lâm nghiệp | Hồ sơ xử lý vi phạm | N4 — 120 |
| KTLN.08 | Theo dõi khắc phục hậu quả sau vi phạm | Biên bản/Báo cáo kết quả | N3 — 70 |
| KTLN.26 | Tham mưu chuyển hồ sơ vụ việc vượt thẩm quyền | Hồ sơ chuyển xử lý | N4 — 110 |

---

## 3. PHÒNG CHÁY CHỮA CHÁY RỪNG (PCCCR)

### 3.1 Mùa cao điểm nguy cơ cháy rừng tại Nghĩa Lâm

- **Mùa khô cao điểm:** Tháng 5–8 (gió Lào, nắng hạn)
- **Cấp độ cháy:** Theo thông báo hàng ngày của Chi cục Kiểm lâm Nghệ An
- **Vùng trọng điểm:** Rừng thông, rừng keo già trên địa bàn

### 3.2 Kế hoạch PCCCR hàng năm [KTLN.10]

**Trước mùa khô (tháng 3–4), CT UBND xã chỉ đạo:**

```
Kiểm tra hệ thống đường băng cản lửa, hồ chứa nước
    ↓
Kiểm tra phương tiện, dụng cụ chữa cháy
    ↓
Tổ chức tập huấn PCCCR cho lực lượng xung kích
    ↓
Phân công lực lượng trực PCCCR theo ca
    ↓
Ký cam kết bảo vệ rừng với chủ rừng
    ↓
Lắp đặt biển cấm lửa tại các vị trí trọng điểm
```

### 3.3 Xử lý khi xảy ra cháy rừng [KTLN.12]

```
Phát hiện cháy rừng
    ↓
Gọi 114 + Hạt Kiểm lâm Nghĩa Đàn NGAY LẬP TỨC
    ↓
CT UBND xã huy động lực lượng tại chỗ chữa cháy
    ↓
Báo cáo UBND tỉnh + Sở NN&MT (trong 1 giờ)
    ↓
Phối hợp Kiểm lâm, lực lượng hỗ trợ chữa cháy
    ↓
Lập Biên bản vụ cháy (diện tích, nguyên nhân, thiệt hại)
    ↓
Điều tra nguyên nhân + xử lý vi phạm nếu do con người
    ↓
Lập hồ sơ hỗ trợ thiệt hại (nếu đủ điều kiện) [KTLN.24]
```

> ⚠️ **Không để người đốt lửa trong rừng hoặc gần rừng trong mùa khô.** CT UBND xã có thể ra Thông báo cấm đốt lửa trên địa bàn khi Cấp cháy rừng từ cấp III trở lên.

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTLN.10 | Theo dõi công tác PCCCR | Kế hoạch/Báo cáo PCCCR | N3 — 80 |
| KTLN.11 | Kiểm tra, đôn đốc PCCCR mùa khô | Công văn/Biên bản kiểm tra | N3 — 70 |
| KTLN.12 | Phối hợp xử lý vụ cháy rừng | Biên bản/Báo cáo vụ việc | N4 — 130 |

---

## 4. KHAI THÁC VÀ PHÁT TRIỂN RỪNG TRỒNG

### 4.1 Khai thác rừng trồng hợp pháp

Chủ rừng (hộ dân) muốn khai thác rừng trồng (keo, bạch đàn) phải:
- Thông báo với UBND xã trước khi khai thác
- CC Phòng Kinh tế phối hợp kiểm lâm kiểm tra thực địa [KTLN.14]
- Xác nhận nguồn gốc lâm sản hợp pháp

**Lưu ý:** Rừng sản xuất do hộ dân tự trồng trên đất được giao → được khai thác theo quy định, không cần xin phép khai thác (chỉ cần xác nhận nguồn gốc).

### 4.2 Trồng rừng và chăm sóc sau khai thác

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTLN.16 | Theo dõi trồng rừng, chăm sóc rừng sau khai thác | Báo cáo/Bảng theo dõi | N3 — 70 |
| KTLN.17 | Tham mưu phát triển kinh tế lâm nghiệp, rừng trồng | Báo cáo/Đề xuất mô hình | N3 — 75 |
| KTLN.18 | Theo dõi, hỗ trợ cấp mã số vùng trồng rừng | Bảng theo dõi/Hồ sơ | N3 — 75 |

### 4.3 Kinh tế lâm nghiệp — hướng phát triển tại Nghĩa Lâm

- Phát triển rừng trồng keo, bạch đàn gắn với chứng chỉ FSC
- Khai thác lâm sản phụ (măng, mây, tre, dược liệu dưới tán rừng)
- Dịch vụ môi trường rừng — đề nghị Chi trả DVMTR từ Quỹ Bảo vệ và Phát triển rừng tỉnh

---

## 5. ĐẤT LÂM NGHIỆP VÀ TRANH CHẤP

### 5.1 Phối hợp giải quyết tranh chấp đất lâm nghiệp

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTLN.19 | Rà soát hồ sơ đất LN liên quan GCN, tranh chấp | Báo cáo rà soát/Hồ sơ | N3 — 80 |
| KTLN.20 | Phối hợp giải quyết tranh chấp, kiến nghị đất LN | Biên bản/Báo cáo đề xuất | N4 — 120 |
| KTLN.21 | Tham mưu góp ý hồ sơ dự án liên quan rừng | Công văn góp ý/Báo cáo | N3 — 85 |

> ⚠️ **Tranh chấp đất lâm nghiệp** thường phức tạp do ranh giới rừng khó xác định trên thực địa. UBND xã chỉ hòa giải — trường hợp không hòa giải được → hướng dẫn khởi kiện ra Tòa án hoặc chuyển Sở NN&MT.

---

## 6. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Diễn biến rừng | Hàng quý | Hạt Kiểm lâm + Sở NN&MT | Diện tích rừng tăng/giảm, nguyên nhân |
| PCCCR | Trước và sau mùa khô | Sở NN&MT | Chuẩn bị, kết quả, sự cố (nếu có) |
| Vi phạm lâm nghiệp | Đột xuất | Hạt Kiểm lâm + Sở NN&MT | Mô tả vụ việc, biện pháp xử lý |
| Thiệt hại rừng do thiên tai | Đột xuất | Sở NN&MT + UBND tỉnh | Theo mẫu tỉnh |
| Phần lâm nghiệp trong BC KTXH | Tháng/quý/năm | UBND tỉnh | Tổng hợp chung |

---

## 7. CÂU LỆNH MẪU

- "Lập kế hoạch bảo vệ rừng và PCCCR năm 2026 xã Nghĩa Lâm"
- "Phát hiện người đang chặt cây trong rừng phòng hộ — xử lý thế nào?"
- "Cháy rừng tại thôn Đồng Tâm — quy trình báo cáo và xử lý?"
- "Hộ dân muốn khai thác keo trồng 7 năm — thủ tục cần gì?"
- "Rà soát diện tích rừng bị lấn chiếm trên địa bàn — làm thế nào?"
- "Soạn phương án PCCCR mùa khô năm 2026"
- "Thiệt hại rừng do bão — hồ sơ hỗ trợ gồm những gì?"

---

## 8. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`quan-ly-nong-nghiep-xa`** — khi vụ việc liên quan chuyển đổi đất lâm nghiệp sang nông nghiệp
- **`quan-ly-moi-truong-xa`** — bảo vệ rừng gắn với bảo vệ nguồn nước, chống sạt lở
- **`quan-ly-khoang-san-xa`** — khai thác khoáng sản trong vùng rừng
- **`dat-dai-xa`** — tranh chấp ranh giới đất lâm nghiệp, cấp GCN đất lâm nghiệp
- **`mtqg-ntm-xa`** — tiêu chí cảnh quan, môi trường gắn với bảo vệ rừng
- **`an-ninh-trat-tu-xa`** — khi vi phạm lâm nghiệp có dấu hiệu tội phạm có tổ chức
