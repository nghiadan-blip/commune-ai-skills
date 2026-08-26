---
name: dan-toc-ton-giao-xa
description: "Hỗ trợ nghiệp vụ công tác dân tộc, tín ngưỡng, tôn giáo, bình đẳng giới tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: đồng bào dân tộc thiểu số, người Thái, người Thổ, chính sách DTTS, Chương trình MTQG DTTS và miền núi, đất ở đất sản xuất đồng bào DTTS, hỗ trợ sinh kế DTTS, xóa đói giảm nghèo vùng DTTS, tín ngưỡng thờ cúng, lễ hội truyền thống, tôn giáo, đăng ký sinh hoạt tôn giáo, bình đẳng giới, phòng chống bạo lực gia đình, hôn nhân cận huyết. Cũng kích hoạt với: DTTS, người dân tộc, dân tộc thiểu số, chính sách 1719, CTMTQG 1719, đất DTTS, sinh kế DTTS, tín ngưỡng, tôn giáo, đạo Công giáo, đạo Tin lành, Phật giáo địa bàn, bạo lực gia đình, hôn nhân tảo hôn, Nguyễn Huy Anh dân tộc, Phòng VH-XH dân tộc."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Công Tác Dân Tộc — Tín Ngưỡng — Tôn Giáo — Bình Đẳng Giới Xã Nghĩa Lâm

> **Phân công:** PCT Nguyễn Huy Anh | Phòng Văn hóa-Xã hội tham mưu
> **Căn cứ:** Luật Tín ngưỡng, Tôn giáo 2016 | Luật Bình đẳng giới | NĐ 59/2024/NĐ-CP (Chương trình MTQG 1719) | QĐ 1719/QĐ-TTg (CTMTQG DTTS&MN)
> **Đặc điểm Nghĩa Lâm:** Xã miền núi vùng Phủ Quỳ, có đồng bào DTTS (chủ yếu người Thái, người Thổ, người Kinh sống xen kẽ)

---

## A. CÔNG TÁC DÂN TỘC THIỂU SỐ

### A1. Chương trình MTQG 1719 — Phần UBND xã thực hiện

Chương trình MTQG Phát triển KT-XH vùng đồng bào DTTS và miền núi giai đoạn 2021-2030 (QĐ 1719/QĐ-TTg).

**Dự án xã Nghĩa Lâm có thể thụ hưởng:**

| Dự án | Nội dung | PCT phụ trách phần |
|---|---|---|
| DA1: Giải quyết đất ở, đất SX | Hỗ trợ đất ở, đất SX cho DTTS thiếu | Lô Xuân Du (đất) |
| DA2: Định canh định cư | Hỗ trợ hộ di cư, du canh ổn định | Lô Xuân Du |
| DA3: Nhà ở | Hỗ trợ xây/sửa nhà DTTS nghèo | Lô Xuân Du (XD) |
| DA4: Đầu tư hạ tầng | Đường, điện, nước vùng DTTS | Lô Xuân Du (hạ tầng) |
| DA5: Phát triển SX | Hỗ trợ cây giống, vật nuôi, KHKT | Lô Xuân Du (nông nghiệp) |
| DA6: Giảm nghèo bền vững | Đào tạo nghề, sinh kế | Nguyễn Huy Anh (VH-XH) |
| DA8: Truyền thông | Tuyên truyền chính sách DTTS | Nguyễn Huy Anh (VH-XH) |
| DA9: Đầu tư phát triển văn hóa | Bảo tồn văn hóa DTTS | Nguyễn Huy Anh (VH-XH) |
| DA10: Thanh niên DTTS | Đào tạo nghề, việc làm | Nguyễn Huy Anh (VH-XH) |

### A2. Hỗ trợ đất ở, đất sản xuất cho đồng bào DTTS

```
Thủ tục đề nghị hỗ trợ:
① UBND xã lập danh sách hộ DTTS thiếu đất ở/đất SX
② Xác minh thực tế: diện tích đất hiện có, nhu cầu, nguồn đất có thể bố trí
③ Lập hồ sơ đề nghị gửi Sở NN&MT Nghệ An (qua kênh CT UBND xã trình)
④ Phối hợp Sở NN&MT khi đo đạc, giao đất
⑤ Theo dõi việc sử dụng đất sau khi được giao
```


### A3. Hỗ trợ đất ở, đất sản xuất cho đồng bào DTTS (DA1 — Chương trình 1719)

**Đối tượng được hỗ trợ:**
- Hộ DTTS thiếu đất ở: không có đất ở hoặc diện tích dưới mức tối thiểu tỉnh quy định
- Hộ DTTS thiếu đất sản xuất: không có hoặc có ít hơn 50% mức bình quân chung của địa phương
- Ưu tiên: hộ nghèo, hộ cận nghèo DTTS; hộ phụ nữ đơn thân

**Mức hỗ trợ đất ở (tham khảo — kiểm tra NQ tỉnh NA hiện hành):**
- Hỗ trợ tiền mua đất ở: tối đa 40 triệu đồng/hộ (nếu không có quỹ đất giao)
- Hoặc giao đất ở từ quỹ đất công ích, đất thu hồi (ưu tiên hơn)

**Mức hỗ trợ đất sản xuất:**
- Hỗ trợ chuyển đổi nghề: tối đa 10 triệu đồng/hộ (nếu không còn quỹ đất SX)
- Hoặc giao đất SX từ quỹ đất địa phương

**Quy trình UBND xã thực hiện DA1:**
```
① Lập danh sách hộ DTTS thiếu đất ở, thiếu đất SX
   (CC Địa chính phối hợp CC VH-XH rà soát)
② Xác minh thực địa từng hộ: có đất không, diện tích bao nhiêu
③ Phân loại: thiếu đất ở / thiếu đất SX / cả hai
④ Xác định nguồn đất có thể bố trí:
   - Đất công ích 5% của xã
   - Đất thu hồi từ dự án, đất vắng chủ
   - Hoặc không có quỹ đất → hỗ trợ tiền
⑤ Lập hồ sơ đề nghị hỗ trợ gửi Sở NN&MT + Ban Dân tộc tỉnh
⑥ Phối hợp Sở NN&MT đo đạc, giao đất (nếu có quỹ đất)
⑦ Chi hỗ trợ tiền (nếu không có quỹ đất) theo QĐ của CT UBND tỉnh
⑧ Theo dõi sử dụng đất sau giao (hàng năm báo cáo Sở NN&MT)
```

**Lưu ý:** CT UBND xã không tự giao đất cho DTTS mà phải qua Sở NN&MT phê duyệt.
Tiền hỗ trợ từ nguồn CTMTQG 1719 — hạch toán riêng, quyết toán theo hướng dẫn Sở TC.

### A4. Phòng chống tảo hôn và hôn nhân cận huyết

Nhiệm vụ bắt buộc tại vùng DTTS:
- Tuyên truyền pháp luật Hôn nhân gia đình (cấm tảo hôn, kết hôn cận huyết)
- Phát hiện, báo cáo ca tảo hôn → CC Tư pháp-HT từ chối đăng ký, vận động
- Thống kê số ca tảo hôn hàng năm, báo cáo Sở Nội vụ

---

## B. TÍN NGƯỠNG VÀ TÔN GIÁO

### B1. Thẩm quyền UBND xã về tín ngưỡng, tôn giáo

| Nội dung | Thẩm quyền xã | Thẩm quyền tỉnh/TW |
|---|---|---|
| Đăng ký sinh hoạt tôn giáo tập trung (nhóm) | CT UBND xã chấp thuận | |
| Đăng ký người hoạt động tôn giáo | Tiếp nhận, chuyển Sở Nội vụ | Sở Nội vụ quyết định |
| Xây dựng, cải tạo cơ sở tôn giáo | Xác nhận tình trạng | UBND tỉnh phê duyệt |
| Lễ hội tín ngưỡng dân gian (đền, chùa) | CT UBND xã cấp phép (cấp xã) | |
| Giải quyết tranh chấp liên quan tín ngưỡng | Hòa giải cơ sở + báo cáo Sở NV | |

### B2. Nguyên tắc ứng xử với tín ngưỡng, tôn giáo

```
✅ Tôn trọng quyền tự do tín ngưỡng, tôn giáo của công dân
✅ Không can thiệp vào nội dung sinh hoạt tôn giáo hợp pháp
✅ Yêu cầu đăng ký theo đúng quy định (không tự phát)
✅ Phát hiện và báo cáo tổ chức tôn giáo hoạt động trái phép / mê tín dị đoan
✅ Bảo vệ di tích lịch sử tín ngưỡng (đền, miếu, nhà thờ họ)
✅ Không phân biệt đối xử với người theo tôn giáo
```

### B3. Xử lý hoạt động mê tín dị đoan

```
Phát hiện hoạt động mê tín dị đoan (bói toán, chữa bệnh bằng mê tín...)
    ↓
CC VH-XH lập biên bản vi phạm
    ↓
Xử phạt VPHC theo NĐ 144/2021/NĐ-CP (về ANTT) hoặc NĐ liên quan
    ↓
Báo cáo Sở Nội vụ nếu phức tạp
```

---

## C. BÌNH ĐẲNG GIỚI VÀ PHÒNG CHỐNG BẠO LỰC GIA ĐÌNH

### C1. Nhiệm vụ bình đẳng giới tại xã

- Tuyên truyền Luật Bình đẳng giới, phòng chống BL gia đình
- Đảm bảo phụ nữ được tham gia HĐND, cán bộ lãnh đạo quản lý (chỉ tiêu tối thiểu)
- Hỗ trợ phụ nữ tiếp cận tín dụng, đào tạo nghề, tham gia chính trị
- Phối hợp Hội Phụ nữ xã trong công tác bình đẳng giới

### C2. Xử lý bạo lực gia đình

```
Phát hiện / nhận tin báo bạo lực gia đình
    ↓
    ├── Khẩn cấp (đang xảy ra): gọi CA xã ngay
    └── Không khẩn cấp: CC VH-XH gặp gỡ các bên
    ↓
Lập biên bản, ghi nhận sự việc
    ↓
Hòa giải (nếu nhẹ) HOẶC xử phạt VPHC / chuyển CA (nếu nặng)
    ↓
Theo dõi, hỗ trợ nạn nhân tiếp cận địa chỉ tin cậy, nhà tạm lánh
    ↓
Báo cáo Sở Nội vụ theo mẫu thống kê hàng quý
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Phân công:** PCT Nguyễn Huy Anh | Phòng VH-XH tham mưu
> **Theo dõi:** Hướng dẫn thực hiện CTMTQG 1719 giai đoạn 2026-2030; chính sách DTTS mới từ Ủy ban Dân tộc TW và tỉnh Nghệ An
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | QĐ 1719/QĐ-TTg | CTMTQG DTTS&MN giai đoạn 2021-2030 | Đang thực hiện**
- Xã Nghĩa Lâm thuộc vùng miền núi, có đồng bào DTTS → được thụ hưởng chương trình
- Cần: lập danh sách hộ DTTS cần hỗ trợ từng DA; phối hợp PCT Lô Xuân Du (DA hạ tầng/đất/SX) và PCT Nguyễn Huy Anh (DA VH-XH)

*(Paste hướng dẫn CTMTQG 1719 giai đoạn 2026-2030 từ Ban Dân tộc tỉnh Nghệ An vào đây)*

