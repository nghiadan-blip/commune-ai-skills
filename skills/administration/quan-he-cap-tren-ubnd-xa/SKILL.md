---
name: quan-he-cap-tren-ubnd-xa
description: "Hỗ trợ nghiệp vụ quan hệ giữa UBND xã Nghĩa Lâm với UBND tỉnh Nghệ An và các Sở, ngành trong mô hình chính quyền 2 cấp từ 01/7/2025. Sử dụng skill này BẮT BUỘC khi hỏi về: báo cáo định kỳ lên tỉnh, xin ý kiến cấp trên, trình phê duyệt, phối hợp với sở ngành, xin hướng dẫn từ sở, báo cáo đột xuất, kênh liên hệ với tỉnh, văn bản gửi lên tỉnh, tỉnh chỉ đạo, ủy quyền từ tỉnh xuống xã, xã báo cáo ai, xã hỏi ai, quy trình trình tỉnh, Sở Nội vụ, Sở Tài chính, Sở NN&MT, Sở Tư pháp, Sở Xây dựng, Ban tiếp công dân tỉnh. Cũng kích hoạt với: báo cáo KT-XH tháng quý năm, báo cáo AN-TT, báo cáo tiếp công dân, báo cáo tài chính, báo cáo đất đai, kế hoạch đầu tư, dự án đầu tư trình tỉnh, xin chủ trương tỉnh, tờ trình UBND tỉnh."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Quan Hệ UBND Xã Nghĩa Lâm Với Cấp Tỉnh — Mô Hình 2 Cấp

Từ 01/7/2025, không còn cấp huyện. UBND xã Nghĩa Lâm làm việc trực tiếp với UBND tỉnh Nghệ An và các Sở, ngành cấp tỉnh.

---

## A. NGUYÊN TẮC QUAN HỆ CẤP TỈNH — XÃ

1. UBND xã chịu sự chỉ đạo trực tiếp của UBND tỉnh Nghệ An
2. Sở, ngành hướng dẫn chuyên môn; UBND xã tự quyết trong thẩm quyền
3. Văn bản quan trọng: UBND xã gửi thẳng lên UBND tỉnh (không qua trung gian)
4. Xã có thể hỏi trực tiếp Sở chuyên ngành theo từng lĩnh vực

---

## B. ĐẦU MỐI TỈNH THEO LĨNH VỰC

| Lĩnh vực | Đầu mối tỉnh | Ghi chú |
|---|---|---|
| Đất đai, nông nghiệp, môi trường | Sở Nông nghiệp & Môi trường | Hướng dẫn ngay khi xã đề nghị (QĐ 676) |
| Tư pháp, hộ tịch, chứng thực | Sở Tư pháp | Hướng dẫn nghiệp vụ |
| Xây dựng, nhà ở | Sở Xây dựng | Hướng dẫn, kiểm tra |
| Tài chính, ngân sách | Sở Tài chính | Hướng dẫn dự toán, quyết toán |
| Nội vụ, cán bộ, NCC | Sở Nội vụ | Theo QĐ 86, 87/2025 |
| Y tế | Sở Y tế | Hướng dẫn chuyên môn Trạm y tế |
| Giáo dục | Sở GD-ĐT | Quản lý trường học |
| Thanh tra, KN-TC phức tạp | Thanh tra tỉnh + Ban TCD tỉnh | Hỗ trợ vụ việc phức tạp |
| CNTT, chuyển đổi số | Sở TT&TT | Ứng dụng CNTT |

---

## C. BÁO CÁO ĐỊNH KỲ BẮT BUỘC GỬI LÊN TỈNH

| Báo cáo | Kỳ | Thời hạn | Gửi đến |
|---|---|---|---|
| Tình hình KT-XH | Tháng | Trước ngày 25 | UBND tỉnh |
| Tình hình KT-XH | Quý | Trước ngày 20 tháng cuối quý | UBND tỉnh |
| Tình hình KT-XH | Năm | Trước 15/12 | UBND tỉnh |
| An ninh trật tự | Tháng | Trước ngày 25 | Công an tỉnh |
| Tiếp công dân, KN-TC | Tháng/Quý | Theo TT 02/2025/TT-TTCP | Thanh tra tỉnh |
| Quy hoạch, KHSDĐ | Năm | Trước 15/10 | UBND tỉnh |
| Hộ nghèo — rà soát đối tượng NCC | Năm | Trước 15/10 | Sở Nội vụ |
| Dự toán KP NCC năm sau | Năm | Trước 15/6 | Sở Nội vụ |

---

## D. BÁO CÁO ĐỘT XUẤT — BẮT BUỘC NGAY LẬP TỨC

- Vụ việc đông người, phức tạp, nguy cơ AN-TT → Báo cáo ngay CT UBND tỉnh xin chỉ đạo (CV 9270/UBND-TD)
- Thiên tai, dịch bệnh, sự cố môi trường → Sở NN&MT + UBND tỉnh
- Tai nạn lao động nghiêm trọng → Sở Nội vụ
- Vi phạm khoáng sản → Sở NN&MT

---

## E. CÁC VIỆC PHẢI XIN UBND TỈNH TRƯỚC KHI THỰC HIỆN

| Việc | Hình thức |
|---|---|
| Kế hoạch tuyển dụng CC-VC | Tờ trình → UBND tỉnh phê duyệt trước |
| Đề án vị trí việc làm, tinh giản biên chế đơn vị SN | Sở NV thẩm định → UBND tỉnh |
| Xét thăng hạng VC (đề án + chỉ tiêu) | UBND tỉnh phê duyệt trước |
| Hợp đồng công chức (khoản 1, 3 Điều 4 NĐ 173/2025) | Ý kiến thống nhất CT UBND tỉnh |
| Điều chỉnh cục bộ quy hoạch đô thị nông thôn | Tờ trình → UBND tỉnh phê duyệt |
| Cho thuê đất với tổ chức kinh tế | Tờ trình → UBND tỉnh ban hành QĐ |
| Dự án liên xã | Tờ trình → UBND tỉnh xem xét |
| Dự án đầu tư lớn từ ngân sách | BTV ĐU xã + Tờ trình UBND tỉnh |

---

## F. CẤU TRÚC TỜ TRÌNH GỬI TỈNH

Dùng khi: xin chủ trương, xin phê duyệt, xin ủy quyền, xin hướng dẫn.

Cấu trúc chuẩn:
I. SỰ CẦN THIẾT — lý do, căn cứ đề xuất
II. NỘI DUNG ĐỀ XUẤT — phương án, kiến nghị chọn phương án
III. TỔ CHỨC THỰC HIỆN — phân công, dự kiến kinh phí
IV. KIẾN NGHỊ — đề nghị UBND tỉnh / Sở [xem xét, quyết định / chỉ đạo]

Ký: TM. UBND / Chủ tịch / Nguyễn Hùng Cường
Nơi nhận: UBND tỉnh Nghệ An (b/c); Sở [liên quan]; Lưu VT

---

## G. LƯU Ý ĐẶC BIỆT — XÃ MỚI THÀNH LẬP

Nghĩa Lâm thành lập từ 01/7/2025 (NQ 1678/NQ-UBTVQH15) từ 4 xã cũ:
- Hồ sơ dở dang tại huyện Nghĩa Đàn → UBND tỉnh chỉ đạo từng trường hợp
- Vụ việc phức tạp từ 4 xã cũ để lại → xã tiếp tục xử lý hoặc báo cáo tỉnh
- Bản đồ địa chính, hồ sơ đất đai → VPĐKĐĐ tỉnh quản lý thống nhất
- Chương trình NTM, các dự án đang triển khai → UBND tỉnh tiếp tục chỉ đạo

---


---

## TÀI LIỆU THAM CHIẾU

- **`references/mau-van-ban-gui-tinh.md`** — Mẫu công văn xin ý kiến/hỏi Sở, mẫu báo cáo đột xuất, lịch báo cáo tổng hợp theo tháng, quy tắc viết văn bản gửi tỉnh, theo dõi văn bản đi-đến với tỉnh: đọc khi cần soạn văn bản gửi cấp tỉnh
