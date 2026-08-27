---
name: cong-dan-cu-tru-xa
description: "Hỗ trợ toàn bộ nghiệp vụ quản lý cư trú, dân số, cơ sở dữ liệu dân cư, CCCD tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: đăng ký thường trú, tạm trú, xóa đăng ký thường trú, xác nhận cư trú, thay đổi nơi cư trú, hộ khẩu, sổ hộ khẩu cũ, giấy xác nhận tình trạng cư trú, dân số xã, quản lý dân số, cơ sở dữ liệu dân cư, CCCD, căn cước công dân, Đề án 06, liên thông dữ liệu dân cư, xác minh thông tin công dân, địa chỉ cư trú. Cũng kích hoạt với: cư trú, hộ khẩu, thường trú, tạm trú, KT3, KT4, CCCD, căn cước, dân số, số dân, hộ gia đình, nhân khẩu, cơ sở dữ liệu quốc gia dân cư, VNeID, Luật Cư trú 2020, Đề án 06/CP, CA xã quản lý cư trú."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Quản Lý Cư Trú — Dân Số — Dữ Liệu Dân Cư Xã Nghĩa Lâm

> **Căn cứ:** Luật Cư trú 2020 (hiệu lực 01/7/2021) | NĐ 104/2022/NĐ-CP | Luật CCCD 2014 (sửa đổi 2023) | Đề án 06/CP
> **Quan trọng:** Từ 01/7/2021 — **không còn sổ hộ khẩu giấy**. Thông tin cư trú được quản lý trên Cơ sở dữ liệu quốc gia về dân cư (CSDLQGDC). CA xã là cơ quan thực hiện đăng ký cư trú, UBND xã phối hợp.

---

## A. PHÂN ĐỊNH THẨM QUYỀN QUẢN LÝ CƯ TRÚ

### A1. Công an xã thực hiện (không phải UBND xã)

| Việc | Cơ quan thực hiện |
|---|---|
| Đăng ký thường trú, tạm trú | **Công an xã** |
| Xóa đăng ký thường trú | **Công an xã** |
| Điều chỉnh thông tin cư trú | **Công an xã** |
| Cấp, đổi, cấp lại CCCD | **Công an tỉnh** (CA xã hỗ trợ) |
| Khai thác CSDLQGDC | **Công an xã** |

### A2. UBND xã phối hợp và sử dụng dữ liệu dân cư

UBND xã sử dụng dữ liệu dân cư (qua liên thông) để:
- Xác nhận thông tin công dân trong TTHC (thay thế sổ hộ khẩu giấy)
- Lập danh sách hộ nghèo, đối tượng BTXH, NCC
- Lập danh sách cử tri cho bầu cử
- Báo cáo dân số hàng năm
- Hỗ trợ thống kê dân số phục vụ quy hoạch

---

## B. THAY THẾ SỔ HỘ KHẨU GIẤY — HƯỚNG DẪN CHO DÂN

### B1. Kể từ 01/7/2021: không còn sổ hộ khẩu

Người dân **KHÔNG CẦN** mang sổ hộ khẩu khi làm TTHC. Thay vào đó:
- Xuất trình **CCCD** hoặc **VNeID** (ứng dụng định danh điện tử)
- Cơ quan tiếp nhận tra cứu thông tin trực tiếp trên CSDLQGDC

**Giấy tờ thay thế sổ hộ khẩu** (khi cần xác nhận thông tin cư trú):
- **Giấy xác nhận thông tin về cư trú** (do CA xã cấp) — miễn phí, cấp ngay
- **Thông báo số định danh cá nhân và thông tin trong CSDLQGDC** (do CA xã cấp)

### B2. Xác nhận cư trú cho các TTHC phổ biến

| TTHC cần xác nhận cư trú | Cách làm mới |
|---|---|
| Đăng ký học cho con | Xuất trình CCCD + tra cứu online (hoặc xin giấy XN CA xã) |
| Đăng ký kết hôn tại xã khác | Giấy XN tình trạng hôn nhân (CC Tư pháp-HT cấp) |
| Hưởng BHYT tại địa phương | CCCD + thẻ BHYT |
| Đăng ký hộ nghèo | CA xã xác nhận thông tin qua CSDL |
| Xin cấp GCN QSDĐ | CCCD + tra cứu CSDL |

---

## C. QUẢN LÝ DÂN SỐ XÃ NGHĨA LÂM

### C1. Số liệu dân số cơ bản cần nắm

| Chỉ tiêu | Đơn vị | Ghi chú |
|---|---|---|
| Tổng số hộ gia đình | Hộ | Cập nhật từ CA xã hàng năm |
| Tổng dân số | Người | Cập nhật từ CA xã |
| Dân số theo từng xóm/làng | Người | Cần cho quy hoạch, bầu cử |
| Số trẻ em 0-5 tuổi | Người | Tiêm chủng, giáo dục mầm non |
| Số học sinh 6-15 tuổi | Người | Phổ cập giáo dục |
| Số người trong độ tuổi lao động | Người | Lao động việc làm |
| Số người ≥ 60 tuổi | Người | BTXH, BHYT người cao tuổi |
| Số người ≥ 80 tuổi không có lương | Người | Trợ cấp BTXH |

### C2. Thống kê dân số hàng năm

```
Thời điểm 01/01 hàng năm: CC VP-TK phối hợp CA xã
→ Lấy số liệu từ CSDLQGDC
→ Tổng hợp dân số theo xóm/làng
→ Báo cáo Sở Tài chính, Sở Nội vụ theo biểu mẫu
→ Đưa vào báo cáo KT-XH năm
```

---

## D. ĐỀ ÁN 06 — ỨNG DỤNG DỮ LIỆU DÂN CƯ

### D1. Đề án 06 là gì và xã được lợi gì

Đề án 06/CP (Phát triển ứng dụng dữ liệu dân cư, định danh và xác thực điện tử) giúp:
- UBND xã **không cần** yêu cầu dân photo sổ hộ khẩu nữa (đã liên thông CSDL)
- Xác minh thông tin công dân nhanh hơn qua VNeID
- Hồ sơ TTHC được số hóa, không cần nộp bản giấy trùng lặp

### D2. Triển khai Đề án 06 tại UBND xã

```
✅ Tất cả CC xã phải có tài khoản định danh điện tử (VNeID)
✅ Bộ phận một cửa (PVHCC) được cấp quyền truy cập CSDLQGDC để tra cứu
✅ Hướng dẫn người dân cài đặt và sử dụng VNeID (qua Trưởng xóm, Đoàn TN)
✅ Không yêu cầu dân nộp thêm bản photo sổ hộ khẩu khi đã có CCCD/VNeID
✅ Liên thông kết quả TTHC về CSDL quốc gia (không phải lưu hồ sơ giấy trùng)
```

---

## E. LẬP DANH SÁCH CỬ TRI CHO BẦU CỬ

### E1. Quy trình lập danh sách cử tri

```
Phân công: UBND xã lập danh sách cử tri, CA xã cung cấp dữ liệu.

① Nhận dữ liệu từ CA xã (danh sách công dân ≥ 18 tuổi có cư trú tại xã)
② Lọc loại những người không đủ điều kiện:
   - Đang chấp hành án phạt tù
   - Bị tòa tuyên không có năng lực hành vi dân sự
   - Đang bị tạm giam
③ Lập danh sách theo từng khu vực bỏ phiếu (xóm/làng)
④ Niêm yết danh sách cử tri ≥ 20 ngày trước ngày bầu cử
⑤ Tiếp nhận và giải quyết khiếu nại về danh sách cử tri trong thời hạn
⑥ Hoàn thiện danh sách → giao cho Ban bầu cử xóm
```

### E2. Bầu cử HĐND xã nhiệm kỳ 2026-2031 (đang chuẩn bị)

```
Dự kiến ngày bầu cử: 15/3/2026 hoặc thời điểm UBND tỉnh thông báo

Các mốc thời gian:
□ Thành lập Ủy ban bầu cử xã
□ Công bố ngày bầu cử và phân khu vực bỏ phiếu
□ Lập và niêm yết danh sách cử tri (≥ 20 ngày trước)
□ Tổ chức hội nghị cử tri giới thiệu ứng cử viên
□ Niêm yết danh sách ứng cử viên (≥ 10 ngày trước)
□ Tổ chức bỏ phiếu
□ Kiểm phiếu và công bố kết quả
```

---

## F. XÁC MINH THÔNG TIN CÔNG DÂN PHỤC VỤ TTHC

### F1. Những trường hợp UBND xã cần xác minh thông tin dân cư

- Xác nhận nhân thân (họ tên, ngày sinh, quê quán) phục vụ hộ tịch
- Xác nhận địa chỉ cư trú phục vụ GCN QSDĐ
- Xác nhận tình trạng hôn nhân (CC Tư pháp-HT)
- Xác nhận thân nhân liệt sĩ, NCC
- Xác nhận hộ nghèo, cận nghèo (đối chiếu với CSDL dân cư)

### F2. Cách thức xác minh

```
Cách 1: Tra cứu CSDLQGDC (qua tài khoản được cấp)
  → Nhanh nhất, chính xác nhất

Cách 2: Đề nghị CA xã xác minh
  → Khi không có quyền truy cập hoặc cần xác minh phức tạp hơn

Cách 3: Yêu cầu công dân xuất trình CCCD/VNeID
  → Đối chiếu thông tin trực tiếp tại bộ phận tiếp nhận
```

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** Luật Căn cước 2023 (thay Luật CCCD); hướng dẫn mới về liên thông CSDL; cập nhật Đề án 06; kế hoạch bầu cử 2026.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | Luật Cư trú 2020 | Bỏ sổ hộ khẩu từ 01/7/2021 | Đang áp dụng**
- Không còn sổ hộ khẩu giấy — mọi thông tin cư trú trên CSDLQGDC
- Khi dân hỏi về sổ hộ khẩu: hướng dẫn dùng CCCD/VNeID thay thế

**09/05/2026 | Bầu cử ĐBQH và HĐND nhiệm kỳ 2026-2031 | Đang chuẩn bị**
- Dự kiến bầu cử 15/3/2026 (hoặc thời điểm UBND tỉnh thông báo)
- Cần: lập ngay Ủy ban bầu cử xã, phân khu vực bỏ phiếu, lập danh sách cử tri

*(Paste kế hoạch bầu cử của UBND tỉnh Nghệ An vào đây khi ban hành)*

