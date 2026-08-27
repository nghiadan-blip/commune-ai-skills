---
name: mot-cua-pvhcc-xa
description: "Hỗ trợ nghiệp vụ vận hành Trung tâm Phục vụ hành chính công (PVHCC) tại xã Nghĩa Lâm: tiếp nhận hồ sơ TTHC, số hóa hồ sơ, trả kết quả, phối hợp bưu điện trả kết quả tại nhà, đo lường hài lòng người dân, văn hóa công sở tại bộ phận một cửa. Dùng khi hỏi về: tiếp nhận hồ sơ TTHC, số hóa hồ sơ, trả kết quả TTHC, bộ phận một cửa, một cửa điện tử, DVC trực tuyến, thời hạn giải quyết TTHC, đôn đốc hồ sơ trễ hạn, trả kết quả qua bưu điện, khảo sát hài lòng người dân, văn hóa ứng xử tại PVHCC, quy tắc ứng xử công chức, xếp hàng điện tử, giám sát thực hiện TTHC. Kích hoạt với: HCC.TNHSTTHC, HCC.BD, HCC.HLCC, PVHCC, một cửa, hành chính công, TTHC, tiếp nhận hồ sơ, trả kết quả, số hóa, DVC trực tuyến, bưu điện, hài lòng, NĐ 61/2018, NĐ 107/2021, Cổng DVC tỉnh Nghệ An."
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


# Trung Tâm PVHCC — Một Cửa Xã Nghĩa Lâm

> **Phụ trách:** Trung tâm Phục vụ hành chính công xã Nghĩa Lâm (TT PVHCC)
> **Căn cứ:** NĐ 61/2018/NĐ-CP | NĐ 107/2021/NĐ-CP | QĐ 766/QĐ-TTg | Quy chế một cửa UBND xã Nghĩa Lâm

> 💡 **Vai trò TT PVHCC:** Là bộ mặt giao tiếp giữa UBND xã và người dân. Mọi TTHC đều tiếp nhận qua TT PVHCC — các phòng chuyên môn không trực tiếp nhận hồ sơ từ dân.

---

## 1. TỔ CHỨC VÀ NHÂN LỰC

### 1.1 Cơ cấu TT PVHCC xã Nghĩa Lâm

- **Giám đốc TT PVHCC:** CT hoặc PCT UBND xã kiêm nhiệm
- **Nhân viên tiếp nhận-trả kết quả:** CC hoặc nhân viên hợp đồng
- **Nhân viên hỗ trợ số hóa:** Kiêm nhiệm từ CC văn thư hoặc CC chuyên môn
- **Bộ phận hướng dẫn:** Đặt tại quầy tiếp nhận, hỗ trợ người dân điền mẫu

### 1.2 Giờ làm việc

- Thứ Hai – Thứ Sáu: 7h30 – 11h30 và 13h30 – 17h00
- Không nghỉ trưa nếu có người dân đến trong giờ nghỉ (ưu tiên phục vụ)
- Thứ Bảy: làm việc buổi sáng (nếu UBND xã quy định)

---

## 2. TIẾP NHẬN HỒ SƠ TTHC

### 2.1 Quy trình tiếp nhận [HCC.TNHSTTHC.01]

```
Người dân đến TT PVHCC
    ↓
Nhân viên chào hỏi, hỏi nhu cầu
    ↓
Hướng dẫn loại TTHC cần thực hiện + yêu cầu hồ sơ
    ↓
Kiểm tra hồ sơ:
    Đủ thành phần → In Giấy tiếp nhận (ghi mã hồ sơ, ngày hẹn trả)
    Chưa đủ → Phiếu yêu cầu bổ sung (ghi rõ thiếu gì, bổ sung ở đâu)
    ↓
Vào sổ + phần mềm quản lý hồ sơ
    ↓
Chuyển hồ sơ (điện tử qua iOffice + bản giấy) đến phòng chuyên môn
```

### 2.2 Nguyên tắc tiếp nhận

- **Không từ chối** tiếp nhận hồ sơ khi chưa kiểm tra đầy đủ
- **Không yêu cầu** giấy tờ ngoài danh mục công khai
- **Phải trả lời rõ ràng** lý do khi từ chối tiếp nhận (bằng Phiếu từ chối)
- **Kiểm tra thành phần**, không kiểm tra nội dung (nội dung do phòng chuyên môn kiểm tra)

### 2.3 Thời hạn giải quyết TTHC thường gặp

| Nhóm TTHC | Thời hạn | Phòng chuyên môn |
|---|---|---|
| Khai sinh, khai tử, kết hôn | 5 ngày làm việc | VP (CC Tư pháp-Hộ tịch) |
| Chứng thực bản sao | Ngay trong ngày | VP (CC Tư pháp-Hộ tịch) |
| Cấp GCN đất lần đầu | 30–45 ngày làm việc | CC Địa chính |
| Đăng ký biến động đất đai | 10–15 ngày làm việc | CC Địa chính |
| Cấp phép xây dựng nhà ở | 15 ngày làm việc | CC Địa chính-XD |
| Xác nhận hộ nghèo, chính sách | 3–5 ngày làm việc | CC VH-XH |
| BTXH (xét duyệt) | 15–30 ngày làm việc | CC VH-XH |

---

## 3. SỐ HÓA HỒ SƠ [HCC.TNHSTTHC.02]

### 3.1 Phạm vi số hóa

Theo NĐ 107/2021 và QĐ 766/QĐ-TTg, TT PVHCC thực hiện số hóa:
- **Tài liệu của công dân nộp:** Scan tại bộ phận tiếp nhận, lưu vào hệ thống
- **Kết quả giải quyết:** Scan kết quả trước khi trả cho dân, lưu hồ sơ điện tử
- **Ưu tiên số hóa:** TTHC có tần suất cao (hộ tịch, chứng thực, đất đai)

### 3.2 Thiết bị cần thiết tại TT PVHCC

- Máy scan (ít nhất 01 cái, tốt nhất có ADF)
- Máy tính kết nối mạng, truy cập được Cổng DVC tỉnh
- Máy in để in Giấy tiếp nhận, Phiếu hẹn trả
- Camera (nếu có) để giám sát giao dịch

---

## 4. TRẢ KẾT QUẢ TTHC

### 4.1 Các phương thức trả kết quả [HCC.TNHSTTHC.03]

| Phương thức | Áp dụng | Ghi chú |
|---|---|---|
| **Tại TT PVHCC** | Mặc định | Người dân đến nhận theo hẹn |
| **Qua Bưu điện** | Khi người dân đăng ký | Phối hợp VNPost giao đến tận nhà |
| **Qua DVC trực tuyến** | Kết quả có thể số hóa | Tải file kết quả trên Cổng DVC |

### 4.2 Quy trình trả kết quả [HCC.TNHSTTHC.03]

```
Nhận kết quả từ phòng chuyên môn
    ↓
Kiểm tra: kết quả đúng yêu cầu? Đủ chữ ký, dấu?
    ↓
Vào sổ theo dõi + phần mềm (đánh dấu trạng thái "Đã có kết quả")
    ↓
Thông báo cho người dân (SMS/Zalo nếu có hệ thống)
    ↓ Người dân đến nhận
Kiểm tra CCCD, đối chiếu với giấy tiếp nhận
Trả kết quả + yêu cầu ký nhận vào sổ/phần mềm
    ↓ Trả qua bưu điện
Lập danh sách gửi bưu điện → bàn giao kèm biên bản
Theo dõi xác nhận đã giao đến tay người nhận
```

### 4.3 Xử lý hồ sơ trễ hạn [HCC.TNHSTTHC.10]

```
Hệ thống cảnh báo hồ sơ sắp đến hạn (trước 2 ngày)
    ↓
TT PVHCC nhắc nhở phòng chuyên môn bằng phiếu
    ↓
Nếu trễ hạn: báo cáo Chánh VP + CT UBND xã ngay
    ↓
Thông báo cho người dân về lý do chậm + thời hạn mới
    ↓
Ghi nhận vào sổ theo dõi trễ hạn → phục vụ đánh giá CCHC
```

---

## 5. PHỐI HỢP BƯU ĐIỆN TRẢ KẾT QUẢ TẠI NHÀ

### 5.1 Quy trình phối hợp VNPost [HCC.BD]

```
Người dân đăng ký nhận kết quả qua bưu điện (tại quầy hoặc online)
    ↓
TT PVHCC tổng hợp danh sách gửi hàng ngày/tuần
    ↓
Liên hệ VNPost theo hợp đồng phối hợp
    ↓
Bàn giao kết quả + danh sách cho bưu tá + lập biên bản
    ↓
Bưu tá giao đến người dân, thu chữ ký xác nhận
    ↓
VNPost trả lại biên bản xác nhận đã giao cho TT PVHCC
    ↓
TT PVHCC cập nhật trạng thái hồ sơ
```

### 5.2 Chi phí bưu chính công ích

Theo chính sách hiện hành: người dân **không phải trả phí** khi sử dụng dịch vụ bưu chính công ích trả kết quả TTHC (Nhà nước thanh toán cho VNPost).

---

## 6. ĐO LƯỜNG HÀI LÒNG NGƯỜI DÂN

### 6.1 Các phương thức khảo sát [HCC.HLCC]

| Phương thức | Thời điểm | Cách thực hiện |
|---|---|---|
| **Thiết bị đánh giá tại chỗ** | Khi người dân nhận kết quả | Nhấn nút (rất hài lòng / hài lòng / không hài lòng) |
| **Phiếu khảo sát giấy** | Hàng tháng | Phát ngẫu nhiên cho 10–20 người dân |
| **Cổng DVC tỉnh** | Sau khi nhận kết quả online | Hệ thống gửi link khảo sát tự động |
| **Điện thoại** | Theo mẫu của Sở Nội vụ | Gọi ngẫu nhiên hàng quý |

### 6.2 Chỉ tiêu hài lòng

- **Mục tiêu CCHC:** Tỷ lệ hài lòng ≥ **90%** (xã nhóm 3)
- Hàng quý: TT PVHCC tổng hợp, báo cáo CT UBND xã
- Khi tỷ lệ hài lòng < 80%: phân tích nguyên nhân, đề xuất biện pháp cải thiện

### 6.3 Xử lý phản ánh tiêu cực

```
Nhận phản ánh/khiếu nại về thái độ CC, chậm hẹn
    ↓
Chánh VP + Giám đốc TT PVHCC xác minh
    ↓
Nếu CC có lỗi: nhắc nhở, chấn chỉnh; tái phạm → xử lý kỷ luật
    ↓
Phản hồi cho người dân phản ánh về kết quả xử lý
    ↓
Ghi nhận vào hồ sơ đánh giá CC năm
```

---

## 7. VĂN HÓA CÔNG SỞ TẠI TT PVHCC

### 7.1 Quy tắc ứng xử bắt buộc

- **Trang phục:** Lịch sự, đeo thẻ công chức/nhân viên
- **Thái độ:** Chào hỏi khi người dân đến; giải thích rõ ràng, kiên nhẫn; không nói trống không
- **Điện thoại:** Không nghe điện thoại cá nhân khi đang phục vụ dân
- **Ăn uống:** Không ăn uống tại quầy tiếp nhận trong giờ làm việc
- **Không:** Từ chối tiếp dân không có lý do; gây khó dễ; yêu cầu phong bì

### 7.2 Nguyên tắc "5 xin"

1. Xin chào khi dân đến
2. Xin lỗi khi xảy ra nhầm lẫn
3. Xin phép khi cần rời chỗ
4. Xin cảm ơn khi dân ra về
5. Xin ý kiến đánh giá của dân

---

## 8. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Tình hình giải quyết TTHC | Hàng tháng | Sở Nội vụ | Số hồ sơ, đúng hạn, trễ hạn, tỷ lệ |
| Hài lòng người dân | Hàng quý | Sở Nội vụ | Tỷ lệ hài lòng từng phương thức |
| Số hóa hồ sơ | 6 tháng/năm | Sở Nội vụ | Tỷ lệ hồ sơ được số hóa |
| Phần CCHC trong BC KTXH | Tháng/quý/năm | UBND tỉnh | Tổng hợp |

---

## 9. CÂU LỆNH MẪU

- "Người dân nộp hồ sơ đất đai thiếu 1 giấy tờ — từ chối hay nhận?"
- "Hồ sơ khai sinh đã quá 5 ngày nhưng chưa có kết quả — đôn đốc thế nào?"
- "Người dân muốn nhận kết quả tại nhà qua bưu điện — hướng dẫn?"
- "Tỷ lệ hài lòng tháng này chỉ đạt 75% — cần làm gì?"
- "CC bị phản ánh thái độ không tốt — quy trình xử lý?"
- "Tổng hợp số hồ sơ tiếp nhận tháng 5/2026 theo nhóm TTHC"
- "Soạn báo cáo tình hình giải quyết TTHC tháng 6/2026"

---

## 10. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`cchc-chuyen-doi-so-xa`** — cải cách TTHC, đơn giản hóa thủ tục, DVC trực tuyến
- **`tu-phap-ho-tich-xa`** — hộ tịch, chứng thực là TTHC nhiều nhất tại PVHCC
- **`dat-dai-xa`** — GCN, biến động đất là TTHC phức tạp nhất, cần thời gian lâu nhất
- **`van-thu-luu-tru-xa`** — số hóa hồ sơ, lưu trữ điện tử
- **`bao-cao-kt-xh-xa`** — tổng hợp kết quả CCHC, TTHC vào báo cáo KTXH
