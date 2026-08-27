---
name: kinh-te-hop-tac-lang-nghe-xa
description: "Hỗ trợ nghiệp vụ quản lý kinh tế hợp tác, làng nghề, ngành nghề nông thôn tại UBND xã Nghĩa Lâm: theo dõi HTX, tổ hợp tác, kinh tế hộ, trang trại, làng nghề, ngành nghề nông thôn. Dùng khi hỏi về: hợp tác xã, HTX nông nghiệp, tổ hợp tác, kinh tế tập thể, kinh tế tư nhân, kinh tế hộ gia đình, trang trại, gia trại, làng nghề, ngành nghề nông thôn, OCOP, sản phẩm OCOP, liên kết sản xuất, chuỗi giá trị nông sản, phát triển kinh tế hộ, đăng ký HTX, thành lập HTX, xác nhận HTX, tổng hợp kinh tế tập thể. Kích hoạt với: KT.HTX, KT.KTNTH, HTX, tổ hợp tác, kinh tế tập thể, trang trại, gia trại, làng nghề, OCOP, liên kết tiêu thụ, chuỗi giá trị, Luật HTX 2023, Nghị định HTX, Sở KH&ĐT hỗ trợ HTX, kinh tế nông thôn Nghĩa Lâm."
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


# Kinh Tế Hợp Tác và Làng Nghề — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Kinh tế xã Nghĩa Lâm
> **Căn cứ:** Luật HTX 2023 | NĐ 113/2023/NĐ-CP (hướng dẫn Luật HTX) | Luật Doanh nghiệp 2020 | NĐ 52/2018/NĐ-CP (phát triển ngành nghề nông thôn)

---

## 1. HỢP TÁC XÃ VÀ TỔ HỢP TÁC

### 1.1 Phân biệt các hình thức kinh tế tập thể

| Hình thức | Số thành viên tối thiểu | Đăng ký tại | Đặc điểm |
|---|---|---|---|
| **Hợp tác xã (HTX)** | 7 thành viên trở lên | Sở KH&ĐT tỉnh (ủy quyền) | Có tư cách pháp nhân, hoạt động độc lập |
| **Tổ hợp tác (THT)** | 2 thành viên trở lên | UBND xã xác nhận hợp đồng | Không có tư cách pháp nhân |
| **Nhóm hộ liên kết** | Không giới hạn | Không cần đăng ký | Liên kết tự nguyện, không chính thức |

### 1.2 Vai trò UBND xã với HTX và THT

**Với HTX:**
- Xác nhận địa điểm trụ sở, điều kiện hoạt động khi đăng ký
- Tuyên truyền, vận động thành lập HTX mới
- Theo dõi hoạt động HTX trên địa bàn
- Phối hợp Sở KH&ĐT hỗ trợ HTX gặp khó khăn

**Với THT:**
- UBND xã **xác nhận Hợp đồng hợp tác** (không "cấp phép")
- Lưu 1 bản hợp đồng THT tại UBND xã
- Theo dõi hoạt động, hỗ trợ khi THT cần xác nhận

### 1.3 Quy trình xác nhận Hợp đồng hợp tác (THT)

```
Các thành viên ký Hợp đồng hợp tác (theo mẫu Điều 111 BLDS 2015)
    ↓
Nộp 1 bản tại UBND xã (thông qua PVHCC)
    ↓
CC Phòng Kinh tế kiểm tra nội dung hợp đồng [trong 3 ngày]
    → Đủ điều kiện: CT UBND xã ký xác nhận
    → Chưa đủ: hướng dẫn bổ sung
    ↓
Lưu hồ sơ + trả bản xác nhận cho THT
```

### 1.4 Danh mục HTX, THT cần theo dõi

CC Phòng Kinh tế duy trì bảng theo dõi:

| Thông tin | Nội dung theo dõi |
|---|---|
| Tên HTX/THT | Loại hình, lĩnh vực hoạt động |
| Số thành viên | Có thay đổi không? |
| Tình hình hoạt động | Đang hoạt động / tạm dừng / giải thể |
| Doanh thu, lợi nhuận (ước tính) | Theo báo cáo HTX |
| Các khó khăn, vướng mắc | Để UBND xã hỗ trợ, kiến nghị cấp trên |

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KT.HTX.03 | Tổng hợp, cập nhật dữ liệu quản lý chuyên ngành | Bảng dữ liệu/Theo dõi | N2 — 50 |
| KT.HTX.05 | Kiểm tra, xác minh, làm việc với HTX/THT liên quan | Biên bản/Báo cáo | N3 — 85 |
| KT.HTX.08 | Tổng hợp báo cáo định kỳ, đột xuất | Báo cáo định kỳ | N3 — 80 |

---

## 2. KINH TẾ HỘ, TRANG TRẠI, GIA TRẠI

### 2.1 Theo dõi phát triển kinh tế hộ

Tại Nghĩa Lâm, kinh tế hộ là hình thức phổ biến nhất, gồm:
- Hộ trồng lúa, ngô, sắn
- Hộ chăn nuôi trâu bò, lợn, gà (quy mô vừa và nhỏ)
- Hộ trồng rừng keo, bạch đàn
- Hộ kinh doanh buôn bán nhỏ

### 2.2 Trang trại và gia trại

**Tiêu chí xác định trang trại** (theo Thông tư 02/2020/TT-BNNPTNT):
- Trang trại trồng trọt: doanh thu ≥ 1 tỷ đồng/năm
- Trang trại chăn nuôi: doanh thu ≥ 1 tỷ đồng/năm
- Trang trại lâm nghiệp: diện tích ≥ 31 ha

**Vai trò UBND xã:**
- Theo dõi phát triển trang trại, gia trại trên địa bàn [KTNN.17]
- Xác nhận điều kiện khi chủ trang trại đề nghị cấp Giấy chứng nhận trang trại
- Phối hợp Sở NN&MT trong hỗ trợ kỹ thuật cho trang trại

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KT.KTNTH.01 | Rà soát cơ sở pháp lý, phạm vi tham mưu | Phiếu rà soát/Báo cáo | N3 — 75 |
| KT.KTNTH.03 | Tổng hợp, cập nhật dữ liệu kinh tế hộ, trang trại | Bảng dữ liệu/Theo dõi | N2 — 50 |
| KT.KTNTH.05 | Kiểm tra, xác minh trang trại, gia trại | Biên bản/Báo cáo kiểm tra | N3 — 85 |

---

## 3. LÀNG NGHỀ VÀ NGÀNH NGHỀ NÔNG THÔN

### 3.1 Làng nghề tại Nghĩa Lâm

Xã Nghĩa Lâm (vùng DTTS miền núi) có thể có các nghề truyền thống:
- Dệt thổ cẩm của người Thái, người Thổ
- Đan lát mây tre
- Chế biến nông sản (sấy khô, muối chua)
- Nghề mộc, rèn thủ công

**Công nhận làng nghề** (theo NĐ 52/2018):
- Có ≥ 30% hộ tham gia nghề truyền thống
- Doanh thu từ nghề chiếm ≥ 30% tổng thu nhập hộ
- → UBND xã lập hồ sơ trình Sở NN&MT xét công nhận

### 3.2 Phát triển sản phẩm OCOP từ làng nghề

**Tiêu chí OCOP:** Sản phẩm đặc trưng gắn với địa phương, có bao bì nhãn mác, chất lượng đảm bảo, có thể thương mại hóa.

**Quy trình hỗ trợ:**
```
CC Phòng Kinh tế tư vấn cho hộ/HTX có sản phẩm tiềm năng
    ↓
Hướng dẫn lập hồ sơ đăng ký sản phẩm OCOP
    ↓
UBND xã xác nhận → gửi Sở NN&MT (Văn phòng điều phối NTM tỉnh)
    ↓
Hội đồng đánh giá phân hạng sản phẩm OCOP (3 sao trở lên)
    ↓
Hỗ trợ quảng bá, kết nối tiêu thụ
```

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| KT.KTNTH.02 | Xây dựng kế hoạch triển khai nhiệm vụ | Kế hoạch triển khai | N3 — 80 |
| KT.KTNTH.06 | Tham mưu phương án xử lý nội dung phát sinh | Tờ trình/Báo cáo tham mưu | N4 — 110 |
| KT.KTNTH.09 | Chuẩn bị hồ sơ phục vụ họp, kiểm tra, thẩm định | Bộ hồ sơ phục vụ | N3 — 85 |

---

## 4. HỖ TRỢ KINH TẾ TẬP THỂ

### 4.1 Các nguồn hỗ trợ HTX có thể tiếp cận

| Nguồn | Nội dung hỗ trợ | Cơ quan xét duyệt |
|---|---|---|
| **Ngân sách tỉnh** | Đào tạo nhân lực HTX, hỗ trợ xúc tiến thương mại | Sở KH&ĐT |
| **CTMTQG giảm nghèo** | HTX có thành viên hộ nghèo, DTTS | Sở NN&MT |
| **CTMTQG 1719** | HTX do người DTTS thành lập hoặc có đông thành viên DTTS | Sở NN&MT + Ban DT |
| **NHCSXH** | Vay vốn ưu đãi cho HTX, THT | Chi nhánh NHCSXH tỉnh |
| **Quỹ Hỗ trợ HTX** | Hỗ trợ vốn, kỹ thuật | Liên minh HTX tỉnh Nghệ An |

### 4.2 Kết nối HTX với thị trường

CC Phòng Kinh tế hỗ trợ:
- Giới thiệu HTX tham gia hội chợ, triển lãm nông sản tỉnh
- Kết nối với siêu thị, chuỗi cung ứng tại Nghệ An
- Hỗ trợ đăng ký nhãn hiệu, chỉ dẫn địa lý (qua Sở KH&CN)

---

## 5. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Tình hình HTX, THT | Hàng năm | Sở KH&ĐT + Liên minh HTX | Số lượng, hoạt động, khó khăn |
| Tình hình trang trại | Hàng năm | Sở NN&MT | Số lượng, sản lượng |
| Sản phẩm OCOP | Theo yêu cầu | Sở NN&MT | Danh sách, tiến độ |
| Phần KTTT trong BC KTXH | Tháng/quý/năm | UBND tỉnh | Tổng hợp |

---

## 6. CÂU LỆNH MẪU

- "Nhóm hộ muốn thành lập tổ hợp tác trồng rau — thủ tục gì?"
- "HTX nông nghiệp trên địa bàn đang gặp khó khăn vốn — hỗ trợ thế nào?"
- "Sản phẩm chổi đót của bà con tại thôn A có thể đăng ký OCOP không?"
- "Nghề dệt thổ cẩm của người Thái xóm B — thủ tục công nhận làng nghề?"
- "Tổng hợp danh sách HTX, tổ hợp tác đang hoạt động trên địa bàn"
- "Lập hồ sơ đề nghị hỗ trợ HTX từ nguồn CTMTQG DTTS 1719"
- "Báo cáo tình hình kinh tế tập thể năm 2026 gửi Sở KH&ĐT"

---

## 7. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`quan-ly-nong-nghiep-xa`** — HTX nông nghiệp gắn với sản xuất trồng trọt, chăn nuôi
- **`quan-ly-cong-thuong-xa`** — HTX, làng nghề trong lĩnh vực TTCN, thương mại
- **`mtqg-dtts-xa`** — hỗ trợ HTX do người DTTS thành lập (Dự án 3 CT 1719)
- **`mtqg-giam-ngheo-xa`** — HTX có đông thành viên hộ nghèo
- **`mtqg-ntm-xa`** — tiêu chí 13 về tổ chức sản xuất trong NTM
- **`dang-ky-kinh-doanh-kinh-te-xa`** — đăng ký hộ kinh doanh, hướng dẫn thành lập HTX
