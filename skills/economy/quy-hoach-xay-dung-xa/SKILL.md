---
name: quy-hoach-xay-dung-xa
description: "Hỗ trợ toàn bộ nghiệp vụ quy hoạch xây dựng tại UBND xã Nghĩa Lâm, bao gồm: lập, thẩm định, phê duyệt, điều chỉnh, công bố quy hoạch chung xã, quy hoạch chi tiết điểm dân cư, quy hoạch nông thôn mới, quy chế quản lý kiến trúc, quản lý xây dựng theo quy hoạch. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: quy hoạch xây dựng, quy hoạch chung xã, quy hoạch chi tiết, quy hoạch điểm dân cư nông thôn, quy chế quản lý kiến trúc, chỉ giới xây dựng, chỉ giới đường đỏ, mật độ xây dựng, hệ số sử dụng đất, công bố quy hoạch, vi phạm quy hoạch, điều chỉnh quy hoạch, quy hoạch nông thôn mới tiêu chí 1, bản đồ quy hoạch, đất quy hoạch, đất trong quy hoạch, thu hồi vì quy hoạch. Cũng kích hoạt với: QHXD, QH chung, QH chi tiết, điểm dân cư, quy chế kiến trúc, NĐ 145/2025, Luật QH ĐT&NT, Thông tư 10/2026/TT-BXD, quy hoạch NTM, tiêu chí 1 NTM, hành lang bảo vệ, chỉ giới, khoảng lùi, Sở Xây dựng quy hoạch."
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


# Quy Hoạch Xây Dựng — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> Căn cứ: **Luật Quy hoạch Đô thị và Nông thôn** | **NĐ 145/2025/NĐ-CP** (phân định + phân quyền quy hoạch) | **Thông tư 10/2026/TT-BXD** (tiêu chí NTM về quy hoạch) | **NĐ 140/2025, NĐ 144/2025** (thẩm quyền XD)

> ⚠️ **Đặc thù Nghĩa Lâm:** Xã mới thành lập 01/7/2025 từ 4 xã cũ (Nghĩa Lâm, Nghĩa Lộc, Nghĩa Khánh, Nghĩa Hồng). Hiện chưa có quy hoạch chung xã mới. Đang áp dụng chuyển tiếp quy hoạch SDĐ huyện Nghĩa Đàn và các quy hoạch nông thôn mới của 4 xã cũ.

---

## 1. PHÂN ĐỊNH THẨM QUYỀN QUY HOẠCH — XÃ VÀ TỈNH

### 1.1 UBND xã Nghĩa Lâm CÓ THẨM QUYỀN

| Nhiệm vụ | Nội dung | Ai phê duyệt |
|---|---|---|
| **Đề xuất, tổ chức lập** quy hoạch chung xã | Chuẩn bị nhiệm vụ, thuê tư vấn, lấy ý kiến cộng đồng | UBND tỉnh phê duyệt |
| **Đề xuất, tổ chức lập** quy hoạch chi tiết điểm dân cư nông thôn | Chuẩn bị nhiệm vụ, hồ sơ trình | UBND tỉnh phê duyệt |
| **Công bố, niêm yết công khai** quy hoạch sau khi được phê duyệt | Niêm yết tại trụ sở xã, thông báo đến từng thôn | UBND xã thực hiện |
| **Quản lý xây dựng theo quy hoạch** | Kiểm tra, giám sát công trình trên địa bàn | CT UBND xã chỉ đạo |
| **Cung cấp thông tin quy hoạch** cho người dân | Xác nhận vị trí đất trong/ngoài quy hoạch | CC Địa chính-XD thực hiện |
| **Đề xuất điều chỉnh cục bộ** quy hoạch khi cần | Lập tờ trình trình Sở Xây dựng/UBND tỉnh | UBND tỉnh quyết định |
| **Phê duyệt quy chế quản lý kiến trúc** điểm dân cư nông thôn | Sau khi Sở XD thẩm định | CT UBND xã ký (nếu được phân cấp) |

### 1.2 THUỘC TỈNH — Xã đề xuất, tỉnh quyết định

- Phê duyệt quy hoạch chung xã
- Phê duyệt quy hoạch chi tiết xây dựng điểm dân cư nông thôn
- Điều chỉnh tổng thể quy hoạch
- Phê duyệt quy chế quản lý kiến trúc (khi không phân cấp cho xã)
- Cấp phép công trình lớn, khu đô thị

---

## 2. THỰC TRẠNG QUY HOẠCH TẠI NGHĨA LÂM (2026)

### 2.1 Tình trạng hiện tại

| Loại quy hoạch | Tình trạng | Xử lý chuyển tiếp |
|---|---|---|
| Quy hoạch chung xã Nghĩa Lâm mới | **Chưa có** — đang lập | Dùng QH SDĐ huyện Nghĩa Đàn cũ |
| QH chi tiết điểm dân cư trung tâm xã | **Chưa có** | Đang tổ chức lập |
| QH nông thôn mới 4 xã cũ | Còn hiệu lực chuyển tiếp | Áp dụng theo từng khu vực cũ |
| Quy chế quản lý kiến trúc | **Chưa có** cho xã mới | Chưa ban hành |
| Bản đồ địa chính | Đang tích hợp từ 4 xã cũ | CC Địa chính phối hợp VPĐKĐĐ tỉnh |

### 2.2 Hệ quả thực tiễn

- **Phần lớn nhà ở nông thôn** tại Nghĩa Lâm thuộc khu vực **chưa có quy hoạch chi tiết** → **được miễn phép xây dựng** (dưới 7 tầng) nhưng chủ đầu tư phải cam kết phù hợp quy hoạch
- Khi giải quyết hồ sơ cấp GCN, CMĐSDĐ, cấp phép XD: **đối chiếu bản đồ quy hoạch SDĐ huyện Nghĩa Đàn** và quy hoạch NTM của xã cũ tương ứng
- Vướng mắc về quy hoạch → hỏi **Sở Xây dựng tỉnh Nghệ An** (phòng quy hoạch)

---

## 3. CÁC LOẠI QUY HOẠCH XÂY DỰNG XÃ CẦN BIẾT

### 3.1 Quy hoạch chung xã

**Mục đích:** Xác định định hướng phát triển không gian, sử dụng đất, hạ tầng kỹ thuật, hạ tầng xã hội toàn xã trong 10–20 năm.

**Thành phần hồ sơ** (khi xã tổ chức lập trình tỉnh phê duyệt):
- Tờ trình của UBND xã
- Báo cáo thuyết minh quy hoạch
- Bản đồ hiện trạng (tỷ lệ 1/5.000 hoặc 1/10.000)
- Bản đồ quy hoạch sử dụng đất
- Bản đồ quy hoạch hạ tầng kỹ thuật
- Danh mục công trình ưu tiên đầu tư

**Vai trò UBND xã:**
- Phối hợp cung cấp số liệu hiện trạng, số liệu dân số, kinh tế-xã hội
- Tổ chức lấy ý kiến cộng đồng dân cư (bắt buộc, có biên bản)
- Thẩm định sơ bộ trước khi trình Sở Xây dựng
- Công bố công khai sau khi tỉnh phê duyệt (niêm yết tại trụ sở, thông báo thôn)

### 3.2 Quy hoạch chi tiết điểm dân cư nông thôn

**Mục đích:** Xác định cụ thể lô đất, tuyến đường, công trình hạ tầng trong khu vực trung tâm xã hoặc điểm dân cư mới.

**Khi nào cần lập:**
- Khi có dự án khu dân cư mới tập trung
- Khi cần tái định cư, chỉnh trang khu dân cư hiện hữu
- Khi phục vụ tiêu chí NTM (tiêu chí 1.2)

**Nội dung chính:**
- Phân lô, xác định diện tích từng lô đất ở
- Chỉ giới xây dựng, khoảng lùi từng lô
- Mặt cắt đường, hành lang bảo vệ
- Vị trí, quy mô công trình hạ tầng (điện, nước, thoát nước, VSMT)

### 3.3 Quy chế quản lý kiến trúc điểm dân cư nông thôn

**Mục đích:** Quy định về hình thức kiến trúc, màu sắc, vật liệu xây dựng, chiều cao tối đa, mật độ tối đa cho từng khu vực.

**Tại Nghĩa Lâm:** Chưa ban hành. Khi lập, phải lấy ý kiến cộng đồng và Sở Xây dựng thẩm định.

**Nội dung thường có:**
- Phân vùng kiến trúc (trung tâm xã, khu dân cư, vùng sản xuất)
- Quy định số tầng tối đa từng vùng
- Quy định mật độ xây dựng, hệ số SDĐ
- Màu sắc, vật liệu khuyến khích/cấm sử dụng
- Kiến trúc đặc trưng bản sắc địa phương

---

## 4. CÁC CHỈ TIÊU QUY HOẠCH THƯỜNG GẶP

### 4.1 Giải thích các khái niệm cơ bản

| Khái niệm | Định nghĩa | Ứng dụng thực tế |
|---|---|---|
| **Chỉ giới đường đỏ** | Ranh giới phần đất dành cho đường (kể cả vỉa hè) | Không được xây vào hoặc vượt qua |
| **Chỉ giới xây dựng** | Ranh giới được phép xây công trình | Thường lùi vào so với chỉ giới đường đỏ |
| **Khoảng lùi** | Khoảng cách từ chỉ giới đường đỏ đến mặt trước nhà | Quy hoạch quy định cụ thể (thường 2–6m) |
| **Mật độ xây dựng** | Tỷ lệ % diện tích xây dựng/diện tích lô đất | Nhà ở nông thôn thường ≤ 80% |
| **Hệ số sử dụng đất (FAR)** | Tổng diện tích sàn/diện tích lô đất | Phụ thuộc số tầng và mật độ |
| **Cốt nền** | Cao độ mặt đất xây dựng so với mực nước biển | Phải đảm bảo thoát lũ |

### 4.2 Hành lang bảo vệ bắt buộc tại Nghĩa Lâm

| Công trình hạ tầng | Hành lang bảo vệ tối thiểu | Lưu ý |
|---|---|---|
| **Quốc lộ 15** | 50m từ tim đường (đất nông thôn) | Không cấp phép XD trong hành lang |
| **Quốc lộ 48** | 50m từ tim đường | Như trên |
| **Tỉnh lộ** | 30m từ tim đường | |
| **Đường huyện** | 15–20m từ tim đường | Theo từng tuyến |
| **Đường điện cao thế 110kV** | 15m mỗi bên | Tính từ dây ngoài cùng |
| **Đường điện trung thế 22kV** | 6m mỗi bên | |
| **Suối, kênh mương thủy lợi** | 5–10m từ mép bờ | Theo QH thủy lợi |
| **Hồ đập thủy lợi** | Theo thiết kế từng công trình | Hỏi Phòng Kinh tế |

> ⚠️ **Bắt buộc kiểm tra hành lang** trước khi thẩm định hồ sơ GPXD hoặc GCN. Nếu không chắc → hỏi CC Địa chính-XD tra bản đồ.

---

## 5. TIÊU CHÍ NTM VỀ QUY HOẠCH (Tiêu chí 1 — Thông tư 10/2026/TT-BXD)

### 5.1 Ba tiêu chí cụ thể

**Tiêu chí 1.1 — Quy hoạch chung:**
- Có quy hoạch chung xã hoặc quy hoạch đô thị được phê duyệt
- Đã công bố công khai đúng thời hạn
- Đã ban hành kế hoạch thực hiện quy hoạch

**Tiêu chí 1.2 — Quy hoạch chi tiết:**
- Có quy hoạch chi tiết xây dựng trung tâm xã HOẶC quy hoạch chi tiết điểm dân cư mới được phê duyệt

**Tiêu chí 1.3 — Quy chế kiến trúc:**
- Có quy chế quản lý kiến trúc được phê duyệt HOẶC đã được tích hợp trong quy hoạch chung xã

### 5.2 Tình trạng đáp ứng tiêu chí của Nghĩa Lâm

| Tiêu chí | Tình trạng | Việc cần làm |
|---|---|---|
| 1.1 — Quy hoạch chung | ⚠️ Chưa có QH chung xã mới | Ưu tiên tổ chức lập, trình tỉnh phê duyệt |
| 1.2 — Quy hoạch chi tiết | ⚠️ Chưa có | Lập sau khi có QH chung |
| 1.3 — Quy chế kiến trúc | ⚠️ Chưa có | Lập sau khi có QH chung hoặc tích hợp vào QH chung |

> **Lưu ý:** 3 tiêu chí này là điều kiện tiên quyết để xét công nhận xã NTM. UBND xã cần ưu tiên trình UBND tỉnh phê duyệt kinh phí lập quy hoạch chung xã Nghĩa Lâm.

---

## 6. QUY TRÌNH LẬP VÀ PHÊ DUYỆT QUY HOẠCH

### 6.1 Quy trình tổng quát (xã tổ chức, tỉnh phê duyệt)

```
Bước 1: UBND xã lập Tờ trình đề nghị lập quy hoạch → gửi Sở Xây dựng
    ↓
Bước 2: Sở Xây dựng tham mưu UBND tỉnh chấp thuận chủ trương + cấp kinh phí
    ↓
Bước 3: UBND xã tổ chức đấu thầu/lựa chọn đơn vị tư vấn lập QH
    ↓
Bước 4: Tư vấn khảo sát, lập hồ sơ quy hoạch
    ↓
Bước 5: UBND xã tổ chức LẤY Ý KIẾN CỘNG ĐỒNG (bắt buộc — có biên bản)
    ↓
Bước 6: UBND xã tổng hợp ý kiến, hoàn thiện hồ sơ
    ↓
Bước 7: Sở Xây dựng thẩm định
    ↓
Bước 8: UBND tỉnh phê duyệt (CT UBND tỉnh ký Quyết định)
    ↓
Bước 9: UBND xã CÔNG BỐ công khai trong 30 ngày kể từ ngày phê duyệt
    ↓
Bước 10: Niêm yết bản đồ, thuyết minh tại trụ sở + các thôn; cập nhật lên Cổng TTĐT
```

### 6.2 Lấy ý kiến cộng đồng — yêu cầu bắt buộc

- **Hình thức:** Họp cộng đồng tại từng thôn + niêm yết công khai tối thiểu 30 ngày
- **Thành phần:** Đại diện hộ dân, đoàn thể, cán bộ thôn
- **Biên bản:** Ghi đầy đủ ý kiến đồng thuận, phản đối, kiến nghị
- **Tích hợp ý kiến:** Tư vấn phải giải trình từng ý kiến không tiếp thu

---

## 7. CÔNG BỐ VÀ QUẢN LÝ SAU KHI QH ĐƯỢC PHÊ DUYỆT

### 7.1 Trách nhiệm công bố (trong 30 ngày)

- Niêm yết **Quyết định phê duyệt** và **bản đồ quy hoạch** tại trụ sở UBND xã
- Gửi bản sao hồ sơ quy hoạch đến từng thôn để niêm yết
- Đăng tải trên **Cổng Thông tin điện tử xã** (nếu có) và Cổng TTĐT tỉnh
- Thông báo đến người dân qua loa phát thanh, họp thôn

### 7.2 Cung cấp thông tin quy hoạch theo yêu cầu

Khi người dân hoặc doanh nghiệp yêu cầu xác nhận thông tin quy hoạch:
- CC Địa chính-XD tra cứu bản đồ quy hoạch
- Cung cấp thông tin: thửa đất nằm trong vùng nào, chức năng sử dụng đất theo QH, chỉ tiêu xây dựng (nếu có QH chi tiết)
- **Không xác nhận bằng văn bản** khi chưa có quy hoạch chi tiết hoặc thông tin chưa rõ → hướng dẫn hỏi Sở Xây dựng

### 7.3 Giám sát thực hiện quy hoạch

- CC Địa chính-XD định kỳ rà soát công trình xây dựng so với quy hoạch
- Phát hiện vi phạm quy hoạch → lập biên bản, báo cáo CT UBND xã
- Trường hợp vi phạm nghiêm trọng → báo cáo Sở Xây dựng

---

## 8. ĐIỀU CHỈNH QUY HOẠCH

### 8.1 Khi nào phải điều chỉnh

- Quy hoạch không còn phù hợp thực tiễn (phát triển KT-XH thay đổi)
- Có dự án lớn cần điều chỉnh chức năng sử dụng đất
- Theo yêu cầu của cấp trên
- Định kỳ rà soát (thường 5 năm/lần)

### 8.2 Phân loại điều chỉnh

| Loại | Nội dung | Thẩm quyền |
|---|---|---|
| **Điều chỉnh tổng thể** | Thay đổi cơ bản định hướng, ranh giới, cơ cấu SDĐ | UBND tỉnh phê duyệt lại toàn bộ |
| **Điều chỉnh cục bộ** | Thay đổi 1 khu vực nhỏ, không ảnh hưởng tổng thể | UBND tỉnh phê duyệt theo đề xuất của xã |

### 8.3 Quy trình đề xuất điều chỉnh cục bộ

```
UBND xã lập Tờ trình đề xuất điều chỉnh cục bộ
  - Nêu lý do cụ thể
  - Phạm vi điều chỉnh (thửa đất/khu vực)
  - Đề xuất chức năng mới
  - Đính kèm bản đồ vị trí
    ↓
Gửi Sở Xây dựng → Sở thẩm định → Trình UBND tỉnh
    ↓
UBND tỉnh quyết định (chấp thuận/không chấp thuận)
```

> ⚠️ **Không tự điều chỉnh hoặc bỏ qua quy hoạch** khi cấp phép hay cấp GCN — đây là vi phạm nghiêm trọng. Mọi trường hợp vướng mắc quy hoạch phải hỏi Sở Xây dựng trước.

---

## 9. CÁC TÌNH HUỐNG THƯỜNG GẶP VÀ CÁCH XỬ LÝ

| Tình huống | Cách xử lý an toàn |
|---|---|
| Dân xin cấp phép XD nhưng chưa rõ có QH chi tiết không | CC Địa chính-XD tra bản đồ QH → nếu chưa có QH chi tiết: miễn phép nhưng yêu cầu cam kết tuân thủ QH |
| Dân hỏi đất của họ có nằm trong QH gì không | CC Địa chính-XD tra bản đồ QH hiện hành → cung cấp thông tin miệng hoặc phiếu tra cứu, không xác nhận văn bản nếu chưa chắc |
| Dự án xin đất nằm trong vùng QH đất ở nhưng thực tế là đất rừng | Báo cáo Sở NN&MT + Sở Xây dựng trước khi giải quyết |
| Người dân phản đối quy hoạch, không đồng ý bàn giao mặt bằng | Giải thích QH đã được công bố công khai; nếu có khiếu nại → xử lý theo Luật Khiếu nại |
| Quy hoạch cũ của 4 xã cũ mâu thuẫn nhau ở vùng giáp ranh | Báo cáo Sở Xây dựng xin ý kiến; tạm thời không cấp phép vùng mâu thuẫn cho đến khi có QH mới |
| Nhà đầu tư muốn làm dự án nhưng chưa có QH chi tiết | Hướng dẫn nhà đầu tư làm việc trực tiếp với Sở Xây dựng; xã phối hợp cung cấp thông tin |

---

## 10. MẪU CÂU VĂN BẢN THƯỜNG DÙNG

**Khi xác nhận thông tin quy hoạch (chưa có QH chi tiết):**
> "UBND xã Nghĩa Lâm xác nhận thửa đất số [...], tờ bản đồ số [...] tại thôn [...], xã Nghĩa Lâm hiện nằm trong vùng [...] theo quy hoạch sử dụng đất huyện Nghĩa Đàn (đang áp dụng chuyển tiếp). Xã Nghĩa Lâm hiện chưa có quy hoạch chi tiết. Đề nghị liên hệ Sở Xây dựng tỉnh Nghệ An để được hướng dẫn thêm."

**Khi trả lời dân về miễn phép XD:**
> "Căn cứ khoản 2 Điều 43 Luật Xây dựng số 135/2025/QH15, nhà ở riêng lẻ nông thôn dưới 7 tầng tại khu vực chưa có quy hoạch chi tiết được miễn giấy phép xây dựng. Tuy nhiên, chủ đầu tư có trách nhiệm đảm bảo công trình phù hợp với quy hoạch sử dụng đất và các quy định pháp luật về xây dựng."

📌 *Câu trên chỉ dùng khi trả lời câu hỏi quy hoạch. Toàn bộ điều kiện miễn phép, hồ sơ và quy trình cấp GPXD xem `cap-phep-xay-dung-xa` (mục 1, 2, 3, 4).*

**Khi đề xuất lập quy hoạch chung xã:**
> "UBND xã Nghĩa Lâm kính trình UBND tỉnh Nghệ An xem xét, chấp thuận chủ trương lập quy hoạch chung xã Nghĩa Lâm giai đoạn 2026–2040, tầm nhìn đến 2050 để làm căn cứ quản lý xây dựng, cấp giấy phép xây dựng, cấp giấy chứng nhận quyền sử dụng đất và thực hiện tiêu chí số 1 trong xây dựng nông thôn mới."

---

## 11. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung | Ghi chú |
|---|---|---|
| **Luật QH Đô thị và Nông thôn** | Khung pháp lý lập, thẩm định, phê duyệt QH | Văn bản gốc |
| **NĐ 145/2025/NĐ-CP** | Phân định + phân quyền quy hoạch 2 cấp | Xác định thẩm quyền xã |
| **Thông tư 10/2026/TT-BXD** | Tiêu chí NTM về quy hoạch, GT, nhà ở, thoát nước | Tiêu chí 1.1–1.3 |
| **NĐ 140/2025/NĐ-CP** | Phân định thẩm quyền XD | Liên quan cấp phép |
| **NĐ 144/2025/NĐ-CP** | Phân quyền, phân cấp XD | Bổ sung thẩm quyền xã |
| **QĐ phê duyệt QH SDĐ huyện Nghĩa Đàn** | QH đang áp dụng chuyển tiếp | Cần lưu bản gốc tại xã |

---

## 11bis. TÀI LIỆU THAM CHIẾU BỔ SUNG (thư mục `references/`)

| Tệp | Nội dung | Khi nào đọc |
|---|---|---|
| `quy-hoach-do-thi-nong-thon-xa.md` | Ba vai trò của UBND xã trong quy hoạch; quy trình 8 bước lập - thẩm định - phê duyệt; quy hoạch tổng mặt bằng (quy trình rút gọn); rà soát và điều chỉnh; quy định chuyển tiếp; Sở Xây dựng là đầu mối hỏi | Khi lập hồ sơ trình quy hoạch, quy hoạch tổng mặt bằng, hoặc xử lý chuyển tiếp |

> ⚠️ Tệp trên chuyển từ skill `dat-dai-xay-dung-xa` (dừng sử dụng ngày 24/8/2026), cập nhật đến 5/2026 — kiểm tra hiệu lực trước khi dẫn chiếu vào hồ sơ.

---

## 12. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`cap-phep-xay-dung-xa`** — 📌 **nơi giữ toàn bộ chi tiết cấp giấy phép xây dựng**: thẩm quyền cấp GPXD, trường hợp miễn phép, thành phần hồ sơ, quy trình thẩm định, gia hạn - điều chỉnh - thu hồi, xử lý vi phạm trật tự xây dựng. Skill này **không viết lại chi tiết GPXD**, chỉ cung cấp đầu vào quy hoạch (quy hoạch chi tiết, chỉ giới, hành lang bảo vệ) để phục vụ thẩm định GPXD
- **`dat-dai-xa`** — khi QH liên quan đến chuyển mục đích SDĐ, thu hồi đất theo QH
- **`mtqg-ntm-xa`** — khi rà soát tiêu chí 1 (QH), tiêu chí 2 (GT), tiêu chí 9 (nhà ở)
- **`cap-giay-chung-nhan-qsd-dat`** — khi cấp GCN cần đối chiếu QH để xác định mục đích SDĐ
- **`dau-tu-cong-xa`** — khi lập dự án đầu tư hạ tầng cần căn cứ QH
