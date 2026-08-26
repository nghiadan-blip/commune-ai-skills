---
name: tham-dinh-van-ban-ubnd-xa
description: "Thẩm định toàn diện nội dung và thể thức văn bản hành chính của UBND xã Nghĩa Lâm theo Nghị định 30/2020/NĐ-CP. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến: thẩm định văn bản, kiểm tra văn bản, rà soát văn bản, phát hiện lỗi văn bản, sửa văn bản, góp ý văn bản, xem lại văn bản trước khi ký, văn bản có đúng không, thể thức đúng chưa, căn cứ pháp lý đúng chưa, nội dung có hợp pháp không. Cũng kích hoạt khi người dùng paste hoặc upload toàn văn một văn bản hành chính và hỏi ý kiến, hoặc dùng từ: rà soát, góp ý dự thảo, chuẩn chưa, đúng không, sai chỗ nào, hoàn thiện văn bản."
---


## v0.8 Migration Guard

- Purpose: operate only within thẩm định thể thức, thẩm quyền và căn cứ văn bản UBND workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Thẩm Định Văn Bản Hành Chính UBND Xã Nghĩa Lâm
## Căn cứ: Nghị định 30/2020/NĐ-CP về công tác văn thư

---

## NGUYÊN TẮC THẨM ĐỊNH

Khi nhận được văn bản cần thẩm định, Claude thực hiện **tuần tự 5 nhóm kiểm tra** theo thứ tự ưu tiên từ cao đến thấp, sau đó xuất kết quả theo cấu trúc chuẩn.

### ⚡ BƯỚC 0 — NHẬN DIỆN TRẠNG THÁI VĂN BẢN (BẮT BUỘC TRƯỚC KHI THẨM ĐỊNH)

Trước khi kiểm tra lỗi, Claude **phải xác định** văn bản đang ở trạng thái nào:

| Dấu hiệu trong văn bản | Trạng thái | Cách xử lý |
|---|---|---|
| Số hiệu để trống: `Số: /QĐ-UBND` | **Dự thảo chưa phát hành** | Bỏ qua lỗi 1 và 4 (xem bên dưới) |
| Ngày tháng để trống: `ngày tháng năm` | **Dự thảo chưa phát hành** | Bỏ qua lỗi 1 và 4 (xem bên dưới) |
| Có chữ "DỰ THẢO" hoặc "DRAFT" trong văn bản | **Dự thảo chưa phát hành** | Bỏ qua lỗi 1 và 4 (xem bên dưới) |
| Số hiệu và ngày tháng đều có đầy đủ | **Văn bản đã/sắp phát hành** | Kiểm tra đầy đủ tất cả lỗi |

**QUY TẮC DỰ THẢO — BỎ QUA 2 LOẠI LỖI SAU:**

- **Lỗi 1 — Số hiệu bỏ trống** (`Số: /QĐ-UBND`): Đây là **thông lệ bình thường** với văn bản dự thảo chưa phát hành — số hiệu sẽ điền khi ký chính thức. **KHÔNG báo lỗi.**
- **Lỗi 4 — Ngày tháng bỏ trống** (`ngày tháng năm`): Đây là **thông lệ bình thường** với văn bản dự thảo chưa phát hành — ngày ký sẽ điền khi ban hành. **KHÔNG báo lỗi.**

> Khi xác định là dự thảo, ghi chú ngắn đầu kết quả: `📋 Văn bản dự thảo — bỏ qua kiểm tra số hiệu và ngày tháng`

### Cấu trúc đầu ra bắt buộc

```
## KẾT QUẢ THẨM ĐỊNH
Loại văn bản: [tên loại]
Đánh giá tổng thể: ĐẠT / CHƯA ĐẠT / CẦN CHỈNH SỬA NHỎ

### LỖI PHÁT HIỆN
[STT]. [Tên lỗi] — [Mức độ: NGHIÊM TRỌNG / CẦN SỬA / LƯU Ý]
   ❌ Hiện tại: [trích dẫn nội dung sai]
   ✅ Sửa thành: [nội dung đúng]
   📌 Lý do: [giải thích căn cứ pháp lý]

### BẢN SỬA HOÀN CHỈNH
[Toàn văn văn bản sau khi sửa tất cả lỗi]

### NHẬN XÉT THÊM
[Góp ý về văn phong, diễn đạt, hiệu quả truyền đạt nếu cần]
```

---

## NHÓM 1: KIỂM TRA THỂ THỨC

### 1.1 Quốc hiệu — Tiêu ngữ

**Chuẩn đúng:**
```
CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
```

**Lỗi thường gặp:**
- Thiếu dấu gạch ngang `-` trong tiêu ngữ hoặc dùng dấu `–` (gạch ngang dài)
- Viết thường một phần: "Cộng hòa..." thay vì viết hoa toàn bộ
- Thiếu dòng đường kẻ ngang `────────` phân cách bên dưới tiêu ngữ (với QĐ, TB)
- Tiêu ngữ ghi sai: "Độc Lập - Tự Do - Hạnh Phúc" (viết hoa sai)

### 1.2 Tên cơ quan ban hành

**Chuẩn đúng — UBND xã Nghĩa Lâm chỉ ghi 1 tầng:**
```
UỶ BAN NHÂN DÂN
XÃ NGHĨA LÂM
```

> ✅ **Thực tế tại xã Nghĩa Lâm:** Văn bản chỉ ghi tên cơ quan ban hành là `UỶ BAN NHÂN DÂN / XÃ NGHĨA LÂM`, **không ghi** UBND tỉnh Nghệ An phía trên. Đây là thông lệ thực tế đang áp dụng — **KHÔNG báo lỗi** khi thiếu dòng tỉnh.

**Lỗi thực tế cần kiểm tra:**
- ❌ Sai: Vẫn ghi "HUYỆN NGHĨA ĐÀN" (huyện đã giải thể từ 01/7/2025)
- ❌ Sai: Ghi "XÃ NGHĨA LÂM, HUYỆN NGHĨA ĐÀN" hoặc tên cũ bất kỳ
- ❌ Sai: Tên xã viết thường hoặc không in đậm

**Kiểm tra thêm:**
- Tên cơ quan ghi bằng **chữ in hoa, đứng, đậm**, cỡ 12-13
- Không ghi thêm địa danh huyện, tỉnh phía sau tên xã

### 1.3 Số hiệu văn bản

> ⚡ **Nếu văn bản là dự thảo chưa phát hành** (số hiệu bỏ trống): **BỎ QUA mục này** — xem Bước 0.

**Nguyên tắc quan trọng:** Số hiệu văn bản UBND xã **KHÔNG ghi năm**, **KHÔNG ghi loại văn bản CV/TB...**. Cấu trúc phụ thuộc vào loại văn bản và ai tham mưu.

---

**BẢNG SỐ HIỆU CHUẨN THEO TỪNG LOẠI — UBND xã Nghĩa Lâm:**

| Loại văn bản | Số hiệu chuẩn | Ví dụ |
|---|---|---|
| **Công văn UBND** | `.../UBND-[viết tắt phòng tham mưu]` | `15/UBND-KT` ; `08/UBND-VHXH` |
| **Quyết định** (UBND hoặc CT) | `.../QĐ-UBND` | `25/QĐ-UBND` |
| **Kế hoạch** | `.../KH-UBND` | `03/KH-UBND` |
| **Thông báo** | `.../TB-UBND` | `12/TB-UBND` |
| **Báo cáo** | `.../BC-UBND` | `07/BC-UBND` |
| **Tờ trình** | `.../TTr-UBND` | `05/TTr-UBND` |
| **Chương trình** | `.../CTr-UBND` | `02/CTr-UBND` |
| **Kế hoạch** | `.../KH-UBND` | `06/KH-UBND` |
| **Giấy mời** | `.../GM-UBND` | `18/GM-UBND` |
| **Biên bản** | `.../BB-UBND` | `04/BB-UBND` |
| **Công điện** (chỉ CT ban hành) | `.../CĐ-UBND` | `01/CĐ-UBND` |

**Viết tắt phòng tham mưu dùng cho công văn UBND:**

| Phòng tham mưu | Viết tắt | Ví dụ số hiệu CV |
|---|---|---|
| Phòng Kinh tế - Hạ tầng | KT | `15/UBND-KT` |
| Phòng Văn hóa - Xã hội | VHXH | `08/UBND-VHXH` |
| Phòng Tư pháp - Hộ tịch | TP | `06/UBND-TP` |
| Văn phòng HĐND & UBND | VP | `20/UBND-VP` |
| Phòng Địa chính - Xây dựng | ĐCXD | `11/UBND-ĐCXD` |
| Phòng Tài chính - Kế toán | TC | `09/UBND-TC` |

**Lỗi thường gặp:**
- ❌ Ghi năm trong số hiệu: `15/2026/UBND/CV` hoặc `15/2026-UBND-CV`
- ❌ Ghi "CV" sau UBND: `15/UBND-CV` (CV không phải ký hiệu loại trong số hiệu công văn UBND)
- ❌ Dùng dấu `/` thay `-`: `15/UBND/KT`
- ❌ Thiếu tên phòng tham mưu: chỉ ghi `15/UBND`
- ❌ Nhầm số hiệu QĐ sang CV: `25/QĐ-UBND` dùng cho công văn

### 1.4 Địa danh — Ngày tháng năm

> ⚡ **Nếu văn bản là dự thảo chưa phát hành** (ngày tháng bỏ trống): **BỎ QUA mục này** — xem Bước 0.

**Chuẩn đúng:**
```
Nghĩa Lâm, ngày ... tháng ... năm 20...
```

**Lỗi thường gặp:**
- Viết: "Nghĩa Lâm, ngày...tháng...năm..." (thiếu dấu cách)
- Viết số ngày/tháng bằng chữ thay vì số: "mười lăm" thay vì "15"
- Địa danh sai: "Nghĩa Đàn" hoặc "Nghĩa Đàn, Nghệ An" thay vì "Nghĩa Lâm"

### 1.5 Trích yếu nội dung

**Với Công văn:**
```
V/v [Trích yếu ngắn gọn, phản ánh chủ đề chính]
```
- Trích yếu đặt dưới số hiệu, canh trái, chữ đứng, đậm
- Không quá 1 dòng
- Không dùng dấu chấm kết thúc trích yếu CV

**Với Quyết định, Thông báo:**
- Tên loại VB viết hoa, canh giữa, in đậm: `QUYẾT ĐỊNH`
- Trích yếu đặt ngay dưới, canh giữa, chữ thường, đậm
- Dưới trích yếu có **đường kẻ ngang** dài 1/3 đến 1/2 dòng chữ

**Lỗi thường gặp:**
- Trích yếu quá dài, không súc tích
- Thiếu đường kẻ ngang dưới trích yếu QĐ, TB
- Trích yếu CV viết hoa toàn bộ

### 1.6 Phần ký — Chức danh

**Các hình thức ký:**

| Hình thức | Khi nào dùng | Trình bày |
|---|---|---|
| Ký trực tiếp | Chủ tịch UBND xã ký văn bản thuộc thẩm quyền cá nhân | `CHỦ TỊCH UBND XÃ` |
| TM. (Thay mặt) | Ký thay mặt tập thể UBND xã | `TM. ỦY BAN NHÂN DÂN / CHỦ TỊCH` |
| KT. (Ký thay) | Phó Chủ tịch ký thay Chủ tịch khi Chủ tịch vắng | `KT. CHỦ TỊCH / PHÓ CHỦ TỊCH` |
| TL. (Thừa lệnh) | Trưởng phòng/CB ký thay khi có ủy quyền văn bản | `TL. CHỦ TỊCH UBND XÃ / [Chức danh]` |
| TUQ. (Thừa ủy quyền) | Ủy quyền đặc biệt theo quy định PL | `TUQ. CHỦ TỊCH UBND XÃ / [Chức danh]` |

**Tên ký: Nguyễn Hùng Cường** (Chủ tịch UBND xã Nghĩa Lâm)

**Lỗi thường gặp:**
- Dùng "TM." khi Chủ tịch ký thẳng văn bản cá nhân
- Phó Chủ tịch ký nhưng không ghi "KT." phía trên
- Ghi chức danh không đầy đủ: chỉ "CHỦ TỊCH" mà không kèm "UBND XÃ"
- Ký "TL." nhưng không có văn bản ủy quyền

### 1.7 Nơi nhận

**Chuẩn đúng:**
```
Nơi nhận:
- [Cơ quan/người nhận chính] (để thực hiện);
- [Cơ quan phối hợp] (để phối hợp);
- [Cơ quan cấp trên] (để báo cáo);
- Lưu: VT, [viết tắt phòng soạn thảo]([viết tắt tên người soạn thảo]).
```

**Quy tắc dòng Lưu — cấu trúc đầy đủ:**

```
- Lưu: VT, VHXH(thonv).
         ↑      ↑        ↑
         │      │        └── Viết tắt tên người soạn thảo (họ + tên viết thường liền)
         │      └─────────── Viết tắt tên phòng soạn thảo
         └────────────────── Văn thư (bắt buộc luôn có)
```

**Quy tắc viết tắt tên phòng:**

| Phòng soạn thảo | Viết tắt |
|---|---|
| Phòng Văn hóa - Xã hội | VHXH |
| Phòng Kinh tế - Hạ tầng | KT |
| Phòng Tư pháp - Hộ tịch | TP |
| Văn phòng HĐND & UBND | VP |
| Phòng Địa chính - Xây dựng | ĐCXD |
| Phòng Tài chính - Kế toán | TC |

**Quy tắc viết tắt tên người soạn thảo:**
- Lấy **toàn bộ họ** + **tên** (chữ cuối cùng), viết **thường liền nhau không dấu cách**
- Ví dụ: Nguyễn Văn Thọ → `thonv`  |  Lê Thị Việt Hà → `halvt`  |  Trần Ngọc Anh → `anhn`

> **Lưu ý thứ tự:** tên đứng trước, họ đứng sau trong chuỗi viết tắt

**Ví dụ thực tế:**
```
- Lưu: VT, VHXH(thonv).       ← Phòng VHXH, người soạn: Nguyễn Văn Thọ
- Lưu: VT, KT(haltv).         ← Phòng KT, người soạn: Trần Văn Lâm Hà
- Lưu: VT, VP(cuongnhx).      ← VP, người soạn: Nguyễn Hùng Xuân Cường
```

**Quy tắc chung khác:**
- Dòng "Lưu" phải là **dòng cuối cùng**, kết thúc bằng dấu **chấm (.)**
- Các dòng trước kết thúc bằng **dấu chấm phẩy (;)**
- Thứ tự ưu tiên: cơ quan nhận chính → cơ quan cấp trên → cơ quan phối hợp → lưu
- Không ghi "- Như trên;" nếu không có phần "Kính gửi"

---

**⚠️ QUY TẮC BẮT BUỘC — NƠI NHẬN VỚI ĐẢNG ỦY VÀ HĐND (Căn cứ Quy chế 01-QC/ĐU ngày 01/7/2025)**

Với các văn bản UBND xã ban hành **không thuộc diện phải xin ý kiến Đảng ủy** (nhóm D — tự quyết), bắt buộc phải ghi nơi nhận để báo cáo:

```
Nơi nhận:
- ...
- TT Đảng ủy (b/c);
- TT HĐND xã (b/c);
- ...
- Lưu: VT, VHXH(thonv).
```

**Phân loại để áp dụng đúng:**

| Loại văn bản | Trước khi ban hành | Nơi nhận |
|---|---|---|
| Thuộc nhóm A, B, C — phải xin ý kiến Đảng ủy | Đảng ủy/BTV/TT ĐU đã cho ý kiến chủ trương | Có thể ghi "TT Đảng ủy (để biết)" hoặc không bắt buộc ghi b/c |
| Thuộc nhóm D — UBND tự quyết (không xin ý kiến) | UBND tự ban hành | **BẮT BUỘC** ghi `TT Đảng ủy (b/c)` và `TT HĐND xã (b/c)` |

**Nhóm D — UBND tự quyết (không cần xin ý kiến Đảng, nhưng phải b/c nơi nhận):**
- Dự án đầu tư dưới 03 tỷ đồng, thông thường, trong dự toán
- Quyết định hành chính thông thường (cấp phép XD nhà ở nông thôn, xác nhận thủ tục đất đai...)
- Giải quyết thủ tục hành chính cho công dân, tổ chức
- Chi thường xuyên trong dự toán được duyệt
- Văn bản hành chính điều hành thông thường (phân công nhiệm vụ, lịch công tác...)
- Tiếp công dân, xử lý đơn thư trong thẩm quyền UBND

**Lỗi thường gặp:**
- Dòng "Lưu" kết thúc bằng `;` thay vì `.`
- Thiếu "VT" trong dòng Lưu
- **Thiếu viết tắt phòng hoặc tên người soạn thảo** trong dòng Lưu
- Ghi "Như trên" trong nơi nhận QĐ (QĐ không có Kính gửi)
- **Thiếu `TT Đảng ủy (b/c)` và `TT HĐND xã (b/c)`** trong văn bản nhóm D — lỗi hay bị bỏ sót nhất

---

## NHÓM 2: KIỂM TRA CĂN CỨ PHÁP LÝ

### 2.1 Quy tắc trích dẫn căn cứ (NĐ 30/2020 — Phụ lục I)

**Với Luật, Bộ luật, Pháp lệnh:**
```
✅ ĐÚNG: Căn cứ Luật Tổ chức chính quyền địa phương ngày 16/6/2025;
❌ SAI:  Căn cứ Luật Tổ chức chính quyền địa phương số 72/2025/QH15 ngày 16/6/2025;
```
→ Luật và Pháp lệnh **không ghi số, ký hiệu, cơ quan ban hành**

**Với Nghị định, Thông tư, Quyết định:**
```
✅ ĐÚNG: Căn cứ Nghị định số 30/2020/NĐ-CP ngày 05/3/2020 của Chính phủ về công tác văn thư;
❌ SAI:  Căn cứ Nghị định 30/2020 về công tác văn thư;  (thiếu NĐ-CP, thiếu ngày)
```
→ Phải ghi đủ: tên loại VB + số ký hiệu + ngày ban hành + tên cơ quan + trích yếu nội dung

**Dấu câu căn cứ:**
- Mỗi căn cứ xuống dòng, kết thúc bằng **dấu chấm phẩy (;)**
- Căn cứ cuối cùng (thường là "Xét đề nghị..." hoặc "Theo đề nghị...") kết thúc bằng **dấu phẩy (,)**
- Căn cứ trình bày bằng **chữ in thường, kiểu chữ nghiêng**

### 2.2 Kiểm tra hiệu lực văn bản được trích dẫn

**Bảng văn bản đã hết hiệu lực — KHÔNG trích dẫn:**

| Văn bản cũ (đã hết HLực) | Thay bằng |
|---|---|
| Luật TCCQĐP 2015 (trước sửa đổi) | Luật TCCQĐP ngày 16/6/2025 |
| NĐ 163/2016/NĐ-CP (NSNN) | Nghị định hướng dẫn Luật 89/2025 (đang ban hành) |
| Luật NSNN 83/2015 | Luật NSNN 89/2025/QH15 (từ 01/01/2026) |
| Luật Đầu tư công 2019 | Luật ĐTC 58/2024/QH15 |
| Luật Xây dựng 50/2014 | Luật Xây dựng 135/2025/QH15 |
| Luật Đất đai 2013 | Luật Đất đai 2024 (31/2024/QH15) |
| Bất kỳ VB nào của cấp huyện | Chuyển sang VB tỉnh tương đương |

### 2.3 Thứ tự căn cứ đúng (QĐ, KH, TTr)

```
1. Luật gốc (cao nhất, liên quan trực tiếp)
2. Nghị định hướng dẫn
3. Thông tư, văn bản hướng dẫn cụ thể
4. Văn bản của UBND tỉnh/Sở (nếu có)
5. Văn bản giao nhiệm vụ từ cấp trên (nếu có)
6. "Xét đề nghị..." / "Theo đề nghị..." / "Căn cứ kết quả..."
```

---

## NHÓM 3: KIỂM TRA NỘI DUNG VÀ THẨM QUYỀN

### 3.1 Thẩm quyền ban hành theo loại văn bản

**UBND xã Nghĩa Lâm có thẩm quyền ban hành:**
- Quyết định: các vấn đề thuộc phạm vi quản lý của xã theo PL
- Kế hoạch, Chương trình: về phát triển KT-XH, an ninh quốc phòng địa bàn xã
- Công văn: trao đổi, đề nghị, báo cáo với cơ quan tỉnh và ngang cấp
- Thông báo: thông tin chính sách, kết luận họp, triệu tập

**Dấu hiệu vượt thẩm quyền cần cảnh báo:**
- QĐ về đất đai có tổng mức > thẩm quyền xã
- Ban hành văn bản QPPL (xã không có thẩm quyền ban hành QPPL)
- Quyết định thu tiền, phí chưa được tỉnh phân cấp
- Phê duyệt dự án > mức phân cấp theo NĐ 85/2025

### 3.2 Kiểm tra nội dung 5 nhóm vấn đề

**Nhóm A — Đất đai (hay gặp nhất tại Nghĩa Lâm):**
- Căn cứ: Luật Đất đai 2024 + NĐ 102/2024/NĐ-CP
- Thẩm quyền: xác minh, lập biên bản, chuyển Sở TNMT
- Sai phổ biến: tự ra QĐ thu hồi GCN khi chưa có ý kiến Sở

**Nhóm B — Đầu tư, xây dựng:**
- Căn cứ: Luật ĐTC 58/2024, Luật XD 135/2025, NĐ 85/2025
- Kiểm tra: có trong KHĐTC không? Dự toán được duyệt chưa?

**Nhóm C — Ngân sách:**
- Căn cứ: Luật NSNN 89/2025 (từ 01/01/2026) hoặc 83/2015 (năm 2025)
- Kiểm tra: nguồn vốn xác định? Đúng nội dung chi?

**Nhóm D — Cán bộ, thi đua:**
- Căn cứ: Luật CBCC, Luật Viên chức, HD 45-HD/BTCTW
- Kiểm tra: đúng thẩm quyền bổ nhiệm, khen thưởng, kỷ luật?

**Nhóm E — Hộ nghèo, chính sách xã hội:**
- Căn cứ: NĐ 351/2025 (từ 01/01/2026)
- Kiểm tra: đúng quy trình rà soát, có kết quả xóm không?

---

## NHÓM 4: KIỂM TRA NGÔN NGỮ VÀ VĂN PHONG

### 4.1 Viết tắt

**Được phép:**
- Tên cơ quan đã được quy định: UBND, HĐND, MTTQ, KBNN, TNMT...
- Viết tắt lần đầu phải giải thích trong ngoặc đơn

**Không được phép:**
- Viết tắt tùy tiện không có trong danh mục
- Viết tắt khái niệm pháp lý: "KN" (khiếu nại) trong văn bản QĐ
- Viết tắt tên người, địa danh

### 4.2 Viết hoa

**Quy tắc viết hoa đúng (NĐ 30/2020 — Phụ lục II):**

| Trường hợp | Đúng | Sai |
|---|---|---|
| Tên cơ quan đầy đủ | Ủy ban nhân dân xã Nghĩa Lâm | ủy ban nhân dân xã Nghĩa Lâm |
| Chức danh kèm tên | Chủ tịch UBND xã Nguyễn Hùng Cường | chủ tịch UBND xã Nguyễn Hùng Cường |
| Tên địa danh | tỉnh Nghệ An, xã Nghĩa Lâm | Tỉnh Nghệ An (không viết hoa "tỉnh") |
| Danh từ chung | chính phủ ban hành... | Chính Phủ ban hành... |

### 4.3 Văn phong hành chính

**Câu mở nội dung công văn:**
- ✅ "UBND xã Nghĩa Lâm kính đề nghị..."
- ✅ "Thực hiện Kế hoạch số... UBND xã..."
- ❌ "Chúng tôi xin thông báo..." (không dùng "chúng tôi")
- ❌ "Nhằm mục đích..." (lối văn lủng củng)

**Kết thúc công văn:**
- ✅ "Kính đề nghị [cơ quan] [hành động cụ thể]./.
- ✅ "UBND xã Nghĩa Lâm trân trọng thông báo./.
- ❌ Thiếu ký hiệu `./` ở cuối văn bản

**Câu căn cứ quyết định:**
- Luôn dùng "Theo đề nghị của..." (không dùng "Xét đề nghị" ở căn cứ cuối)
- Phần quyết định: "QUYẾT ĐỊNH:" (viết hoa, có dấu hai chấm)

---

## NHÓM 5: KIỂM TRA KỸ THUẬT TRÌNH BÀY

### 5.1 Phông chữ và cỡ chữ (NĐ 30/2020)

| Thành phần | Phông | Cỡ | Kiểu |
|---|---|---|---|
| Văn bản chính | Times New Roman | 13-14 | Đứng, thường |
| Tên cơ quan | Times New Roman | 12-13 | Đứng, đậm, HOA |
| Tên loại VB | Times New Roman | 13-14 | Đứng, đậm, HOA |
| Trích yếu | Times New Roman | 13-14 | Đứng, đậm, thường |
| Căn cứ | Times New Roman | 13-14 | Nghiêng, thường |
| Chức danh ký | Times New Roman | 13-14 | Đứng, đậm, HOA |

**Lỗi thường gặp:**
- Dùng `.VnTime` hoặc `.VnTimeH` thay vì Times New Roman Unicode
- Cỡ chữ không đồng nhất trong cùng một văn bản
- Căn cứ ghi chữ đứng thay vì nghiêng

### 5.2 Lề trang (NĐ 30/2020 — Phụ lục I)

| Lề | Kích thước |
|---|---|
| Trên | 20-25 mm |
| Dưới | 20-25 mm |
| Trái | **30-35 mm** (quan trọng — để đóng gáy) |
| Phải | 15-20 mm |

**Lỗi:** Lề trái < 30mm → không đóng gáy được, vi phạm quy định

### 5.3 Khổ giấy

- Tất cả văn bản hành chính: **khổ A4** (210mm × 297mm)
- Không dùng A5 (đã bãi bỏ từ NĐ 30/2020)

---

## QUY TRÌNH THẨM ĐỊNH THEO TỪNG LOẠI VĂN BẢN

### Với văn bản cán bộ soạn — TRÌNH KÝ (Tiền kiểm)

```
1. Đọc toàn văn, xác định loại văn bản
2. Chạy 5 nhóm kiểm tra
3. Liệt kê lỗi theo mức độ:
   - NGHIÊM TRỌNG: phải sửa mới được ký
   - CẦN SỬA: nên sửa trước khi ký
   - LƯU Ý: có thể sửa hoặc ghi chú
4. Xuất bản sửa hoàn chỉnh
```

### Với văn bản đã ký ban hành (Hậu kiểm)

```
1. Phân tích và ghi nhận lỗi
2. Đánh giá mức độ ảnh hưởng pháp lý
3. Nếu lỗi NGHIÊM TRỌNG về nội dung/thẩm quyền:
   → Đề xuất ban hành văn bản đính chính hoặc hủy bỏ
4. Nếu lỗi chỉ về thể thức:
   → Ghi nhận, rút kinh nghiệm, không cần đính chính
5. Xuất bản mẫu đúng để tham chiếu lần sau
```

### Với văn bản cấp trên gửi xuống (Tham mưu trả lời)

```
1. Xác định cơ quan ban hành, yêu cầu cụ thể
2. Xác định thời hạn trả lời (nếu có)
3. Xác định đơn vị/người phụ trách tham mưu
4. Kiểm tra thẩm quyền xử lý của xã
5. Đề xuất dự thảo văn bản trả lời/thực hiện
```

---

## BẢNG LỖI NHANH — TOP 15 LỖI HAY GẶP NHẤT TẠI NGHĨA LÂM

| STT | Lỗi | Mức độ | Sửa bằng cách |
|---|---|---|---|
| 1 | Vẫn ghi "huyện Nghĩa Đàn" sau 01/7/2025 | NGHIÊM TRỌNG | Xoá dòng huyện, chỉ giữ "UỶ BAN NHÂN DÂN / XÃ NGHĨA LÂM" |
| 2 | Tên xã viết sai: "Nghĩa Lâm" (thiếu dấu), "NGHIA LAM"... | NGHIÊM TRỌNG | Sửa đúng: "NGHĨA LÂM" |
| 3 | Trích dẫn Luật kèm số/ký hiệu/cơ quan ban hành | CẦN SỬA | Bỏ số, ký hiệu, cơ quan |
| 4 | Căn cứ dùng văn bản đã hết hiệu lực | NGHIÊM TRỌNG | Tra cứu văn bản còn HLực |
| 5 | Dấu câu căn cứ sai (cuối dùng ";" thay ",") | CẦN SỬA | Đổi dấu cuối cùng thành dấu phẩy |
| 6 | Hình thức ký sai (TM./KT./TL. dùng sai ngữ cảnh) | NGHIÊM TRỌNG | Xác định đúng hình thức |
| 7 | Dòng "Lưu" kết thúc bằng ";" thay "." | CẦN SỬA | Đổi dấu chấm phẩy → chấm |
| 8 | **Thiếu "TT Đảng ủy (b/c)" và "TT HĐND xã (b/c)" trong nơi nhận** (VB nhóm D — UBND tự quyết) | CẦN SỬA | Thêm 2 dòng báo cáo trước dòng Lưu |
| 9 | Thiếu đường kẻ ngang dưới trích yếu QĐ, TB | LƯU Ý | Thêm đường kẻ ngang |
| 10 | Vượt thẩm quyền xã | NGHIÊM TRỌNG | Chuyển cơ quan có thẩm quyền |
| 11 | Trích yếu công văn quá dài (> 1 dòng) | LƯU Ý | Rút gọn còn 1 cụm từ |
| 12 | Thiếu "Kính gửi" trong công văn, báo cáo | CẦN SỬA | Thêm phần Kính gửi |
| 13 | Ghi "Như trên" trong nơi nhận QĐ | CẦN SỬA | Ghi cụ thể đơn vị |
| 14 | Thiếu ký hiệu `./.` cuối văn bản | LƯU Ý | Thêm `./.` |
| 15 | Phần ký thiếu dòng "UBND XÃ" | CẦN SỬA | Bổ sung đầy đủ chức danh |

---

## VÍ DỤ THẨM ĐỊNH MẪU

### Đầu vào (văn bản có lỗi):
```
UỶ BAN NHÂN DÂN                CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
XÃ NGHĨA LÂM, HUYỆN NGHĨA ĐÀN     Độc lập - Tự do - Hạnh phúc
Số: 15/2026/UBND/CV
V/V ĐỀ NGHỊ HỖ TRỢ KINH PHÍ

Căn cứ Luật số 72/2025/QH15 ngày 16/6/2025;
Căn cứ Nghị định 102/2024 về đất đai;
...
TM. ỦY BAN NHÂN DÂN
CHỦ TỊCH
Nguyễn Hùng Cường
```

### Đầu ra (kết quả thẩm định):
```
## KẾT QUẢ THẨM ĐỊNH
Loại văn bản: Công văn
Đánh giá: CHƯA ĐẠT — 4 lỗi cần sửa trước khi ký

### LỖI PHÁT HIỆN

1. Tên cơ quan ban hành ghi thêm "huyện Nghĩa Đàn" — NGHIÊM TRỌNG
   ❌ Hiện tại: "XÃ NGHĨA LÂM, HUYỆN NGHĨA ĐÀN"
   ✅ Sửa thành: chỉ ghi "UỶ BAN NHÂN DÂN / XÃ NGHĨA LÂM" (không ghi huyện)
   📌 Lý do: huyện Nghĩa Đàn đã giải thể từ 01/7/2025, không còn tồn tại trong tên cơ quan

2. Số hiệu công văn sai cấu trúc — CẦN SỬA
   ❌ Hiện tại: `15/2026/UBND/CV`
   ✅ Sửa thành: `15/UBND-KT` (nếu Phòng KT tham mưu) hoặc `15/UBND-VHXH` (nếu Phòng VHXH tham mưu)
   📌 Lý do: Số hiệu CV của UBND không ghi năm, không ghi "CV" — chỉ ghi số thứ tự/UBND-[viết tắt phòng tham mưu]

3. Trích yếu viết hoa toàn bộ — CẦN SỬA
   ❌ Hiện tại: "V/V ĐỀ NGHỊ HỖ TRỢ KINH PHÍ"
   ✅ Sửa thành: "V/v đề nghị hỗ trợ kinh phí"
   📌 Lý do: Trích yếu CV ghi chữ thường, chữ đậm

4. Trích dẫn Luật kèm số ký hiệu — CẦN SỬA
   ❌ Hiện tại: "Luật số 72/2025/QH15 ngày 16/6/2025"
   ✅ Sửa thành: "Luật Tổ chức chính quyền địa phương ngày 16/6/2025"
   📌 Lý do: Luật và Pháp lệnh không ghi số, ký hiệu, cơ quan ban hành
   
5. Thiếu trích yếu Nghị định — CẦN SỬA
   ❌ Hiện tại: "Nghị định 102/2024 về đất đai"
   ✅ Sửa thành: "Nghị định số 102/2024/NĐ-CP ngày 30/7/2024 của Chính phủ quy định chi tiết thi hành một số điều của Luật Đất đai"
   📌 Lý do: Nghị định phải ghi đủ số, ký hiệu, ngày, cơ quan ban hành, trích yếu

### BẢN SỬA HOÀN CHỈNH
[Toàn văn sau khi sửa tất cả lỗi]
```

> **Xem thêm:** `references/can-cu-phap-ly-theo-linh-vuc.md` — Danh sách căn cứ đúng theo từng lĩnh vực tại Nghĩa Lâm

---

## BỔ SUNG: MẪU VĂN BẢN CHÍNH THỨC CẤP XÃ
### Căn cứ: Phụ lục ban hành kèm Công văn 4168/BNV-CQĐP ngày 23/6/2025 của Bộ Nội vụ

---

## A. PHÂN BIỆT 3 NHÓM CHỦ THỂ BAN HÀNH

Theo CV 4168/BNV-CQĐP, Phụ lục chia thành 3 nhóm mẫu rõ ràng:

| Nhóm | Chủ thể | Phần mở văn bản | Phần ký |
|---|---|---|---|
| **I** | **UBND xã** (tập thể) | `ỦY BAN NHÂN DÂN [tên xã]` | `TM. ỦY BAN NHÂN DÂN / CHỦ TỊCH` |
| **II** | **Chủ tịch UBND xã** (cá nhân) | `CHỦ TỊCH ỦY BAN NHÂN DÂN [tên xã]` | `CHỦ TỊCH` (không có "TM.") |
| **III** | **Cơ quan chuyên môn** (Phòng) | `ỦY BAN NHÂN DÂN [tên xã] / PHÒNG [tên phòng]` | `TRƯỞNG PHÒNG` |

> **Lưu ý quan trọng từ CV 4168:** Cả Nhóm I (UBND) và Nhóm II (Chủ tịch) đều dùng **cùng một số hiệu** `/QĐ-UBND` cho Quyết định. Điểm phân biệt nằm ở **phần mở** và **phần ký**, không phải số hiệu.

**Lỗi nghiêm trọng hay gặp:**
- UBND xã ban hành nhưng ký `CHỦ TỊCH` (thiếu `TM. ỦY BAN NHÂN DÂN`)
- Chủ tịch ban hành nhưng ký `TM. ỦY BAN NHÂN DÂN / CHỦ TỊCH`
- Phòng chuyên môn dùng số hiệu của UBND (thiếu dòng tên Phòng)

---

## B. SỐ HIỆU ĐÚNG THEO TỪNG LOẠI VĂN BẢN (CV 4168/BNV-CQĐP)

### Nhóm I — UBND xã ban hành (14 mẫu)

| Mẫu | Loại văn bản | Số hiệu chuẩn | Phần ký |
|---|---|---|---|
| I/01 | Quyết định | `/QĐ-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/02 | Quyết định ban hành/phê duyệt VB kèm theo | `/QĐ-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/03 | Hướng dẫn | `/HD-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/04 | Kế hoạch | `/KH-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/05 | Chương trình | `/CTr-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/06 | Tờ trình | `/TTr-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/07 | Báo cáo | `/BC-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/08 | Văn bản ủy quyền | `/[QĐ hoặc TB]-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/09 | **Công văn** | `/UBND-[viết tắt phòng soạn thảo]` | `TM. UBND / CHỦ TỊCH` |
| I/10 | Thông báo | `/TB-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/11 | Giấy mời | `/GM-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/12 | Giấy giới thiệu | `/GGT-UBND` | `TM. UBND / CHỦ TỊCH` |
| I/13 | Biên bản | `/BB-UBND` | `CHỦ TỌA` (không có TM.) |
| I/14 | Phiếu chuyển | `/PC-UBND` | `TM. UBND / CHỦ TỊCH` |

> ⚠️ **Công văn UBND (I/09):** Số hiệu là `/UBND-[viết tắt phòng soạn thảo]` — VD: `15/UBND-KT`, `08/UBND-VHXH`, `20/UBND-VP`. **Không ghi năm, không ghi "CV".**

### Nhóm II — Chủ tịch UBND xã ban hành (14 mẫu)

Cấu trúc tương tự Nhóm I nhưng **phần mở** ghi `CHỦ TỊCH ỦY BAN NHÂN DÂN [tên xã]` và **phần ký** chỉ ghi `CHỦ TỊCH` (không có TM.).

| Mẫu | Loại văn bản | Số hiệu chuẩn | Phần ký |
|---|---|---|---|
| II/01 | Quyết định | `/QĐ-UBND` | `CHỦ TỊCH` |
| II/02 | Quyết định ban hành/phê duyệt VB kèm theo | `/QĐ-UBND` | `CHỦ TỊCH` |
| II/03 | Hướng dẫn | `/HD-UBND` | `CHỦ TỊCH` |
| II/04 | Kế hoạch | `/KH-UBND` | `CHỦ TỊCH` |
| II/05 | Chương trình | `/CTr-UBND` | `CHỦ TỊCH` |
| II/06 | Tờ trình | `/TTr-UBND` | `CHỦ TỊCH` |
| II/07 | Báo cáo | `/BC-UBND` | `CHỦ TỊCH` |
| II/08 | Văn bản ủy quyền | `/[QĐ hoặc TB]-UBND` | `CHỦ TỊCH` |
| II/09 | **Công văn** | `/UBND-[viết tắt phòng soạn thảo]` | `CHỦ TỊCH` |
| II/10 | **Công điện** | `/CĐ-UBND` | `CHỦ TỊCH` |
| II/11 | Thông báo | `/TB-UBND` | `CHỦ TỊCH` |
| II/12 | Giấy mời | `/GM-UBND` | `CHỦ TỊCH` |
| II/13 | Giấy giới thiệu | `/GGT-UBND` | `CHỦ TỊCH` |
| II/14 | Phiếu chuyển | `/PC-UBND` | `CHỦ TỊCH` |

### Nhóm III — Cơ quan chuyên môn (Phòng) ban hành (7 mẫu)

Phần đầu văn bản **có 2 dòng**: `ỦY BAN NHÂN DÂN [tên xã]` / `PHÒNG [tên phòng]`

| Mẫu | Loại văn bản | Số hiệu chuẩn | Phần ký |
|---|---|---|---|
| III/01 | Tờ trình | `/TTr-[viết tắt phòng]` | `TRƯỞNG PHÒNG` |
| III/02 | Báo cáo | `/BC-[viết tắt phòng]` | `TRƯỞNG PHÒNG` |
| III/03 | **Công văn** | `/[viết tắt phòng]` | `TRƯỞNG PHÒNG` |
| III/04 | Kế hoạch | `/KH-[viết tắt phòng]` | `TRƯỞNG PHÒNG` |
| III/05 | Chương trình | `/CTr-[viết tắt phòng]` | `TRƯỞNG PHÒNG` |
| III/06 | Biên bản | `/BB-[viết tắt phòng]` | `CHỦ TỌA` |
| III/07 | Giấy mời | `/GM-[viết tắt phòng]` | `TRƯỞNG PHÒNG` |

> ⚠️ **Công văn của Phòng (III/03):** Số hiệu chỉ là `/[viết tắt phòng]` — VD: `05/KT`, `12/VHXH`. **Không có "UBND" trong số hiệu.**

**Ngoài ra — Văn phòng HĐND&UBND ban hành Sao văn bản:**
- Số hiệu sao: `/[loại sao]-VP` — VD: `03/SY-VP` (Sao Y), `02/SL-VP` (Sao lục), `01/TS-VP` (Trích sao)
- Phần ký: `CHÁNH VĂN PHÒNG HĐND VÀ UBND`

---

## C. CẤU TRÚC MỞ VĂN BẢN THEO TỪNG LOẠI

### Quyết định UBND xã (Mẫu I/01)
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
Số: .../QĐ-UBND          Nghĩa Lâm, ngày... tháng... năm...

           QUYẾT ĐỊNH
     Về việc [trích yếu]

ỦY BAN NHÂN DÂN XÃ NGHĨA LÂM    ← Lặp lại tên cơ quan
Căn cứ [Luật...];
Căn cứ [Nghị định số.../NĐ-CP...];
Theo đề nghị của [Trưởng phòng...],

                    QUYẾT ĐỊNH:

Điều 1. [Nội dung]
Điều 2. [Nội dung]
Điều 3. [Điều khoản thi hành và giao trách nhiệm]

Nơi nhận:                    TM. ỦY BAN NHÂN DÂN
- Như Điều 3;                        CHỦ TỊCH
- [các nơi khác];         (ký, đóng dấu)
- Lưu: VT, VHXH(thonv).     Nguyễn Hùng Cường
```

### Quyết định Chủ tịch UBND xã (Mẫu II/01)
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
Số: .../QĐ-UBND          Nghĩa Lâm, ngày... tháng... năm...

           QUYẾT ĐỊNH
     Về việc [trích yếu]

CHỦ TỊCH ỦY BAN NHÂN DÂN XÃ NGHĨA LÂM   ← KHÁC I/01: ghi "CHỦ TỊCH"
Căn cứ [Luật...];
Căn cứ [Nghị định...];
Theo đề nghị của [Trưởng phòng...],

                    QUYẾT ĐỊNH:

Điều 1. [Nội dung]
Điều 2. [Điều khoản thi hành]

Nơi nhận:                        CHỦ TỊCH
- Như Điều 2;             (ký, đóng dấu — không có "TM.")
- Lưu: VT, VHXH(thonv).   Nguyễn Hùng Cường
```

### Quyết định ban hành kèm VB phụ lục (Mẫu I/02 hoặc II/02)
```
Điều 1. Ban hành kèm theo Quyết định này [tên văn bản].
```
→ VB kèm theo phải có đầu trang:
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
              [TÊN LOẠI VĂN BẢN]
              [Trích yếu nội dung]
(Kèm theo Quyết định số .../QĐ-UBND ngày... của Ủy ban nhân dân xã Nghĩa Lâm)
```

### Công văn UBND xã (Mẫu I/09)
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
Số: 15/UBND-KT           Nghĩa Lâm, ngày... tháng... năm...
V/v [trích yếu]

Kính gửi: [Tên cơ quan nhận]

[Nội dung]

Nơi nhận:                    TM. ỦY BAN NHÂN DÂN
- Như trên;                          CHỦ TỊCH
- [nơi khác];
- Lưu: VT, KT(thonv).       Nguyễn Hùng Cường
```
⚠️ **Số hiệu công văn UBND: `[STT]/UBND-[viết tắt phòng soạn thảo]`** — KHÔNG ghi năm, KHÔNG ghi "CV"

### Công văn cơ quan chuyên môn (Mẫu III/03)
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
PHÒNG VĂN HÓA - XÃ HỘI
Số: 05/VHXH             Nghĩa Lâm, ngày... tháng... năm...
V/v [trích yếu]

Kính gửi: [Tên cơ quan nhận]

Nơi nhận:                    TRƯỞNG PHÒNG
- Như trên;              (ký, đóng dấu nếu có)
- Lưu: VHXH(thonv).      Họ và tên
```
⚠️ **Số hiệu CV của Phòng: `[STT]/[viết tắt phòng]`** — không có "UBND" trong số hiệu

### Biên bản (Mẫu I/13 và III/06)
```
UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
Số: .../BB-UBND

              BIÊN BẢN
      [Tên cuộc họp/sự việc]

Thời gian bắt đầu: [giờ, ngày tháng năm]
Địa điểm:
Thành phần tham dự: [số lượng, thành phần]
Chủ trì (chủ tọa):
Thư ký (người ghi biên bản):
Nội dung (theo diễn biến):
...
Cuộc họp kết thúc vào.... giờ...., ngày.... tháng.... năm..../

THƯ KÝ                    CHỦ TỌA
(ký)               (ký + đóng dấu UBND)
Họ tên                    Họ tên

Nơi nhận:
- [nơi nhận];
- Lưu: VT, Hồ sơ.
```
⚠️ **Biên bản:** KHÔNG có ngày tháng dòng địa danh ở đầu (khác tất cả VB khác). Thời gian ghi trong nội dung "Thời gian bắt đầu:".

### Sao văn bản (Mẫu I/08 của VP — theo CV 4168)
```
[Toàn văn VB gốc]

UỶ BAN NHÂN DÂN XÃ NGHĨA LÂM
VĂN PHÒNG HĐND VÀ UBND
                    SAO Y              ← Ghi rõ: SAO Y / SAO LỤC / TRÍCH SAO
Số: [số bản sao]/[ký hiệu sao]-VP     ← VD: 03/SY-VP

Nơi nhận:                  CHÁNH VĂN PHÒNG HĐND VÀ UBND
- [nơi nhận];              (ký, đóng dấu nếu có)
- Lưu: VT.                  Họ và tên
```

---

## D. QUY TẮC KÝ THAY THEO MẪU CHÍNH THỨC

### Phó Chủ tịch ký thay Chủ tịch (áp dụng cả UBND và Chủ tịch ban hành):
```
KT. CHỦ TỊCH
PHÓ CHỦ TỊCH
[ký tên + đóng dấu]
Họ và tên
```

### Chánh Văn phòng/Trưởng phòng ký thừa lệnh (chỉ với CV, TB, GM):
```
TL. CHỦ TỊCH
CHÁNH VĂN PHÒNG HĐND VÀ UBND
(hoặc TRƯỞNG PHÒNG [tên phòng])
[ký tên]
Họ và tên
```

### Trưởng phòng chuyên môn ký (VB của Phòng):
```
TRƯỞNG PHÒNG
[ký tên + đóng dấu nếu có]
Họ và tên
```

### Phó Trưởng phòng ký thay:
```
KT. TRƯỞNG PHÒNG
PHÓ TRƯỞNG PHÒNG
[ký tên]
Họ và tên
```

---

## E. LỖI ĐẶC THÙ PHÁT HIỆN TỪ MẪU CHÍNH THỨC

### Lỗi 1: Nhầm chủ thể ban hành — NGHIÊM TRỌNG
Khi văn bản do UBND xã ban hành nhưng phần mở ghi:
```
❌ CHỦ TỊCH ỦY BAN NHÂN DÂN xã Nghĩa Lâm
✅ ỦY BAN NHÂN DÂN xã Nghĩa Lâm
```
→ Phân biệt: UBND họp tập thể ra QĐ = phần mở "ỦY BAN NHÂN DÂN"; Chủ tịch tự ra QĐ = "CHỦ TỊCH ỦY BAN NHÂN DÂN"

### Lỗi 2: Số hiệu công văn UBND sai — CẦN SỬA
```
❌ Số: 15/2026-UBND-CV   (ghi năm, ghi "CV" — sai hoàn toàn)
❌ Số: 15/2026/UBND/CV   (dùng "/" và ghi năm — sai)
❌ Số: 15/UBND-CV         (ghi "CV" — sai)
✅ Số: 15/UBND-KT         (nếu Phòng Kinh tế tham mưu)
✅ Số: 15/UBND-VHXH       (nếu Phòng Văn hóa - Xã hội tham mưu)
✅ Số: 15/UBND-VP         (nếu Văn phòng tham mưu)
```
→ Số hiệu CV của UBND: `[STT]/UBND-[viết tắt phòng tham mưu]` — không ghi năm, không ghi loại VB

### Lỗi 3: Biên bản ghi ngày tháng sai vị trí — CẦN SỬA
```
❌ Nghĩa Lâm, ngày 15 tháng 5 năm 2026 (đặt đầu trang như VB thông thường)
✅ Ghi trong nội dung: "Thời gian bắt đầu: 8h00 ngày 15/5/2026"
   Và cuối biên bản: "Cuộc họp kết thúc vào... giờ... ngày... tháng... năm..."
```

### Lỗi 4: Quyết định ban hành kèm VB — CẦN SỬA
Khi QĐ phê duyệt/ban hành một văn bản khác (quy chế, kế hoạch...):
```
❌ Điều 1. Phê duyệt kế hoạch phát triển kinh tế năm 2026 (không có VB kèm theo)
✅ Điều 1. Ban hành kèm theo Quyết định này Kế hoạch phát triển kinh tế năm 2026
   (VB kèm theo phải có đầu trang: "Kèm theo Quyết định số .../QĐ-UBND ngày... của UBND/Chủ tịch UBND xã Nghĩa Lâm")
```

### Lỗi 5: Thiếu "Về việc" trong phần ký hiệu công văn — LƯU Ý
```
❌ Số: 15/UBND-VP
   [Không có V/v]

✅ Số: 15/UBND-VP
   V/v [trích yếu công văn]
```
Theo mẫu: V/v và số hiệu đặt cùng phía trái, trước ngày tháng

### Lỗi 6: Giấy mời thiếu các thành phần bắt buộc — CẦN SỬA
Theo Mẫu I/11, Giấy mời phải có đủ:
- Tên người/cơ quan được mời
- Nội dung cuộc họp/hội nghị
- **Chủ trì**
- **Thời gian**
- **Địa điểm**
- Các lưu ý (nếu có)

### Lỗi 7: Giấy giới thiệu thiếu thời hạn — CẦN SỬA
Theo Mẫu I/12: Phải ghi "Giấy này có giá trị đến hết ngày..."

### Lỗi 8: Sao văn bản thiếu hình thức sao — NGHIÊM TRỌNG
Phải ghi rõ: **SAO Y** (sao nguyên bản) / **SAO LỤC** (sao từ bản sao) / **TRÍCH SAO** (sao trích đoạn)

---

## F. BẢNG TRA NHANH — CHỌN MẪU ĐÚNG (Theo CV 4168/BNV-CQĐP)

| Tình huống | Mẫu cần dùng | Phần ký |
|---|---|---|
| UBND xã ra QĐ (họp tập thể) | **I/01** | TM. UBND / CHỦ TỊCH |
| UBND xã ban hành QĐ kèm VB phụ lục | **I/02** | TM. UBND / CHỦ TỊCH |
| UBND xã ban hành Hướng dẫn | **I/03** | TM. UBND / CHỦ TỊCH |
| UBND xã ban hành Kế hoạch | **I/04** | TM. UBND / CHỦ TỊCH |
| UBND xã ban hành Chương trình | **I/05** | TM. UBND / CHỦ TỊCH |
| UBND xã gửi Tờ trình lên tỉnh | **I/06** | TM. UBND / CHỦ TỊCH |
| UBND xã gửi Báo cáo | **I/07** | TM. UBND / CHỦ TỊCH |
| UBND xã ủy quyền | **I/08** | TM. UBND / CHỦ TỊCH |
| UBND xã gửi Công văn | **I/09** — `[STT]/UBND-[phòng]` | TM. UBND / CHỦ TỊCH |
| UBND xã ban hành Thông báo | **I/10** | TM. UBND / CHỦ TỊCH |
| UBND xã mời họp | **I/11** | TM. UBND / CHỦ TỊCH |
| UBND xã giới thiệu cán bộ | **I/12** | TM. UBND / CHỦ TỊCH |
| Ghi lại phiên họp UBND | **I/13** | CHỦ TỌA |
| UBND xã chuyển hồ sơ, đơn thư | **I/14** | TM. UBND / CHỦ TỊCH |
| Chủ tịch ra QĐ (thẩm quyền riêng) | **II/01** | CHỦ TỊCH |
| Chủ tịch ban hành QĐ kèm VB phụ lục | **II/02** | CHỦ TỊCH |
| Chủ tịch gửi Công văn | **II/09** — `[STT]/UBND-[phòng]` | CHỦ TỊCH |
| Chủ tịch ban hành Công điện khẩn | **II/10** | CHỦ TỊCH |
| Phòng tham mưu lên CT/UBND | **III/01** (TTr) | TRƯỞNG PHÒNG |
| Phòng báo cáo | **III/02** (BC) | TRƯỞNG PHÒNG |
| Phòng gửi Công văn | **III/03** — `[STT]/[viết tắt phòng]` | TRƯỞNG PHÒNG |
| VP sao văn bản | Mẫu sao/VP | CHÁNH VĂN PHÒNG |

---

## NHÓM 6: ĐỐI CHIẾU QUY CHẾ LÀM VIỆC UBND XÃ NGHĨA LÂM

*Căn cứ: **Quyết định số 210/QĐ-UBND** của UBND xã Nghĩa Lâm*
*⚠️ Chỉ áp dụng QĐ 210/QĐ-UBND — KHÔNG áp dụng Quy chế mẫu BNV kèm CV 4168*

### 6.1 Xác định đúng chủ thể ban hành — BƯỚC QUAN TRỌNG NHẤT

**Bước 1 — Đọc nội dung văn bản → phân loại:**

**Văn bản PHẢI do UBND xã (tập thể) ban hành** — ký `TM. UBND / CHỦ TỊCH`:
- Chương trình công tác năm
- Kế hoạch phát triển KT-XH hằng năm
- Dự toán và quyết toán ngân sách
- Tổ chức bộ máy, nhân sự thuộc thẩm quyền UBND
- Đề án lớn về quốc phòng, an ninh
- Kiểm điểm công tác chỉ đạo, điều hành hằng năm
- Các vấn đề theo khoản 2 Điều 40 Luật TCCQĐP

**Văn bản do Chủ tịch (cá nhân) ban hành** — ký `CHỦ TỊCH`:
- Tất cả chỉ đạo, điều hành thường xuyên ngoài danh sách trên
- Phân công, ủy quyền cho PCT và người đứng đầu đơn vị
- Quyết định xử lý công việc trong phạm vi thẩm quyền cá nhân

**Bước 2 — Kiểm tra hồ sơ đi kèm theo phân loại:**

| Phân loại | Hồ sơ bắt buộc phải có |
|---|---|
| **Thẩm quyền tập thể UBND** | Biên bản phiên họp UBND (≥2/3 TV dự, >1/2 TV đồng ý) HOẶC Phiếu lấy ý kiến thành viên UBND (kết quả đạt >1/2) |
| **Thẩm quyền cá nhân Chủ tịch** | Phiếu trình có đủ ý kiến: Chuyên viên → Trưởng/Phó phòng → Phó CT → **Chủ tịch quyết định** |
| **Phó Chủ tịch ký thay Chủ tịch** | Phiếu trình có đầy đủ **và** Chủ tịch đã có ý kiến đồng ý trong Phiếu trình; HOẶC có văn bản ủy quyền điều hành khi CT đi vắng |

**Lỗi nghiêm trọng:**
- Chủ tịch ký văn bản thuộc thẩm quyền tập thể UBND → vô hiệu lực pháp lý
- PCT ký văn bản mà Phiếu trình thiếu ý kiến Chủ tịch → vô hiệu lực pháp lý

### 6.2 Kiểm tra Phiếu trình (Theo QĐ 210/QĐ-UBND)

Phiếu trình là tài liệu **BẮT BUỘC** trong mọi hồ sơ trình CT/PCT ký ban hành văn bản. Phải đủ 5 thành phần có chữ ký:

```
[1] Chuyên viên soạn thảo:  tóm tắt, đề xuất, ký tên
[2] Trưởng phòng / Phó TP:  cho ý kiến, ký tên
[3] Phó Chủ tịch phụ trách: cho ý kiến, ký tên
[4] Chủ tịch:               quyết định (đồng ý / chưa đồng ý
                             / đưa ra phiên họp / ý kiến khác)
```

**Trường hợp PCT ký thay Chủ tịch:**
```
→ Phiếu trình VẪN PHẢI có ý kiến của Chủ tịch ở bước [4]
→ Chủ tịch ghi ý kiến đồng ý cho PCT ký thay
→ Nếu CT đi vắng hoàn toàn: phải có VB ủy quyền điều hành riêng
```

### 6.3 Kiểm tra thông báo kết luận họp

Theo QĐ 210/QĐ-UBND, thông báo kết luận họp PHẢI có đủ 4 yếu tố:
```
✅ Rõ việc (nội dung cụ thể)
✅ Rõ đơn vị chủ trì (ai chịu trách nhiệm)
✅ Rõ thời hạn (ngày hoàn thành)
✅ Rõ trách nhiệm kiểm tra, đôn đốc (ai theo dõi)
```
Thiếu bất kỳ yếu tố nào → CẦN SỬA

### 6.4 Kiểm tra văn bản ủy quyền

Theo QĐ 210/QĐ-UBND:
- Ủy quyền PHẢI bằng văn bản
- Phải xác định rõ: nội dung + phạm vi + thời hạn + trách nhiệm
- Người được ủy quyền **không được ủy quyền tiếp**

### 6.5 Kiểm tra điều kiện phiên họp UBND xã hợp lệ

| Điều kiện | Quy định |
|---|---|
| Số thành viên dự họp tối thiểu | ≥ 2/3 tổng số thành viên UBND xã |
| Thông qua nghị quyết/quyết định | > 1/2 tổng số thành viên tán thành |
| Gửi tài liệu trước họp | ≥ 2 ngày làm việc |
| Biên bản họp có chữ ký | Chánh VP HĐND&UBND xã xác nhận |

### 6.6 Lịch tiếp công dân Chủ tịch UBND xã Nghĩa Lâm

Theo QĐ 210/QĐ-UBND: **ít nhất 1 ngày/tháng** (định kỳ), kết hợp đột xuất khi vụ việc phức tạp, đông người.

> **Xem chi tiết:** `references/quy-che-lam-viec-ubnd-xa.md`
