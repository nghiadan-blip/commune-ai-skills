---
name: tai-chinh-ngan-sach-xa
description: "Hỗ trợ toàn bộ nghiệp vụ tài chính, ngân sách, đầu tư công tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi hỏi về: lập dự toán ngân sách, phân bổ ngân sách, quyết toán ngân sách, thu chi ngân sách xã, vượt thu, tăng thu, ngân sách bổ sung, quỹ dự phòng, đầu tư công, phê duyệt dự án đầu tư, mua sắm tài sản, quản lý tài sản công, kiểm soát chi, kho bạc nhà nước, chương trình MTQG. Cũng kích hoạt với: NSNN, dự toán, quyết toán, chi thường xuyên, chi đầu tư, nguồn thu, ngân sách xã, kết dư ngân sách, Luật NSNN 89/2025, NĐ 125/2025, NĐ 127/2025, Sở Tài chính, Kho bạc, đầu tư phát triển, quyết định đầu tư, nợ XDCB, MTQG, QĐ 41/2026/QĐ-UBND Nghệ An, thẩm quyền phê duyệt chủ trương mua sắm, ngưỡng 500 triệu, thủ trưởng đơn vị sử dụng ngân sách cấp xã, NĐ 104/2026, chi thường xuyên Điều 40 Luật NSNN."
---


## v0.8 Migration Guard

- Purpose: operate only within ngân sách, tài sản công và quản lý tài chính xã workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Tài Chính — Ngân Sách — Đầu Tư Công Xã Nghĩa Lâm

> Khung pháp lý: Luật NSNN 89/2025/QH15 | NĐ 125/2025 | NĐ 127/2025 | NĐ 104/2026/NĐ-CP | Luật Đầu tư công 2024 | NQ 12/2025/NQ-HĐND và **QĐ 41/2026/QĐ-UBND** tỉnh Nghệ An

---

## A. CẤU TRÚC NGÂN SÁCH XÃ

### A1. Nguồn thu

Thu 100% ngân sách xã hưởng: Thuế môn bài từ hộ kinh doanh; lệ phí trước bạ nhà đất (phần phân cấp); phí, lệ phí thu tại xã; thu từ cho thuê đất công ích; thu từ đấu giá tài sản công; đóng góp tự nguyện.

Thu bổ sung từ UBND tỉnh: Bổ sung cân đối ngân sách (ổn định theo chu kỳ 3-5 năm); bổ sung có mục tiêu; bổ sung từ Chương trình MTQG (giảm nghèo, NTM, DTTS).

Kết dư năm trước chuyển sang.

### A2. Nhiệm vụ chi

Chi thường xuyên: Lương, phụ cấp cán bộ công chức xã; hoạt động HĐND, UBND, MTTQ, đoàn thể; quản lý nhà nước các lĩnh vực; các chương trình MTQG phần chi thường xuyên; mua sắm, sửa chữa nhỏ.

Chi đầu tư phát triển: Xây dựng công trình hạ tầng nông thôn; mua sắm tài sản cố định giá trị lớn; các dự án đầu tư theo phê duyệt.

---

## B. LỊCH NGÂN SÁCH HẰNG NĂM

| Thời điểm | Việc UBND xã phải làm |
|---|---|
| Trước 15/7 | Xây dựng dự toán thu-chi năm N+1 |
| Trước 15/8 | Gửi dự toán lên UBND tỉnh qua Sở Tài chính |
| Tháng 11-12 | HĐND tỉnh quyết định + phân bổ cho xã |
| Tháng 12 | HĐND xã thông qua dự toán ngân sách xã năm N+1 |
| Trước 31/12 | CT UBND xã ban hành QĐ giao dự toán cho đơn vị |
| Tháng 6 | HĐND xã họp sơ kết, điều chỉnh dự toán nếu cần |
| Trước 31/1 năm N+2 | Khóa sổ quyết toán |
| Trước 31/3 năm N+2 | Gửi báo cáo quyết toán lên UBND tỉnh |
| Trước 30/6 năm N+2 | HĐND xã phê chuẩn quyết toán |

---

## C. THẨM QUYỀN QUYẾT ĐỊNH NGÂN SÁCH

| Nội dung | Thẩm quyền |
|---|---|
| Thông qua dự toán ngân sách xã | HĐND xã |
| Phê chuẩn quyết toán ngân sách xã | HĐND xã |
| Điều chỉnh dự toán lớn giữa năm | HĐND xã |
| Phân bổ, giao dự toán cho các đơn vị | UBND xã |
| Chi thường xuyên trong dự toán được duyệt | CT UBND xã |
| Phê duyệt chủ trương + dự kiến kinh phí mua sắm **dưới 500 triệu/nhiệm vụ** | **Thủ trưởng cơ quan, đơn vị sử dụng NS cấp xã** (khoản 4 Điều 3 QĐ 41/2026) |
| Phê duyệt chủ trương + dự kiến kinh phí mua sắm **từ 500 triệu/nhiệm vụ trở lên** | **UBND cấp xã** (khoản 3 Điều 3 QĐ 41/2026) |
| Phê duyệt chủ trương + chi phí sửa chữa, cải tạo, xây mới hạng mục công trình trong dự án đã đầu tư | **UBND cấp xã** — mọi mức giá trị (khoản 2 Điều 5 QĐ 41/2026) |
| Phê duyệt dự kiến chi phí hoạt động quy hoạch | **UBND cấp xã** (khoản 2 Điều 4 QĐ 41/2026) |
| Quyết định đầu tư CNTT < 5 tỷ | CT UBND xã (NQ 12/2025/NQ-HĐND) |
| Sử dụng vượt thu, tăng thu | BTV ĐU xem xét → HĐND xã quyết định |

---

## D. ĐẦU TƯ CÔNG — THẨM QUYỀN VÀ QUY TRÌNH

### D1. Phân cấp thẩm quyền

| Quy mô dự án | Thẩm quyền quyết định đầu tư |
|---|---|
| Nhóm C: < 45 tỷ đồng | UBND tỉnh (xã đề xuất, tổ chức thực hiện) |
| Dự án cấp xã (phân cấp tỉnh) | HĐND xã thông qua chủ trương + CT UBND xã quyết định |
| Mua sắm, sửa chữa nhỏ | CT UBND xã (trong dự toán được duyệt) |
| CNTT chi thường xuyên < 5 tỷ | CT UBND xã (NQ 12/2025/NQ-HĐND) |

### D2. Quy trình phê duyệt dự án

Xác định nhu cầu → Lập Báo cáo đề xuất chủ trương → BTV ĐU cho ý kiến (dự án > 3 tỷ) → HĐND xã thông qua chủ trương → Thuê tư vấn lập báo cáo KT-KT → Thẩm định → CT UBND xã ban hành QĐ phê duyệt → Lựa chọn nhà thầu → Ký hợp đồng, thi công → Nghiệm thu, quyết toán → Bàn giao đưa vào sử dụng.

### D3. Sai phạm thường gặp cần tránh

- Thi công rồi mới lập thủ tục → vi phạm Luật Đầu tư công
- Tách nhỏ dự án để tránh đấu thầu → vi phạm pháp luật đấu thầu
- Không lấy ý kiến BTV với dự án > 3 tỷ → vi phạm Quy chế Đảng ủy
- Không công khai thông tin dự án → vi phạm minh bạch

---

## E. SỬ DỤNG VƯỢT THU — TĂNG THU

Nguyên tắc sử dụng vượt thu theo thứ tự ưu tiên (Điều 59 Luật NSNN):
1. Trả nợ gốc và lãi vay (nếu có)
2. Bổ sung quỹ dự trữ tài chính (tối đa 25% số tăng thu)
3. Tăng chi trả nợ XDCB
4. Bổ sung chi đầu tư phát triển
5. Chi thực hiện một số chính sách, nhiệm vụ quan trọng

Quy trình: UBND xã trình HĐND xã phương án → BTV ĐU xem xét trước → HĐND xã thông qua → UBND xã ban hành QĐ phân bổ.

---

## F. QUẢN LÝ TÀI SẢN CÔNG (NĐ 127/2025)

UBND xã quản lý: Trụ sở, phương tiện, thiết bị được giao; nhà văn hóa xóm, công trình hạ tầng; đất và tài sản trên đất được giao cho UBND xã.

Nguyên tắc: Lập danh mục, theo dõi đầy đủ; kiểm kê hằng năm (trước 31/12); không tự ý bán, chuyển nhượng; sửa chữa theo kế hoạch được phê duyệt.

---

## G. KIỂM SOÁT CHI — KHO BẠC NHÀ NƯỚC

Điều kiện để chi ngân sách: Có trong dự toán được phê duyệt + đúng chế độ, định mức + đủ hồ sơ chứng từ + thủ trưởng đơn vị phê duyệt.

Chứng từ cơ bản: Giấy rút dự toán/lệnh chi; hợp đồng (nếu mua sắm); hóa đơn, biên bản nghiệm thu; bảng lương; quyết định phê duyệt.

---

## H. LƯU Ý ĐẶC BIỆT NGHĨA LÂM

1. Xã mới 01/7/2025 — ngân sách tích hợp từ 4 xã cũ. UBND tỉnh ban hành QĐ riêng về phân bổ ngân sách chuyển tiếp.

2. Nợ XDCB kế thừa ~17,5 tỷ đồng từ cấp huyện cũ — đang trình UBND tỉnh phê duyệt phương án xử lý theo Luật 72/2025 (trách nhiệm thuộc tỉnh trong mô hình 2 cấp).

3. Chương trình MTQG (giảm nghèo, NTM, DTTS) tổng ~8.334,65 triệu đồng/năm — quản lý theo QĐ riêng của UBND tỉnh.

4. Quy mô dân số lớn (~30.000 dân) — nhu cầu chi lớn hơn xã thông thường. Cần bám sát kế hoạch đầu tư công trung hạn của tỉnh phân bổ cho Nghĩa Lâm.

---

## I. NĐ 104/2026/NĐ-CP — CHI THƯỜNG XUYÊN CHO NHIỆM VỤ ĐẶC THÙ

> NĐ 104/2026/NĐ-CP ngày 31/3/2026 — Quy định việc lập dự toán, quản lý, sử dụng và quyết toán chi thường xuyên để thực hiện các nhiệm vụ quy định tại Điều 40 Luật NSNN 89/2025.

### I1. 6 nhiệm vụ được dùng chi thường xuyên (Điều 1)

| STT | Nhiệm vụ | Ghi chú |
|---|---|---|
| 1 | **Bồi thường, hỗ trợ, TĐC khi thu hồi đất, trưng dụng đất; GPMB** | Phổ biến nhất tại xã |
| 2 | Chi phí chuẩn bị, phê duyệt dự án đầu tư công ODA | Ít gặp ở cấp xã |
| 3 | **Lập, thẩm định, phê duyệt báo cáo tiền khả thi, chủ trương đầu tư; quyết định đầu tư dự án** | Chuẩn bị đầu tư từ chi TX |
| 4 | **Mua sắm, sửa chữa, cải tạo, nâng cấp tài sản, thiết bị; thuê hàng hóa, dịch vụ; sửa chữa, nâng cấp hạng mục công trình trong dự án đã xây dựng** | Phổ biến tại xã |
| 5 | Hoạt động quy hoạch | Quy hoạch SDĐ cấp xã |
| 6 | Các nhiệm vụ cần thiết khác | Phát sinh đột xuất trong năm |

**KHÔNG áp dụng NĐ 104 cho:** Thiên tai, dịch bệnh, bất khả kháng (áp dụng NĐ khác); nhiệm vụ đã nằm trong vốn đầu tư công; bảo dưỡng sửa chữa thông thường không thay đổi công năng; mua xe ô tô.

### I2. Nguyên tắc cốt lõi (Điều 4)

1. **Không trùng lắp** với nhiệm vụ đã bố trí trong kế hoạch đầu tư công trung hạn
2. **Cần thực hiện ngay** trong năm ngân sách để đảm bảo hoạt động thường xuyên
3. **Phải được cấp có thẩm quyền phê duyệt** chủ trương và dự kiến kinh phí trước khi thực hiện
4. Sửa chữa, cải tạo, nâng cấp, xây dựng mới hạng mục công trình: tối đa **không quá 20 tỷ đồng/nhiệm vụ**

### I3. Chi GPMB từ chi thường xuyên (Điều 5-9)

Khi UBND xã thực hiện thu hồi đất, bồi thường, GPMB:

**Nội dung chi được dùng chi thường xuyên:**
- Chi hỗ trợ theo NĐ 88/2024 (sửa đổi bởi NĐ 226/2025): hỗ trợ di chuyển, ổn định đời sống, chuyển đổi nghề...
- Chi phí tổ chức thực hiện GPMB (chi phí Ban bồi thường, kiểm đếm, tuyên truyền...)

**Quy trình:**
1. Cấp có thẩm quyền phê duyệt quyết định đầu tư (có xác định kinh phí chi TX cho GPMB)
2. Hàng năm: Chủ đầu tư lập dự toán chi TX cho GPMB, gửi lên tổng hợp
3. Sau khi được giao dự toán: triển khai thực hiện chi trả
4. Quyết toán năm + quyết toán GPMB hoàn thành trình cấp có thẩm quyền phê duyệt

### I4. Mua sắm, sửa chữa tài sản từ chi thường xuyên (Điều 17-19)

**Thẩm quyền phê duyệt chủ trương tại địa phương:**
> **UBND tỉnh quyết định hoặc quy định thẩm quyền** quyết định phê duyệt chủ trương và dự kiến kinh phí mua sắm, sửa chữa, cải tạo, nâng cấp tài sản, thiết bị của cơ quan đơn vị thuộc địa phương (khoản 3 Điều 17).

→ Với UBND xã Nghĩa Lâm: áp dụng theo quy định phân cấp của UBND tỉnh Nghệ An.

**Thanh toán qua Kho bạc:** Theo NĐ 347/2025/NĐ-CP ngày 29/12/2025.

### I5. Sửa chữa, xây dựng mới hạng mục công trình từ chi thường xuyên (Điều 20-22)

| Mức dự toán | Thủ tục thực hiện | Thanh toán |
|---|---|---|
| **Dưới 500 triệu đồng** | Thủ trưởng đơn vị quản lý công trình tự tổ chức thực hiện | Theo NĐ 347/2025 |
| **Từ 500 triệu đến 20 tỷ đồng** | Phải lập và phê duyệt Báo cáo kinh tế-kỹ thuật đầu tư xây dựng | Theo NĐ 254/2025 |

**Quyết toán:**
- Dưới 500 triệu: tổng hợp vào quyết toán ngân sách hằng năm
- Từ 500 triệu đến 20 tỷ: quyết toán hằng năm + quyết toán dự án hoàn thành

### I6. Chi chuẩn bị đầu tư từ chi thường xuyên (Điều 13-16)

Khi cần lập, thẩm định báo cáo tiền khả thi, chủ trương đầu tư, quyết định đầu tư mà dự án **chưa có trong kế hoạch đầu tư công trung hạn** → được dùng chi thường xuyên.

Yêu cầu: Phải được cấp có thẩm quyền phê duyệt trước khi thực hiện. Chi phí này sau đó được tổng hợp vào quyết toán dự án khi dự án được phê duyệt.

### I7. Nhiệm vụ cần thiết khác (khoản 4 Điều 3)

Nhiệm vụ phát sinh cần thực hiện ngay trong năm → theo **quyết định phê duyệt của Chủ tịch UBND các cấp** (đối với ngân sách địa phương).

→ CT UBND xã có thể phê duyệt "nhiệm vụ cần thiết khác" trong phạm vi chi thường xuyên ngân sách xã được giao.

---

## J. QĐ 41/2026/QĐ-UBND NGHỆ AN — THẨM QUYỀN PHÊ DUYỆT CHỦ TRƯƠNG VÀ DỰ KIẾN KINH PHÍ

> **Quyết định số 41/2026/QĐ-UBND ngày 08/7/2026** của UBND tỉnh Nghệ An — Quy định một số nội dung được giao tại Nghị định số 104/2026/NĐ-CP ngày 31/3/2026 của Chính phủ. **Hiệu lực kể từ ngày ký ban hành (08/7/2026).** Ký bởi Phó Chủ tịch UBND tỉnh Bùi Thanh An, theo đề nghị của Giám đốc Sở Tài chính tại Tờ trình số 5497/TTr-STC ngày 25/6/2026.

⚠️ **Đây là văn bản phân cấp hiện hành, thay cho việc áp dụng NQ 15/2025/NQ-HĐND.** NQ 15/2025 được ban hành để triển khai NĐ 98/2025/NĐ-CP — nghị định này đã bị NĐ 104/2026/NĐ-CP thay thế. Khi soạn văn bản mua sắm, **viện dẫn QĐ 41/2026/QĐ-UBND**; không viện dẫn NQ 15/2025 để tránh mâu thuẫn căn cứ.

### J1. Phạm vi điều chỉnh (Điều 1)

QĐ 41/2026 quy định thẩm quyền quyết định phê duyệt:
1. **Chủ trương và dự kiến kinh phí** thực hiện mua sắm, sửa chữa, cải tạo, nâng cấp tài sản, trang thiết bị; thuê hàng hóa, dịch vụ;
2. **Chủ trương và dự kiến chi phí** thực hiện sửa chữa, cải tạo, nâng cấp, mở rộng, xây dựng mới hạng mục công trình trong các dự án đã đầu tư xây dựng;
3. **Dự kiến chi phí** thực hiện hoạt động quy hoạch;

sử dụng nguồn chi thường xuyên ngân sách địa phương các cấp tỉnh Nghệ An — **bao gồm cả nguồn bổ sung từ ngân sách cấp trên**.

Căn cứ được giao: khoản 3 Điều 17; điểm b khoản 2 Điều 20; điểm b khoản 2 Điều 25 và khoản 1 Điều 27 NĐ 104/2026/NĐ-CP.

### J2. Thẩm quyền phê duyệt MUA SẮM, SỬA CHỮA TÀI SẢN, TRANG THIẾT BỊ, THUÊ HÀNG HÓA DỊCH VỤ (Điều 3)

| Khoản | Chủ thể phê duyệt | Phạm vi |
|---|---|---|
| 1 | UBND tỉnh | Nhiệm vụ của cơ quan Trung ương đóng trên địa bàn, bảo đảm từ ngân sách cấp tỉnh |
| 2 | Thủ trưởng cơ quan, đơn vị dự toán cấp I thuộc cấp tỉnh | Nhiệm vụ của cơ quan mình và các đơn vị sử dụng ngân sách trực thuộc (trừ khoản 4) |
| **3** | **UBND cấp xã** | Nhiệm vụ của các cơ quan, đơn vị cấp xã sử dụng **nguồn ngân sách cấp xã, bao gồm cả nguồn ngân sách cấp trên hỗ trợ ngân sách cấp xã** (trừ khoản 4) |
| **4** | **Thủ trưởng cơ quan, đơn vị sử dụng ngân sách cấp xã** (không gồm cơ quan trung ương đóng trên địa bàn xã) | Nhiệm vụ **của cơ quan, đơn vị mình** có mức dự kiến **DƯỚI 500 triệu đồng/nhiệm vụ** |

**Ba điểm phải nhớ:**

1. **Ngưỡng là "dưới 500 triệu", không phải "không quá 500 triệu".** Đúng 500.000.000 đồng → thuộc UBND cấp xã (khoản 3).
2. **Nguồn cấp trên hỗ trợ vẫn thuộc thẩm quyền cấp xã.** Khoản 3 nói rõ "bao gồm cả nguồn ngân sách cấp trên hỗ trợ ngân sách cấp xã" → kinh phí bổ sung có mục tiêu của tỉnh (ví dụ theo TB 282/TB-STC) KHÔNG phải xin ý kiến tỉnh để phê duyệt chủ trương.
3. **Khoản 4 gắn với "nhiệm vụ của cơ quan, đơn vị mình".** Nếu nhiệm vụ là của xã (thiết bị bàn giao cho nhiều đơn vị, xã giữ dự toán), thì thủ trưởng cơ quan là **Chủ tịch UBND xã**; nếu dự toán đã giao cho một đơn vị sự nghiệp trực thuộc và nhiệm vụ là của đơn vị đó, thì thủ trưởng đơn vị đó phê duyệt.

### J3. Thẩm quyền phê duyệt HOẠT ĐỘNG QUY HOẠCH (Điều 4)

| Khoản | Chủ thể | Phạm vi |
|---|---|---|
| 1 | Thủ trưởng đơn vị dự toán cấp I thuộc cấp tỉnh | Nhiệm vụ của cơ quan mình và đơn vị trực thuộc |
| **2** | **UBND cấp xã** | Nhiệm vụ của các cơ quan, đơn vị cấp xã sử dụng nguồn NS cấp xã, **bao gồm cả nguồn cấp trên hỗ trợ** |

→ **Không có ngoại lệ theo ngưỡng tiền.** Mọi hoạt động quy hoạch từ chi thường xuyên đều do UBND cấp xã phê duyệt.

### J4. Thẩm quyền phê duyệt SỬA CHỮA, CẢI TẠO, NÂNG CẤP, MỞ RỘNG, XÂY DỰNG MỚI HẠNG MỤC CÔNG TRÌNH trong dự án đã đầu tư (Điều 5)

| Khoản | Chủ thể | Phạm vi |
|---|---|---|
| 1 | Thủ trưởng đơn vị dự toán cấp I thuộc cấp tỉnh | Nhiệm vụ của cơ quan mình và đơn vị trực thuộc |
| **2** | **UBND cấp xã** | Nhiệm vụ của các cơ quan, đơn vị sử dụng nguồn NS cấp xã, **bao gồm cả nguồn cấp trên hỗ trợ** |

→ **Cũng KHÔNG có ngoại lệ dưới 500 triệu.** Khác với Điều 3 (mua sắm tài sản), mọi việc sửa chữa, xây mới hạng mục công trình đều phải do **UBND cấp xã** phê duyệt, kể cả giá trị nhỏ. Đây là điểm rất dễ nhầm.

### J5. Bảng tra nhanh — ai ký quyết định phê duyệt chủ trương?

| Tình huống tại xã Nghĩa Lâm | Người/cơ quan phê duyệt |
|---|---|
| Mua máy tính, bàn ghế cho Phòng Kinh tế, 80 triệu, NS xã | Thủ trưởng đơn vị sử dụng NS (dưới 500 triệu) |
| Mua trang thiết bị PCCC rừng 442 triệu từ nguồn tỉnh bổ sung, giao Trung tâm CƯDVC thực hiện, thiết bị bàn giao nhiều đơn vị | Nhiệm vụ của xã → **Chủ tịch UBND xã** ký với tư cách thủ trưởng cơ quan (dưới 500 triệu). Nếu xã đã giao dự toán cho Trung tâm và xác định là nhiệm vụ của Trung tâm → Người phụ trách Trung tâm |
| Mua sắm trang thiết bị 700 triệu từ NS xã | **UBND cấp xã** (khoản 3 Điều 3) |
| Sửa chữa hội trường UBND xã 200 triệu từ chi thường xuyên | **UBND cấp xã** (khoản 2 Điều 5 — không có ngoại lệ ngưỡng) |
| Lập quy hoạch chi tiết điểm dân cư, chi thường xuyên | **UBND cấp xã** (khoản 2 Điều 4) |

### J6. ĐỪNG NHẦM HAI CON SỐ 500 TRIỆU

Đây là bẫy phổ biến nhất khi soạn hồ sơ mua sắm:

| Ngưỡng | Ý nghĩa | Căn cứ |
|---|---|---|
| **Dưới 500 triệu/nhiệm vụ** | Ranh giới **THẨM QUYỀN PHÊ DUYỆT CHỦ TRƯƠNG** — thủ trưởng đơn vị hay UBND xã ký | Khoản 4 Điều 3 QĐ 41/2026/QĐ-UBND |
| **Không quá 500 triệu/gói thầu** | Ranh giới **HÌNH THỨC LỰA CHỌN NHÀ THẦU** — có được chỉ định thầu hay phải chào hàng cạnh tranh | Khoản 4 Điều 78 NĐ 214/2025/NĐ-CP |

Hai ngưỡng trùng con số nhưng khác bản chất và khác cả cách tính (một bên "dưới", một bên "không quá"). Trong một hồ sơ phải xác định riêng từng ngưỡng.

### J7. Trách nhiệm và điều khoản thi hành (Điều 6, Điều 7)

- Thủ trưởng các cơ quan, đơn vị các cấp và **UBND cấp xã chịu trách nhiệm phê duyệt theo thẩm quyền**, đề xuất phê duyệt đúng nguyên tắc, trình tự, thủ tục và các nội dung khác quy định tại NĐ 104/2026/NĐ-CP.
- QĐ 41/2026 chỉ phân định **AI phê duyệt**; **TRÌNH TỰ, THỦ TỤC** vẫn theo NĐ 104/2026/NĐ-CP, và **LỰA CHỌN NHÀ THẦU** theo Luật Đấu thầu 2023 và NĐ 214/2025/NĐ-CP.
- QĐ 41/2026 không có điều khoản bãi bỏ NQ 15/2025/NQ-HĐND, nhưng do NQ 15/2025 triển khai NĐ 98/2025 (đã bị thay thế) nên trên thực tế áp dụng QĐ 41/2026.

### J8. Kết hợp với NĐ 104/2026 — trình tự thực hiện

| Mức dự toán | Thủ tục | Quyết toán |
|---|---|---|
| Mua sắm tài sản, thiết bị bất kỳ mức nào | Phê duyệt chủ trương + dự kiến kinh phí → lập dự toán → thẩm định → phê duyệt → lựa chọn nhà thầu | Tổng hợp vào quyết toán ngân sách hằng năm |
| Sửa chữa, xây hạng mục công trình **dưới 500 triệu** | Thủ trưởng đơn vị quản lý công trình tự tổ chức thực hiện (NĐ 347/2025 về thanh toán) | Quyết toán ngân sách hằng năm |
| Sửa chữa, xây hạng mục công trình **500 triệu → 20 tỷ** | Phải lập và phê duyệt Báo cáo kinh tế - kỹ thuật đầu tư xây dựng (NĐ 254/2025) | Quyết toán hằng năm + quyết toán dự án hoàn thành |
| **Trên 20 tỷ** | Không được dùng chi thường xuyên → chuyển sang đầu tư công | Theo Luật Đầu tư công |

### J9. Nguồn bổ sung có mục tiêu — lưu ý riêng

- Nguồn bổ sung có mục tiêu từ ngân sách tỉnh (thông báo qua Sở Tài chính) **vẫn thuộc thẩm quyền phê duyệt của cấp xã** theo khoản 3 và khoản 4 Điều 3 QĐ 41/2026.
- Trước khi chi, UBND xã **phải ban hành quyết định phân bổ, giao bổ sung dự toán** cho đơn vị sử dụng ngân sách — nếu thiếu bước này, khoản chi bị coi là chi ngoài dự toán.
- **Phải sử dụng đúng mục đích ghi trong thông báo bổ sung.** Ví dụ: Thông báo số 282/TB-STC ngày 05/6/2026 giới hạn mục đích là "phòng, chống cháy rừng, cứu hộ, cứu nạn" — không được mua thiết bị phục vụ nhiệm vụ khác.
- Phải giải ngân trong niên độ ngân sách; không hết phải làm thủ tục chuyển nguồn hoặc hoàn trả theo Luật NSNN.

---

## K. LỊCH SỬ VĂN BẢN — THAM CHIẾU

| Văn bản | Tình trạng | Ghi chú |
|---|---|---|
| NĐ 98/2025/NĐ-CP | Đã bị thay thế | Bởi NĐ 104/2026/NĐ-CP ngày 31/3/2026 |
| NQ 15/2025/NQ-HĐND ngày 05/9/2025 | Không còn là căn cứ áp dụng | Ban hành để triển khai NĐ 98/2025; nay áp dụng QĐ 41/2026/QĐ-UBND |
| NĐ 24/2024/NĐ-CP; NĐ 17/2025/NĐ-CP | Đã bị thay thế | Bởi NĐ 214/2025/NĐ-CP ngày 04/8/2025 |
| Luật NSNN 83/2015/QH13 | Hết hiệu lực | Bởi Luật NSNN 89/2025/QH15 |
| Luật Đầu tư công 39/2019/QH14 | Hết hiệu lực | Bởi Luật Đầu tư công 58/2024/QH15 |

> Khi soạn văn bản, tuyệt đối không viện dẫn các văn bản ở cột "đã bị thay thế / hết hiệu lực".
