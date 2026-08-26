---
name: lua-chon-nha-thau-hop-dong-xa
description: "Hỗ trợ nghiệp vụ lựa chọn nhà thầu, quản lý hợp đồng và giải phóng mặt bằng cho các dự án đầu tư xây dựng tại xã Nghĩa Lâm (Ban Quản lý dự án). Dùng khi hỏi về: kế hoạch lựa chọn nhà thầu, danh mục gói thầu, hồ sơ mời thầu, hồ sơ yêu cầu, chào hàng cạnh tranh, chỉ định thầu, mở thầu, đánh giá hồ sơ dự thầu, phê duyệt kết quả lựa chọn nhà thầu, thông báo kết quả đấu thầu, ký kết hợp đồng, thương thảo hợp đồng, theo dõi thực hiện hợp đồng, điều chỉnh hợp đồng, vi phạm hợp đồng, thanh lý hợp đồng, giải phóng mặt bằng GPMB, bàn giao mặt bằng, công khai dự án, giám sát đầu tư cộng đồng, Ban giám sát cộng đồng. Kích hoạt với: BQLDA.LCNT, BQLDA.GPMB, đấu thầu, nhà thầu, gói thầu, hợp đồng xây lắp, hợp đồng tư vấn, GPMB, mặt bằng, bồi thường, hỗ trợ tái định cư, Luật Đấu thầu 2023, NĐ 24/2024, Hệ thống đấu thầu quốc gia, mạng đấu thầu."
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


# Lựa Chọn Nhà Thầu, Hợp Đồng và GPMB — Xã Nghĩa Lâm

> **Phụ trách:** Ban Quản lý dự án đầu tư xây dựng xã Nghĩa Lâm (BQLDA)
> **Căn cứ:** Luật Đấu thầu 2023 | NĐ 24/2024/NĐ-CP | TT 06/2024/TT-BKHĐT | Luật Xây dựng 135/2025 | NĐ 127/2025/NĐ-CP | Luật Đất đai 2024

---

## 1. TỔNG QUAN QUY TRÌNH LỰA CHỌN NHÀ THẦU

### 1.1 Các hình thức lựa chọn nhà thầu phổ biến tại cấp xã

| Hình thức | Áp dụng khi | Gói thầu điển hình |
|---|---|---|
| **Chỉ định thầu** | Gói thầu ≤ 500 triệu (XL), ≤ 100 triệu (TV) | Sửa chữa nhỏ, mua sắm thiết yếu |
| **Chào hàng cạnh tranh** | 500 triệu → 5 tỷ (XL) | Đường GTNT, kênh mương nhỏ |
| **Đấu thầu rộng rãi** | > 5 tỷ hoặc theo quy định | Trường học, NVH xã, công trình lớn |
| **Mua sắm trực tiếp** | Tương tự gói đã có hợp đồng | Mua bổ sung vật tư, thiết bị |

### 1.2 Sơ đồ quy trình tổng thể

```
Phê duyệt Kế hoạch LCNT [BQLDA.LCNT.03]
    ↓
Chuẩn bị và phát hành Hồ sơ LCNT [BQLDA.LCNT.07]
    ↓
Tiếp nhận, mở thầu [BQLDA.LCNT.12-13]
    ↓
Đánh giá HS dự thầu [BQLDA.LCNT.14-16]
    ↓
Thẩm định, phê duyệt kết quả LCNT [BQLDA.LCNT.17-20]
    ↓
Thông báo kết quả + Thương thảo, ký HĐ [BQLDA.LCNT.21-24]
    ↓
Theo dõi thực hiện hợp đồng [BQLDA.LCNT.26-29]
    ↓
Thanh lý hợp đồng [BQLDA.LCNT.32]
```

---

## 2. LẬP KẾ HOẠCH LỰA CHỌN NHÀ THẦU

### 2.1 Nội dung kế hoạch LCNT [BQLDA.LCNT.03]

Kế hoạch LCNT phải gồm đầy đủ cho từng gói thầu:
- Tên gói thầu
- Giá gói thầu (tổng dự toán hoặc dự toán gói)
- Nguồn vốn
- Hình thức và phương thức LCNT
- Thời gian bắt đầu tổ chức LCNT
- Loại hợp đồng (trọn gói / theo đơn giá / hỗn hợp)
- Thời gian thực hiện hợp đồng

### 2.2 Điều kiện tổ chức LCNT [BQLDA.LCNT.01]

Trước khi phát hành hồ sơ, BQLDA kiểm tra đủ điều kiện:
- [ ] Quyết định phê duyệt dự án / BCKTKT đã có
- [ ] Kế hoạch LCNT đã được CT UBND xã phê duyệt
- [ ] Nguồn vốn đã được bố trí (kế hoạch ĐTC, ngân sách)
- [ ] Thiết kế BVTC + dự toán đã được phê duyệt (với gói XL)
- [ ] Mặt bằng sạch hoặc có kế hoạch GPMB cụ thể
- [ ] Đã đăng tải thông tin LCNT lên Hệ thống đấu thầu quốc gia

---

## 3. TỔ CHỨC LỰA CHỌN NHÀ THẦU

### 3.1 Chỉ định thầu — quy trình rút gọn

```
BQLDA lập Hồ sơ yêu cầu + gửi cho 01 nhà thầu
    ↓ Nhà thầu nộp HS đề xuất
BQLDA đánh giá [trong 10 ngày]
    ↓ Đạt
Thương thảo, hoàn thiện hợp đồng
    ↓
CT UBND xã ký hợp đồng
```

### 3.2 Chào hàng cạnh tranh — quy trình cơ bản

```
Đăng tải thông báo mời chào hàng [BQLDA.LCNT.10]
    ↓ Tối thiểu 5 ngày làm việc
Phát hành HS yêu cầu báo giá
    ↓
Tiếp nhận ≥ 3 báo giá hợp lệ
    ↓
Tổ chức mở thầu [BQLDA.LCNT.13]
    ↓
Đánh giá, lựa chọn báo giá thấp nhất đáp ứng yêu cầu
    ↓
Phê duyệt kết quả [BQLDA.LCNT.20]
    ↓
Ký hợp đồng
```

### 3.3 Rà soát hồ sơ LCNT trước khi phát hành [BQLDA.LCNT.08-09]

Checklist rà soát hồ sơ mời thầu/yêu cầu:
- [ ] Tiêu chuẩn đánh giá rõ ràng, khả thi, không phân biệt đối xử
- [ ] Giá gói thầu hợp lý, đúng dự toán được duyệt
- [ ] Yêu cầu kỹ thuật phù hợp với thiết kế
- [ ] Điều kiện hợp đồng đúng quy định
- [ ] Không có điều khoản hạn chế cạnh tranh

---

## 4. QUẢN LÝ HỢP ĐỒNG

### 4.1 Theo dõi thực hiện hợp đồng

| Loại HĐ | Nội dung theo dõi | Mã |
|---|---|---|
| **HĐ tư vấn** | Tiến độ nộp sản phẩm theo từng bước | BQLDA.LCNT.27 |
| **HĐ xây lắp** | Tiến độ thi công theo kế hoạch; chất lượng; an toàn | BQLDA.LCNT.28 |
| **HĐ mua sắm thiết bị** | Tiến độ giao hàng; kiểm tra chất lượng khi nhận | BQLDA.LCNT.29 |

### 4.2 Xử lý chậm tiến độ và vi phạm hợp đồng [BQLDA.LCNT.31]

```
Phát hiện nhà thầu chậm tiến độ hoặc vi phạm
    ↓
BQLDA lập Biên bản xác nhận vi phạm
    ↓
Gửi Văn bản yêu cầu nhà thầu giải trình, cam kết khắc phục
    ↓ Nhà thầu cam kết và khắc phục
Theo dõi chặt, lập biên bản tiến độ hàng tuần
    ↓ Nhà thầu không khắc phục
Phạt vi phạm hợp đồng (0,05% giá trị HĐ/ngày chậm)
Cắt hợp đồng nếu vi phạm nghiêm trọng
→ Báo cáo CT UBND xã → quyết định phương án xử lý
```

### 4.3 Điều chỉnh hợp đồng [BQLDA.LCNT.30]

Hợp đồng được điều chỉnh khi:
- Khối lượng phát sinh do thiết kế thay đổi (phải có QĐ điều chỉnh dự toán trước)
- Gia hạn thời gian do nguyên nhân khách quan (thiên tai, dịch bệnh...)
- Điều chỉnh giá theo quy định hợp đồng

> ⚠️ Mọi điều chỉnh hợp đồng phải lập **Phụ lục hợp đồng** và được CT UBND xã phê duyệt. Không được thực hiện điều chỉnh bằng miệng hoặc văn bản trao đổi thông thường.

### 4.4 Thanh lý hợp đồng [BQLDA.LCNT.32]

Điều kiện thanh lý hợp đồng:
- [ ] Nghiệm thu hoàn thành toàn bộ khối lượng
- [ ] Quyết toán hợp đồng được chủ đầu tư phê duyệt
- [ ] Nhà thầu đã nộp đủ hồ sơ hoàn công
- [ ] Hết thời gian bảo hành (hoặc nhà thầu đã sửa chữa xong lỗi bảo hành)
- [ ] Không còn tranh chấp, khiếu kiện

---

## 5. GIẢI PHÓNG MẶT BẰNG (GPMB)

### 5.1 Nguyên tắc GPMB tại cấp xã

BQLDA xã phụ trách GPMB cho dự án do xã làm chủ đầu tư. Dự án lớn hơn (thu hồi đất ở, tái định cư) do Hội đồng BTGP tỉnh thực hiện, UBND xã phối hợp.

### 5.2 Quy trình GPMB

```
Rà soát nhu cầu sử dụng đất [BQLDA.GPMB.01]
    ↓
Kiểm tra hiện trạng khu vực dự án [BQLDA.GPMB.02]
    ↓
Xác định ranh giới, mốc giới [BQLDA.GPMB.03]
    ↓
Kiểm kê tài sản, cây cối, hoa màu bị ảnh hưởng [BQLDA.GPMB.06]
    ↓
Làm việc với hộ dân, tổ chức bị ảnh hưởng [BQLDA.GPMB.07]
    ↓
Lập phương án bồi thường, hỗ trợ [→ Sở NN&MT phê duyệt]
    ↓
Chi trả bồi thường, hỗ trợ cho hộ dân
    ↓
Tổ chức bàn giao mặt bằng cho nhà thầu thi công [BQLDA.GPMB.11]
    ↓
Theo dõi bảo vệ mặt bằng trong suốt quá trình thi công [BQLDA.GPMB.12]
```

### 5.3 Xử lý vướng mắc GPMB [BQLDA.GPMB.08-09]

| Vướng mắc | Hướng xử lý |
|---|---|
| Hộ không đồng ý với phương án bồi thường | Họp đối thoại; giải thích căn cứ tính giá; nếu vẫn không đồng ý → báo cáo Sở NN&MT |
| Hộ nhận tiền nhưng không bàn giao mặt bằng | Lập biên bản; văn bản yêu cầu; nếu cố tình cản trở → Sở NN&MT ra quyết định cưỡng chế |
| Phát sinh thêm đối tượng bị ảnh hưởng | Lập bổ sung hồ sơ kiểm kê; đề nghị phê duyệt bổ sung |
| Tranh chấp ranh giới giữa các hộ | UBND xã hòa giải; nếu không thành → hướng dẫn khởi kiện |

---

## 6. CÔNG KHAI DỰ ÁN VÀ GIÁM SÁT CỘNG ĐỒNG

### 6.1 Nội dung phải công khai [BQLDA.GPMB.14]

Theo Luật ĐTC và NĐ 29/2021, dự án phải công khai:
- Tên dự án, mục tiêu, quy mô, địa điểm
- Tổng mức đầu tư, nguồn vốn
- Thời gian thực hiện, đơn vị thi công
- Kết quả đấu thầu, giá trị hợp đồng
- Tiến độ thi công, nghiệm thu, bàn giao

**Hình thức công khai:** Niêm yết tại trụ sở UBND xã + bảng thông tin tại công trường + Cổng TTĐT xã.

### 6.2 Ban Giám sát đầu tư cộng đồng (BGSĐTCĐ)

UBND xã phối hợp với MTTQ xã thành lập BGSĐTCĐ theo NĐ 29/2021:
- Giám sát việc tuân thủ quyết định đầu tư
- Giám sát chất lượng thi công, vật liệu
- Giám sát việc thực hiện GPMB, bồi thường
- Phản ánh kiến nghị của người dân về dự án

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| BQLDA.GPMB.21 | Phối hợp với BGSĐTCĐ | Biên bản/Báo cáo | N3 — 80 |
| BQLDA.GPMB.22 | Tiếp nhận ý kiến giám sát cộng đồng | Phiếu tiếp nhận | N3 — 75 |
| BQLDA.GPMB.23 | Tham mưu xử lý kiến nghị của BGSĐTCĐ | Văn bản xử lý | N3 — 80 |

---

## 7. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Tình hình đấu thầu | 6 tháng/năm | Sở KH&ĐT | Số gói thầu, hình thức, kết quả |
| Tình hình GPMB | Theo dự án | UBND tỉnh/Sở NN&MT | Tiến độ, vướng mắc |
| Giám sát cộng đồng | Theo dự án | Sở KH&ĐT | Kết quả kiến nghị, xử lý |

---

## 8. CÂU LỆNH MẪU

- "Lập kế hoạch lựa chọn nhà thầu cho gói thi công đường bê tông xóm A 800 triệu đồng"
- "Chỉ định thầu sửa chữa nhà văn hóa 200 triệu — quy trình?"
- "Nhà thầu thi công chậm 30 ngày so với hợp đồng — xử lý thế nào?"
- "Hộ dân không chịu bàn giao mặt bằng dự án kênh mương — hướng xử lý?"
- "Nội dung công khai dự án tại công trường gồm những gì?"
- "Ban giám sát cộng đồng phản ánh chất lượng bê tông kém — BQLDA xử lý thế nào?"
- "Điều chỉnh hợp đồng khi phát sinh thêm khối lượng — thủ tục gì?"

---

## 9. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`quan-ly-du-an-xay-dung-xa`** — quản lý thi công sau khi ký hợp đồng
- **`tham-dinh-du-an-xay-dung-xa`** — thẩm định BCKTKT/dự toán trước khi đấu thầu
- **`dau-tu-cong-xa`** — kế hoạch ĐTC, phân bổ vốn trước khi lập KH LCNT
- **`dat-dai-xa`** — GPMB, bồi thường hỗ trợ tái định cư
- **`tai-chinh-ngan-sach-xa`** — kiểm soát chi, thanh toán hợp đồng qua Kho bạc
