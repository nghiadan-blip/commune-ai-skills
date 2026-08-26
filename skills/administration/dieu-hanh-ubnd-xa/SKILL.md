---
name: dieu-hanh-ubnd-xa
description: "Hỗ trợ toàn bộ nghiệp vụ điều hành nội bộ UBND xã Nghĩa Lâm theo Quy chế làm việc ban hành kèm theo Quyết định 210/QĐ-UBND ngày 29/4/2026. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến bất kỳ nội dung nào liên quan vận hành UBND xã: tổ chức phiên họp UBND, họp giao ban, biên bản họp, thông báo kết luận, phiếu biểu quyết, phiếu trình ký, chương trình công tác (năm/quý/tháng/tuần), phân công nhiệm vụ thành viên UBND, thẩm quyền ký văn bản, quy trình xử lý hồ sơ trình, rà soát hồ sơ trước khi ký, lấy ý kiến thành viên bằng phiếu, ủy quyền Chủ tịch, Phó Chủ tịch điều hành thay, theo dõi tiến độ nhiệm vụ. Cũng kích hoạt với: phiên họp thường kỳ, họp đột xuất, lịch công tác, thông báo kết luận họp, điều hành UBND, kỷ luật hành chính, đôn đốc nhiệm vụ, VNPT iOffice, Quy chế UBND xã, NĐ 315/2025, NĐ 150/2025."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Điều Hành Nội Bộ UBND Xã Nghĩa Lâm

> **Căn cứ gốc:** Quy chế làm việc UBND xã Nghĩa Lâm nhiệm kỳ 2026–2031 ban hành kèm Quyết định số **210/QĐ-UBND** ngày 29/4/2026 (Chủ tịch Nguyễn Hùng Cường ký).
> Luật TCCQĐP số 72/2025/QH15 | NĐ 315/2025/NĐ-CP | NĐ 150/2025/NĐ-CP | NĐ 30/2020/NĐ-CP.

---

## 1. SƠ ĐỒ THẨM QUYỀN VÀ PHÂN CÔNG UBND XÃ

### 1.1 Nguyên tắc cốt lõi (Điều 2 Quy chế)

| Nguyên tắc | Nội dung cụ thể |
|---|---|
| Tập thể – đa số | UBND họp bàn, biểu quyết; thông qua khi >½ thành viên đồng ý |
| Đề cao thẩm quyền CT | Chủ tịch lãnh đạo, điều hành toàn bộ; chịu trách nhiệm cá nhân |
| Một việc – một đầu mối | Mỗi việc chỉ 1 cơ quan/cá nhân chủ trì; không đùn đẩy lên tỉnh |
| Điện tử hóa | Toàn bộ gửi nhận, ký duyệt qua VNPT iOffice (trừ bí mật nhà nước) |
| 4 rõ trong giao việc | Rõ **việc** – rõ **đơn vị chủ trì** – rõ **thời hạn** – rõ **trách nhiệm kiểm tra** |

### 1.2 Phân định thẩm quyền

| Chủ thể | Thẩm quyền riêng | Tham chiếu |
|---|---|---|
| **Tập thể UBND xã** | Chương trình công tác năm; KH KT-XH; Dự toán/quyết toán NS; Tổ chức bộ máy; Đề án lớn QP-AN; Kiểm điểm chỉ đạo điều hành hằng năm | Khoản 2 Điều 40 Luật 72/2025 |
| **Chủ tịch UBND** | Tất cả vấn đề còn lại thuộc UBND; quyết định thay khi cấp bách; phân công Phó Chủ tịch; ký ban hành văn bản | Điều 4 Quy chế |
| **Phó Chủ tịch** | Nhân danh CT giải quyết lĩnh vực được phân công; ký thay trong phạm vi được giao | Điều 5 Quy chế |
| **Ủy viên UBND** | Tham mưu, tổ chức thực hiện trong lĩnh vực phụ trách; biểu quyết tại phiên họp | Điều 6 Quy chế |
| **Chánh VP HĐND-UBND** | Rà soát hồ sơ trước khi trình; phát hành văn bản; theo dõi đôn đốc; ký TL Chủ tịch một số văn bản | Điều 8 Quy chế |

---

## 2. QUY TRÌNH XỬ LÝ HỒ SƠ TRÌNH

### 2.1 Thành phần hồ sơ bắt buộc (Điều 12 Quy chế)

```
✅ Tờ trình (nêu rõ: sự cần thiết, căn cứ PL, thẩm quyền, ý kiến các bên, đề xuất)
✅ Dự thảo văn bản / đề án / báo cáo
✅ Văn bản thẩm định / thẩm tra (nếu có)
✅ Báo cáo tổng hợp tiếp thu, giải trình ý kiến
✅ Văn bản tham gia ý kiến của đơn vị liên quan
✅ Tài liệu, phụ lục, số liệu kèm theo
✅ PHIẾU TRÌNH KÝ (bắt buộc — là tài liệu lưu trữ)
```

> ⚠️ **Hồ sơ chưa đủ → không trình.** Chánh VP trả lại trong ≤ 2 ngày làm việc.

### 2.2 Thời hạn xử lý (Điều 14 Quy chế)

| Loại công việc | Thời hạn CT/PCT cho ý kiến |
|---|---|
| Không phức tạp | ≤ **2 ngày làm việc** kể từ khi nhận đủ hồ sơ |
| Phức tạp, cần họp hoặc xin ý kiến | ≤ **5 ngày làm việc** — CT phải có ý kiến chỉ đạo hoặc giao VP chuẩn bị |

### 2.3 Luồng xử lý hồ sơ

```
Đơn vị soạn thảo
      ↓ gửi qua VNPT iOffice
Văn phòng HĐND-UBND
      ↓ rà soát thành phần, thể thức, thẩm quyền (≤ 1 ngày làm việc)
      ├─ Thiếu → Trả lại + hướng dẫn bổ sung (≤ 2 ngày)
      └─ Đủ → Trình CT hoặc PCT phụ trách
            ↓
      CT/PCT cho ý kiến chỉ đạo trên iOffice
            ↓
      Đơn vị tiếp thu, hoàn chỉnh
            ↓
      VP rà soát lần cuối → CT/PCT ký ban hành → Phát hành trên iOffice
```

---

## 3. PHIÊN HỌP UBND XÃ (Điều 23–26 Quy chế)

### 3.1 Loại phiên họp

| Loại | Tần suất | Ghi chú |
|---|---|---|
| Thường kỳ | **1 lần/tháng** | Theo lịch chương trình công tác |
| Giao ban | Theo quyết định CT | Thường **hằng tuần** CT với các PCT |
| Chuyên đề | Khi cần | Tập trung 1 vấn đề cụ thể |
| Đột xuất | Khi phát sinh | Xử lý vấn đề cấp bách |

### 3.2 Điều kiện tiến hành phiên họp

> ⚠️ Phiên họp chỉ hợp lệ khi có **ít nhất 2/3 tổng số thành viên UBND xã** tham dự.

**Thay thế phiên họp bằng biểu quyết điện tử** (Điều 23 khoản 2) khi:
- Nội dung cấp bách, cần giải quyết ngay
- Không nhất thiết phải thảo luận tập thể
- Hồ sơ đã gửi đầy đủ, không còn ý kiến khác nhau về nội dung lớn
- Hệ thống kỹ thuật đáp ứng yêu cầu an toàn, bảo mật

### 3.3 Quy trình chuẩn bị phiên họp (Điều 24 Quy chế)

| Thời điểm | Việc cần làm | Đơn vị thực hiện |
|---|---|---|
| T - 20 ngày | Các đơn vị đăng ký nội dung cần trình | Các phòng/bộ phận |
| T - 5 ngày | Tổng hợp, chuẩn bị dự kiến chương trình | VP HĐND-UBND |
| T - 3 ngày | Trình CT quyết định ND, thành phần, hình thức | VP HĐND-UBND |
| T - 2 ngày | Gửi giấy mời + tài liệu đến thành viên & đại biểu | VP HĐND-UBND |
| Sau họp | Lập biên bản, ban hành thông báo kết luận | Chánh VP (ký TL CT) |

### 3.4 Thành phần phiên họp (Điều 25 Quy chế)

**Thành viên bắt buộc:**
- Chủ tịch UBND (chủ trì) — hoặc PCT được phân công khi CT vắng
- Các Phó Chủ tịch UBND
- Các Ủy viên UBND xã

**Khách mời theo nội dung:**
- Đại diện Ban Thường vụ Đảng ủy xã
- Đại diện Thường trực HĐND xã
- Chủ tịch UBMTTQ xã
- Người đứng đầu đơn vị sự nghiệp, ngành dọc liên quan
- Trưởng xóm khi bàn vấn đề liên quan địa bàn

### 3.5 Trình tự phiên họp (Điều 26 Quy chế)

```
1. Chánh VP báo cáo: số thành viên có mặt/vắng, đại biểu, chương trình
2. CT tuyên bố khai mạc, điều hành theo chương trình
3. Với từng nội dung:
   a. Đơn vị chủ trì trình bày tóm tắt + vấn đề cần xin ý kiến
   b. Thành viên UBND phát biểu (tán thành / không tán thành / đề nghị sửa)
   c. Đại biểu mời phát biểu (theo đề nghị CT)
   d. Chánh VP tổng hợp ý kiến — nội dung đã thống nhất / còn khác nhau
   e. Đơn vị chủ trì tiếp thu, giải trình
   f. CT kết luận → quyết định biểu quyết
4. Biểu quyết: thông qua khi > ½ tổng số thành viên tán thành
   (Phiếu ngang → theo ý kiến Chủ tịch)
5. CT phát biểu kết thúc, giao nhiệm vụ
6. Lập biên bản + ban hành thông báo kết luận
```

---

## 4. THÔNG BÁO KẾT LUẬN HỌP

**4 yếu tố bắt buộc** trong mọi thông báo kết luận (Điều 11.5 Quy chế):

```
① RÕ VIỆC — nêu tên công việc/nội dung cụ thể
② RÕ ĐƠN VỊ CHỦ TRÌ — chỉ đích danh cơ quan/người phụ trách
③ RÕ THỜI HẠN — ngày hoàn thành cụ thể (không ghi "sớm nhất có thể")
④ RÕ TRÁCH NHIỆM KIỂM TRA, ĐÔN ĐỐC — ai theo dõi việc thực hiện
```

> Chánh VP ký thừa lệnh (TL.) Chủ tịch UBND đối với thông báo kết luận phiên họp.

---

## 5. THẨM QUYỀN KÝ VĂN BẢN (Điều 16 Quy chế)

| Hình thức ký | Người ký | Văn bản áp dụng |
|---|---|---|
| **TM. UBND / Chủ tịch** | Nguyễn Hùng Cường | Quyết định UBND; tờ trình, BC gửi tỉnh, Đảng ủy, HĐND; văn bản thuộc thẩm quyền CT |
| **KT. CHỦ TỊCH / Phó Chủ tịch** | PCT được phân công | Văn bản thuộc lĩnh vực PCT phụ trách; khi CT vắng mặt theo phân công |
| **KT. CHỦ TỊCH / THỪA ỦY QUYỀN** | Công chức được ủy quyền | Văn bản HC thông thường theo QĐ của HĐND tỉnh Nghệ An; phải có QĐ ủy quyền bằng văn bản |
| **TL. CHỦ TỊCH / Chánh VP** | Chánh VP HĐND-UBND | Thông báo kết luận họp; một số văn bản, giấy tờ theo phân công CT |

---

## 6. CHƯƠNG TRÌNH CÔNG TÁC (Điều 19–21 Quy chế)

### 6.1 Hệ thống chương trình công tác

| Loại | Nội dung | Thời hạn ban hành |
|---|---|---|
| **Năm** | Định hướng, mục tiêu; danh mục văn bản/đề án cần ban hành | Cuối năm trước (sau phiên họp thường kỳ tháng 12) |
| **Quý** | Cụ thể hóa theo quý; nhiệm vụ trọng tâm; nội dung phiên họp | 25 tháng cuối quý trước |
| **Tháng** | Cụ thể hóa theo tháng; văn bản cần ban hành trong tháng | 25 hằng tháng |
| **Tuần** | Lịch CT, họp, kiểm tra theo từng ngày; công khai trên Trang TTĐT | Thứ sáu của tuần trước |

### 6.2 Quy trình xây dựng CTCT năm

```
25/11 hằng năm: Các đơn vị gửi VP danh mục văn bản/đề án cần trình năm sau
      ↓ (trong 5 ngày)
VP tổng hợp, dự thảo CTCT năm → gửi lấy ý kiến đơn vị
      ↓ (trong 5 ngày)
Các đơn vị trả lời → VP hoàn chỉnh → trình CT → báo cáo UBND phiên họp cuối năm
      ↓ (trong 3 ngày sau UBND thông qua)
CT phê duyệt → gửi đến thành viên UBND + đơn vị → báo cáo tỉnh → công khai Trang TTĐT
```

### 6.3 Theo dõi tiến độ thực hiện (Điều 21 Quy chế)

**Trách nhiệm đơn vị:** Cập nhật tiến độ trên iOffice; báo cáo VP hằng tháng về:
- Công việc đã hoàn thành / đang thực hiện / chậm tiến độ
- Nguyên nhân chậm và biện pháp xử lý

**Trách nhiệm Chánh VP:** Chủ động **nhắc việc, cảnh báo quá hạn** trên iOffice; tổng hợp báo cáo CT hằng tháng/quý/năm; đề xuất điều chỉnh CTCT khi cần.

---

## 7. LẤY Ý KIẾN THÀNH VIÊN UBND BẰNG PHIẾU (Điều 3.d Quy chế)

**Quy trình:**

```
VP gửi hồ sơ + Phiếu biểu quyết đến từng thành viên UBND (qua iOffice)
      ↓
Thành viên trả lời trong ≤ 3 ngày làm việc
(Đột xuất/cấp bách: thời hạn ngắn hơn — ghi rõ trong phiếu)
      ↓
Kết quả > ½ đồng ý: VP báo cáo CT → CT quyết định → báo cáo UBND phiên gần nhất
Kết quả ≤ ½ đồng ý: VP báo cáo CT → CT quyết định đưa ra phiên họp UBND
```

**Mẫu phiếu:** Phụ lục 1 kèm theo Quy chế 210/QĐ-UBND.

---

## 8. QUY ĐỊNH VỀ ĐI CÔNG TÁC (Điều 33 Quy chế)

- Người đứng đầu đơn vị đi công tác ngoài xã: **phải báo cáo bằng văn bản hoặc trên iOffice**, được CT đồng ý; phân công cấp phó điều hành.
- CT, PCT, Ủy viên: **dành thời gian đi cơ sở**, kiểm tra xóm/làng, đôn đốc thực hiện.
- **Sau mỗi chuyến đi cơ sở: cập nhật kết quả lên iOffice trong ≤ 1 ngày làm việc.** Phát hiện vấn đề cần xử lý ngay → báo cáo CT trong ngày.
- Đi công tác nước ngoài (PCT, đầu đơn vị): phải có văn bản và được CT đồng ý.

---

## 9. CHƯƠNG TRÌNH CÔNG TÁC TUẦN — LẬP LỊCH

**Thời hạn:** Chánh VP trình CT quyết định **chậm nhất thứ sáu tuần trước**.

**Nội dung lịch công tác tuần gồm:**
- Lịch họp các loại (phiên họp, giao ban, làm việc với đơn vị)
- Lịch tiếp công dân (CT tiếp ít nhất 1 ngày/tháng)
- Lịch đi kiểm tra cơ sở
- Các công việc trọng tâm của CT và PCT theo từng ngày

> Lịch công tác tuần **công khai trên Trang TTĐT của xã**.

---

## 10. XỬ LÝ CÁC TÌNH HUỐNG THƯỜNG GẶP

### TH1: Hồ sơ trình thiếu thành phần
→ Chánh VP **trả lại trên iOffice trong ≤ 2 ngày**, nêu rõ nội dung cần bổ sung.

### TH2: Hai đơn vị còn ý kiến khác nhau về hồ sơ trình
→ VP tổng hợp → báo cáo CT/PCT phụ trách → CT/PCT chỉ đạo hoặc triệu tập họp; **không trình khi chưa xử lý ý kiến khác nhau**.

### TH3: Chủ tịch vắng mặt
→ CT **phân công 1 PCT điều hành bằng văn bản**, xác định rõ nội dung, thời hạn, trách nhiệm.

### TH4: Nhiệm vụ chậm tiến độ
→ VP nhắc trên iOffice → nếu vẫn chậm → VP báo cáo CT/PCT → CT/PCT xử lý theo thẩm quyền (chấn chỉnh hoặc có văn bản đôn đốc).

### TH5: Phiên họp không đủ 2/3 thành viên
→ Chưa được tiến hành → CT quyết định hoãn hoặc chuyển sang lấy ý kiến bằng phiếu tùy tính chất nội dung.

### TH6: Vấn đề liên quan ≥ 2 xã
→ Thuộc thẩm quyền UBND tỉnh — không tự giải quyết, phải trình tỉnh. (Điều 2.6 Quy chế)

---

## 11. BIỂU MẪU VĂN BẢN CỐT LÕI

Đọc thêm: `references/mau-bien-ban-phien-hop.md` — Mẫu biên bản phiên họp UBND
Đọc thêm: `references/mau-thong-bao-ket-luan.md` — Mẫu thông báo kết luận
Đọc thêm: `references/mau-chuong-trinh-cong-tac.md` — Mẫu CTCT tuần/tháng/quý

> **Phiếu biểu quyết** và **Phiếu trình ký** đã có mẫu trong Phụ lục 1 và Phụ lục 2 của Quy chế 210/QĐ-UBND — sử dụng mẫu gốc, không tự tạo mới.

---


---

## TÀI LIỆU THAM CHIẾU

Đọc thêm khi cần chi tiết:

- **`references/mau-bien-ban-phien-hop.md`** — Mẫu biên bản phiên họp UBND: dùng khi cần soạn biên bản họp
- **`references/mau-chuong-trinh-cong-tac.md`** — Mẫu chương trình công tác năm/quý/tháng: dùng khi cần lập chương trình
- **`references/mau-thong-bao-ket-luan.md`** — Mẫu thông báo kết luận họp: dùng khi cần soạn thông báo kết luận
- **`references/mau-bieu-va-quy-trinh-bo-sung.md`** — Biểu mẫu văn bản nội bộ, lịch công tác tuần mẫu, quy trình họp giao ban, theo dõi nhiệm vụ, quan hệ phòng ban, chế độ báo cáo nội bộ, điều hành tình huống đặc biệt, hệ thống văn bản bắt buộc, thẩm quyền CNTT, cẩm nang BNV: đọc khi cần tra cứu mẫu hoặc quy trình cụ thể
