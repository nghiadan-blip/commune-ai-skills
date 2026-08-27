---
name: quan-ly-y-te-xa
description: "Hỗ trợ toàn bộ nghiệp vụ quản lý y tế tại UBND xã Nghĩa Lâm, bao gồm: quản lý Trạm Y tế xã, triển khai chương trình y tế quốc gia, tiêm chủng mở rộng, phòng chống dịch bệnh, chăm sóc sức khỏe bà mẹ trẻ em, bảo hiểm y tế toàn dân, an toàn thực phẩm, dinh dưỡng, phối hợp Sở Y tế tỉnh, tiêu chí NTM về y tế. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: trạm y tế xã, bác sĩ trạm y tế, y sĩ, điều dưỡng, nữ hộ sinh, nhân lực y tế xã, tiêm chủng, tiêm phòng, dịch bệnh, phòng chống dịch, bùng phát dịch, bệnh truyền nhiễm, khám chữa bệnh ban đầu, BHYT xã, tỷ lệ BHYT, bảo hiểm y tế toàn dân, sức khỏe bà mẹ trẻ em, suy dinh dưỡng trẻ em, kế hoạch hóa gia đình, an toàn thực phẩm, vệ sinh an toàn thực phẩm, cơ sở vật chất trạm y tế, kinh phí y tế xã. Cũng kích hoạt với: TYT, trạm xá, y tế thôn bản, cộng tác viên y tế, NĐ 147/2025, NĐ 148/2025, Sở Y tế Nghệ An, tiêu chí 13 NTM, tiêu chí 15 NTM, QĐ 1102/QĐ-BYT, SKSS, phòng chống sốt xuất huyết, tả lỵ, cúm, COVID, lao, tăng huyết áp, đái tháo đường, phục hồi chức năng."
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


# Quản Lý Y Tế — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> Căn cứ: **Luật Khám bệnh, chữa bệnh 2023** | **NĐ 147/2025/NĐ-CP** (phân định thẩm quyền Y tế 2 cấp) | **NĐ 148/2025/NĐ-CP** (phân quyền, phân cấp Y tế) | **QĐ 1102/QĐ-BYT** (tiêu chí y tế NTM) | Luật ATTP 2010 (sửa đổi)

> ⚠️ **Sở quản lý chuyên ngành:** Sở Y tế tỉnh Nghệ An (vẫn giữ nguyên tên từ 01/7/2025 — không hợp nhất). Mọi vấn đề vượt thẩm quyền xã → báo cáo Sở Y tế.

---

## 1. PHÂN ĐỊNH THẨM QUYỀN Y TẾ CẤP XÃ

### 1.1 CT UBND xã CÓ THẨM QUYỀN (NĐ 147 + 148/2025)

| Nhiệm vụ | Nội dung cụ thể |
|---|---|
| **Quản lý Trạm Y tế xã** | Đảm bảo CSVC, trang thiết bị; đôn đốc hoạt động; phê duyệt kế hoạch công tác TYT |
| **Triển khai CTYTQG** | Tiêm chủng mở rộng, phòng chống lao, sốt rét, SKSS, dinh dưỡng, tâm thần, ung thư... |
| **Phòng chống dịch bệnh** | Xử lý ổ dịch ban đầu; báo cáo Sở Y tế; vận động dân phòng dịch |
| **BHYT toàn dân** | Vận động người dân tham gia BHYT; phối hợp với BHXH tỉnh |
| **An toàn thực phẩm** | Kiểm tra cơ sở dịch vụ ăn uống nhỏ; cấp GCN ATTP (phân cấp); xử phạt VPHC trong thẩm quyền |
| **Dân số - KHHGĐ** | Tuyên truyền kế hoạch hóa gia đình; theo dõi tỷ lệ sinh, tử; báo cáo dân số |
| **Chăm sóc SKBMTE** | Vận động khám thai định kỳ, sinh tại cơ sở y tế, nuôi con bằng sữa mẹ |
| **Phục hồi chức năng** | Hỗ trợ người khuyết tật tiếp cận dịch vụ phục hồi chức năng dựa vào cộng đồng |
| **Báo cáo y tế** | Báo cáo định kỳ lên Sở Y tế về tình hình sức khỏe, dịch bệnh, chỉ tiêu y tế |

### 1.2 THUỘC TỈNH — Sở Y tế quyết định

- Cấp phép hành nghề y, dược tư nhân
- Quản lý bệnh viện, phòng khám lớn
- Xử lý ổ dịch quy mô lớn, dịch nguy hiểm cấp độ 3–4
- Cấp GCN ATTP cho cơ sở sản xuất, chế biến thực phẩm quy mô lớn
- Thanh tra, kiểm tra cơ sở y tế tư nhân

---

## 2. TRẠM Y TẾ XÃ NGHĨA LÂM

### 2.1 Cơ cấu nhân lực TYT (tiêu chuẩn)

| Vị trí | Số lượng | Tiêu chuẩn | Ghi chú |
|---|---|---|---|
| Bác sĩ / Y sĩ (Trạm trưởng) | 1 | Bác sĩ (ưu tiên) | Tiêu chí NTM yêu cầu có bác sĩ |
| Y sĩ / Điều dưỡng | 1–2 | Y sĩ trở lên | |
| Nữ hộ sinh | 1 | Trung cấp trở lên | Phụ trách SKBMTE, đỡ đẻ |
| Dược sĩ / Y sĩ YHCT | 1 | | Có thể kiêm nhiệm |
| Cộng tác viên y tế thôn | 1/thôn | Đã qua tập huấn | 26 thôn → 26 CTV |

> ⚠️ **Tiêu chí NTM (QĐ 1102/QĐ-BYT):** Trạm Y tế xã phải có **ít nhất 01 bác sĩ** làm việc toàn thời gian. Nếu thiếu → báo cáo Sở Y tế xin tăng cường; đây là điểm thường bị thiếu ở xã miền núi.

### 2.2 Trách nhiệm UBND xã với TYT

**Về nhân lực:**
- Phối hợp Sở Y tế trong tuyển dụng, điều động, bổ sung nhân lực TYT
- Tạo điều kiện để cán bộ TYT đi học nâng cao chuyên môn
- Đề xuất Sở Y tế tăng cường bác sĩ nếu thiếu

**Về CSVC, trang thiết bị:**
- Bố trí ngân sách xã hỗ trợ duy tu, sửa chữa TYT (phần nhỏ)
- Phối hợp Sở Y tế trong đầu tư nâng cấp từ nguồn ngân sách tỉnh, CTMTQG
- Đảm bảo TYT có đủ thuốc thiết yếu, vật tư y tế cơ bản

**Về hoạt động:**
- Phê duyệt Kế hoạch công tác y tế năm của TYT
- Đôn đốc TYT thực hiện đủ các CTYTQG được giao
- Phối hợp khi TYT cần huy động cộng đồng (chiến dịch tiêm chủng, phòng dịch)

### 2.3 Kinh phí hoạt động TYT

| Nguồn | Nội dung | Ai quản lý |
|---|---|---|
| Ngân sách tỉnh | Lương, phụ cấp cán bộ TYT; thuốc thiết yếu; CTYTQG | Sở Y tế cấp |
| Ngân sách xã | Hỗ trợ hoạt động TYT; sửa chữa nhỏ | UBND xã phê duyệt |
| BHYT | Thanh toán khám chữa bệnh tại TYT | BHXH tỉnh thanh toán |
| CTMTQG | Đầu tư CSVC, nâng cấp TYT | Theo kế hoạch MTQG |

---

## 3. TIÊM CHỦNG MỞ RỘNG

### 3.1 Lịch tiêm chủng thường quy

TYT xã tổ chức tiêm chủng **định kỳ hàng tháng** theo lịch của Sở Y tế. UBND xã phối hợp:
- Thông báo đến dân qua loa truyền thanh và thôn trưởng trước **3–5 ngày**
- Bố trí địa điểm tiêm (nếu cần tổ chức ngoài TYT)
- Huy động cộng tác viên y tế thôn vận động gia đình đưa trẻ đi tiêm

### 3.2 Các vắc-xin trong chương trình TCMR

| Vắc-xin | Đối tượng | Mũi/liều |
|---|---|---|
| BCG (lao) | Trẻ sơ sinh | 1 mũi |
| Viêm gan B | Trẻ sơ sinh trong 24h | 1 mũi + 3 mũi sau |
| Bạch hầu-Ho gà-Uốn ván-Bại liệt-Hib (5 trong 1) | Trẻ 2, 3, 4 tháng | 3 mũi |
| Sởi | Trẻ 9 tháng | 1 mũi + nhắc lại |
| Viêm não Nhật Bản | Trẻ 1–5 tuổi | 3 mũi |
| HPV | Trẻ gái 9–14 tuổi | 2 mũi |
| Uốn ván | Phụ nữ có thai | 2–3 mũi |

### 3.3 Khi tỷ lệ tiêm chủng thấp

```
Nguyên nhân thường gặp tại Nghĩa Lâm:
• Cha mẹ bận làm nương rẫy — không đưa con đi tiêm đúng hẹn
• Đồng bào DTTS có tâm lý e ngại tiêm chủng
• Thôn xa TYT, đi lại khó khăn

Giải pháp:
✅ Tổ chức tiêm chủng lưu động tại thôn xa (TYT + CTV)
✅ CTV y tế thôn đến từng nhà nhắc nhở, vận động
✅ Kết hợp với họp thôn, sinh hoạt đoàn thể để tuyên truyền
✅ CT UBND xã chỉ đạo trưởng thôn chịu trách nhiệm tỷ lệ tiêm tại thôn
```

---

## 4. PHÒNG CHỐNG DỊCH BỆNH

### 4.1 Phân cấp xử lý dịch

| Mức độ | Dấu hiệu | Thẩm quyền xử lý |
|---|---|---|
| **Mức 1 — Ổ dịch nhỏ** | 1–2 ca mắc bệnh truyền nhiễm thông thường (tiêu chảy, cúm mùa...) | TYT xã xử lý, báo cáo Sở Y tế |
| **Mức 2 — Ổ dịch lan rộng** | Nhiều ca, liên quan nhiều thôn, hoặc bệnh nguy hiểm (sốt xuất huyết, tay chân miệng...) | TYT + UBND xã phối hợp xử lý; Sở Y tế hỗ trợ |
| **Mức 3 — Dịch nghiêm trọng** | Dịch nguy hiểm (tả, bạch hầu, dại...) hoặc lan ra nhiều xã | **Sở Y tế chủ trì**; UBND xã phối hợp |
| **Mức 4 — Khẩn cấp** | Dịch bệnh nguy hiểm mới nổi, có nguy cơ lây lan rộng | Tỉnh/Trung ương chỉ đạo |

### 4.2 Quy trình xử lý khi phát hiện ổ dịch

```
Phát hiện ca mắc bệnh truyền nhiễm
(TYT / CTV y tế / người dân báo)
    ↓
TYT xã điều tra, xác minh ca bệnh [trong 24 giờ]
    ↓
Báo cáo khẩn đến Sở Y tế Nghệ An [trong 24 giờ kể từ phát hiện]
    ↓
UBND xã ra Thông báo khẩn về ổ dịch (nếu cần thiết)
    ↓
Triển khai biện pháp xử lý ổ dịch:
  • Cách ly ca bệnh (tại nhà hoặc cơ sở y tế)
  • Khử khuẩn, tiêu độc môi trường
  • Giám sát người tiếp xúc
  • Tuyên truyền phòng bệnh trong cộng đồng
    ↓
Theo dõi, báo cáo tiến triển hàng ngày đến Sở Y tế
    ↓
Công bố kết thúc ổ dịch (khi đủ điều kiện theo Sở Y tế)
```

### 4.3 Các bệnh truyền nhiễm cần báo cáo ngay (trong 24 giờ)

- Tả, thương hàn, lỵ trực khuẩn
- Bạch hầu, ho gà, bại liệt
- Sởi, rubella
- Sốt xuất huyết dengue (khi có ổ dịch)
- Bệnh dại (sau phơi nhiễm)
- Cúm A (H5N1, H7N9 và các chủng nguy hiểm mới)
- COVID-19 hoặc bệnh truyền nhiễm mới nổi bất kỳ

> ⚠️ **Tại Nghĩa Lâm:** Đặc biệt chú ý bệnh **dại** (vùng có nhiều chó, mèo thả rông), **sốt rét** (vùng rừng núi), **liên cầu lợn** (chăn nuôi lợn nhiều).

---

## 5. BẢO HIỂM Y TẾ TOÀN DÂN

### 5.1 Các nhóm đối tượng BHYT và trách nhiệm đóng

| Nhóm | Ai đóng | Tỷ lệ hỗ trợ từ NS nhà nước |
|---|---|---|
| Người có công | Ngân sách nhà nước | 100% |
| Hộ nghèo | Ngân sách nhà nước | 100% |
| Hộ cận nghèo | NS nhà nước + bản thân | NS hỗ trợ 70% |
| Trẻ em dưới 6 tuổi | Ngân sách nhà nước | 100% |
| Học sinh, sinh viên | Bản thân + NS hỗ trợ | NS hỗ trợ 30% |
| Người DTTS vùng khó khăn | Ngân sách nhà nước | 100% |
| Nông dân, lao động tự do | Tự đóng (có thể hỗ trợ theo chương trình) | Theo QĐ tỉnh |
| Người lao động hợp đồng | Người lao động + chủ sử dụng | — |

### 5.2 Trách nhiệm UBND xã trong mở rộng BHYT

- Phối hợp BHXH tỉnh trong tuyên truyền, vận động người dân tham gia BHYT
- Cung cấp danh sách hộ nghèo, cận nghèo, người DTTS để BHXH cấp thẻ
- Xác nhận hồ sơ đề nghị cấp thẻ BHYT cho các đối tượng được NS hỗ trợ
- Theo dõi, báo cáo tỷ lệ bao phủ BHYT theo yêu cầu của Sở Y tế

### 5.3 Tiêu chí NTM về BHYT

**Tiêu chí 15 (theo QĐ 1102/QĐ-BYT):** Tỷ lệ người dân tham gia BHYT đạt ≥ **95%** (xã nhóm 3).

Cách tính và rà soát:
```
Tỷ lệ BHYT = Số người có thẻ BHYT còn hiệu lực / Tổng dân số xã × 100%

Nguồn số liệu:
  • BHXH tỉnh cung cấp số người có thẻ BHYT còn hiệu lực
  • UBND xã cung cấp tổng dân số (từ CC hộ tịch-tư pháp)

Nhóm thường bị thiếu BHYT tại Nghĩa Lâm:
  • Người lao động tự do, nông dân chưa tham gia
  • Thanh niên 18–25 tuổi đã ra trường, chưa đi làm chính thức
  → Vận động tham gia BHYT hộ gia đình
```

---

## 6. AN TOÀN THỰC PHẨM CẤP XÃ

### 6.1 Thẩm quyền cấp GCN ATTP của UBND xã (từ 01/7/2025)

Theo NĐ 148/2025, UBND xã cấp **Giấy chứng nhận cơ sở đủ điều kiện ATTP** cho:

| Đối tượng | Điều kiện | Ghi chú |
|---|---|---|
| Cơ sở sản xuất nước đá dùng liền | Quy mô nhỏ, do xã cấp ĐKKD | Không kể cơ sở vừa SX nước đá vừa nước uống đóng chai |
| Cơ sở kinh doanh dịch vụ ăn uống | Do xã cấp ĐKKD (hộ kinh doanh) | Nhà hàng, quán ăn, quán nhậu... |
| Bếp ăn tập thể trường mầm non, phổ thông | Trên địa bàn xã | Kể cả có GCN kinh doanh |

**KHÔNG thuộc thẩm quyền xã:**
- Cơ sở sản xuất, chế biến thực phẩm quy mô lớn
- Cơ sở do Sở Y tế, Sở NN&MT quản lý

### 6.2 Quy trình cấp GCN ATTP tại xã

```
Cơ sở nộp hồ sơ tại PVHCC
    ↓
CC VH-XH kiểm tra hồ sơ [5 ngày làm việc]
    ↓
Đoàn kiểm tra thực tế tại cơ sở [trong 10 ngày]
Thành phần: CC VH-XH + CC Địa chính-XD (hoặc TYT) + đại diện UBND xã
    ↓
Đánh giá: Đủ điều kiện / Không đủ (yêu cầu khắc phục)
    ↓ Đủ điều kiện
CT UBND xã ký GCN ATTP
[Tổng thời hạn: không quá 15 ngày làm việc]
```

**Hồ sơ đề nghị cấp GCN ATTP:**
- Đơn đề nghị cấp GCN ATTP
- Bản thuyết minh về CSVC, trang thiết bị
- Giấy xác nhận đã tập huấn kiến thức ATTP (chủ cơ sở + người trực tiếp SX, chế biến)
- Giấy xác nhận đủ sức khỏe (khám sức khỏe định kỳ)
- Giấy ĐKKD (bản sao)

### 6.3 Kiểm tra ATTP định kỳ

CT UBND xã chỉ đạo thành lập **Đoàn kiểm tra liên ngành ATTP** trước các dịp lễ, Tết:
- Thành phần: CC VH-XH + Công an xã + TYT xã + đại diện MTTQ
- Kiểm tra ít nhất **2 lần/năm** (dịp Tết Nguyên Đán và tháng hành động ATTP tháng 4–5)
- Lập biên bản, xử phạt VPHC trong thẩm quyền (≤ 5 triệu đồng)

---

## 7. CHĂM SÓC SỨC KHỎE BÀ MẸ TRẺ EM

### 7.1 Các chỉ tiêu SKBMTE cần theo dõi

| Chỉ tiêu | Mục tiêu | Nguồn số liệu |
|---|---|---|
| Tỷ lệ phụ nữ có thai được khám thai ≥ 3 lần | ≥ 90% | TYT xã |
| Tỷ lệ sinh tại cơ sở y tế | ≥ 90% | TYT xã |
| Tỷ lệ trẻ em dưới 5 tuổi suy dinh dưỡng thể nhẹ cân | < 15% (xã nhóm 3) | TYT xã |
| Tỷ lệ trẻ em dưới 1 tuổi được tiêm đủ 8 loại vắc-xin | ≥ 90% | TYT xã |
| Tỷ lệ phụ nữ 15–49 tuổi áp dụng biện pháp tránh thai hiện đại | Theo chỉ tiêu tỉnh | TYT xã |

### 7.2 Giảm suy dinh dưỡng trẻ em — trọng điểm tại Nghĩa Lâm

Xã miền núi có đồng bào DTTS → nguy cơ suy dinh dưỡng cao hơn bình quân. UBND xã:
- Vận động cha mẹ đưa trẻ đến cân đo định kỳ tại TYT
- Phối hợp TYT triển khai bữa ăn bổ sung, tư vấn dinh dưỡng cho hộ có trẻ SDD
- Lồng ghép vào chương trình MTQG giảm nghèo (hỗ trợ thực phẩm cho hộ nghèo có trẻ SDD)
- Phối hợp trường học trong bữa ăn bán trú đảm bảo dinh dưỡng

### 7.3 Phòng chống tảo hôn, hôn nhân cận huyết

Đây là vấn đề đặc thù ở vùng DTTS. UBND xã:
- Lập kế hoạch phòng chống tảo hôn hàng năm (theo NQ Nghĩa Lâm)
- CC Tư pháp-Hộ tịch từ chối đăng ký kết hôn dưới tuổi
- Phối hợp đoàn thể (Đoàn TN, Hội PN) tuyên truyền trong trường học và cộng đồng

---

## 8. TIÊU CHÍ NTM VỀ Y TẾ (QĐ 1102/QĐ-BYT)

### 8.1 Tiêu chí 13 — Tổ chức sản xuất và phát triển kinh tế nông thôn (phần y tế)

*Xem tiêu chí này trong `mtqg-ntm-xa` để biết chi tiết.*

### 8.2 Tiêu chí 15 — Y tế

| Chỉ tiêu | Yêu cầu xã nhóm 3 | Tình trạng Nghĩa Lâm |
|---|---|---|
| TYT có bác sĩ làm việc toàn thời gian | **Có** | Cần cập nhật từ TYT |
| TYT đạt tiêu chí quốc gia về y tế | **Đạt** | Rà soát theo bộ tiêu chí Bộ Y tế |
| Tỷ lệ người dân tham gia BHYT | **≥ 95%** | Cần số liệu từ BHXH tỉnh |
| Tỷ lệ trẻ dưới 5 tuổi SDD thể nhẹ cân | **< 15%** | Cần số liệu từ TYT |
| Không có tình trạng tảo hôn và hôn nhân cận huyết mới phát sinh | **Đạt** | Theo dõi qua CC Tư pháp |

### 8.3 Hồ sơ minh chứng tiêu chí 15 cần chuẩn bị

- Danh sách nhân lực TYT + bằng cấp chuyên môn (chứng minh có bác sĩ)
- Biên bản đánh giá TYT đạt tiêu chí quốc gia (Sở Y tế đánh giá)
- Số liệu tỷ lệ BHYT (xác nhận của BHXH tỉnh)
- Số liệu tỷ lệ SDD trẻ em (từ TYT)
- Báo cáo về tảo hôn, hôn nhân cận huyết trong năm (CC Tư pháp + TYT)

---

## 9. BÁO CÁO Y TẾ ĐỊNH KỲ

### 9.1 Lịch báo cáo

| Báo cáo | Kỳ | Gửi trước ngày | Gửi đến |
|---|---|---|---|
| Tình hình bệnh truyền nhiễm | Hàng tuần | Thứ Hai hàng tuần | Sở Y tế |
| Dịch bệnh đột xuất | Ngay khi phát hiện | Trong 24 giờ | Sở Y tế |
| Tiêm chủng mở rộng | Hàng tháng | Ngày 5 hàng tháng | Sở Y tế |
| Các chỉ tiêu SKBMTE, SDD | Hàng quý | Ngày 15 cuối quý | Sở Y tế |
| Tổng kết y tế năm | Năm | Ngày 15/12 | Sở Y tế |
| Báo cáo KT-XH (phần y tế) | Tháng/quý/năm | Theo lịch chung | UBND tỉnh |

### 9.2 Đầu mối phụ trách y tế tại xã

- **Trạm trưởng TYT xã**: chịu trách nhiệm chuyên môn, báo cáo Sở Y tế
- **CC Văn hóa-Xã hội (Phòng VH-XH)**: phụ trách nghiệp vụ ATTP, BTXH, báo cáo UBND xã
- **PCT phụ trách VH-XH (Nguyễn Huy Anh)**: tổng hợp chỉ đạo lĩnh vực y tế, xã hội

---

## 10. XỬ LÝ TÌNH HUỐNG KHẨN CẤP

### 10.1 Ngộ độc thực phẩm tập thể

```
Phát hiện nhiều người cùng bị ngộ độc sau khi ăn chung
    ↓
Gọi cấp cứu 115 + thông báo TYT xã ngay
    ↓
TYT xơ cứu ban đầu, chuyển lên bệnh viện nếu nặng
    ↓
CT UBND xã báo cáo ngay Sở Y tế + Sở NN&MT
    ↓
Điều tra nguồn gốc thực phẩm, niêm phong mẫu thức ăn còn lại
    ↓
Phối hợp Sở Y tế điều tra, xử lý cơ sở gây ngộ độc
```

### 10.2 Tai nạn thương tích nghiêm trọng

```
Gọi 115 + báo TYT xã → sơ cứu ban đầu → chuyển cấp cứu
CT UBND xã thông báo gia đình nạn nhân
Nếu liên quan TNGT: báo Công an xã
Nếu tai nạn lao động: báo Sở LĐTBXH (qua tỉnh)
```

### 10.3 Bệnh dại (sau cắn chó, mèo)

Đặc biệt quan trọng tại Nghĩa Lâm (vùng có chó thả rông):
```
Người bị cắn → đến TYT ngay
TYT hướng dẫn rửa vết thương + tiêm phòng dại
Báo cáo Sở Y tế nếu con vật có biểu hiện dại
UBND xã thông báo toàn xã tăng cường quản lý chó, mèo
Phối hợp Phòng Kinh tế (thú y) tiêm phòng dại cho đàn chó, mèo
```

---

## 11. ĐẶC THÙ Y TẾ TẠI NGHĨA LÂM

1. **Xã miền núi, vùng DTTS:** Tiếp cận dịch vụ y tế khó khăn hơn, cần tăng cường tiêm chủng lưu động, khám sức khỏe định kỳ lưu động tại thôn xa.

2. **Sốt rét:** Vùng rừng núi có nguy cơ — TYT cần duy trì giám sát, phát màn chống muỗi cho hộ dân vùng rừng.

3. **Bệnh dại:** Nhiều hộ nuôi chó thả rông — cần vận động tiêm phòng dại định kỳ cho đàn chó, mèo (phối hợp thú y xã).

4. **Tảo hôn:** Còn xảy ra ở một số thôn DTTS — UBND xã cần phối hợp chặt giữa CC Tư pháp và TYT để phát hiện sớm.

5. **Nhà máy nước Núi Tiên:** Nguồn nước cấp cho dân — cần giám sát chất lượng nước định kỳ, phối hợp TYT lấy mẫu kiểm tra khi có nghi ngờ ô nhiễm.

6. **4 xã cũ ghép lại:** Hồ sơ sức khỏe dân số, sổ tiêm chủng từ 4 TYT cũ cần được hợp nhất và cập nhật đầy đủ.

---

## 12. CÂU LỆNH MẪU

- "TYT xã chưa có bác sĩ — làm thế nào để đề xuất Sở Y tế tăng cường?"
- "Phát hiện 3 ca tiêu chảy cùng xóm — quy trình xử lý?"
- "Soạn kế hoạch chiến dịch tiêm chủng bổ sung tại xã Nghĩa Lâm"
- "Tỷ lệ BHYT của xã đang ở mức nào, cần làm gì để đạt 95%?"
- "Cơ sở quán ăn xin cấp GCN ATTP — hồ sơ và quy trình?"
- "Soạn thông báo phòng dịch sốt xuất huyết gửi đến các thôn"
- "Báo cáo y tế 6 tháng gồm những nội dung gì?"
- "Tiêu chí 15 NTM về y tế — Nghĩa Lâm cần chuẩn bị những gì?"

---

## 13. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung |
|---|---|
| **Luật KCB 2023** | Khám chữa bệnh ban đầu tại TYT xã |
| **NĐ 147/2025/NĐ-CP** | Phân định thẩm quyền Y tế 2 cấp |
| **NĐ 148/2025/NĐ-CP** | Phân quyền, phân cấp Y tế — nhiệm vụ cụ thể của xã |
| **QĐ 1102/QĐ-BYT** | Tiêu chí y tế trong bộ tiêu chí NTM 2026–2030 |
| **Luật ATTP 2010** (sửa đổi) | ATTP cơ sở, kinh doanh thực phẩm |
| **Luật BHYT 2008** (sửa đổi) | BHYT toàn dân, mức đóng, quyền lợi |
| **Nghị định về phòng, chống bệnh truyền nhiễm** | Phân loại bệnh, quy trình báo cáo, xử lý ổ dịch |

---

## 14. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`ho-ngheo-can-ngheo-xa`** — danh sách hộ nghèo/CN là cơ sở cấp thẻ BHYT miễn phí/hỗ trợ
- **`bao-tro-xa-hoi-xa`** — người KT hưởng BTXH cũng cần theo dõi sức khỏe qua TYT
- **`dan-toc-ton-giao-xa`** — phòng chống tảo hôn, SDD trong đồng bào DTTS
- **`quan-ly-moi-truong-xa`** — chất lượng nước sạch, VSMT ảnh hưởng đến sức khỏe
- **`mtqg-ntm-xa`** — tiêu chí 15 về y tế trong xây dựng NTM
- **`bao-cao-kt-xh-xa`** — tổng hợp chỉ tiêu y tế vào báo cáo KT-XH định kỳ
- **`dang-ky-kinh-doanh-kinh-te-xa`** — khi cơ sở kinh doanh ăn uống cần xin GCN ATTP
