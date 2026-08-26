---
name: cap-phep-xay-dung-xa
description: "Hỗ trợ toàn bộ nghiệp vụ cấp giấy phép xây dựng, miễn phép, gia hạn, điều chỉnh, thu hồi giấy phép xây dựng và xử lý vi phạm trật tự xây dựng tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: cấp giấy phép xây dựng, GPXD, nhà ở riêng lẻ nông thôn, nhà ở nông thôn xây mới, sửa chữa lớn, cải tạo, miễn giấy phép xây dựng, hồ sơ xin phép xây dựng, thẩm định hồ sơ GPXD, trật tự xây dựng, xây không phép, xây sai phép, đình chỉ thi công, tháo dỡ công trình vi phạm, gia hạn GPXD, điều chỉnh GPXD, thu hồi GPXD, công trình tạm, cấp III cấp IV, công trình dự án đầu tư, GPXD công trình dự án, hồ sơ GPXD dự án, thông báo khởi công, thông báo khởi công không cần phép, điều kiện khởi công. Cũng kích hoạt với: giấy phép XD, phép xây, xây dựng nông thôn, nhà ở nông thôn, công trình dự án, GPXD dự án, điều kiện khởi công, thông báo khởi công, NĐ 140/2025, NĐ 144/2025, Luật XD 135/2025, Luật QHĐT&NT, xử phạt XD, vi phạm xây dựng, CC Địa chính-XD, Sở Xây dựng, kiểm tra trật tự XD, công trình không phép."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.1.0
  updated: 2026-06-13
---


## v0.8 Migration Guard

- Purpose: operate only within cấp phép xây dựng và trật tự xây dựng workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Cấp Giấy Phép Xây Dựng — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> Căn cứ: **Luật Xây dựng 135/2025/QH15** | **NĐ 140/2025/NĐ-CP** (phân định thẩm quyền XD) | **NĐ 144/2025/NĐ-CP** (phân quyền, phân cấp XD) | Luật Quy hoạch Đô thị và Nông thôn | NĐ 102/2024/NĐ-CP (xử phạt VPHC XD)

---

## 1. PHÂN ĐỊNH THẨM QUYỀN CẤP GPXD CẤP XÃ

### 1.1 CT UBND xã ĐƯỢC cấp GPXD (NĐ 140/2025 + NĐ 144/2025)

| Loại công trình | Điều kiện | Căn cứ |
|---|---|---|
| **Nhà ở riêng lẻ nông thôn** — xây mới, sửa chữa lớn, cải tạo thay đổi kiến trúc | Trong khu vực **có quy hoạch chi tiết** được duyệt | Luật XD 135/2025 |
| **Công trình cấp III, IV** trên địa bàn xã | Không thuộc danh mục tỉnh giữ lại | NĐ 140/2025 |
| **Công trình tạm** phục vụ thi công | Trong phạm vi dự án đã được phê duyệt | NĐ 144/2025 |
| **Gia hạn, điều chỉnh, thu hồi** GPXD do xã cấp | — | — |

### 1.2 THUỘC TỈNH — CT UBND xã KHÔNG cấp

- Công trình cấp I, cấp II
- Khu đô thị, khu nhà ở tập trung diện tích lớn
- Công trình đặc biệt: điện, viễn thông, hạ tầng kỹ thuật liên vùng
- Công trình có vốn đầu tư nước ngoài
- Công trình nằm trong khu vực quy hoạch do tỉnh quản lý

> ⚠️ **Lưu ý quan trọng tại Nghĩa Lâm:** Xã mới thành lập 01/7/2025, chưa có quy hoạch chi tiết riêng — đang dùng quy hoạch sử dụng đất huyện Nghĩa Đàn cũ. Kiểm tra kỹ vị trí thửa đất trước khi xác định có phải cấp phép hay miễn phép.

---

## 1bis. GPXD CÔNG TRÌNH DỰ ÁN ĐẦU TƯ XÂY DỰNG

> Áp dụng khi chủ đầu tư là tổ chức, doanh nghiệp, UBND xã (dự án đầu tư công) — khác với nhà ở riêng lẻ của hộ dân.

### 1bis.1 Phân biệt 2 trường hợp công trình dự án

| | Có GPXD | Không cần GPXD (chỉ thông báo khởi công) |
|---|---|---|
| **Điều kiện** | Công trình cấp III, IV trong khu vực có quy hoạch chi tiết | Công trình đã có BCKTKT/thiết kế BVTC được cấp có thẩm quyền phê duyệt + đủ điều kiện miễn phép |
| **Thẩm quyền** | CT UBND xã cấp GPXD | Chủ đầu tư tự thông báo khởi công đến UBND xã |
| **Thời gian** | Tối đa 15 ngày làm việc | Thông báo trước khởi công ≥ 3 ngày |
| **Ví dụ** | Nhà văn hóa thôn, trường học cấp IV trong khu QH chi tiết | Đường GTNT, kênh mương, công trình hạ tầng nông thôn đã được phê duyệt BCKTKT |

### 1bis.2 Điều kiện khởi công công trình dự án (Điều 107 Luật XD 135/2025)

Dù có hay không có GPXD, trước khi khởi công **bắt buộc phải đủ**:

```
✅ 1. Có mặt bằng xây dựng sạch (đã GPMB, bàn giao mặt bằng)
✅ 2. Có thiết kế BVTC được phê duyệt (BCKTKT với dự án nhóm C)
✅ 3. Có GPXD (nếu thuộc loại phải xin phép) HOẶC thông báo khởi công (nếu miễn phép)
✅ 4. Có hợp đồng thi công với nhà thầu hợp lệ
✅ 5. Có đủ vốn để thực hiện gói thầu theo tiến độ
✅ 6. Nhà thầu thi công đáp ứng điều kiện năng lực theo quy định
```

> ⚠️ **Thiếu bất kỳ điều kiện nào → chưa được khởi công.** CT UBND xã chỉ đạo CC Địa chính-XD kiểm tra đủ điều kiện trước khi nhà thầu đưa máy móc vào công trường.

### 1bis.3 Hồ sơ đề nghị GPXD — công trình dự án (cấp III, IV)

| STT | Thành phần hồ sơ | Yêu cầu |
|---|---|---|
| 1 | **Đơn đề nghị cấp GPXD** | Theo mẫu quy định, chủ đầu tư ký |
| 2 | **Quyết định phê duyệt dự án / BCKTKT** | Bản sao có xác nhận |
| 3 | **Thiết kế bản vẽ thi công** được phê duyệt | Đủ: kiến trúc + kết cấu + hạ tầng kỹ thuật |
| 4 | **Giấy tờ về đất** (GCN hoặc quyết định giao đất/cho thuê đất) | Đất sạch, không tranh chấp |
| 5 | **Kết quả thẩm tra thiết kế** của đơn vị độc lập | Bắt buộc với công trình cấp III, IV |
| 6 | **Chứng chỉ hành nghề** chủ nhiệm thiết kế | Bản sao, còn hiệu lực |
| 7 | **Văn bản thỏa thuận đấu nối** hạ tầng kỹ thuật (nếu có) | Điện, nước, thoát nước |

### 1bis.4 Thông báo khởi công — trường hợp miễn GPXD

Công trình dự án đầu tư công (đường GTNT, kênh mương, nhà văn hóa ở khu vực chưa có QH chi tiết...) được miễn GPXD nhưng **phải thông báo khởi công** đến UBND xã:

**Nội dung thông báo khởi công gồm:**
- Tên công trình, địa điểm
- Chủ đầu tư, nhà thầu thi công
- Ngày dự kiến khởi công
- Số Quyết định phê duyệt BCKTKT/thiết kế
- Tên tư vấn giám sát

**Xử lý tại UBND xã:**
- CC Địa chính-XD tiếp nhận thông báo, vào sổ theo dõi
- Kiểm tra điều kiện khởi công (mục 1bis.2) trong 2 ngày làm việc
- Nếu chưa đủ điều kiện: văn bản yêu cầu chủ đầu tư bổ sung trước khi khởi công
- Đưa vào danh sách công trình giám sát trên địa bàn

### 1bis.5 Thẩm định GPXD công trình dự án — điểm khác so với nhà ở

| Nội dung thẩm định | Nhà ở riêng lẻ | Công trình dự án |
|---|---|---|
| Quyền sử dụng đất | GCN / giấy tờ hợp lệ | Quyết định giao đất / cho thuê đất |
| Thiết kế | 3 bản vẽ cơ bản | Đủ hồ sơ thiết kế BVTC + kết quả thẩm tra |
| Năng lực tư vấn | Không yêu cầu | Chứng chỉ hành nghề chủ nhiệm thiết kế |
| Phòng cháy chữa cháy | Không bắt buộc (nhà ≤ 3 tầng) | Bắt buộc xác nhận PCCC với công trình công cộng |
| Bảo vệ môi trường | Không yêu cầu | Đánh giá tác động MT hoặc cam kết BVMT (tùy quy mô) |

### 1bis.6 PCCC — yêu cầu bắt buộc với công trình dự án

Trước khi cấp GPXD cho công trình **phục vụ công cộng** (nhà văn hóa, trường học, trạm y tế, chợ...):
- Phải có **văn bản chấp thuận giải pháp PCCC** của Phòng Cảnh sát PCCC tỉnh Nghệ An
- CC Địa chính-XD hướng dẫn chủ đầu tư nộp hồ sơ PCCC **trước khi nộp hồ sơ xin GPXD**
- Không cấp GPXD khi thiếu văn bản PCCC với công trình công cộng

> ⚠️ **Công trình dân dụng ≤ 3 tầng, diện tích ≤ 300m² không bắt buộc thẩm duyệt PCCC** — nhưng vẫn phải đảm bảo khoảng cách PCCC theo quy chuẩn.

### 1bis.7 Checklist đặc thù trình CT UBND xã ký GPXD công trình dự án

- [ ] Đã có Quyết định phê duyệt BCKTKT/dự án của CT UBND xã
- [ ] Dự án đã có trong kế hoạch ĐTC được duyệt
- [ ] Thiết kế BVTC đã được phê duyệt (hoặc kèm theo BCKTKT)
- [ ] Có kết quả thẩm tra thiết kế + dự toán độc lập
- [ ] Đất sạch: quyết định giao đất / đất công xã quản lý / đã GPMB xong
- [ ] Văn bản PCCC (với công trình công cộng)
- [ ] Chứng chỉ hành nghề chủ nhiệm thiết kế còn hiệu lực
- [ ] Tờ trình CC Địa chính-XD đã ký xác nhận đủ điều kiện


---

## 2. CÔNG TRÌNH ĐƯỢC MIỄN GPXD

### 2.1 Miễn phép theo Luật XD 135/2025 (khoản 2 Điều 43)

| Trường hợp miễn phép | Điều kiện bắt buộc |
|---|---|
| Nhà ở riêng lẻ nông thôn **dưới 7 tầng** | Khu vực **KHÔNG có quy hoạch chi tiết** được duyệt |
| Nhà ở riêng lẻ nông thôn **dưới 7 tầng** | Có quy hoạch nhưng chủ đầu tư **cam kết tự chịu trách nhiệm** phù hợp quy hoạch |
| Sửa chữa, cải tạo bên trong | Không thay đổi kết cấu chịu lực, không thay đổi công năng sử dụng, không thay đổi kiến trúc mặt ngoài |
| Công trình xây dựng tạm | Phục vụ thi công công trình chính đã được cấp phép |
| Công trình hạ tầng kỹ thuật quy mô nhỏ | Đường nội bộ, sân, tường rào trong khuôn viên |

> ⚠️ **Miễn phép KHÔNG có nghĩa là miễn tuân thủ quy hoạch.** Chủ công trình vẫn phải đảm bảo đúng chỉ giới xây dựng, mật độ xây dựng, chiều cao theo quy hoạch hiện hành.

### 2.2 Trường hợp khó xác định — nguyên tắc xử lý an toàn

```
Quy tắc: Khi không chắc có phải cấp phép không → YÊU CẦU CẤP PHÉP.
Lý do: Rủi ro cấp phép thừa thấp hơn nhiều so với rủi ro để dân xây sai rồi phải xử lý vi phạm.
```

---

## 3. HỒ SƠ ĐỀ NGHỊ CẤP GPXD

### 3.1 Hồ sơ cơ bản — nhà ở riêng lẻ nông thôn

| STT | Thành phần hồ sơ | Yêu cầu |
|---|---|---|
| 1 | **Đơn đề nghị cấp GPXD** | Theo mẫu quy định |
| 2 | **Giấy tờ chứng minh QSD đất** | GCN hoặc giấy tờ hợp lệ theo Điều 137 Luật ĐĐ 2024 |
| 3 | **Bản vẽ thiết kế xây dựng** | Mặt bằng, mặt đứng, mặt cắt; tỷ lệ 1/100 hoặc 1/200 |
| 4 | **CCCD/CMND** chủ đầu tư | Bản sao |
| 5 | **Văn bản ủy quyền** (nếu nộp thay) | Có công chứng/chứng thực |

### 3.2 Hồ sơ bổ sung theo tình huống

| Tình huống | Hồ sơ bổ sung |
|---|---|
| Nhà tiếp giáp chỉ giới đường đỏ | Xác nhận chỉ giới xây dựng từ CC Địa chính-XD |
| Công trình gần công trình khác | Cam kết không ảnh hưởng kết cấu, thoát nước hàng xóm |
| Sửa chữa, cải tạo | Bản vẽ hiện trạng + bản vẽ thiết kế cải tạo |
| Khu vực có quy hoạch chi tiết | Bản đồ vị trí thửa đất trong quy hoạch (CC Địa chính cung cấp) |
| Công trình cấp III, IV không phải nhà ở | Thiết kế có chủ nhiệm thiết kế ký tên, đóng dấu |

---

## 4. QUY TRÌNH THẨM ĐỊNH VÀ CẤP GPXD

### 4.1 Sơ đồ quy trình

```
Tiếp nhận (PVHCC)
    ↓
Kiểm tra hồ sơ hình thức [CC Địa chính-XD — 1 ngày]
    ↓ Đủ hồ sơ
Thẩm định nội dung [CC Địa chính-XD — 7-10 ngày]
    ↓
Xác minh thực địa (nếu cần)
    ↓
Lập tờ trình trình CT UBND xã
    ↓
CT UBND xã ký GPXD [trong 15 ngày làm việc tổng cộng]
    ↓
Trả kết quả (PVHCC)
```

### 4.2 Nội dung thẩm định bắt buộc (CC Địa chính-XD thực hiện)

**Nhóm 1 — Chủ thể và quyền sử dụng đất:**
- Người đề nghị cấp phép có quyền sử dụng đất hợp pháp không?
- Giấy tờ QSD đất có phù hợp vị trí, diện tích không?
- Đất có đang tranh chấp, thế chấp, phong tỏa không?

**Nhóm 2 — Quy hoạch:**
- Vị trí công trình có phù hợp quy hoạch sử dụng đất không?
- Có nằm trong hành lang bảo vệ đường bộ, đường điện, thủy lợi không?
- Có vi phạm chỉ giới xây dựng, khoảng lùi không?

**Nhóm 3 — Thiết kế:**
- Bản vẽ có đủ thành phần (mặt bằng, mặt đứng, mặt cắt) không?
- Số tầng, chiều cao có phù hợp quy hoạch không?
- Mật độ xây dựng, hệ số sử dụng đất có vượt quy định không?

**Nhóm 4 — An toàn:**
- Khoảng cách đến công trình liền kề có đảm bảo phòng cháy không?
- Thoát nước mưa, nước thải có giải quyết ổn không?

### 4.3 Checklist trình CT UBND xã ký

- [ ] Hồ sơ đầy đủ thành phần theo mục 3.1-3.2
- [ ] Đất hợp lệ, không tranh chấp, không phong tỏa
- [ ] Phù hợp quy hoạch SDĐ hiện hành
- [ ] Không vi phạm hành lang bảo vệ công trình hạ tầng
- [ ] Bản vẽ đủ 3 loại (mặt bằng, đứng, cắt)
- [ ] Tờ trình CC Địa chính-XD đã ký
- [ ] Dự thảo GPXD ghi đủ: số tầng, chiều cao, diện tích xây dựng, mốc giới, thời hạn

---

## 5. NỘI DUNG GPXD PHẢI GHI ĐẦY ĐỦ

Giấy phép xây dựng phải thể hiện:

| Nội dung | Ghi chú |
|---|---|
| Tên công trình | Nhà ở riêng lẻ / công trình dân dụng... |
| Địa điểm xây dựng | Số thửa, tờ bản đồ, thôn, xã |
| Chủ đầu tư | Họ tên, địa chỉ, CCCD |
| Cấp công trình | Cấp III hoặc IV |
| Diện tích xây dựng (m²) | Tầng 1 |
| Tổng diện tích sàn (m²) | Toàn bộ các tầng |
| Số tầng | Bao gồm tầng hầm (nếu có) |
| Chiều cao công trình (m) | Từ cốt nền đến mái |
| Mốc giới | Khoảng cách đến tim đường, ranh thửa |
| Thời hạn khởi công | Trong vòng 12 tháng kể từ ngày cấp phép |
| Thời hạn hoàn thành | Theo thiết kế (ghi rõ tháng/năm dự kiến) |
| Yêu cầu khác | PCCC, môi trường, kết nối hạ tầng... |

---

## 6. GIA HẠN, ĐIỀU CHỈNH, THU HỒI GPXD

### 6.1 Gia hạn GPXD

**Điều kiện:** Công trình chưa khởi công trong thời hạn ghi trên GPXD (thường 12 tháng).

**Hồ sơ:** Đơn đề nghị gia hạn + GPXD gốc.

**Xử lý:** CC Địa chính-XD xác minh công trình chưa khởi công → trình CT UBND xã ký Quyết định gia hạn. Mỗi GPXD chỉ được gia hạn **1 lần, tối đa 12 tháng**.

### 6.2 Điều chỉnh GPXD

Phải điều chỉnh khi thay đổi một trong các nội dung: số tầng, chiều cao, diện tích xây dựng, mốc giới, kiến trúc mặt ngoài.

**Hồ sơ:** Đơn đề nghị điều chỉnh + GPXD gốc + bản vẽ điều chỉnh.

> ⚠️ **Không được tự điều chỉnh công trình mà chưa có GPXD điều chỉnh** — đây là vi phạm xây dựng.

### 6.3 Thu hồi GPXD

CT UBND xã ra Quyết định thu hồi GPXD khi:
- Chủ đầu tư tự nguyện đề nghị hoãn/hủy dự án
- GPXD cấp sai thẩm quyền, sai quy hoạch, sai điều kiện
- Chủ đầu tư không khởi công sau 2 lần gia hạn

---

## 7. XỬ LÝ VI PHẠM TRẬT TỰ XÂY DỰNG

### 7.1 Phân loại vi phạm và hướng xử lý

| Vi phạm | Thẩm quyền xử lý | Biện pháp |
|---|---|---|
| Xây **không phép** (thuộc loại phải xin phép) | CT UBND xã | Đình chỉ thi công + xử phạt VPHC + buộc tháo dỡ |
| Xây **sai phép** (sai số tầng, diện tích, mốc giới...) | CT UBND xã | Đình chỉ + buộc phá dỡ phần sai + xử phạt |
| Không thông báo khởi công | CT UBND xã | Xử phạt VPHC |
| Công trình không phép **đã hoàn thành** | CT UBND xã + báo cáo Sở XD | Xử phạt + buộc tháo dỡ toàn bộ (nếu không hợp pháp hóa được) |
| Vi phạm của dự án lớn, công trình cấp I-II | Sở Xây dựng | Xã phối hợp, cung cấp thông tin |

### 7.2 Quy trình xử lý vi phạm xây dựng

```
Phát hiện vi phạm (CC Địa chính-XD kiểm tra hoặc qua phản ánh)
    ↓
Lập BIÊN BẢN VI PHẠM (ghi rõ: địa chỉ, chủ công trình, mô tả vi phạm, hiện trạng)
    ↓
Báo cáo CT UBND xã ngay trong ngày
    ↓
CT UBND xã ra QUYẾT ĐỊNH ĐÌNH CHỈ THI CÔNG (trong 24 giờ)
    ↓
Xác minh, đo đạc, định giá trị vi phạm
    ↓
Ra QUYẾT ĐỊNH XỬ PHẠT VPHC (trong thẩm quyền)
    ↓
Ra QUYẾT ĐỊNH BUỘC THÁO DỠ (nếu không thể hợp pháp hóa)
    ↓
Theo dõi thực hiện QĐ; cưỡng chế nếu không tự nguyện
```

### 7.3 Mức xử phạt tham khảo (NĐ 102/2024/NĐ-CP)

| Hành vi | Mức phạt tham khảo |
|---|---|
| Xây nhà ở riêng lẻ không phép (nông thôn) | 3.000.000 – 5.000.000 đồng |
| Xây sai nội dung GPXD | 5.000.000 – 10.000.000 đồng |
| Không thông báo khởi công | 500.000 – 1.000.000 đồng |
| Không có bản vẽ thi công tại công trường | 500.000 – 1.000.000 đồng |

> ⚠️ Mức phạt cụ thể theo điều khoản NĐ 102/2024 — CC Địa chính-XD phải tra đúng điều khoản trước khi lập biên bản.

### 7.4 Mẫu câu an toàn khi tiếp nhận phản ánh vi phạm XD

```
"UBND xã Nghĩa Lâm đã nhận được phản ánh về công trình xây dựng tại [địa chỉ].
CC Địa chính-Xây dựng đang tiến hành kiểm tra thực địa.
UBND xã sẽ xử lý theo đúng quy định của pháp luật về xây dựng."
```

---

## 8. KIỂM TRA ĐỊNH KỲ TRẬT TỰ XÂY DỰNG

CT UBND xã chỉ đạo CC Địa chính-XD:
- **Kiểm tra định kỳ** ít nhất **1 lần/tháng** trên địa bàn
- **Kiểm tra đột xuất** khi có phản ánh hoặc phát hiện dấu hiệu vi phạm
- **Lập sổ theo dõi** công trình đã cấp phép, tiến độ thi công, hoàn công

Báo cáo Sở Xây dựng tỉnh Nghệ An:
- Định kỳ hàng quý về tình hình cấp phép và vi phạm trật tự XD
- Ngay khi phát hiện vi phạm nghiêm trọng hoặc vượt thẩm quyền xử lý của xã

---

## 9. PHỐI HỢP SỞ XÂY DỰNG NGHỆ AN

Các trường hợp UBND xã **phải báo cáo/xin ý kiến** Sở Xây dựng:

- Công trình vi phạm nhưng xã xác định vượt thẩm quyền xử lý
- Công trình có dấu hiệu ảnh hưởng an toàn kết cấu hàng xóm/cộng đồng
- Hồ sơ GPXD có nội dung phức tạp về quy hoạch, kỹ thuật
- Công trình do tổ chức, doanh nghiệp làm chủ đầu tư (có thể thuộc thẩm quyền tỉnh)

Kênh liên hệ: **Sở Xây dựng tỉnh Nghệ An** — phòng chuyên môn quản lý trật tự xây dựng.

---

## 10. LƯU Ý ĐẶC THÙ NGHĨA LÂM

1. **Chưa có quy hoạch chi tiết riêng:** Xã Nghĩa Lâm mới thành lập 01/7/2025 từ 4 xã cũ. Hiện dùng quy hoạch SDĐ huyện Nghĩa Đàn và quy hoạch nông thôn mới cũ. Khi chưa có quy hoạch chi tiết → phần lớn nhà ở nông thôn dưới 7 tầng được **miễn phép** nhưng chủ đầu tư phải cam kết tuân thủ quy hoạch.

2. **Hành lang bảo vệ QL15, QL48 và các tuyến tỉnh lộ:** Phải kiểm tra khoảng cách xây dựng đến tim đường. Nhà ở trong hành lang bảo vệ đường bộ → **không cấp phép** (báo cáo Sở GTVT).

3. **Hành lang suối, hồ đập thủy lợi:** Không cấp phép xây dựng trong hành lang bảo vệ công trình thủy lợi — phải xác minh với CC Địa chính-XD trước.

4. **Công trình 4 xã cũ dở dang:** Một số công trình đã xin phép tại huyện Nghĩa Đàn trước 01/7/2025 nhưng chưa hoàn thành → GPXD cũ vẫn còn hiệu lực; xã Nghĩa Lâm quản lý tiếp, không yêu cầu xin phép lại.

---

## 11. CÂU LỆNH MẪU

- "Hồ sơ xin phép xây nhà ở nông thôn tại Nghĩa Lâm cần những gì?"
- "Nhà ở nông thôn 2 tầng tại Nghĩa Lâm có phải xin phép không?"
- "Dân xây không phép, xử lý như thế nào?"
- "Soạn quyết định đình chỉ thi công công trình xây dựng không phép"
- "Soạn tờ trình cấp GPXD nhà ở nông thôn"
- "Điều chỉnh giấy phép xây dựng khi dân muốn tăng thêm 1 tầng"
- "Hồ sơ xin GPXD nhà văn hóa thôn cấp IV gồm những gì?"
- "Công trình đường GTNT có phải xin GPXD không?"
- "Soạn thông báo khởi công công trình đường bê tông nông thôn"
- "Trước khi khởi công công trình cần kiểm tra những điều kiện gì?"
- "Công trình trường học có cần thẩm duyệt PCCC không?"

---

## 12. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung | Ghi chú |
|---|---|---|
| **Luật Xây dựng 135/2025/QH15** | Điều kiện, thủ tục cấp GPXD; miễn phép | Văn bản gốc |
| **NĐ 140/2025/NĐ-CP** | Phân định thẩm quyền XD 2 cấp | Xác định xã được cấp loại nào |
| **NĐ 144/2025/NĐ-CP** | Phân quyền, phân cấp trong XD | Bổ sung thẩm quyền CT UBND xã |
| **NĐ 102/2024/NĐ-CP** | Xử phạt VPHC lĩnh vực XD | Tra mức phạt cụ thể |
| **Luật QH Đô thị và Nông thôn** | Quy hoạch làm căn cứ cấp phép | |
| **QĐ 82/2025/QĐ-UBND Nghệ An** (sửa bởi QĐ 32/2026) | Điều kiện tách thửa, hạn mức — liên quan khi cấp phép kèm tách thửa | |

---

## 13. ĐIỀU PHỐI VỚI SKILL KHÁC

> 📌 **Từ ngày 24/8/2026, đây là nơi duy nhất giữ chi tiết cấp giấy phép xây dựng.** Skill `dat-dai-xa` (mục E) và `quy-hoach-xay-dung-xa` (mục 12) chỉ còn dòng dẫn chiếu về đây. Khi sửa nội dung GPXD, chỉ sửa tại tệp này.


- **`dat-dai-xa`** — khi hồ sơ GPXD kèm theo chuyển mục đích SDĐ hoặc tách thửa
- **`cap-giay-chung-nhan-qsd-dat`** — khi sau khi xây dựng xong cần cấp/điều chỉnh GCN
- **`tham-dinh-van-ban-ubnd-xa`** — khi soạn thảo Quyết định cấp phép, đình chỉ, xử phạt cần thẩm định thể thức
- **`an-ninh-trat-tu-xa`** — khi vi phạm XD kéo theo mâu thuẫn, khiếu kiện phức tạp
- **`tham-dinh-du-an-xay-dung-xa`** — khi thẩm định BCKTKT/dự toán trước khi xin GPXD
- **`quan-ly-du-an-xay-dung-xa`** — sau khi có GPXD: quản lý thi công, nghiệm thu
