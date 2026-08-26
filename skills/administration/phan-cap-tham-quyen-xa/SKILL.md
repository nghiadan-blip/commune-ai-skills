---
name: phan-cap-tham-quyen-xa
description: "Tra cứu nhanh phân định thẩm quyền của chính quyền địa phương 02 cấp (tỉnh-xã) theo hệ thống 28 Nghị định ban hành tháng 6/2025, có hiệu lực từ 01/7/2025. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về thẩm quyền của xã trong bất kỳ lĩnh vực nào: tư pháp, hộ tịch, chứng thực, thuế, tài chính, ngân sách, tài sản công, nội vụ, cán bộ công chức, nông nghiệp, môi trường, khoa học công nghệ, văn hóa thể thao du lịch, công thương, xây dựng, quy hoạch đô thị nông thôn, thanh tra, giáo dục, y tế, đất đai, dân tộc tôn giáo. Cũng kích hoạt với: NĐ 120 đến NĐ 151/2025, phân quyền phân cấp 2 cấp, thẩm quyền xã trong lĩnh vực X, xã có được làm Y không, ai có thẩm quyền quyết định Z, phân định thẩm quyền tỉnh-xã, không còn cấp huyện, mô hình 2 cấp từ 01/7/2025, an toàn thực phẩm xã, ATTP cấp xã, cấp giấy chứng nhận ATTP, dịch vụ ăn uống xã, sản xuất nước đá, NĐ 148/2025 y tế."
---


## v0.8 Migration Guard

- Purpose: operate only within phân định thẩm quyền và phân quyền giữa tỉnh và xã workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Phân Định Thẩm Quyền Chính Quyền 2 Cấp — Xã Nghĩa Lâm

> **Căn cứ:** 28 Nghị định ban hành tháng 6/2025, hiệu lực từ **01/7/2025** cùng ngày thực hiện mô hình chính quyền 2 cấp theo Luật 72/2025/QH15.

---

## 1. DANH MỤC 28 NGHỊ ĐỊNH PHÂN ĐỊNH THẨM QUYỀN

| NĐ số | Lĩnh vực | Loại |
|---|---|---|
| **120/2025** | Tư pháp — phân định thẩm quyền 2 cấp | Phân định |
| **121/2025** | Tư pháp — phân quyền, phân cấp | Phân quyền |
| **122/2025** | Quản lý thuế | Phân quyền |
| **124/2025** | Dân tộc, tín ngưỡng, tôn giáo | Phân định + Phân quyền |
| **125/2025** | Tài chính — phân định thẩm quyền 2 cấp | Phân định |
| **126/2025** | Dự trữ quốc gia | Phân quyền |
| **127/2025** | Tài sản công | Phân cấp |
| **128/2025** | Nội vụ — phân quyền, phân cấp | Phân quyền |
| **129/2025** | Nội vụ — phân định thẩm quyền 2 cấp | Phân định |
| **130/2025** | Thống kê | Phân quyền |
| **131/2025** | Nông nghiệp và môi trường — phân định 2 cấp | Phân định |
| **132/2025** | Khoa học và Công nghệ — phân định 2 cấp | Phân định |
| **133/2025** | Khoa học và Công nghệ — phân quyền, phân cấp | Phân quyền |
| **134/2025** | Đối ngoại | Phân quyền |
| **136/2025** | Nông nghiệp và môi trường — phân quyền, phân cấp | Phân quyền |
| **137/2025** | Văn hóa, thể thao và du lịch — phân định 2 cấp | Phân định |
| **138/2025** | Văn hóa, thể thao và du lịch — phân quyền, phân cấp | Phân quyền |
| **139/2025** | Công Thương — phân định 2 cấp | Phân định |
| **140/2025** | Xây dựng — phân định 2 cấp | Phân định |
| **141/2025** | Thanh tra — phân định 2 cấp | Phân định |
| **142/2025** | Giáo dục và Đào tạo — phân định 2 cấp | Phân định |
| **143/2025** | Giáo dục và Đào tạo — phân quyền, phân cấp | Phân quyền |
| **144/2025** | Xây dựng — phân quyền, phân cấp | Phân quyền |
| **145/2025** | Quy hoạch đô thị và nông thôn | Phân định + Phân quyền |
| **146/2025** | Công nghiệp và thương mại — phân quyền, phân cấp | Phân quyền |
| **147/2025** | Y tế — phân định 2 cấp | Phân định |
| **148/2025** | Y tế — phân quyền, phân cấp | Phân quyền |
| **151/2025** | Đất đai — phân định + phân quyền, phân cấp | Phân định + Phân quyền |

---

## 2. NGUYÊN TẮC VẬN HÀNH MÔ HÌNH 2 CẤP

### 2.1 Cấu trúc mới (từ 01/7/2025)

```
TRUNG ƯƠNG
     ↕
TỈNH (cấp trung gian duy nhất)
     ↕
XÃ (cấp chính quyền địa phương cơ sở — trực tiếp với dân)
```

**Không còn cấp huyện** → Xã báo cáo thẳng tỉnh; tỉnh chỉ đạo thẳng xã.

### 2.2 Phân biệt 3 loại phân định

| Loại | Ý nghĩa | Thực tế |
|---|---|---|
| **Phân định thẩm quyền 2 cấp** | Xác định rõ tỉnh làm gì, xã làm gì | Bắt buộc tuân thủ theo ranh giới đã vạch |
| **Phân quyền** | Cấp trên giao hẳn quyền cho xã thực hiện độc lập | Xã được làm như thẩm quyền của mình, không xin phép từng vụ |
| **Phân cấp** | Giao một phần thẩm quyền, có thể thu hồi, phải báo cáo | Xã làm theo điều kiện và trong giới hạn được giao |

---

## 3. THẨM QUYỀN CẤP XÃ THEO TỪNG LĨNH VỰC

### 3.1 Tư pháp – Hộ tịch – Chứng thực (NĐ 120 + 121)

**Xã có thẩm quyền:**
- Đăng ký hộ tịch: khai sinh, kết hôn, khai tử, nhận cha/mẹ/con, thay đổi cải chính hộ tịch (trong nước)
- Chứng thực bản sao từ bản chính; chứng thực chữ ký; hợp đồng giao dịch về bất động sản
- Hòa giải cơ sở; phổ biến giáo dục pháp luật tại xã; quản lý tủ sách pháp luật

**Thuộc tỉnh (không phải xã):**
- Hộ tịch có yếu tố nước ngoài (kết hôn với người nước ngoài, nhận con nuôi nước ngoài)
- Công chứng (do Phòng Công chứng hoặc VP Công chứng tư)

### 3.2 Nội vụ – Cán bộ – Tổ chức (NĐ 128 + 129)

**Xã có thẩm quyền:**
- Tuyển dụng, quản lý, đánh giá, kỷ luật công chức cấp xã theo phân cấp tỉnh
- Quản lý người hoạt động không chuyên trách tại xã và tại thôn/xóm
- Tổ chức hội nghị cán bộ, công chức; kiểm điểm đánh giá hằng năm
- Báo cáo biên chế, tổ chức bộ máy lên tỉnh

### 3.3 Tài chính – Ngân sách – Tài sản công (NĐ 125 + 127)

**Xã có thẩm quyền:**
- Lập, chấp hành, quyết toán ngân sách xã trong phân cấp nguồn thu-nhiệm vụ chi
- Quản lý quỹ dự phòng NS xã; phân bổ tăng thu theo Luật NSNN 2015 và Luật 89/2025
- Quản lý, sử dụng tài sản công tại UBND xã (trụ sở, xe cộ, máy móc thiết bị)
- Thanh lý, điều chuyển tài sản theo phân cấp của tỉnh

### 3.4 Đất đai (NĐ 151/2025 + **QĐ 30/2026/QĐ-UBND Nghệ An**)

> ⚠️ **Từ 11/6/2026:** Thẩm quyền đất đai tại Nghệ An xác định theo **QĐ 30/2026/QĐ-UBND** (thay khoản 1 Điều 1 QĐ 676). Hiệu lực đến 01/3/2027.

**CT UBND xã có thẩm quyền rộng, bao gồm cả một số thẩm quyền MỚI từ 11/6/2026:**

- Giao đất, cho thuê đất, CMĐSDĐ cho **cá nhân, hộ gia đình**; giao đất không thu tiền cho tổ chức (Điều 118); **cho thuê đất tổ chức kinh tế trả tiền hàng năm** (không liên xã, không hỗn hợp) ← MỚI
- Cấp GCN sau khi xã ra QĐ giao đất/CMĐSDĐ
- **Quyết định giá đất cụ thể**; thành lập Hội đồng thẩm định giá đất cụ thể ← MỚI
- **Phê duyệt phương án đấu giá QSD đất** ← MỚI
- Quyết định thu hồi đất: theo Điều 78, 79; khoản 2 Điều 83; tự nguyện trả lại; nguy cơ tính mạng ← MỞ RỘNG
- Phê duyệt phương án bồi thường, hỗ trợ, TĐC; giá bán nhà ở TĐC ← MỚI
- **Chuyển hình thức SDĐ** (giao ↔ thuê hàng năm) ← MỚI
- **Quyết định trưng dụng đất** ← MỚI
- Giải quyết tranh chấp đất không có giấy tờ; phê duyệt phương án cưỡng chế thi hành quyết định giải quyết tranh chấp ← MỚI
- Chấp thuận phương án SDĐ nông nghiệp của tổ chức kinh tế; phê duyệt SDĐ lúa của cá nhân ← MỚI

**Thuộc CT UBND tỉnh (ủy quyền) — xã không có:**
- Cho thuê đất trả tiền **một lần** không miễn toàn bộ; giao đất **có thu tiền** SDĐ
- Thu hồi đất **do vi phạm pháp luật** (khoản 1 Điều 83 — trường hợp vi phạm)
- Dự án liên 2 xã trở lên; dự án hỗn hợp nhiều hình thức giao thuê
- Chấp thuận thỏa thuận nhận QSD đất để thực hiện dự án đầu tư

> Xem chi tiết bảng tra nhanh tại skill `dat-dai-xa` — Mục A5.

### 3.5 Nông nghiệp – Môi trường (NĐ 131 + 136)

**Xã có thẩm quyền:**
- Quản lý sản xuất nông, lâm, ngư nghiệp trên địa bàn; hướng dẫn kỹ thuật
- Theo dõi, phòng chống dịch bệnh cây trồng, vật nuôi; báo cáo Sở NNMT
- Phòng chống thiên tai, dịch bệnh cấp xã; quản lý đê điều, thủy lợi nhỏ
- Bảo vệ môi trường tại khu dân cư; xử lý vi phạm môi trường quy mô nhỏ
- Quản lý nghĩa trang, bãi tập kết rác theo phân cấp

> **Sở quản lý chuyên ngành:** Sở Nông nghiệp và Môi trường tỉnh Nghệ An (hợp nhất từ 01/7/2025 — thay cho Sở TNMT + Sở NN cũ).

### 3.6 Xây dựng – Quy hoạch (NĐ 140 + 144 + 145)

**Xã có thẩm quyền:**
- Cấp phép xây dựng nhà ở riêng lẻ nông thôn (Luật XD 135/2025)
- Quản lý trật tự xây dựng, xử lý vi phạm trong thẩm quyền
- Đề xuất, tổ chức lập quy hoạch xây dựng điểm dân cư nông thôn (tỉnh phê duyệt)
- Theo dõi thi công công trình trên địa bàn

**Thuộc tỉnh:** Cấp phép dự án lớn, khu đô thị, công trình đặc biệt.

### 3.7 Giáo dục (NĐ 142 + 143)

**Xã có thẩm quyền:**
- Quản lý cơ sở giáo dục mầm non, tiểu học được phân cấp
- Hỗ trợ phổ cập giáo dục, xóa mù chữ; vận động trẻ đến trường
- **Hội đồng Tư vấn Giáo dục xã** (NĐ 142/2025 + NĐ 315/2025): tổ chức tư vấn, phản biện chính sách giáo dục trên địa bàn
- Phối hợp với Sở GD&ĐT trong kiểm tra, đánh giá các cơ sở giáo dục

### 3.8 Y tế (NĐ 147 + 148)

**Xã có thẩm quyền:**
- Quản lý Trạm Y tế xã; đảm bảo nhân lực, cơ sở vật chất Trạm
- Triển khai các chương trình y tế quốc gia (tiêm chủng, kiểm soát dịch bệnh, SKSS)
- Vệ sinh an toàn thực phẩm tại cơ sở — kiểm tra hộ kinh doanh nhỏ
- Theo dõi, báo cáo tình hình sức khỏe, dịch bệnh cộng đồng

### 3.9 Văn hóa – Thể thao – Du lịch (NĐ 137 + 138)

**Xã có thẩm quyền:**
- Quản lý nhà văn hóa xã, nhà văn hóa thôn/xóm
- Tổ chức lễ hội truyền thống địa phương; quản lý hoạt động văn hóa
- Xây dựng làng/thôn văn hóa, gia đình văn hóa
- Quản lý di tích lịch sử được phân cấp
- Phối hợp phát triển du lịch cộng đồng, du lịch nông nghiệp (liên quan: Cánh đồng hoa hướng dương — TH Group)

### 3.10 Thanh tra – Kiểm tra (NĐ 141)

**Xã có thẩm quyền:**
- UBND xã tổ chức thanh tra, kiểm tra trong phạm vi QLNN của xã
- Tiếp công dân, phân loại, xử lý đơn thư trong thẩm quyền
- Phối hợp với thanh tra tỉnh khi được yêu cầu hoặc khi vụ việc vượt thẩm quyền

### 3.11 Dân tộc – Tôn giáo – Tín ngưỡng (NĐ 124)

**Xã có thẩm quyền:**
- Theo dõi, nắm tình hình dân tộc, tôn giáo, tín ngưỡng trên địa bàn
- Báo cáo định kỳ và đột xuất lên UBND tỉnh
- Phối hợp giải quyết vụ việc phát sinh liên quan dân tộc, tôn giáo
- Hỗ trợ thực hiện chính sách đối với đồng bào DTTS

### 3.12 Thuế (NĐ 122)

**Lưu ý:** Quản lý thuế do cơ quan thuế thực hiện. UBND xã hỗ trợ:
- Phối hợp khai thác thông tin về hộ kinh doanh, bất động sản trên địa bàn
- Xác nhận các thông tin liên quan đến địa bàn theo yêu cầu của cơ quan thuế

---

## 4. BẢNG TRA CỨU NHANH

| Câu hỏi thực tế | Trả lời |
|---|---|
| Xã có cấp phép kinh doanh không? | **Không** — thẩm quyền tỉnh (qua Sở KH&ĐT) |
| Xã có thể chứng thực hợp đồng mua bán nhà? | **Có** — theo NĐ 120, 121/2025 |
| Xã có thu hồi đất của tổ chức không? | **Có** (trường hợp tự nguyện, vi phạm theo Điều 82) — nhưng giao đất có thu tiền cho tổ chức thuộc tỉnh |
| Xã có cấp phép nhà ở 3 tầng không? | **Có** nếu là nhà ở riêng lẻ nông thôn |
| Ai duyệt quy hoạch SDĐ cấp xã? | **UBND tỉnh** (xã lập, HĐND xã thông qua, rồi trình tỉnh) |
| Ai phê duyệt dự án đầu tư > 5 tỷ? | **BCH Đảng bộ** cho chủ trương; **UBND tỉnh** phê duyệt đầu tư |
| Xã tự quyết chi NS bao nhiêu? | Trong phạm vi dự toán được duyệt và NS được phân cấp |
| Ai giải quyết tranh chấp đất giữa 2 hộ? | **Chủ tịch UBND xã** (sau khi hòa giải) |
| Hộ tịch người nước ngoài kết hôn với người Việt nộp đâu? | **UBND tỉnh** (không phải xã) |
| Quản lý TH Group làm cánh đồng hoa thuộc xã không? | **Có** phối hợp theo NĐ 138/2025 và NĐ 136/2025 |

---

## 5. SỞ NGÀNH TỈNH NGHỆ AN TƯƠNG ỨNG

| Lĩnh vực | Sở/Cơ quan tiếp nhận |
|---|---|
| Tư pháp, hộ tịch | Sở Tư pháp tỉnh Nghệ An |
| Tài chính, ngân sách | Sở Tài chính tỉnh Nghệ An |
| Nội vụ, cán bộ | Sở Nội vụ tỉnh Nghệ An |
| Đất đai, nông nghiệp, môi trường | **Sở Nông nghiệp và Môi trường** Nghệ An |
| Đăng ký đất đai (GCN) | Văn phòng Đăng ký Đất đai tỉnh Nghệ An |
| Xây dựng, quy hoạch | Sở Xây dựng tỉnh Nghệ An |
| Giáo dục | Sở Giáo dục và Đào tạo tỉnh Nghệ An |
| Y tế | Sở Y tế tỉnh Nghệ An |
| Văn hóa, du lịch | Sở Văn hóa, Thể thao và Du lịch tỉnh Nghệ An |
| Thanh tra | Thanh tra tỉnh Nghệ An |
| Dân tộc | Ban Dân tộc tỉnh Nghệ An |
| Thuế | Cục Thuế Nghệ An / Chi cục Thuế khu vực Nghĩa Đàn |

---

## 6. ĐIỀU HƯỚNG ĐẾN SKILLS CHUYÊN SÂU

| Cần tư vấn về | Dùng skill |
|---|---|
| Điều hành phiên họp UBND, phiếu trình ký, lịch công tác | `dieu-hanh-ubnd-xa` |
| Xin ý kiến Đảng ủy, mối quan hệ Đảng-Chính quyền | `dieu-hanh-dang-uy-xa` |
| Đất đai, GCN, thu hồi đất, tranh chấp đất | `dat-dai-xay-dung-xa` |
| Tiếp công dân, khiếu nại, tố cáo | `tiep-cong-dan-khieu-nai-to-cao` |
| Hộ nghèo, hộ cận nghèo, rà soát định kỳ | `ho-ngheo-can-ngheo-xa` |
| Thẩm định văn bản hành chính trước khi ký | `tham-dinh-van-ban-ubnd-xa` |

---

## PHÂN CẤP RIÊNG CỦA TỈNH NGHỆ AN (Lớp bổ sung — quan trọng với Nghĩa Lâm)

> Ngoài 28 NĐ Chính phủ, tỉnh Nghệ An ban hành thêm các quyết định phân cấp cụ thể xuống cấp xã. Đây là lớp thứ hai — áp dụng cho toàn bộ xã tỉnh Nghệ An, trong đó có xã Nghĩa Lâm.

### 1. PHÂN CẤP CÁN BỘ, CÔNG CHỨC, VIÊN CHỨC

**Theo QĐ 86/2025/QĐ-CTUBND và QĐ 87/2025/QĐ-UBND tỉnh Nghệ An (ngày 10/11/2025, hiệu lực 21/11/2025)**

**Chủ tịch UBND xã được thêm 9 thẩm quyền (tổng hợp từ cả 2 QĐ):**

| STT | Thẩm quyền | Căn cứ |
|-----|-----------|--------|
| 1 | **Điều động, luân chuyển, biệt phái công chức** giữa các phòng chuyên môn và tổ chức hành chính thuộc chính quyền cấp xã | QĐ 87 |
| 2 | **Điều động viên chức** giữa các đơn vị sự nghiệp công lập thuộc UBND xã | QĐ 87 |
| 3 | Quyết định **chuyển xếp lương, nâng bậc lương** (trước thời hạn/thường xuyên), **phụ cấp thâm niên** đối với công chức **ngạch chuyên viên chính và tương đương trở xuống** | QĐ 86 |
| 4 | **Xếp ngạch** đối với công chức ngạch chuyên viên và tương đương trở xuống | QĐ 86 |
| 5 | **Bổ nhiệm chức danh nghề nghiệp viên chức hạng I** (trừ tương đương chuyên viên cao cấp) trở xuống | QĐ 86 |
| 6 | Ký kết **hợp đồng thực hiện nhiệm vụ của công chức** (sau khi CT UBND tỉnh thống nhất) | QĐ 86 |
| 7 | Quyết định **chuyển xếp lương, nâng bậc lương, phụ cấp** đối với Thủ trưởng, Phó TT, VC hạng I (trừ CCCC) của đơn vị SN công lập thuộc thẩm quyền | QĐ 86, 87 |
| 8 | Quyết định **nghỉ hưu** đối với công chức, Thủ trưởng, Phó TT đơn vị sự nghiệp | QĐ 86, 87 |
| 9 | Quyết định **thôi việc** đối với công chức, Thủ trưởng, Phó TT đơn vị sự nghiệp | QĐ 86, 87 |

**UBND xã được thêm 3 thẩm quyền:**

| STT | Thẩm quyền | Điều kiện |
|-----|-----------|----------|
| 1 | **Phê duyệt đề án vị trí việc làm, đề án tinh giản biên chế** của đơn vị sự nghiệp công lập thuộc thẩm quyền | — |
| 2 | **Tuyển dụng công chức cấp xã** và **tuyển dụng viên chức** đơn vị SN thuộc thẩm quyền | Phải có kế hoạch tuyển dụng được UBND tỉnh phê duyệt trước |
| 3 | Tổ chức **xét thăng hạng viên chức hạng II trở xuống** đối với đơn vị SN công lập trực thuộc | Phải được UBND tỉnh phê duyệt đề án và chỉ tiêu trước |

### 2. Y TẾ — TRẠM Y TẾ XÃ (từ 01/01/2026)

**Theo Thông tư 43/2025/TT-BYT (Bộ Y tế, ngày 15/11/2025, hiệu lực 01/01/2026)**

Thay đổi mô hình căn bản — Trạm Y tế xã Nghĩa Lâm trở thành **đơn vị sự nghiệp công lập trực thuộc UBND xã**:

| Nội dung | Trước 01/01/2026 | Từ 01/01/2026 |
|---|---|---|
| Lãnh đạo | Trạm trưởng, Trạm phó | **Giám đốc, Phó Giám đốc** |
| Ai bổ nhiệm? | Giám đốc Trung tâm Y tế huyện | **Chủ tịch UBND xã** |
| Quản lý trực tiếp | Trung tâm Y tế huyện | **UBND xã** (bộ máy, nhân lực, tài sản, tài chính) |
| Hướng dẫn CM | Trung tâm Y tế huyện | **Sở Y tế** |
| Tư cách pháp nhân | Theo huyện | **Có con dấu, tài khoản riêng** |

**Thẩm quyền Chủ tịch UBND xã đối với Trạm Y tế:**
- Bổ nhiệm, bổ nhiệm lại, kéo dài, miễn nhiệm, từ chức, cho thôi chức vụ Giám đốc và Phó Giám đốc
- Quyết định chức năng, nhiệm vụ, cơ cấu tổ chức cụ thể của Trạm căn cứ thực tế địa bàn

> ⚠️ **Lộ trình:** Chậm nhất 31/12/2030 phải hoàn thành chuyển Trạm Y tế thành đơn vị SN công lập thuộc UBND xã.

### 3. TỔ CHỨC BỘ MÁY (NĐ 370/2025 sửa đổi NĐ 150/2025)

- UBND tỉnh Nghệ An quyết định **khung số lượng và tên gọi các phòng** thuộc UBND xã
- UBND xã quyết định cơ cấu tổ chức cụ thể trong khung tỉnh cho phép
- Khung không vượt quá **4,5 tổ chức/xã** (gồm phòng + Trung tâm PVHCC)

### 4. QUY HOẠCH ĐÔ THỊ VÀ NÔNG THÔN (Văn bản tỉnh Nghệ An)

UBND xã Nghĩa Lâm được **tổ chức lập điều chỉnh cục bộ quy hoạch đô thị và nông thôn** trong thẩm quyền — trình UBND tỉnh Nghệ An phê duyệt.

---

## NHỮNG VIỆC CẦN XIN Ý KIẾN/PHÊ DUYỆT UBND TỈNH NGHỆ AN (Không được tự quyết)

| Việc | Phải xin ai trước? |
|---|---|
| Kế hoạch tuyển dụng CC-VC | UBND tỉnh phê duyệt |
| Đề án vị trí việc làm, tinh giản biên chế | Sở NV thẩm định → UBND tỉnh |
| Xét thăng hạng VC (đề án + chỉ tiêu) | UBND tỉnh phê duyệt |
| Hợp đồng công chức (khoản 1, 3 Điều 4 NĐ 173/2025) | Ý kiến thống nhất CT UBND tỉnh |
| Điều chỉnh cục bộ quy hoạch | UBND tỉnh phê duyệt |
| Dự án ≥ 3 tỷ đồng | BTV ĐU xã → UBND tỉnh |

Đọc thêm: `references/nghe-an-phan-cap-rieng.md` — Chi tiết toàn bộ phân cấp riêng tỉnh Nghệ An

---

## CẬP NHẬT QUAN TRỌNG — VĂN BẢN TỈNH NGHỆ AN (Đến 04/2026)

> **Lớp thứ 4** — Văn bản hướng dẫn cụ thể, xác nhận chính thức từ các Sở của tỉnh Nghệ An. Ưu tiên áp dụng khi có xung đột với lớp trên.

### A. THẨM QUYỀN CẤP GCN SAU CHUYỂN MỤC ĐÍCH SDĐ

**Theo Công văn Sở NN&MT Nghệ An (thay thế CV 2402, tháng 3/2026):**

> ✅ **Chủ tịch UBND xã Nghĩa Lâm CÓ thẩm quyền ký GCN** đối với cá nhân, hộ gia đình trong các trường hợp **xã là cơ quan quyết định**: giao đất, cho thuê đất, cho phép CMĐSDĐ, điều chỉnh thời hạn, gia hạn, CHSDĐ, công nhận QSD đất, xác định lại diện tích đất ở.

**Căn cứ pháp lý:** Điểm b khoản 2 Điều 14 NĐ 49/2026/NĐ-CP + Xác nhận chính thức của Sở NN&MT Nghệ An

**Nguyên tắc:** Ai ra quyết định → người đó ký GCN:
- UBND tỉnh ra QĐ → Chi nhánh VPĐKĐĐ hoặc VPĐKĐĐ ký
- **Chủ tịch UBND xã ra QĐ → Chủ tịch UBND xã ký GCN**

### B. CHỨNG THỰC GIAO DỊCH BẤT ĐỘNG SẢN

**Theo QĐ 12/2026/QĐ-UBND (09/3/2026, hiệu lực 20/3/2026):**

Nghệ An chuyển giao thẩm quyền chứng thực giao dịch BĐS từ UBND xã sang tổ chức hành nghề công chứng tại **8 địa bàn đô thị**: Thành Vinh, Trường Vinh, Vinh Lộc, Cửa Lò, Diễn Châu, Quỳnh Lưu, Hưng Nguyên, Đô Lương.

> ✅ **Xã Nghĩa Lâm KHÔNG thuộc 8 địa bàn này** → **UBND xã Nghĩa Lâm vẫn giữ đầy đủ thẩm quyền chứng thực giao dịch BĐS.**

**Tuy nhiên:** Dân có quyền lựa chọn công chứng tại tổ chức hành nghề HOẶC chứng thực tại UBND xã — xã không được từ chối.

**Ngoại lệ xã vẫn thực hiện (kể cả 8 địa bàn đô thị):**
- Sửa đổi, bổ sung, hủy bỏ HĐ/giao dịch đã chứng thực trước 20/3/2026
- Giao dịch liên quan thừa kế

### C. QĐ 676 — Ý NGHĨA THỰC TẾ

**QĐ 676/QĐ-UBND ngày 25/02/2026** của UBND tỉnh Nghệ An:
- **Không phải** văn bản ủy quyền thêm thẩm quyền cho xã
- Chỉ cho phép **tiếp tục dùng khung NĐ 151/2025** trong thời gian chờ QĐ phân cấp mới theo NĐ 49/2026
- **Hết hiệu lực** khi UBND tỉnh ban hành QĐ phân cấp theo khoản 1 Điều 14 NĐ 49/2026

**Điều quan trọng của QĐ 676:** Sở NN&MT có nghĩa vụ **hướng dẫn ngay khi xã có đề nghị** — xã Nghĩa Lâm có thể gửi văn bản hỏi Sở NN&MT bất kỳ vướng mắc đất đai nào.

Đọc thêm: `references/nghe-an-van-ban-dat-dai-chung-thuc.md` — Phân tích chi tiết 4 văn bản tỉnh Nghệ An

---

## CẬP NHẬT LẦN 2 — VĂN BẢN NGHỆ AN (CNTT, NGƯỜI CÓ CÔNG, KHOÁNG SẢN)

### D. THẨM QUYỀN ĐẦU TƯ CNTT (NQ 12/2025/NQ-HĐND ngày 10/7/2025, hiệu lực 21/7/2025)

**HĐND tỉnh Nghệ An quy định thẩm quyền quyết định đầu tư, mua sắm ứng dụng CNTT chi thường xuyên:**

| Thẩm quyền | Mức giá trị | Ghi chú |
|---|---|---|
| **Chủ tịch UBND tỉnh** | ≥ 5 tỷ đồng/dự án | — |
| **Chủ tịch UBND xã** | < 5 tỷ đồng/dự án của cơ quan, đơn vị mình | Áp dụng cho UBND xã Nghĩa Lâm |
| **Chủ tịch UBND xã** | 1 tỷ – dưới 5 tỷ đồng/dự án | Với đơn vị sự nghiệp công lập thuộc cấp xã |
| Thủ trưởng đơn vị SN thuộc xã | < 1 tỷ đồng/dự án | Trưởng các đơn vị SN trực thuộc |

**Phạm vi áp dụng:** Đầu tư hệ thống thông tin, phần cứng, phần mềm, cơ sở dữ liệu, thuê dịch vụ CNTT không có sẵn trên thị trường dùng kinh phí chi thường xuyên ngân sách nhà nước.

> ⚠️ **Lưu ý:** Nếu đầu tư CNTT bằng chi đầu tư phát triển (không phải chi thường xuyên) → áp dụng Luật Đầu tư công, không áp dụng NQ này.

### E. NGƯỜI CÓ CÔNG — PHÂN CẤP NGÂN SÁCH (QĐ UBND tỉnh, 02/2026)

**Phân cấp thẩm quyền quản lý và sử dụng kinh phí chi thường xuyên thực hiện chính sách ưu đãi người có công:**

**UBND xã Nghĩa Lâm được giao (Điều 4 và Điều 5.3):**

| Nhiệm vụ | Thời hạn |
|---|---|
| **Quản lý và quyết toán** kinh phí chi thường xuyên ưu đãi NCC trong phạm vi quản lý | Theo Luật NSNN |
| Xây dựng **dự toán kinh phí NCC năm sau** gửi Sở Nội vụ tổng hợp | Trước 15/6 hằng năm |
| **Rà soát đối tượng, nhu cầu kinh phí** NCC trên địa bàn, gửi Sở Nội vụ | Trước 15/10 hằng năm |
| **Phân bổ, giao dự toán kinh phí NCC** cho cơ quan, đơn vị thuộc phạm vi | Sau khi UBND tỉnh giao dự toán |

**Lộ trình ngân sách NCC hằng năm:**
```
Trước 15/6: UBND xã lập dự toán NCC năm N+1 → gửi Sở Nội vụ
Sở NV tổng hợp → gửi Bộ NV, Bộ TC trước 30/6
NSTW phân bổ cho tỉnh → Sở NV đề xuất phân bổ → Sở TC trình UBND tỉnh → HĐND tỉnh duyệt
UBND tỉnh giao dự toán → UBND xã phân bổ cho đơn vị thuộc phạm vi
Trước 15/10: UBND xã rà soát lại đối tượng + KP → gửi Sở NV
Cuối năm: Sở NV thu hồi KP dư / bổ sung KP thiếu cho xã
```

### F. THỦ TỤC HÀNH CHÍNH ĐỊA CHẤT KHOÁNG SẢN (QĐ 763/QĐ-UBND ngày 05/3/2026)

**UBND tỉnh Nghệ An công bố 38 TTHC lĩnh vực địa chất và khoáng sản thuộc phạm vi chức năng của Sở NN&MT và UBND cấp xã.**

**Liên quan UBND xã:** UBND xã có vai trò phối hợp, tham gia ý kiến trong các TTHC khoáng sản trên địa bàn (theo phân cấp tại NĐ 136/2025). Không có thẩm quyền cấp phép khoáng sản.

Đọc thêm: `references/nghe-an-cntt-nguoi-co-cong.md`

---

## G. AN TOÀN THỰC PHẨM — THẨM QUYỀN VÀ QUY TRÌNH CẤP XÃ

> **Căn cứ:** HD Sở Y tế Nghệ An (tháng 7/2025) + CV 6997/UBND-VX ngày 17/7/2025 + NĐ 148/2025/NĐ-CP ngày 12/6/2025

### G1. Đối tượng UBND xã cấp Giấy chứng nhận ATTP

Từ 01/7/2025, **UBND cấp xã** có thẩm quyền cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP cho:

1. **Cơ sở sản xuất nước đá dùng liền** và nước đá dùng để chế biến thực phẩm (trừ cơ sở vừa sản xuất nước uống đóng chai vừa sản xuất nước đá → tỉnh quản lý)
2. **Cơ sở kinh doanh dịch vụ ăn uống** do UBND cấp huyện (trước đây)/cấp xã cấp Giấy đăng ký kinh doanh
3. **Cơ sở cung cấp suất ăn** trong trường mầm non, phổ thông (kể cả có giấy đăng ký doanh nghiệp)

**Không thuộc thẩm quyền xã:** Cơ sở sản xuất thực phẩm lớn, cơ sở nhập khẩu, cơ sở do Sở Y tế/Sở NN&MT quản lý.

### G2. Quy trình cấp Giấy chứng nhận ATTP tại xã

**Bước 1 — Tiếp nhận:** Trung tâm PVHCC xã tiếp nhận hồ sơ (trực tuyến hoặc trực tiếp)

**Hồ sơ gồm:** Đơn đề nghị + Bản sao ĐKKD + Thuyết minh cơ sở vật chất + Giấy xác nhận sức khoẻ chủ cơ sở và nhân viên + Giấy xác nhận tập huấn ATTP

**Bước 2 — Xử lý:** CC Văn hóa-Xã hội kiểm tra hồ sơ → lập kế hoạch thẩm định thực tế

**Bước 3 — Thẩm định:** CT UBND xã thành lập Đoàn thẩm định → thẩm định tại cơ sở → lập Biên bản kết quả (Đạt / Không đạt / Chờ hoàn thiện)

**Bước 4 — Cấp GCN:** CC Văn hóa-XH tham mưu → CT/PCT phụ trách ATTP ký GCN hoặc thông báo không đạt

**Thời hạn:** Tối đa **15 ngày làm việc** kể từ ngày nhận đủ hồ sơ hợp lệ. GCN có giá trị **3 năm**.

### G3. Số hiệu Giấy chứng nhận ATTP

Cấu trúc: `[STT]/[năm]/ATTP-CNĐK.[tên viết tắt]([huyện cũ])`

Ví dụ xã Nghĩa Lâm (thuộc huyện Nghĩa Đàn cũ): `03/2025/ATTP-CNĐK.XNL(HNĐ)`

### G4. Nội dung thẩm định thực tế

| Loại cơ sở | Nội dung kiểm tra chính |
|---|---|
| Dịch vụ ăn uống | Hồ sơ pháp lý, sức khoẻ, tập huấn, nguồn nguyên liệu, nguồn nước, bếp 1 chiều, vệ sinh cơ sở, kiểm thực 3 bước, lưu mẫu thức ăn |
| Sản xuất nước đá | Hồ sơ pháp lý, nguồn nước (đạt QCĐP 01:2021/NA), nhà xưởng 1 chiều, kho bảo quản, hệ thống xử lý chất thải, truy xuất nguồn gốc |

