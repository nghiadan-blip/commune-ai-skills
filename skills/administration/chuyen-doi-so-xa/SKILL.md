---
name: chuyen-doi-so-xa
description: "Hỗ trợ nghiệp vụ chuyển đổi số tại UBND xã Nghĩa Lâm: hạ tầng số, nền tảng và hệ thống đang vận hành, dữ liệu số và làm sạch cơ sở dữ liệu đất đai, dịch vụ công trực tuyến, khai thác VNPT iOffice, an toàn thông tin và bảo vệ dữ liệu cá nhân, quản trị Trang thông tin điện tử xã. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: chuyển đổi số, CĐS, hạ tầng số, dữ liệu số, số hóa dữ liệu đất đai, chiến dịch 90 ngày làm sạch dữ liệu, KH965, cơ sở dữ liệu quốc gia, dịch vụ công trực tuyến, Cổng DVC tỉnh, ký số, chữ ký số hết hạn, VNPT iOffice, sự cố iOffice, giao việc trên iOffice, Trang TTĐT xã, nhóm Zalo xóm, an toàn thông tin, bảo mật dữ liệu, NĐ 13/2023, Luật An ninh mạng 2025, kỹ năng số cán bộ, tập huấn CĐS, tiêu chí 7 nông thôn mới. Cũng kích hoạt với: số hóa, CSDL, hệ thống thông tin, tích hợp hệ thống, chính quyền số, QĐ 942/QĐ-TTg, QĐ 433/QĐ-TTg. KHÔNG dùng cho: kế hoạch cải cách hành chính, chỉ số PAR Index, rà soát - đơn giản hóa - công khai thủ tục hành chính, khảo sát mức độ hài lòng — các nội dung này thuộc skill `cchc-chuyen-doi-so-xa`."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Chuyển Đổi Số — Xã Nghĩa Lâm

> **Căn cứ:** Nghị quyết 52-NQ/TW | QĐ 942/QĐ-TTg (CĐS đến 2025) | QĐ 433/QĐ-TTg (CĐS DN 2026) | NĐ 13/2023/NĐ-CP (bảo vệ dữ liệu cá nhân) | QĐ 51/2025/QĐ-TTg (NTM 2026-2030 — Tiêu chí 7: KHCN & CĐS)
> **Chú ý:** CĐS là một trong 10 tiêu chí NTM 2026-2030 (Tiêu chí 7). Nghĩa Lâm cần đạt mức chỉ tiêu CĐS theo quy định của tỉnh Nghệ An.

---

## A. KIẾN TRÚC CĐS XÃ NGHĨA LÂM

### A1. Các tầng hệ thống đang vận hành

```
TẦNG 1 — HẠ TẦNG SỐ
  ├── Mạng LAN nội bộ UBND xã
  ├── Đường truyền Internet (VNPT/Viettel)
  ├── Máy tính làm việc CC (phủ 100% CB-CC)
  └── Máy in, scan, thiết bị ngoại vi

TẦNG 2 — NỀN TẢNG SỐ
  ├── VNPT iOffice (VB điện tử, ký số, giao việc)
  ├── Cổng DVC tỉnh Nghệ An (tiếp nhận TTHC trực tuyến)
  ├── Hệ thống địa chính số (quản lý đất đai)
  └── Phần mềm hộ tịch điện tử

TẦNG 3 — DỮ LIỆU SỐ
  ├── Cơ sở dữ liệu đất đai (đang làm sạch — KH965)
  ├── Dữ liệu dân số (kết nối CSDL quốc gia)
  ├── Dữ liệu hộ nghèo, hộ cận nghèo
  └── Dữ liệu tài sản công, công trình

TẦNG 4 — DỊCH VỤ SỐ CHO DÂN
  ├── Trang TTĐT xã (công khai thông tin)
  ├── DVC trực tuyến qua Cổng DVC tỉnh
  ├── Nhóm Zalo 13 xóm (thông tin nhanh)
  └── Chatbot / AI tư vấn (đang nghiên cứu)
```

### A2. Mục tiêu CĐS theo NTM 2026-2030 (Tiêu chí 7)

Nghĩa Lâm cần đạt (mức nhóm 2 do tỉnh Nghệ An quy định cụ thể):
- Tỷ lệ hồ sơ TTHC trực tuyến: ≥ 30% (xem mức tỉnh quy định)
- Tỷ lệ CB-CC có chữ ký số: 100%
- Trang TTĐT xã hoạt động, cập nhật thường xuyên
- Dữ liệu đất đai cơ bản được số hóa, làm sạch
- Mô hình kinh tế số nông thôn (OCOP trực tuyến, thương mại điện tử)

### A3. Bảng phân công quản trị hệ thống

*(chuyển từ skill `cchc-chuyen-doi-so-xa` ngày 24/8/2026)*

| Hệ thống | Chức năng | Đơn vị quản lý |
|---|---|---|
| **VNPT iOffice** | Gửi nhận VB, ký số, theo dõi nhiệm vụ | CC VP-TK quản trị |
| **Cổng DVC tỉnh** | Tiếp nhận hồ sơ trực tuyến | CC VP-TK + CC chuyên môn |
| **Trang TTĐT xã** | Công khai thông tin, TTHC | CC VP-TK cập nhật |
| **Hệ thống địa chính** | Quản lý hồ sơ đất đai | CC Địa chính |
| **Phần mềm hộ tịch** | Đăng ký hộ tịch | CC Tư pháp-HT |

---

## B. CHIẾN DỊCH 90 NGÀY LÀM SẠCH DỮ LIỆU ĐẤT ĐAI (KH965)

### B1. Mục tiêu chiến dịch

Làm sạch và chuẩn hóa toàn bộ dữ liệu địa chính của 4 xã cũ sau sáp nhập vào Nghĩa Lâm, đưa vào hệ thống CSDL đất đai tỉnh Nghệ An.

### B2. Các lỗi dữ liệu cần xử lý

```
Nhóm lỗi thường gặp trong CSDL đất đai sau sáp nhập:
① Trùng thửa (2 hồ sơ cùng thửa đất, khác chủ)
② Sai diện tích (số liệu GCN ≠ đo đạc thực tế)
③ Thiếu tọa độ (hồ sơ cũ không có tọa độ địa lý)
④ Sai thông tin chủ hộ (đã chết, đã chuyển nhượng chưa cập nhật)
⑤ Chưa cập nhật biến động (thừa kế, tặng cho, chuyển nhượng chưa đăng ký)
⑥ Không khớp giữa sổ mục kê và bản đồ địa chính
⑦ Đất thực tế là vườn, hồ sơ ghi là đất lúa (sai mục đích SDĐ)
```

### B3. Quy trình xử lý từng lỗi

```
CC Địa chính rà soát từng thửa đất
    ↓
Phân loại lỗi → lập danh sách ưu tiên xử lý
    ↓
    ├── Lỗi có thể tự xử lý tại xã:
    │     (sai tên chủ hộ, thiếu số thửa, sai diện tích nhỏ)
    │     → Cập nhật trực tiếp trên phần mềm địa chính
    │     → Lập biên bản đính chính → lưu hồ sơ
    │
    └── Lỗi cần Sở NN&MT can thiệp:
          (tranh chấp, sai tọa độ lớn, chồng lấn quy hoạch)
          → Lập hồ sơ báo cáo Sở NN&MT theo KH965
          → Chờ hướng dẫn xử lý
    ↓
Cập nhật CSDL → báo cáo tiến độ theo KH965
```

### B4. Báo cáo tiến độ KH965

Báo cáo định kỳ gửi Sở NN&MT Nghệ An:
- Tuần: cập nhật số thửa đã xử lý / tổng số thửa cần xử lý
- Tháng: báo cáo tổng hợp kết quả, vướng mắc, đề xuất

---

## C. VNPT IOFFICE — KHAI THÁC NÂNG CAO

### C1. Các tính năng thường bị bỏ sót

| Tính năng | Mục đích | Cách dùng |
|---|---|---|
| **Giao việc và theo dõi tiến độ** | Phân công, đôn đốc nhiệm vụ | CT giao → CC nhận → cập nhật trạng thái |
| **Phiếu trình ký điện tử** | Thay phiếu trình giấy | Đính kèm dự thảo VB → trình CT duyệt online |
| **Lịch công tác** | Đồng bộ lịch tuần | Nhập lịch → tự hiển thị trên Trang TTĐT |
| **Báo cáo thống kê VB** | Đánh giá hiệu quả xử lý | Xuất báo cáo tháng → PAR Index |
| **Thông báo đẩy (push notification)** | Nhắc việc tồn đọng | Cài app iOffice mobile trên điện thoại |

### C2. Chỉ tiêu khai thác iOffice hàng tháng

```
✅ Tỷ lệ VB đến-đi qua iOffice: ≥ 95%
✅ Thời gian xử lý VB bình quân: ≤ 2 ngày
✅ Tỷ lệ VB có ký số: 100% (trừ VB mật)
✅ Tỷ lệ nhiệm vụ được giao qua hệ thống: ≥ 80%
✅ Cập nhật lịch công tác tuần: đúng hạn thứ 6 hàng tuần
```

### C3. Xử lý sự cố iOffice thường gặp

*(chuyển từ skill `cchc-chuyen-doi-so-xa` ngày 24/8/2026)*

| Sự cố | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| Không gửi được VB | Chưa ký số hoặc chữ ký hết hạn | Liên hệ VNPT Nghệ An gia hạn chữ ký |
| VB bị trả lại | Thiếu thành phần hồ sơ | Kiểm tra lại checklist trước khi gửi |
| Không nhận được thông báo | Cài đặt thông báo bị tắt | Vào Cài đặt → Bật thông báo |
| Đăng nhập thất bại | Sai mật khẩu hoặc tài khoản | Liên hệ quản trị viên (CC VP-TK Thọ) |

---

## D. DVC TRỰC TUYẾN — TĂNG TỶ LỆ SỬ DỤNG

### D1. TTHC xã đang có trên Cổng DVC tỉnh Nghệ An

Kiểm tra và đảm bảo các TTHC sau đang hoạt động ở mức độ 3-4:
- Đăng ký khai sinh, khai tử, kết hôn
- Chứng thực bản sao, chữ ký
- Xác nhận hộ khẩu, hộ tịch
- Đề nghị cấp GCN QSDĐ (một số trường hợp)
- Đăng ký biến động đất đai

### D2. Vận động người dân dùng DVC trực tuyến

```
Cách tiếp cận hiệu quả với người dân nông thôn:
① Hướng dẫn trực tiếp tại Bộ phận một cửa (1-2 lần/người)
② Nhờ Trưởng xóm hướng dẫn qua nhóm Zalo xóm
③ Tập huấn kỹ năng số cho người dân (phối hợp Đoàn TN, Hội PN)
④ Dán hướng dẫn QR code tại trụ sở UBND xã
⑤ Miễn giảm thời gian chờ cho hồ sơ trực tuyến (khuyến khích)

Nhóm đối tượng ưu tiên vận động:
- Thanh niên: tiếp cận nhanh, dễ hướng dẫn
- Hộ kinh doanh: có nhu cầu TTHC thường xuyên
- Trưởng xóm: nhân lên toàn xóm
```

---

## E. AN TOÀN THÔNG TIN VÀ BẢO VỆ DỮ LIỆU CÁ NHÂN

### E1. Quy định bắt buộc (NĐ 13/2023/NĐ-CP)

```
Dữ liệu cá nhân của người dân mà xã lưu trữ (tên, số CCCD, địa chỉ,
thông tin sức khỏe, tình trạng kinh tế...) phải:

✅ Chỉ thu thập khi có căn cứ pháp lý (thực hiện TTHC, quản lý nhà nước)
✅ Không chia sẻ ra ngoài khi chưa được phép
✅ Bảo mật tránh lộ lọt (đặt mật khẩu máy tính, khóa tủ hồ sơ)
✅ Xóa / hủy khi hết thời hạn lưu trữ theo quy định
✅ Cán bộ không được sử dụng dữ liệu dân vào mục đích cá nhân
```

### E2. Nguyên tắc an toàn thông tin tại UBND xã

```
① Không mở email / link lạ từ người không quen
② Không cắm USB/ổ cứng không rõ nguồn gốc vào máy tính công vụ
③ Đặt mật khẩu máy tính, đổi định kỳ 3 tháng/lần
④ Không lưu tài liệu công vụ trên máy cá nhân / điện thoại cá nhân
⑤ Khi phát hiện sự cố bảo mật: báo ngay CC VP-TK và VNPT Nghệ An
```

---

## F. TRANG THÔNG TIN ĐIỆN TỬ XÃ — QUẢN TRỊ

### F1. Nội dung phải cập nhật định kỳ

| Nội dung | Tần suất | Người phụ trách |
|---|---|---|
| Tin tức hoạt động UBND xã | ≥ 2 tin/tuần | CC VP-TK |
| Lịch công tác tuần lãnh đạo | Thứ 6 hàng tuần | CC VP-TK |
| Thông báo, kết luận họp | Trong 2 ngày sau họp | CC VP-TK |
| Danh mục TTHC + biểu mẫu | Khi có thay đổi | CC VP-TK + CC chuyên môn |
| Kết quả công khai ngân sách | Định kỳ 3/6/9 tháng và cả năm | CC Kế toán |
| Số liệu KT-XH tháng | Sau khi gửi báo cáo lên tỉnh | CC VP-TK |
| Thông tin dự án đầu tư công | Khi khởi công/hoàn thành | CC Địa chính |

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** Tiêu chí 7 NTM 2026-2030 (KH&CN + CĐS) — mức cụ thể tỉnh Nghệ An quy định; QĐ mới về CĐS xã; hướng dẫn KH965 giai đoạn 2.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | QĐ 433/QĐ-TTg ngày 16/3/2026 | Đề án CĐS doanh nghiệp và nông thôn**
- Thúc đẩy thương mại điện tử nông thôn, OCOP trực tuyến
- Cần: vận động hộ sản xuất OCOP lên sàn thương mại điện tử (Shopee, Lazada)

**09/05/2026 | QĐ 51/2025/QĐ-TTg | Tiêu chí 7 NTM 2026-2030 — KH&CN và CĐS**
- Xã phải đạt chỉ tiêu CĐS theo mức nhóm 2 (do tỉnh Nghệ An quy định chi tiết)
- Cần: xin hướng dẫn cụ thể từ Sở NN&MT Nghệ An về mức đạt tiêu chí 7

**09/05/2026 | QĐ 433/QĐ-TTg ngày 16/3/2026 | Đề án CĐS doanh nghiệp và nông thôn**
- Thúc đẩy OCOP, sản phẩm nông thôn lên sàn thương mại điện tử
- → Nghĩa Lâm: vận động hộ sản xuất (cam, chè, mật ong... vùng Phủ Quỳ) đăng ký bán online

**09/05/2026 | Số hóa CSDL đất đai toàn quốc — hạn Quý II/2026**
- Chính phủ chỉ đạo hoàn thành số hóa, làm sạch CSDL đất đai toàn quốc trong Quý II/2026
- Nghĩa Lâm: đẩy nhanh KH965, ưu tiên xử lý trùng thửa và sai diện tích trước hạn

**09/05/2026 | Luật An ninh mạng 2025 | HLực 01/7/2026 — còn ~52 ngày**
- Bổ sung quy định bảo vệ an toàn thông tin cho cơ quan nhà nước
- → Rà soát: mật khẩu máy tính CC, phân quyền truy cập hệ thống iOffice, backup dữ liệu

