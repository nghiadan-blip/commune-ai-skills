---
name: tu-phap-ho-tich-xa
description: "Hỗ trợ toàn bộ nghiệp vụ tư pháp, hộ tịch, chứng thực, PBGDPL, hòa giải cơ sở tại UBND xã Nghĩa Lâm. Dùng khi hỏi về: đăng ký khai sinh, đăng ký khai tử, đăng ký kết hôn, đăng ký nhận cha mẹ con, đăng ký giám hộ, thay đổi cải chính hộ tịch, ghi chú hộ tịch, cấp bản sao trích lục hộ tịch, xác minh hộ tịch, chứng thực bản sao, chứng thực chữ ký, chứng thực hợp đồng giao dịch, phổ biến giáo dục pháp luật, hòa giải cơ sở, tổ hòa giải, hòa giải viên, chuẩn tiếp cận pháp luật, rà soát văn bản pháp luật, xử lý vi phạm hành chính XLVPHC, thi hành án dân sự, trợ giúp pháp lý. Kích hoạt với: VP.TPHT, VP.TPC, hộ tịch, khai sinh, khai tử, kết hôn, chứng thực, PBGDPL, hòa giải, Luật Hộ tịch 2014, Luật Chứng thực, Luật Hòa giải cơ sở, NĐ 23/2015, Sở Tư pháp Nghệ An."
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


# Tư Pháp, Hộ Tịch, Chứng Thực — Xã Nghĩa Lâm

> **Phụ trách:** CC Tư pháp-Hộ tịch xã Nghĩa Lâm (thuộc Văn phòng HĐND&UBND)
> **Căn cứ:** Luật Hộ tịch 2014 | NĐ 123/2015/NĐ-CP | NĐ 23/2015/NĐ-CP (chứng thực) | Luật Hòa giải cơ sở 2013 | NĐ 15/2014/NĐ-CP | Luật Xử lý VPHC 2012 (sửa đổi)

---

## 1. ĐĂNG KÝ HỘ TỊCH

### 1.1 Các loại việc hộ tịch tại xã

| Loại việc | Mã | Thời hạn GQ | Phí/Lệ phí |
|---|---|---|---|
| **Đăng ký khai sinh** | VP.TPHT.02 | 5 ngày làm việc | Miễn phí |
| **Đăng ký khai tử** | VP.TPHT.03 | 5 ngày làm việc | Miễn phí |
| **Đăng ký kết hôn** | VP.TPHT.04 | 5 ngày làm việc | Miễn phí |
| **Đăng ký nhận cha, mẹ, con** | VP.TPHT.05 | 10 ngày làm việc | Miễn phí |
| **Đăng ký giám hộ** | VP.TPHT.06 | 5 ngày làm việc | Miễn phí |
| **Thay đổi, cải chính, bổ sung hộ tịch** | VP.TPHT.07 | 15 ngày làm việc | Theo quy định |
| **Ghi chú hộ tịch** | VP.TPHT.09 | 5 ngày làm việc | Miễn phí |
| **Cấp bản sao trích lục hộ tịch** | VP.TPHT.08 | Ngay trong ngày | Có phí |

### 1.2 Hồ sơ đăng ký khai sinh

**Hồ sơ cơ bản:**
- Tờ khai đăng ký khai sinh (theo mẫu)
- Văn bản xác nhận của cơ sở y tế (giấy chứng sinh)
- CCCD/CMND của cha, mẹ (xuất trình để đối chiếu)
- Giấy chứng nhận kết hôn của cha mẹ (nếu có)

**Trường hợp đặc biệt:**
- Cha mẹ chưa đăng ký kết hôn → ghi tên mẹ, phần cha để trống hoặc theo thỏa thuận
- Trẻ bị bỏ rơi → CC Tư pháp-Hộ tịch lập biên bản xác nhận tình trạng trẻ, đăng ký theo quyết định của UBND xã
- Trẻ sinh ngoài nước → theo hướng dẫn Sở Tư pháp

> ⚠️ Khai sinh phải thực hiện **trong 60 ngày** kể từ ngày sinh. Quá hạn → phải khai sinh quá hạn, có xác nhận của thôn trưởng và biên bản xác minh.

### 1.3 Hồ sơ đăng ký kết hôn

**Hồ sơ:**
- Tờ khai đăng ký kết hôn (2 người cùng ký)
- CCCD/CMND của cả hai bên
- Giấy xác nhận tình trạng hôn nhân (nếu một bên không có hộ khẩu tại xã)

**Điều kiện:**
- Nam ≥ 20 tuổi, nữ ≥ 18 tuổi
- Không đang có vợ/chồng hợp pháp
- Không thuộc các trường hợp cấm kết hôn (cùng dòng máu trực hệ, họ hàng 3 đời)

> ⚠️ **Tảo hôn tại Nghĩa Lâm:** Nếu một trong hai người chưa đủ tuổi → **từ chối đăng ký**, lập biên bản từ chối, báo cáo CT UBND xã và Sở Tư pháp để xử lý theo pháp luật.

### 1.4 Đăng ký khai tử

**Thời hạn:** Phải khai tử trong **15 ngày** kể từ ngày người chết.

**Hồ sơ:**
- Tờ khai đăng ký khai tử
- Văn bản xác nhận cái chết (giấy báo tử từ cơ sở y tế hoặc biên bản xác nhận của CA)
- CCCD của người khai tử

---

## 2. CHỨNG THỰC

### 2.1 Thẩm quyền chứng thực của UBND xã (NĐ 23/2015)

| Loại chứng thực | Thẩm quyền | Ghi chú |
|---|---|---|
| **Bản sao từ bản chính** [VP.TPHT.15] | CT UBND xã hoặc người được ủy quyền | Tất cả loại giấy tờ |
| **Chữ ký** [VP.TPHT.16] | CT UBND xã hoặc người được ủy quyền | Ký trước mặt người chứng thực |
| **Hợp đồng, giao dịch liên quan BĐS tại địa phương** [VP.TPHT.17] | CT UBND xã | Đất, nhà ở tại xã |
| **Di chúc** | CT UBND xã | |

### 2.2 Quy trình chứng thực bản sao

```
Người dân nộp bản chính + bản photo tại PVHCC
    ↓
CC Tư pháp-Hộ tịch đối chiếu bản photo với bản chính
    → Nội dung khớp: đóng dấu chứng thực + ký
    → Nội dung không khớp: trả lại, yêu cầu photo lại
    ↓
Thu phí chứng thực (theo quy định tỉnh)
    ↓
Vào sổ chứng thực [VP.TPHT.18]
    ↓
Trả kết quả cho người dân (ngay trong ngày nếu hồ sơ đơn giản)
```

> ⚠️ **Không chứng thực** bản sao từ bản photo (không có bản chính để đối chiếu). **Không chứng thực** giấy tờ giả, mờ, rách không đọc được.

---

## 3. PHỔ BIẾN GIÁO DỤC PHÁP LUẬT (PBGDPL)

### 3.1 Kế hoạch PBGDPL hàng năm [VP.TPC.03]

Nội dung kế hoạch:
- Các văn bản pháp luật trọng tâm cần phổ biến (theo hướng dẫn Sở Tư pháp)
- Hình thức: loa truyền thanh, họp thôn, tờ rơi, tập huấn, tủ sách pháp luật
- Phân công đơn vị chủ trì từng nội dung
- Kinh phí PBGDPL (từ ngân sách xã)

### 3.2 Ưu tiên PBGDPL tại Nghĩa Lâm

Vùng DTTS miền núi cần ưu tiên phổ biến:
- Luật Đất đai 2024, quyền và nghĩa vụ SDĐ
- Luật Hôn nhân gia đình — phòng chống tảo hôn
- Luật Phòng chống ma túy
- Luật Bảo vệ môi trường
- Chính sách dân tộc, hỗ trợ đồng bào DTTS
- Luật Lâm nghiệp — bảo vệ rừng

**Hình thức phù hợp với địa bàn:**
- Lồng ghép vào họp thôn, sinh hoạt đoàn thể
- Truyền thanh bằng tiếng Thái, tiếng Thổ (nếu có thể)
- Tờ rơi song ngữ Việt-Thái cho các văn bản quan trọng

---

## 4. HÒA GIẢI Ở CƠ SỞ

### 4.1 Tổ hòa giải tại thôn

Mỗi thôn có **01 Tổ hòa giải** (3–7 thành viên):
- **Tổ trưởng:** Thường là thôn trưởng hoặc người uy tín
- **Thành viên:** Đại diện Mặt trận, Chi hội PN, Chi hội CCB, người có kiến thức pháp luật

CC Tư pháp-Hộ tịch:
- Tham mưu UBND xã ra QĐ công nhận Tổ hòa giải và hòa giải viên
- Bồi dưỡng nghiệp vụ hòa giải hàng năm [VP.TPC.12]
- Theo dõi, tổng hợp kết quả vụ việc hòa giải [VP.TPHT.24]

### 4.2 Các loại tranh chấp thường hòa giải

| Loại tranh chấp | Tỷ lệ hòa giải thành công | Ghi chú |
|---|---|---|
| Tranh chấp đất đai ranh giới hàng xóm | Trung bình | Phức tạp, cần đo đạc |
| Mâu thuẫn vợ chồng, gia đình | Cao | Cần tế nhị, kịp thời |
| Tranh chấp tài sản thừa kế | Thấp | Thường phải ra Tòa |
| Mâu thuẫn hàng xóm (tiếng ồn, ranh giới) | Cao | Thường giải quyết được |
| Nợ tiền nhỏ trong cộng đồng | Trung bình | |

### 4.3 Quy trình hòa giải

```
Nhận vụ việc (từ đơn của đương sự hoặc do phát hiện)
    ↓
Tổ trưởng tổ hòa giải tổ chức gặp gỡ các bên
    → Lắng nghe từng bên
    → Giải thích quy định pháp luật liên quan
    → Đề xuất phương án hòa giải
    ↓
Nếu các bên đồng ý → lập Biên bản hòa giải thành
    ↓
Nếu không đồng ý → Biên bản hòa giải không thành
    → Hướng dẫn các bên khiếu nại đến UBND xã hoặc khởi kiện Tòa
    ↓
CC Tư pháp-Hộ tịch lưu hồ sơ, tổng hợp vào báo cáo định kỳ
```

---

## 5. XỬ LÝ VI PHẠM HÀNH CHÍNH

### 5.1 Thẩm quyền xử phạt VPHC của CT UBND xã

CT UBND xã có thẩm quyền xử phạt VPHC theo nhiều lĩnh vực. CC Tư pháp-Hộ tịch hỗ trợ rà soát hồ sơ trước khi trình ký:

| Bước | Nội dung kiểm tra | Mã |
|---|---|---|
| 1 | Thẩm quyền xử phạt: CT UBND xã có đúng thẩm quyền không? | VP.TPC.24 |
| 2 | Hành vi vi phạm: có đúng điều khoản trong Nghị định xử phạt không? | VP.TPC.25 |
| 3 | Thủ tục: lập biên bản trước khi ra QĐ xử phạt chưa? (trừ phạt cảnh cáo tại chỗ) | VP.TPC.24 |
| 4 | Thời hiệu: còn trong thời hiệu xử phạt không? (thường 1 năm, một số lĩnh vực 2 năm) | VP.TPC.24 |
| 5 | Mức phạt: trong khung quy định không? | VP.TPC.25 |

> ⚠️ QĐ xử phạt VPHC sai thẩm quyền hoặc vượt mức → bị hủy và CT UBND xã phải chịu trách nhiệm. **Bắt buộc để CC Tư pháp-Hộ tịch rà soát trước khi ký.**

### 5.2 Theo dõi chấp hành QĐ xử phạt

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VP.TPC.27 | Theo dõi việc chấp hành QĐ xử phạt VPHC | Bảng theo dõi | N3 — 75 |
| VP.TPC.28 | Tổng hợp báo cáo công tác xử lý VPHC | Báo cáo | N3 — 75 |
| VP.TPC.26 | Rà soát hồ sơ cưỡng chế thi hành QĐ xử phạt | Hồ sơ cưỡng chế | N3 — 75 |

---

## 6. CHUẨN TIẾP CẬN PHÁP LUẬT

### 6.1 Tiêu chí xã đạt chuẩn tiếp cận pháp luật (NĐ 22/2023)

| Tiêu chí | Điểm tối đa | Điểm tối thiểu |
|---|---|---|
| Ban hành văn bản đúng quy định | 15 | 10 |
| Tiếp cận thông tin pháp luật | 20 | 14 |
| Thủ tục hành chính | 15 | 10 |
| Phổ biến, giáo dục pháp luật | 30 | 21 |
| Hòa giải ở cơ sở | 10 | 7 |
| Thực hiện dân chủ ở cơ sở | 10 | 7 |
| **Tổng** | **100** | **70** |

**Đạt chuẩn** khi tổng điểm ≥ 70 và không tiêu chí nào dưới điểm tối thiểu.

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VP.TPC.13 | Tham mưu hồ sơ đánh giá xã đạt chuẩn TCPL | Hồ sơ đánh giá | N3 — 75 |
| VP.TPC.14 | Theo dõi chỉ tiêu, tiêu chí chuẩn TCPL | Bảng theo dõi | N3 — 75 |
| VP.TPHT.25 | Tham mưu đánh giá, công nhận xã đạt chuẩn TCPL | Báo cáo/Hồ sơ | N3 — 75 |

---

## 7. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Thống kê hộ tịch | 6 tháng/năm | Sở Tư pháp | Số liệu đăng ký từng loại việc |
| Chứng thực | Năm | Sở Tư pháp | Số lượng, loại việc, doanh thu phí |
| PBGDPL | 6 tháng/năm | Sở Tư pháp | Hình thức, số buổi, số người |
| Hòa giải cơ sở | Năm | Sở Tư pháp | Số vụ, kết quả, tỷ lệ hòa giải thành |
| Chuẩn TCPL | Năm (tháng 11) | Sở Tư pháp | Điểm tự chấm + hồ sơ minh chứng |
| Xử lý VPHC | 6 tháng/năm | Sở Tư pháp | Số vụ, lĩnh vực, số tiền phạt |

---

## 8. CÂU LỆNH MẪU

- "Hồ sơ đăng ký khai sinh cho trẻ 2 tháng tuổi gồm những gì?"
- "Hai người muốn kết hôn nhưng nữ mới 17 tuổi — xử lý thế nào?"
- "Chứng thực bản sao CCCD — quy trình và phí?"
- "Lập hồ sơ đánh giá xã đạt chuẩn tiếp cận pháp luật năm 2026"
- "Hàng xóm tranh chấp ranh giới đất — hòa giải viên xử lý thế nào?"
- "QĐ xử phạt vi phạm xây dựng — CC Tư pháp cần kiểm tra những gì trước khi trình ký?"
- "Soạn kế hoạch PBGDPL năm 2027 cho xã Nghĩa Lâm"

---

## 9. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`tham-dinh-van-ban-ubnd-xa`** — thẩm định thể thức văn bản hành chính
- **`tiep-cong-dan-khieu-nai-to-cao`** — xử lý khiếu nại trong lĩnh vực tư pháp, hộ tịch
- **`cong-dan-cu-tru-xa`** — phối hợp trong đăng ký khai sinh, hộ tịch liên quan cư trú
- **`dat-dai-xa`** — chứng thực hợp đồng giao dịch đất đai
- **`dan-toc-ton-giao-xa`** — PBGDPL cho đồng bào DTTS, phòng chống tảo hôn
- **`an-ninh-trat-tu-xa`** — xử lý VPHC trong lĩnh vực ANTT
