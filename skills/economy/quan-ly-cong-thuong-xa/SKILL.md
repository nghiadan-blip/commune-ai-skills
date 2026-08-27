---
name: quan-ly-cong-thuong-xa
description: "Hỗ trợ nghiệp vụ quản lý công thương, thương mại-dịch vụ, công nghiệp tại UBND xã Nghĩa Lâm: quản lý chợ, hộ kinh doanh, điện lực, ATTP công thương, cơ sở sản xuất công nghiệp-TTCN, khuyến công, làng nghề. Dùng khi hỏi về: quản lý chợ, sắp xếp điểm kinh doanh chợ, kiểm tra ATTP tại chợ, hộ kinh doanh buôn bán, cơ sở thương mại-dịch vụ, cung ứng hàng hóa thiết yếu, kiểm tra nguồn gốc xuất xứ hàng hóa, điện lực an toàn, xử lý sự cố điện, cơ sở sản xuất công nghiệp, tiểu thủ công nghiệp, cụm công nghiệp, khuyến công, làng nghề ngành nghề nông thôn, kinh doanh xăng dầu khí hóa lỏng. Kích hoạt với: KTCT, KTCN, công thương, thương mại, chợ, điện, hộ kinh doanh, cơ sở sản xuất, làng nghề, TTCN, khuyến công, OCOP công nghiệp, xăng dầu, hàng hóa thiết yếu, ATTP công thương, vi phạm thương mại."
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


# Quản Lý Công Thương — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Kinh tế xã Nghĩa Lâm (CC phụ trách công thương)
> **Căn cứ:** Luật Thương mại 2005 | Luật Điện lực 2004 (sửa đổi) | Luật An toàn thực phẩm 2010 | Luật Doanh nghiệp 2020 | NĐ 141/2026

---

## 1. QUẢN LÝ CHỢ

### 1.1 Thực trạng chợ tại Nghĩa Lâm

Xã Nghĩa Lâm (ghép 4 xã cũ) có thể có một hoặc vài chợ nông thôn trên địa bàn. CC Phòng Kinh tế cần duy trì danh sách:
- Tên chợ, vị trí, quy mô (loại 3 / họp phiên)
- Đơn vị quản lý (Ban quản lý chợ / tổ chức được giao)
- Số hộ kinh doanh cố định và vãng lai

### 1.2 Nhiệm vụ quản lý chợ của UBND xã

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCT.03 | Theo dõi, quản lý hoạt động chợ | Báo cáo/Bảng theo dõi | N3 — 70 |
| KTCT.04 | Tham mưu rà soát, sắp xếp điểm kinh doanh tại chợ | Bảng rà soát/Báo cáo | N3 — 75 |
| KTCT.05 | Phối hợp kiểm tra VS, ATTP, PCCC tại chợ | Biên bản kiểm tra | N3 — 75 |
| KTCT.06 | Xử lý phản ánh liên quan hoạt động chợ | Công văn/Báo cáo xử lý | N3 — 70 |

### 1.3 Kiểm tra định kỳ tại chợ

**Tối thiểu 2 lần/năm** (trước Tết Nguyên Đán và tháng hành động ATTP tháng 4–5):

Nội dung kiểm tra:
- Vệ sinh an toàn thực phẩm: nguồn gốc thực phẩm, điều kiện bảo quản, kinh doanh thực phẩm tươi sống
- PCCC: lối thoát hiểm, bình chữa cháy, không để chất dễ cháy
- Niêm yết giá: các mặt hàng thiết yếu phải niêm yết giá rõ ràng
- Hàng hóa không rõ nguồn gốc, hàng giả, hàng nhái

---

## 2. QUẢN LÝ HỘ KINH DOANH VÀ THƯƠNG MẠI-DỊCH VỤ

### 2.1 Phối hợp quản lý hộ kinh doanh

**Lưu ý phân quyền (NĐ 141/2026):** Đăng ký kinh doanh hộ cá thể thuộc thẩm quyền **Phòng Tài chính-Kế hoạch tỉnh** (không còn cấp huyện). UBND xã có vai trò:
- Xác nhận địa điểm kinh doanh trên địa bàn
- Phối hợp rà soát danh sách hộ kinh doanh [KTCT.08]
- Cung cấp thông tin địa chỉ cho cơ quan thuế, đăng ký

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCT.07 | Theo dõi hộ kinh doanh, cơ sở thương mại-dịch vụ | Bảng theo dõi/Báo cáo | N2 — 45 |
| KTCT.08 | Phối hợp rà soát đăng ký kinh doanh hộ cá thể | Phiếu rà soát/Công văn | N2 — 45 |
| KTCT.09 | Phối hợp kiểm tra hàng hóa, niêm yết giá, nguồn gốc | Biên bản phối hợp kiểm tra | N3 — 75 |

### 2.2 Bình ổn thị trường dịp lễ Tết

Trước Tết Nguyên Đán và các dịp lễ lớn:
- Rà soát tình hình cung ứng hàng hóa thiết yếu (gạo, thực phẩm, xăng dầu)
- Đề xuất phương án bình ổn nếu có nguy cơ thiếu hàng, tăng giá bất thường [KTCT.11]
- Phối hợp Sở Công thương tỉnh trong kiểm soát thị trường

---

## 3. QUẢN LÝ ĐIỆN LỰC VÀ AN TOÀN ĐIỆN

### 3.1 Nhiệm vụ của UBND xã

UBND xã không quản lý trực tiếp lưới điện (thuộc Điện lực Nghĩa Đàn/EVN). Vai trò phối hợp:

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCT.15 | Theo dõi, quản lý hoạt động điện lực, an toàn điện | Báo cáo/Bảng theo dõi | N2 — 50 |
| KTCT.16 | Tham mưu phối hợp xử lý sự cố, kiến nghị về điện | Công văn/Biên bản phối hợp | N2 — 45 |
| KTCT.17 | Phối hợp kiểm tra an toàn điện trong SX, KD, SH | Biên bản phối hợp kiểm tra | N3 — 75 |

### 3.2 Xử lý sự cố điện

```
Người dân phản ánh sự cố điện (đứt dây, chập điện, mất điện)
    ↓
CC Phòng Kinh tế tiếp nhận, phân loại
    ↓
Liên hệ ngay Điện lực Nghĩa Đàn (hotline) để xử lý
    ↓ Nếu nguy hiểm tính mạng (dây điện đứt, người bị điện giật)
Gọi 114/115 + cắt điện khu vực ngay
    ↓
Theo dõi kết quả xử lý, thông báo lại cho người phản ánh
```

---

## 4. QUẢN LÝ CƠ SỞ SẢN XUẤT CÔNG NGHIỆP - TTCN

### 4.1 Danh sách cơ sở sản xuất trên địa bàn

CC Phòng Kinh tế duy trì danh mục cập nhật:
- Tên cơ sở, địa điểm, ngành nghề, quy mô
- Tình trạng ĐKKD, giấy phép môi trường
- Đánh giá mức độ nguy cơ (ô nhiễm, PCCC, ATVSLĐ)

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCN.01 | Theo dõi, tổng hợp tình hình CN, TTCN | Báo cáo/Bảng tổng hợp | N2 — 45 |
| KTCN.02 | Rà soát danh mục cơ sở sản xuất CN, TTCN | Danh mục cơ sở | N2 — 45 |
| KTCN.07 | Theo dõi, tổng hợp tình hình doanh nghiệp, hộ SX | Bảng theo dõi/Báo cáo | N2 — 45 |
| KTCN.18 | Theo dõi cơ sở có nguy cơ ô nhiễm, mất an toàn | Danh sách/Bảng phân loại | N3 — 70 |

### 4.2 Kiểm tra liên ngành cơ sở sản xuất

Đoàn kiểm tra do CT/PCT UBND xã chủ trì, phối hợp:
- CC Phòng Kinh tế (chủ trì chuyên môn)
- Công an xã (PCCC, ANTT)
- CC VH-XH (ATVSLĐ)
- Đại diện TYT xã (môi trường, ATTP nếu liên quan)

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCN.15 | Phối hợp kiểm tra an toàn SX tại cơ sở CN | Biên bản phối hợp kiểm tra | N3 — 80 |
| KTCN.16 | Phối hợp kiểm tra môi trường tại cơ sở SX CN | Biên bản/Báo cáo phối hợp | N3 — 80 |
| KTCN.17 | Phối hợp kiểm tra PCCC tại cơ sở SX CN | Biên bản phối hợp kiểm tra | N3 — 80 |

---

## 5. KHUYẾN CÔNG VÀ LÀNG NGHỀ

### 5.1 Chính sách khuyến công

Cơ sở TTCN trên địa bàn có thể đề nghị hỗ trợ từ Chương trình Khuyến công quốc gia và tỉnh Nghệ An:
- Hỗ trợ đào tạo nghề, truyền nghề
- Hỗ trợ máy móc, thiết bị sản xuất (một phần)
- Hỗ trợ xây dựng nhãn hiệu, OCOP

**Quy trình đề xuất:**
```
Cơ sở TTCN liên hệ CC Phòng Kinh tế
    ↓
CC Phòng Kinh tế hướng dẫn hồ sơ đề xuất [KTCN.10]
    ↓
UBND xã xác nhận → gửi Sở Công thương tỉnh
    ↓
Sở xem xét, phê duyệt chương trình hỗ trợ
```

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCN.10 | Tham mưu triển khai chính sách khuyến công | Hồ sơ đề xuất khuyến công | N3 — 80 |
| KTCN.12 | Tham mưu phát triển làng nghề, ngành nghề nông thôn | Báo cáo/Hồ sơ đề xuất | N3 — 85 |
| KTCN.14 | Tham mưu phát triển sản phẩm OCOP nhóm CN, TTCN | Hồ sơ/Báo cáo đề xuất | N3 — 80 |

---

## 6. KINH DOANH XĂNG DẦU, KHÍ HÓA LỎNG

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCT.22 | Theo dõi kinh doanh xăng dầu, khí hóa lỏng | Bảng theo dõi/Báo cáo | N3 — 75 |
| KTCT.23 | Phối hợp kiểm tra cơ sở kinh doanh xăng dầu | Biên bản phối hợp kiểm tra | N3 — 85 |

> ⚠️ Cơ sở kinh doanh xăng dầu, khí hóa lỏng phải có GPKD do Sở Công thương cấp + Giấy chứng nhận đủ điều kiện PCCC. UBND xã phối hợp kiểm tra, không cấp phép trực tiếp.

---

## 7. XỬ LÝ VI PHẠM THƯƠNG MẠI

| Vi phạm | Xử lý | Thẩm quyền |
|---|---|---|
| Hàng không niêm yết giá | Nhắc nhở → xử phạt VPHC | CT UBND xã (≤ 5 triệu) |
| Hàng giả, hàng không rõ nguồn gốc | Lập biên bản, tịch thu → chuyển Sở Công thương | Sở Công thương |
| Vi phạm ATTP tại chợ | Xử phạt trong thẩm quyền, yêu cầu tiêu hủy | CT UBND xã (≤ 5 triệu) |
| Vi phạm an toàn điện | Lập biên bản, yêu cầu khắc phục → Điện lực Nghĩa Đàn | Điện lực + Sở Công thương |

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KTCT.24 | Tham mưu xử lý vi phạm công thương theo thẩm quyền | Hồ sơ xử lý/Báo cáo | N4 — 120 |
| KTCN.21 | Phối hợp xử lý vi phạm hoạt động SX CN | Hồ sơ/Báo cáo đề xuất | N4 — 120 |

---

## 8. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Tình hình thương mại, thị trường | Hàng tháng | Sở Công thương | Giá cả, cung ứng, vi phạm |
| Tình hình CN, TTCN | Hàng quý | Sở Công thương | Sản lượng, lao động, vấn đề phát sinh |
| Phần công thương trong BC KTXH | Tháng/quý/năm | UBND tỉnh | Tổng hợp chung |

---

## 9. CÂU LỆNH MẪU

- "Chợ xã cần sắp xếp lại điểm kinh doanh — làm thế nào?"
- "Người dân phản ánh mua phải hàng không rõ nguồn gốc tại chợ — xử lý?"
- "Cơ sở xay xát gây tiếng ồn, bụi — phối hợp kiểm tra như thế nào?"
- "Hộ TTCN muốn đăng ký hỗ trợ khuyến công — hướng dẫn gì?"
- "Đứt dây điện giữa đường tại thôn A — xử lý ngay thế nào?"
- "Soạn kế hoạch kiểm tra thị trường trước Tết Nguyên Đán 2027"
- "Cơ sở kinh doanh xăng dầu tại xóm B — cần kiểm tra những gì?"

---

## 10. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`dang-ky-kinh-doanh-kinh-te-xa`** — đăng ký hộ kinh doanh, xác nhận địa điểm
- **`quan-ly-moi-truong-xa`** — cơ sở SX gây ô nhiễm môi trường
- **`quan-ly-y-te-xa`** — ATTP tại chợ, cơ sở dịch vụ ăn uống
- **`an-ninh-trat-tu-xa`** — hàng giả, buôn lậu có tổ chức
- **`bao-cao-kt-xh-xa`** — tổng hợp số liệu công thương vào BC KTXH
- **`kinh-te-hop-tac-lang-nghe-xa`** — HTX, tổ hợp tác trong lĩnh vực TTCN
