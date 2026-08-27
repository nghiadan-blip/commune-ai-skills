---
name: bao-tro-xa-hoi-xa
description: "Hỗ trợ nghiệp vụ xét duyệt, quản lý đối tượng bảo trợ xã hội (BTXH) tại UBND xã Nghĩa Lâm theo NĐ 76/2024/NĐ-CP. Dùng khi hỏi về: trợ cấp xã hội hàng tháng, đối tượng BTXH, người khuyết tật nặng/đặc biệt nặng, người cao tuổi cô đơn (60–80 tuổi hộ nghèo; từ 80 tuổi không lương hưu), trẻ em mồ côi cha lẫn mẹ hoặc cha hoặc mẹ, trẻ em bị bỏ rơi, người đơn thân nghèo nuôi con, hộ nghèo có thành viên khuyết tật nhiễm HIV/AIDS, xét duyệt hồ sơ BTXH, quyết định hưởng/điều chỉnh/thôi hưởng trợ cấp, chi trả trợ cấp qua bưu điện hoặc tài khoản, mức trợ cấp 270.000/405.000/540.000/810.000 đồng, hội đồng xác định mức độ khuyết tật cấp xã, giấy xác nhận khuyết tật, danh sách BTXH, rà soát định kỳ cuối năm, thu hồi trợ cấp sai, bảo lãnh bảo hành. Kích hoạt với: NĐ 76/2024, NĐ 147/2025, người tàn tật, khuyết tật, mồ côi, neo đơn, đơn thân, CC văn hóa xã hội, Phòng VH-XH, Sở NN&MT BTXH, Luật Người khuyết tật, Luật Người cao tuổi, 4 mức độ khuyết tật, hội đồng giám định y khoa tỉnh."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.0.0
  updated: 2026-06-13
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Bảo Trợ Xã Hội — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> Căn cứ: **NĐ 76/2024/NĐ-CP** ngày 01/7/2024 (quy định chính sách BTXH) | **NĐ 147/2025/NĐ-CP** (phân định thẩm quyền Y tế - BTXH 2 cấp) | **TT hướng dẫn của Bộ NN&MT** (nếu có)

> ⚠️ **Thẩm quyền:** CT UBND xã ký Quyết định hưởng/điều chỉnh/thôi hưởng trợ cấp BTXH hàng tháng trong phần lớn trường hợp theo phân cấp mô hình 2 cấp từ 01/7/2025.
> **Cơ quan quản lý chuyên ngành:** Sở Nông nghiệp & Môi trường tỉnh Nghệ An (từ 01/7/2025 — thay Sở LĐTBXH cũ).

---

## 1. CÁC NHÓM ĐỐI TƯỢNG BTXH VÀ MỨC TRỢ CẤP

### 1.1 Bảng đối tượng và mức trợ cấp (NĐ 76/2024)

| Nhóm | Đối tượng | Mức trợ cấp/tháng | Điều kiện |
|---|---|---|---|
| **1. Trẻ em** | Trẻ em dưới 16 tuổi mồ côi cả cha lẫn mẹ | **540.000 đ** | Không có người nuôi dưỡng |
| | Trẻ em mồ côi cha hoặc mẹ, người còn lại mất tích/tù | **270.000 đ** | Hộ nghèo, cận nghèo |
| | Trẻ em bị bỏ rơi chưa có người nhận nuôi | **540.000 đ** | |
| | Trẻ em nhiễm HIV/AIDS không có khả năng lao động | **540.000 đ** | |
| | Trẻ em khuyết tật nặng, đặc biệt nặng | **540.000 đ** | |
| **2. Người cao tuổi** | Từ 60–80 tuổi, hộ nghèo, không có người nuôi dưỡng | **405.000 đ** | Cô đơn không nơi nương tựa |
| | Từ 80 tuổi trở lên không có lương hưu/trợ cấp BHXH | **405.000 đ** | Bất kể hoàn cảnh |
| | Từ 80 tuổi, hộ nghèo, không người nuôi | **540.000 đ** | Cô đơn |
| **3. Người khuyết tật** | KT nặng (mức độ 3) | **405.000 đ** | Có giấy xác nhận KT |
| | KT đặc biệt nặng (mức độ 4) | **540.000 đ** | Có giấy xác nhận KT |
| | KT đặc biệt nặng, hộ nghèo, không người nuôi | **810.000 đ** | |
| **4. Người đơn thân** | Đang nuôi con dưới 16 tuổi (hoặc dưới 22 tuổi nếu còn đi học), thuộc hộ nghèo | **270.000 đ/con** | |
| **5. Người mắc bệnh hiểm nghèo** | Nhiễm HIV/AIDS không còn khả năng lao động, hộ nghèo | **405.000 đ** | |
| **6. Hộ nghèo thiếu hụt** | Hộ nghèo không tự lo được, không có khả năng thoát nghèo | Tùy quyết định tỉnh | Xét từng trường hợp |

> ⚠️ **Mức trợ cấp trên là mức chuẩn theo NĐ 76/2024.** Tỉnh Nghệ An có thể ban hành mức cao hơn — kiểm tra QĐ UBND tỉnh Nghệ An về mức chuẩn trợ cấp BTXH áp dụng tại địa phương.

### 1.2 Các đối tượng KHÔNG thuộc BTXH thường xuyên (chuyển sang loại khác)

- Người cao tuổi có lương hưu, trợ cấp BHXH → **không hưởng** trợ cấp NCT 80 tuổi (trừ trường hợp mức thấp hơn chuẩn)
- Người khuyết tật nhẹ (mức độ 1, 2) → không được hưởng trợ cấp BTXH thường xuyên
- Hộ không nghèo có trẻ mồ côi cha hoặc mẹ → chỉ xét nếu người còn lại mất tích hoặc tù giam

---

## 2. XÁC ĐỊNH MỨC ĐỘ KHUYẾT TẬT — THẨM QUYỀN XÃ

### 2.1 Hội đồng xác định mức độ khuyết tật cấp xã

CT UBND xã ký Quyết định thành lập Hội đồng, gồm:
- **Chủ tịch Hội đồng:** Chủ tịch hoặc Phó Chủ tịch UBND xã
- **Phó Chủ tịch thường trực:** CC Văn hóa-Xã hội
- **Thành viên bắt buộc:** Trạm trưởng Trạm Y tế xã
- **Thành viên:** Chủ tịch Hội người khuyết tật xã (nếu có), đại diện MTTQ xã
- **Thư ký:** CC Văn hóa-Xã hội

> Hội đồng hoạt động theo yêu cầu (khi có người đề nghị xác định hoặc xác định lại mức độ KT).

### 2.2 Quy trình xác định mức độ khuyết tật

```
Bước 1: Người KT / đại diện nộp Đơn đề nghị xác định mức độ KT
         kèm: CCCD + Giấy tờ y tế liên quan (nếu có)
    ↓
Bước 2: CC VH-XH tiếp nhận, kiểm tra hồ sơ [trong 3 ngày]
    ↓
Bước 3: CT UBND xã ra Quyết định thành lập Hội đồng
         (hoặc triệu tập Hội đồng đã có)
    ↓
Bước 4: Hội đồng quan sát, đánh giá trực tiếp [trong 30 ngày]
    ↓
Bước 5: Hội đồng họp, biểu quyết xác định mức độ KT
         4 mức: Nhẹ (1) / Trung bình (2) / Nặng (3) / Đặc biệt nặng (4)
    ↓
Bước 6: CT UBND xã ký Giấy xác nhận khuyết tật
    ↓
Bước 7: Cấp Giấy xác nhận cho người KT — lưu hồ sơ tại xã
```

### 2.3 Các dạng khuyết tật theo luật

- Khuyết tật vận động (liệt tứ chi, cụt chi...)
- Khuyết tật nghe, nói
- Khuyết tật nhìn (mù, thị lực kém)
- Khuyết tật thần kinh, tâm thần
- Khuyết tật trí tuệ
- Khuyết tật khác (tim bẩm sinh, ung thư giai đoạn cuối...)

> ⚠️ Trường hợp khó xác định (tâm thần, trí tuệ phức tạp) → Hội đồng cấp xã chuyển lên Hội đồng Giám định Y khoa tỉnh đề nghị xác định.

---

## 3. QUY TRÌNH XÉT DUYỆT HỒ SƠ BTXH

### 3.1 Hồ sơ đề nghị hưởng trợ cấp BTXH

| Thành phần | Yêu cầu | Ghi chú |
|---|---|---|
| **Tờ khai đề nghị** | Theo mẫu (Sở NN&MT cung cấp) | Đối tượng hoặc người giám hộ ký |
| **CCCD/CMND** | Bản sao | Đối tượng và người giám hộ (nếu có) |
| **Sổ hộ khẩu / xác nhận cư trú** | Bản sao hoặc xác nhận của CC hộ tịch | |
| **Giấy xác nhận KT** (với NKT) | Bản gốc do CT UBND xã cấp | |
| **Giấy khai sinh** (với trẻ em) | Bản sao | |
| **Giấy chứng tử cha/mẹ** (với trẻ mồ côi) | Bản sao | |
| **Xác nhận hộ nghèo** (nếu cần) | Từ danh sách hộ nghèo hiện hành | |
| **Văn bản xác nhận** tình trạng đặc biệt | Tòa án (mất tích), Trại giam (tù giam) | Trường hợp cha/mẹ mất tích, tù |

### 3.2 Quy trình xét duyệt tại xã

```
Bước 1: Tiếp nhận hồ sơ (PVHCC hoặc CC VH-XH)
         Vào sổ tiếp nhận, cấp giấy biên nhận
    ↓
Bước 2: CC VH-XH thẩm định hồ sơ [trong 7 ngày]
         • Kiểm tra tính hợp lệ từng giấy tờ
         • Xác minh thực tế tại hộ (bắt buộc)
         • Lấy xác nhận của trưởng xóm
    ↓
Bước 3: Niêm yết công khai tại xóm [tối thiểu 5 ngày làm việc]
         → Thu thập ý kiến phản ánh (nếu có)
    ↓
Bước 4: CC VH-XH tổng hợp, lập danh sách đề nghị
         → Trình CT UBND xã xem xét
    ↓
Bước 5: CT UBND xã ký Quyết định hưởng trợ cấp BTXH
         [Tổng thời hạn giải quyết: không quá 15 ngày làm việc]
    ↓
Bước 6: Gửi QĐ + hồ sơ đến Sở NN&MT để theo dõi, cấp kinh phí
    ↓
Bước 7: Tổ chức chi trả trợ cấp cho đối tượng
```

### 3.3 Checklist trước khi CT UBND xã ký QĐ

**Hồ sơ:**
- [ ] Đủ thành phần theo mục 3.1
- [ ] Đã xác minh thực tế tại hộ (có biên bản xác minh)
- [ ] Đã lấy xác nhận trưởng xóm
- [ ] Đã niêm yết công khai đủ 5 ngày, không có phản ánh hoặc đã xử lý phản ánh

**Nội dung QĐ:**
- [ ] Họ tên, ngày tháng năm sinh, địa chỉ đối tượng đúng với CCCD
- [ ] Nhóm đối tượng BTXH ghi đúng (trẻ mồ côi / NCT / NKT / đơn thân...)
- [ ] Mức trợ cấp ghi đúng theo NĐ 76/2024 và mức tỉnh áp dụng
- [ ] Ngày bắt đầu hưởng trợ cấp ghi rõ
- [ ] Phương thức chi trả (bưu điện / tài khoản ngân hàng)

---

## 4. ĐIỀU CHỈNH VÀ THÔI HƯỞNG TRỢ CẤP

### 4.1 Các trường hợp điều chỉnh mức trợ cấp

| Tình huống | Xử lý |
|---|---|
| Người 80 tuổi → nâng mức từ 405.000 lên mức NCT 80+ | Ra QĐ điều chỉnh tăng từ tháng đủ 80 tuổi |
| KT nặng xác định lại thành KT đặc biệt nặng | Hội đồng xác định lại → QĐ điều chỉnh tăng |
| Hộ không còn thuộc diện nghèo (ảnh hưởng mức TC) | Rà soát lại, điều chỉnh nếu mức TC phụ thuộc điều kiện nghèo |
| Tỉnh điều chỉnh tăng mức chuẩn TC | Ban hành QĐ điều chỉnh đồng loạt theo QĐ tỉnh |

### 4.2 Các trường hợp thôi hưởng trợ cấp

| Lý do | Thời điểm dừng | Thủ tục |
|---|---|---|
| Đối tượng chết | Từ tháng tiếp theo sau khi chết | Gia đình thông báo → CC VH-XH lập hồ sơ → CT UBND xã ra QĐ thôi hưởng |
| Trẻ em đủ 16 tuổi (hoặc 22 tuổi nếu còn học) | Từ tháng tiếp sau khi đủ tuổi | Tự động rà soát danh sách hàng năm |
| Người có người thân nhận nuôi dưỡng | Từ tháng tiếp theo | Khi phát hiện hoặc có đơn |
| Hộ không còn nghèo (nếu điều kiện là hộ nghèo) | Sau kỳ rà soát hộ nghèo | Đồng thời với rà soát hộ nghèo |
| Chuyển nơi cư trú sang xã khác | Từ tháng tiếp theo | Xã cũ ra QĐ thôi hưởng; xã mới tiếp tục xét |
| Phát hiện hồ sơ gian lận | Từ ngày phát hiện; thu hồi số tiền đã chi sai | Lập biên bản, thu hồi, xử lý vi phạm |

### 4.3 Quy trình thôi hưởng và thu hồi

```
Phát hiện lý do thôi hưởng
    ↓
CC VH-XH xác minh lại thực tế
    ↓
Thông báo cho đối tượng (trước khi dừng chi trả)
    ↓
CT UBND xã ra Quyết định thôi hưởng trợ cấp BTXH
    ↓
Thông báo đến bưu điện / ngân hàng dừng chi trả
    ↓
Gửi QĐ thôi hưởng lên Sở NN&MT
    ↓ Nếu có gian lận
Ra QĐ thu hồi kinh phí + xử lý vi phạm
```

---

## 5. CHI TRẢ TRỌNG CẤP BTXH

### 5.1 Phương thức chi trả

| Phương thức | Ưu điểm | Áp dụng tại Nghĩa Lâm |
|---|---|---|
| **Qua bưu điện** (người đưa tiền tận nhà) | Thuận tiện cho vùng xa, NCT, NKT không đi lại được | Chủ yếu áp dụng |
| **Qua tài khoản ngân hàng** | Minh bạch, đối tượng tự rút | Khuyến khích với đối tượng có tài khoản |
| **Chi trực tiếp tại UBND xã** | Đơn giản | Hạn chế — chỉ khi 2 phương thức trên không khả thi |

### 5.2 Lịch chi trả

- Trợ cấp BTXH chi trả **hàng tháng** (thường vào đầu tháng hoặc theo lịch của Sở NN&MT)
- CC VH-XH theo dõi danh sách, phối hợp Bưu điện/Ngân hàng xác nhận đã chi trả
- Nếu đối tượng chết trong tháng → **dừng chi trả từ tháng sau**, không hoàn trả tháng đó

### 5.3 Xử lý khi đối tượng không nhận được trợ cấp

| Tình huống | Xử lý |
|---|---|
| Bưu điện không tìm được người nhận (đi xa, ốm nặng) | Báo CC VH-XH → phối hợp tìm, xác nhận và chi trả bổ sung |
| Đối tượng khiếu nại thiếu tiền, không đủ mức | Kiểm tra lại QĐ hưởng và số tiền thực chi — đối chiếu mức tỉnh |
| Đối tượng chết nhưng gia đình vẫn nhận tiền | Thu hồi số tiền chi sai; lập biên bản vi phạm nếu cố tình |

---

## 6. QUẢN LÝ DANH SÁCH BTXH

### 6.1 Rà soát định kỳ hàng năm

CC VH-XH thực hiện rà soát danh sách BTXH **ít nhất 1 lần/năm** (thường tháng 9–11, song song với rà soát hộ nghèo):

```
Kiểm tra từng đối tượng trong danh sách:
  □ Còn sống không?
  □ Còn đủ điều kiện không? (tuổi, tình trạng KT, hộ nghèo...)
  □ Mức TC có cần điều chỉnh không? (sinh nhật 80 tuổi, xác định lại KT...)
  □ Địa chỉ cư trú có thay đổi không?
  □ Có người thân đến nhận nuôi dưỡng không?
```

**Đồng thời phát hiện đối tượng mới** chưa có trong danh sách:
- Rà soát danh sách hộ nghèo → lọc hộ có NCT, NKT, trẻ mồ côi chưa hưởng TC
- Tiếp nhận đề nghị của người dân, thôn trưởng

### 6.2 Sổ theo dõi BTXH cấp xã

CC VH-XH duy trì **Sổ theo dõi đối tượng BTXH** ghi đầy đủ:
- Danh sách hiện hưởng: họ tên, ngày sinh, nhóm đối tượng, mức TC, số QĐ, ngày bắt đầu hưởng
- Phương thức chi trả (bưu điện / tài khoản / trực tiếp)
- Lịch sử thay đổi (điều chỉnh mức, thôi hưởng, nguyên nhân)
- Ghi chú đặc biệt (bệnh tật nặng, cần chăm sóc đặc biệt)

---

## 7. CÁC TÌNH HUỐNG THƯỜNG GẶP

| Tình huống | Cách xử lý |
|---|---|
| Người 80 tuổi không có lương hưu đến đăng ký | Tiếp nhận ngay, không cần điều kiện hộ nghèo; hồ sơ đơn giản |
| NKT nặng không có Giấy xác nhận KT | Tổ chức Hội đồng xác định KT trước; sau đó mới xét TC |
| Trẻ mồ côi do tai nạn — bố mẹ chết cùng | Cần giấy chứng tử cả 2; xác nhận không có người nuôi dưỡng |
| Hộ có 2 người cùng hưởng BTXH | Mỗi người 1 QĐ riêng, mức TC tính độc lập |
| Người hưởng BTXH chuyển đến xã Nghĩa Lâm từ xã khác | Xã cũ ra QĐ thôi hưởng → Nghĩa Lâm xét lại và ra QĐ hưởng mới |
| Người nghi gian lận (không thực sự KT nặng) | Triệu tập Hội đồng xác định lại; nếu sai → thu hồi + xử lý |
| Gia đình xin nâng mức TC vì tình trạng bệnh nặng thêm | Hội đồng xác định lại mức độ KT; điều chỉnh QĐ nếu đủ điều kiện |
| Trưởng xóm phản ánh có hộ đủ điều kiện chưa được xét | CC VH-XH xác minh, tiếp nhận hồ sơ bổ sung |

---

## 8. MẪU VĂN BẢN THƯỜNG DÙNG

### 8.1 Quyết định hưởng trợ cấp BTXH hàng tháng

```
UBND XÃ NGHĨA LÂM
Số: .../QĐ-UBND

QUYẾT ĐỊNH
Về việc trợ cấp xã hội hàng tháng

CHỦ TỊCH UBND XÃ NGHĨA LÂM

Căn cứ Luật Tổ chức CQĐP số 72/2025/QH15;
Căn cứ Nghị định số 76/2024/NĐ-CP ngày 01/7/2024 của Chính phủ
quy định chính sách trợ giúp xã hội và hỗ trợ, can thiệp, chăm
sóc trẻ em có hoàn cảnh đặc biệt;
Căn cứ [QĐ UBND tỉnh Nghệ An về mức chuẩn TC BTXH tỉnh];
Xét đề nghị của CC Văn hóa-Xã hội;

QUYẾT ĐỊNH:

Điều 1. Nay công nhận ông/bà/em: [Họ tên]
Sinh ngày: ... Số CCCD: ...
Địa chỉ: xóm ..., xã Nghĩa Lâm
Thuộc đối tượng: [Người khuyết tật đặc biệt nặng / Người cao tuổi
từ 80 tuổi trở lên / Trẻ em mồ côi / ...]
được hưởng trợ cấp xã hội hàng tháng với mức:
**[số tiền] đồng/tháng**
kể từ ngày ... tháng ... năm ...

Điều 2. Phương thức chi trả: [Qua Bưu điện / Tài khoản số...]
Điều 3. Trưởng phòng VH-XH, CC VH-XH và các đơn vị liên quan
chịu trách nhiệm thi hành Quyết định này./.

CHỦ TỊCH UBND XÃ
Nguyễn Hùng Cường
```

### 8.2 Quyết định thôi hưởng trợ cấp BTXH

```
UBND XÃ NGHĨA LÂM
Số: .../QĐ-UBND

QUYẾT ĐỊNH
Về việc thôi hưởng trợ cấp xã hội hàng tháng

Căn cứ [các căn cứ pháp lý];
Căn cứ QĐ số .../QĐ-UBND ngày ... về việc trợ cấp BTXH cho ông/bà/em...;
Căn cứ xác nhận ngày ... [đối tượng đã chết / đủ tuổi / có người nuôi...];

QUYẾT ĐỊNH:

Điều 1. Thôi hưởng trợ cấp xã hội hàng tháng đối với:
Ông/bà/em: [Họ tên], xóm ..., xã Nghĩa Lâm
Kể từ ngày ... tháng ... năm ...
Lý do: [đối tượng đã qua đời ngày ... / đủ 16 tuổi / có người nuôi dưỡng / ...]

Điều 2. [Phần về thu hồi kinh phí nếu có chi sai]
Điều 3. CC VH-XH chịu trách nhiệm thi hành./.

CHỦ TỊCH UBND XÃ
Nguyễn Hùng Cường
```

---

## 9. BÁO CÁO VÀ PHỐI HỢP VỚI SỞ NN&MT

### 9.1 Báo cáo định kỳ

| Báo cáo | Kỳ | Gửi đến | Nội dung |
|---|---|---|---|
| Danh sách đối tượng BTXH | Sau khi rà soát năm (tháng 12) | Sở NN&MT | Số lượng, nhóm đối tượng, mức TC, tổng kinh phí |
| Biến động đối tượng | Khi có thay đổi | Sở NN&MT | QĐ hưởng mới / thôi hưởng / điều chỉnh |
| Báo cáo KT-XH phần BTXH | Hàng quý | UBND tỉnh | Tổng hợp trong BC chung |

### 9.2 Các trường hợp phải báo cáo ngay Sở NN&MT

- Phát hiện đối tượng hưởng trợ cấp sai, gian lận quy mô lớn
- Vụ việc khiếu nại phức tạp liên quan BTXH
- Đối tượng đặc biệt khó (bệnh hiểm nghèo, KT cần giám định y khoa)
- Khi không có nguồn kinh phí để chi trả (báo cáo xin cấp bổ sung)

---

## 10. ĐẶC THÙ TẠI NGHĨA LÂM

1. **Xã mới ghép 4 xã cũ:** Danh sách BTXH từ 4 xã cũ được hợp nhất. CC VH-XH cần rà soát lại toàn bộ danh sách, loại trừ trùng lặp, cập nhật địa chỉ theo xóm mới.

2. **Đồng bào DTTS (Thái, Thổ):** Một số người cao tuổi, người khuyết tật chưa có CCCD hoặc giấy tờ tùy thân đầy đủ → phối hợp CC Hộ tịch-Tư pháp bổ sung giấy tờ song song với xét BTXH.

3. **Vùng xa, đi lại khó:** Ưu tiên chi trả qua Bưu điện đến tận nhà. Với NCT 80+ không đi lại được, Bưu điện phải đến tận nơi.

4. **Phối hợp với Hội người khuyết tật xã:** Khi cần xác minh thực trạng KT, tranh thủ ý kiến của Hội — tránh xác định sai mức độ.

---

## 11. CÂU LỆNH MẪU

- "Người cao tuổi 82 tuổi, không có lương hưu — hồ sơ xin trợ cấp gồm những gì?"
- "Soạn quyết định hưởng trợ cấp xã hội cho trẻ mồ côi cả cha lẫn mẹ"
- "Người KT đặc biệt nặng, hộ nghèo, không người nuôi — mức trợ cấp bao nhiêu?"
- "Đối tượng BTXH chết tháng 5 — khi nào dừng chi trả, thủ tục gì?"
- "Tổ chức Hội đồng xác định mức độ khuyết tật — thành phần và quy trình?"
- "Rà soát danh sách BTXH cuối năm — checklist cần kiểm tra gì?"
- "Gia đình phản ánh người thân đủ điều kiện BTXH nhưng chưa được xét — xử lý thế nào?"
- "Soạn quyết định thôi hưởng trợ cấp vì đối tượng đã qua đời"

---

## 12. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung |
|---|---|
| **NĐ 76/2024/NĐ-CP** ngày 01/7/2024 | Chính sách trợ giúp xã hội, đối tượng, mức TC, quy trình |
| **NĐ 147/2025/NĐ-CP** | Phân định thẩm quyền Y tế - BTXH 2 cấp |
| **Luật Người khuyết tật 2010** (sửa đổi) | Quyền, chính sách, xác định mức độ KT |
| **Luật Người cao tuổi 2009** (sửa đổi) | Quyền, chính sách NCT |
| **QĐ UBND tỉnh Nghệ An** về mức chuẩn TC BTXH | Mức cụ thể áp dụng tại Nghệ An (có thể cao hơn NĐ 76) |

---

## 13. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`ho-ngheo-can-ngheo-xa`** — danh sách hộ nghèo là đầu vào xác định điều kiện hưởng BTXH (NCT 60-80, trẻ mồ côi cha/mẹ, đơn thân)
- **`dan-toc-ton-giao-xa`** — khi đối tượng BTXH là người DTTS có đặc thù về giấy tờ, chính sách
- **`tiep-cong-dan-khieu-nai-to-cao`** — khi đối tượng khiếu nại về kết quả xét duyệt BTXH
- **`bao-cao-kt-xh-xa`** — khi tổng hợp số liệu BTXH vào báo cáo KT-XH định kỳ
- **`mtqg-giam-ngheo-xa`** — khi đối tượng BTXH đồng thời là hộ nghèo hưởng hỗ trợ MTQG
