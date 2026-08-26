---
name: tiep-cong-dan-khieu-nai-to-cao
description: "Hỗ trợ toàn bộ nghiệp vụ tiếp công dân, phân loại và xử lý đơn, giải quyết khiếu nại tố cáo kiến nghị phản ánh tại UBND xã Nghĩa Lâm, tỉnh Nghệ An. Sử dụng skill này BẮT BUỘC khi người dùng đề cập đến: tiếp công dân định kỳ hoặc đột xuất, lịch tiếp dân, phòng tiếp dân, phân loại đơn thư, xử lý đơn khiếu nại, đơn tố cáo, đơn kiến nghị, đơn phản ánh, thụ lý khiếu nại, giải quyết khiếu nại lần đầu, thẩm quyền giải quyết khiếu nại tố cáo của xã, chuyển đơn lên tỉnh, biên bản tiếp công dân, sổ tiếp công dân, quyết định thụ lý, quyết định giải quyết khiếu nại, thông báo kết quả giải quyết, vụ việc đông người phức tạp kéo dài, người dân kéo lên tỉnh, xử lý tố cáo cán bộ, bảo vệ người tố cáo. Cũng kích hoạt với từ khóa: QĐHC, HVHC, khởi kiện hành chính, đối thoại khiếu nại, thời hạn giải quyết, Chỉ thị 35-CT/TW, Luật Tiếp công dân, Luật Khiếu nại, Luật Tố cáo, Luật 136/2025."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 2.0.0
  updated: 2026-06-13
---


## v0.8 Migration Guard

- Purpose: operate only within tiếp công dân, xử lý đơn, khiếu nại và tố cáo workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Tiếp Công Dân — Khiếu Nại — Tố Cáo — Kiến Nghị
## UBND xã Nghĩa Lâm, tỉnh Nghệ An

---

## ⚠️ CẢNH BÁO CHUYỂN TIẾP PHÁP LUẬT QUAN TRỌNG

| Giai đoạn | Luật áp dụng | Lưu ý |
|---|---|---|
| Đến 30/6/2026 | Luật TCD 2013 + Luật KN 2011 + Luật TC 2018 | Đang áp dụng |
| Từ 01/7/2026 | **Luật 136/2025/QH15** sửa đổi cả 3 luật trên | Thay đổi lớn — xem phần IV |

**Khi soạn văn bản hoặc tra cứu thẩm quyền: luôn kiểm tra ngày ban hành để áp đúng luật.**

---

## Khung pháp lý

| Văn bản | Nội dung | Hiệu lực |
|---|---|---|
| Luật Tiếp công dân 42/2013/QH13 | Tổ chức tiếp công dân, địa điểm, trách nhiệm | Đến 30/6/2026 |
| Luật Khiếu nại 02/2011/QH13 | Quyền KN, thẩm quyền, trình tự, thời hạn | Đến 30/6/2026 (sửa đổi bởi 136/2025) |
| Luật Tố cáo 25/2018/QH14 | Quyền TC, thẩm quyền, bảo vệ người TC | Còn hiệu lực (sửa đổi bởi 136/2025) |
| Luật 136/2025/QH15 | Sửa đổi cả 3 luật trên theo mô hình 2 cấp | **01/7/2026** |
| NĐ 124/2020/NĐ-CP | Hướng dẫn Luật Khiếu nại | Còn hiệu lực |
| NĐ 31/2019/NĐ-CP | Hướng dẫn Luật Tố cáo | Còn hiệu lực |
| NĐ 64/2014/NĐ-CP | Hướng dẫn Luật Tiếp công dân | Còn hiệu lực |
| TT 04/2021/TT-TTCP | Quy trình tiếp công dân | Còn hiệu lực |
| TT 05/2021/TT-TTCP | Quy trình xử lý đơn KN, TC, KN, PA | Còn hiệu lực |
| Chỉ thị 19/CT-UBND Nghệ An ngày 06/12/2016 | Trách nhiệm người đứng đầu trong tiếp công dân, giải quyết KN, TC | Nghệ An |
| CV 4449/UBND-TD ngày 17/10/2025 | Tăng cường TCD, GQKNТС — chỉ đạo của CT UBND tỉnh Lê Hồng Vinh | **Đang áp dụng** |
| QĐ 2344/QĐ-UBND ngày 23/7/2025 | TTHC cấp xã: GQ KN lần đầu (≤30 ngày) + GQ TC (≤30 ngày) | Nghệ An |
| TT 06/2025/TT-TTCP ngày 29/9/2025 | Chế độ thông tin, báo cáo — gửi qua I-office trước ngày 12 kỳ báo cáo | 01/10/2025 |
| NĐ 141/2025/NĐ-CP ngày 12/6/2025 | Phân định thẩm quyền chính quyền 2 cấp trong lĩnh vực Thanh tra | 01/7/2025 |
| NQ 15-NQ/ĐU ngày 06/11/2025 Đảng ủy xã | NQ BTV Đảng ủy Nghĩa Lâm về tăng cường lãnh đạo công tác tiếp dân | **Nghĩa Lâm** |

---

## I. TIẾP CÔNG DÂN TẠI XÃ NGHĨA LÂM

### Lịch tiếp công dân bắt buộc

**Hiện hành (đến 30/6/2026):**
- Chủ tịch UBND xã: **1 ngày/tuần** (Điều 20 Luật TCD 2013)
- Công chức được giao: thường trực hằng ngày trong giờ hành chính

**Từ 01/7/2026 (Luật 136/2025):**
- Chủ tịch UBND xã: **ít nhất 2 ngày/tháng** (giảm tần suất nhưng tăng chất lượng)
- Phải ban hành **Quy chế tiếp công dân** riêng của xã
- Được bố trí địa điểm tiếp ngoài trụ sở UBND (thôn, xóm xa)
- Được tổ chức **tiếp trực tuyến** (video call, hệ thống điện tử)

### Địa điểm và điều kiện tiếp

- Phòng tiếp công dân tại trụ sở UBND xã Nghĩa Lâm
- Niêm yết: lịch tiếp, nội quy, quy trình giải quyết KN/TC/KN/PA
- Sổ tiếp công dân (ghi đầy đủ thông tin mỗi lượt tiếp)
- Mẫu biên bản tiếp công dân sẵn sàng

### Trường hợp từ chối tiếp (Điều 9 Luật TCD)

Được từ chối tiếp khi người đến:
1. Say rượu, ma túy, mất năng lực hành vi
2. Đe dọa, xúc phạm, vi phạm nội quy
3. Vụ việc đã được giải quyết đúng pháp luật, đã giải thích đầy đủ nhưng vẫn cố tình khiếu nại kéo dài
4. Không phải người có quyền lợi liên quan và không có ủy quyền hợp lệ

**Lưu ý:** Từ chối phải lập biên bản ghi rõ lý do, có chữ ký nhân chứng.

---

## II. PHÂN LOẠI VÀ XỬ LÝ ĐƠN (TT 05/2021/TT-TTCP)

### Sơ đồ phân loại nhanh

```
ĐƠN ĐẾN
    │
    ├─► Không đủ điều kiện xử lý
    │   (không tên, không địa chỉ, nặc danh TC)
    │   → Lưu hồ sơ, không xử lý
    │
    ├─► ĐƠN KHIẾU NẠI
    │   Người dân không đồng ý với QĐHC hoặc HVHC của xã
    │   → Xem Mục III
    │
    ├─► ĐƠN TỐ CÁO
    │   Tố cáo hành vi vi phạm pháp luật của cán bộ, CC xã
    │   → Xem Mục IV
    │
    ├─► ĐƠN KIẾN NGHỊ / PHẢN ÁNH
    │   Đề xuất chính sách, phản ánh bất cập, không yêu cầu giải quyết quyền lợi cá nhân
    │   → Trả lời trong 10 ngày làm việc
    │
    └─► ĐƠN TRANH CHẤP ĐẤT ĐAI
        Tranh chấp giữa các hộ dân (không phải KN QĐHC của xã)
        → Hòa giải theo Điều 235 Luật Đất đai 2024
```

### Phân biệt Khiếu nại — Tố cáo — Kiến nghị

| | Khiếu nại | Tố cáo | Kiến nghị/Phản ánh |
|---|---|---|---|
| Ai gửi | Người bị ảnh hưởng trực tiếp | Bất kỳ ai (từ 01/7/2026: cả cá nhân nước ngoài) | Bất kỳ ai |
| Nội dung | Không đồng ý QĐHC/HVHC của cơ quan xã | Tố cáo hành vi vi phạm PL của CB, CC | Đề xuất, góp ý, phản ánh |
| Mục đích | Bảo vệ quyền lợi của bản thân | Phát hiện vi phạm PL | Cải thiện chính sách, công tác |
| Ẩn danh | Không chấp nhận | Không chấp nhận (trừ tội phạm hình sự) | Chấp nhận |

### Đơn có nhiều nội dung

- Tách xử lý theo từng loại
- Nội dung nào thuộc thẩm quyền xã → xử lý trực tiếp
- Nội dung nào thuộc thẩm quyền tỉnh → chuyển, thông báo cho người gửi

---

## III. GIẢI QUYẾT KHIẾU NẠI (thẩm quyền xã)

### Thẩm quyền Chủ tịch UBND xã

**Giải quyết lần đầu đối với:**
- Quyết định hành chính do **mình ký ban hành**
- Hành vi hành chính của **mình** và **công chức do mình quản lý trực tiếp**

**Thực tế tại Nghĩa Lâm hay gặp:**
- KN về QĐ thu hồi đất, QĐ cấp GCN sai
- KN về xử phạt vi phạm hành chính
- KN về danh sách hộ nghèo, cận nghèo
- KN về kết quả bình xét NTM thôn, xóm
- KN về phân bổ vật tư (xi măng làm đường)

**Không thuộc thẩm quyền xã → chuyển tỉnh:**
- KN về QĐ của UBND tỉnh hoặc Sở
- KN lần hai (sau khi xã đã giải quyết lần đầu)
- TC về hành vi của cán bộ cấp tỉnh

### Quy trình giải quyết khiếu nại lần đầu

```
Bước 1: Tiếp nhận — Phân loại — Thụ lý (10 ngày)
│
│ Kiểm tra điều kiện thụ lý:
│  ✓ Còn trong thời hiệu KN (90 ngày kể từ ngày nhận QĐHC)
│  ✓ Chưa có quyết định GQ có hiệu lực pháp luật
│  ✓ Chưa được Tòa hành chính thụ lý
│  ✓ Người KN có năng lực hành vi, có quyền lợi liên quan
│
│ Nếu đủ điều kiện: ra Quyết định thụ lý
│ Nếu không đủ: Thông báo bằng văn bản, nêu rõ lý do

Bước 2: Xác minh nội dung (trong thời hạn GQ)
│  • Thu thập hồ sơ, chứng cứ liên quan
│  • Lấy ý kiến của người bị khiếu nại (công chức liên quan)
│  • Đến tận nơi xác minh thực tế nếu cần
│  • Tham khảo ý kiến cơ quan chuyên môn (Sở TNMT nếu liên quan đất)

Bước 3: Tổ chức đối thoại (bắt buộc nếu người KN yêu cầu)
│  • Thành phần: Chủ tịch UBND xã chủ trì, người KN, người bị KN
│  • Lập biên bản đối thoại (có chữ ký các bên)
│  • Biên bản là tài liệu quan trọng trong hồ sơ GQ KN

Bước 4: Ra quyết định giải quyết khiếu nại
│  • Giữ nguyên / Sửa đổi / Hủy bỏ QĐHC bị khiếu nại
│  • Buộc chấm dứt HVHC (nếu KN về hành vi)
│  • Yêu cầu bồi thường thiệt hại (nếu có)
│
└─► Gửi QĐ cho người KN, người bị KN, lưu hồ sơ
```

### Thời hạn giải quyết (Điều 28 Luật KN 2011)

| Trường hợp | Thời hạn thụ lý | Thời hạn GQ |
|---|---|---|
| Thông thường | 10 ngày kể từ ngày nhận đủ hồ sơ | **30 ngày** kể từ ngày thụ lý |
| Vụ việc phức tạp | 10 ngày | **45 ngày** kể từ ngày thụ lý |
| Vùng đi lại khó khăn | 10 ngày | **45 ngày** (phức tạp: 60 ngày) |

**Sau khi xã giải quyết lần đầu, nếu người dân không đồng ý:**
- Gửi khiếu nại lần 2 → **Thủ trưởng Sở chuyên ngành tỉnh Nghệ An** (theo mô hình 2 cấp, không còn cấp huyện)
- Hoặc khởi kiện vụ án hành chính tại **TAND** có thẩm quyền


### Checklist trước khi CT UBND xã ký Quyết định GQ khiếu nại

- [ ] Đã thụ lý đúng thủ tục, trong thẩm quyền
- [ ] Đã xác minh đầy đủ hồ sơ, tài liệu, chứng cứ
- [ ] Đã tổ chức đối thoại (nếu người KN yêu cầu hoặc vụ phức tạp)
- [ ] Biên bản đối thoại đã được ký đầy đủ
- [ ] QĐ GQ KN ghi đúng: tên người KN, QĐHC/HVHC bị KN, kết luận (giữ nguyên/sửa/hủy), căn cứ pháp lý, thời hạn thi hành
- [ ] Nếu buộc bồi thường: ghi rõ mức bồi thường, thời hạn
- [ ] Nếu hủy QĐHC: ghi rõ QĐ hủy và yêu cầu ban hành QĐ mới
- [ ] Đã tham khảo ý kiến Sở chuyên ngành (nếu cần)
- [ ] QĐ được gửi đến đúng các bên: người KN, người bị KN, lưu hồ sơ

### Mẫu Quyết định giải quyết khiếu nại lần đầu

```
UBND XÃ NGHĨA LÂM
Số: .../QĐ-UBND

QUYẾT ĐỊNH
Về việc giải quyết khiếu nại của ông/bà [họ tên]

CHỦ TỊCH UBND XÃ NGHĨA LÂM

Căn cứ Luật Khiếu nại số 02/2011/QH13;
Căn cứ Nghị định số 124/2020/NĐ-CP ngày 19/10/2020;
Xét Quyết định thụ lý số .../QĐ-UBND ngày ...;
Xét kết quả xác minh, đối thoại (nếu có);

QUYẾT ĐỊNH:

Điều 1. [Giữ nguyên / Sửa đổi / Hủy bỏ] [tên QĐHC bị KN] số .../QĐ-UBND ngày ...
Lý do: [nêu căn cứ pháp lý + thực tế]

Điều 2. [Yêu cầu cụ thể: chấm dứt hành vi / bồi thường / ban hành QĐ mới...]
Thời hạn thực hiện: ... ngày kể từ ngày QĐ này có hiệu lực.

Điều 3. Quyết định này có hiệu lực kể từ ngày ký.
Ông/bà [họ tên] có quyền khiếu nại lần hai đến [Sở chuyên ngành]
hoặc khởi kiện vụ án hành chính tại Tòa án trong thời hạn 30 ngày.

CHỦ TỊCH UBND XÃ
(Ký tên, đóng dấu)
```

### Các tình huống đặc biệt trong xử lý KN

**TH1 — Đơn KN đã hết thời hiệu (quá 90 ngày kể từ ngày nhận QĐHC):**
```
→ Không thụ lý
→ Ra Thông báo không thụ lý, nêu rõ: thời hiệu KN là 90 ngày,
   đơn gửi ngày ..., QĐHC được ban hành ngày ..., đã quá thời hiệu.
→ Hướng dẫn: nếu cho rằng còn quyền lợi → có thể khởi kiện tại Tòa
   hoặc phản ánh đến cơ quan cấp trên xem xét.
```

**TH2 — Người dân vừa gửi KN vừa đã khởi kiện ra Tòa:**
```
→ Kiểm tra ngay: Tòa án đã thụ lý hay chưa?
   • Tòa đã thụ lý → UBND xã KHÔNG giải quyết KN (Điều 11 Luật KN)
     → Ra thông báo không thụ lý, nêu lý do Tòa đã thụ lý.
   • Tòa chưa thụ lý → UBND xã tiếp tục giải quyết bình thường.
→ Lưu ý: trong quá trình GQ KN, nếu Tòa thụ lý → UBND xã dừng GQ,
   chuyển toàn bộ hồ sơ cho Tòa theo yêu cầu.
```

**TH3 — Người KN rút đơn trong quá trình giải quyết:**
```
→ Tiếp nhận đơn rút bằng văn bản (yêu cầu người KN ký xác nhận)
→ CT UBND xã ra Quyết định đình chỉ giải quyết KN
→ Lưu hồ sơ đầy đủ (đơn KN gốc + đơn rút + QĐ đình chỉ)
→ Lưu ý: người KN có thể gửi lại trong thời hiệu còn lại
```

**TH4 — Nhiều người cùng KN về một vụ việc:**
```
→ Yêu cầu cử đại diện (không quá 5 người, có ủy quyền bằng văn bản)
→ Chỉ thụ lý 01 hồ sơ KN đại diện cho nhóm
→ QĐ GQ KN áp dụng chung cho tất cả người KN
→ Gửi QĐ đến từng người hoặc gửi cho đại diện và thông báo rộng rãi
```

---

## IV. GIẢI QUYẾT TỐ CÁO (thẩm quyền xã)

### Thẩm quyền Chủ tịch UBND xã (Điều 13 Luật TC 2018, sửa đổi bởi 136/2025)

Giải quyết tố cáo hành vi vi phạm pháp luật trong thực hiện nhiệm vụ, công vụ của:
- Công chức, cán bộ do **Chủ tịch UBND xã trực tiếp quản lý**
- Các cá nhân, tổ chức thuộc quyền quản lý của xã

### Nguyên tắc quan trọng

- **Bảo mật danh tính người tố cáo** — tuyệt đối không tiết lộ
- **Bảo vệ người tố cáo** theo Chương VI Luật TC 2018
- Không được trả thù, trù dập người tố cáo
- Tố cáo nặc danh: không thụ lý, nhưng **nếu có thông tin cụ thể, rõ ràng về vi phạm nghiêm trọng** → báo cáo cấp trên để xem xét

### Quy trình giải quyết tố cáo

```
Bước 1: Tiếp nhận — Phân loại (7 ngày)
│  Thuộc thẩm quyền → Thụ lý, ra Quyết định thụ lý
│  Không thuộc thẩm quyền → Chuyển cơ quan có thẩm quyền (tỉnh)
│  Không đủ điều kiện → Không thụ lý, thông báo lý do

Bước 2: Xác minh nội dung tố cáo (60 ngày, phức tạp: 90 ngày)
│  • Lập kế hoạch xác minh
│  • Thu thập tài liệu, chứng cứ
│  • Làm việc với người bị tố cáo, nhân chứng
│  • Bảo mật thông tin người tố cáo trong suốt quá trình

Bước 3: Kết luận nội dung tố cáo
│  • Tố cáo đúng / Tố cáo sai / Tố cáo một phần đúng
│  • Nêu rõ hành vi vi phạm (nếu có), mức độ, hậu quả

Bước 4: Xử lý kết quả
│  Tố cáo có căn cứ → xử lý kỷ luật CB, CC vi phạm
│  Gây thiệt hại → buộc bồi thường
│  Dấu hiệu tội phạm → chuyển cơ quan điều tra
│  Tố cáo sai → thông báo cho người bị tố cáo được minh oan

Bước 5: Thông báo kết quả
└─► Thông báo cho người tố cáo bằng văn bản
    (Không công khai danh tính người tố cáo)
```


### Mẫu Kết luận nội dung tố cáo

```
UBND XÃ NGHĨA LÂM
Số: .../KL-UBND

KẾT LUẬN NỘI DUNG TỐ CÁO

Căn cứ Luật Tố cáo số 25/2018/QH14;
Căn cứ Quyết định thụ lý số .../QĐ-UBND ngày ...;
Căn cứ kết quả xác minh từ ngày ... đến ngày ...;

I. NỘI DUNG TỐ CÁO
[Tóm tắt nội dung đơn tố cáo — không nêu tên người tố cáo]

II. KẾT QUẢ XÁC MINH
1. Tài liệu, chứng cứ đã thu thập: [liệt kê]
2. Quá trình xác minh: [mô tả ngắn]
3. Ý kiến của người bị tố cáo: [tóm tắt]

III. KẾT LUẬN
[Tố cáo có căn cứ / Tố cáo không có căn cứ / Một phần có căn cứ]

Cụ thể:
- Về nội dung 1: [kết luận + căn cứ]
- Về nội dung 2: [kết luận + căn cứ]

IV. KIẾN NGHỊ XỬ LÝ
[Xử lý kỷ luật / Yêu cầu khắc phục / Chuyển cơ quan điều tra / Không xử lý]

CHỦ TỊCH UBND XÃ
(Ký tên, đóng dấu)
```

> ⚠️ Kết luận TC là tài liệu **mật** — không công bố rộng rãi. Chỉ thông báo kết quả cho người TC (không tiết lộ danh tính) và người bị TC.

---

## V. XỬ LÝ TÌNH HUỐNG ĐẶC BIỆT

### Vụ việc đông người (nhiều hộ cùng khiếu nại một nội dung)

**Nguyên tắc (Điều 18 Luật TCD, Luật 136/2025):**
- Yêu cầu cử đại diện (không quá 5 người)
- Chủ tịch UBND xã phải **trực tiếp tiếp** (không được ủy quyền)
- Phối hợp chặt với Công an xã đảm bảo an ninh trật tự
- Lập biên bản đầy đủ

**Quy trình xử lý:**
1. Báo cáo ngay Thường trực Đảng ủy, thông báo Sở chuyên ngành tỉnh
2. Mời đại diện vào phòng tiếp công dân, ghi rõ số người bên ngoài
3. Chủ tịch UBND xã chủ trì đối thoại trực tiếp
4. Giải thích pháp lý rõ ràng, không hứa hẹn vượt thẩm quyền
5. Nếu không thuộc thẩm quyền: hướng dẫn gửi đơn đúng cơ quan, hẹn trả lời
6. Lập biên bản, các đại diện ký xác nhận

### Vụ việc người dân "kéo lên tỉnh"

**Hành động ngay:**
1. Báo cáo Sở chuyên ngành tỉnh và Thanh tra tỉnh Nghệ An
2. Gửi báo cáo tóm tắt vụ việc (nguồn gốc, quá trình, hiện trạng)
3. Đề nghị được hỗ trợ giải quyết
4. Tiếp tục theo dõi, phối hợp khi tỉnh xuống làm việc

### Vụ việc tố cáo cán bộ xã có dấu hiệu tham nhũng

→ Ngay lập tức chuyển Đảng ủy xã và **Thanh tra tỉnh Nghệ An** xử lý
→ Không tự giải quyết để tránh mâu thuẫn lợi ích

---

## VI. CHUYỂN ĐƠN KHÔNG THUỘC THẨM QUYỀN

### Nguyên tắc chuyển (mô hình 2 cấp — không qua huyện)

```
Đơn thuộc thẩm quyền Sở/tỉnh → chuyển thẳng Sở chuyên ngành
Đơn liên quan đất đai → Sở Tài nguyên & Môi trường Nghệ An
Đơn liên quan đầu tư xây dựng → Sở Xây dựng / Sở KH&ĐT
Đơn liên quan CBCC → Thanh tra tỉnh Nghệ An
```

**Thời hạn chuyển:** trong **5 ngày làm việc** kể từ ngày nhận đơn

**Thông báo cho người gửi đơn:** bằng văn bản, nêu rõ cơ quan được chuyển đến

---

## VII. MẪU VĂN BẢN THƯỜNG DÙNG

### 1. Thông báo thụ lý giải quyết khiếu nại
```
Căn cứ Luật Khiếu nại số 02/2011/QH13 ngày 11/11/2011;
Căn cứ Nghị định số 124/2020/NĐ-CP ngày 19/10/2020 của Chính phủ;
Xét đơn khiếu nại ngày ... của ông/bà ... về việc...;
UBND xã Nghĩa Lâm thông báo:
Thụ lý giải quyết đơn khiếu nại của ông/bà...
Thời hạn giải quyết: ... ngày kể từ ngày thụ lý./.
```

### 2. Công văn chuyển đơn không thuộc thẩm quyền
```
V/v chuyển đơn khiếu nại/tố cáo/kiến nghị

Kính gửi: [Sở chuyên ngành] tỉnh Nghệ An

UBND xã Nghĩa Lâm nhận được đơn của ông/bà [họ tên],
địa chỉ: [xóm, xã Nghĩa Lâm], ngày ..., về việc [nội dung tóm tắt].

Xét thấy nội dung đơn thuộc thẩm quyền giải quyết của [Sở/cơ quan],
UBND xã Nghĩa Lâm chuyển đơn đến [Sở/cơ quan] để xem xét,
giải quyết theo quy định.

Đồng thời, UBND xã đã thông báo cho ông/bà [họ tên] biết./.
```

### 2b. Biên bản đối thoại trong giải quyết khiếu nại

```
BIÊN BẢN ĐỐI THOẠI
Giải quyết khiếu nại của ông/bà [họ tên]

Hồi ... giờ ... ngày ... tháng ... năm ...,
tại Phòng tiếp công dân UBND xã Nghĩa Lâm.

THÀNH PHẦN:
- Chủ trì: Ông/Bà [Chủ tịch UBND xã] — Chủ tịch UBND xã Nghĩa Lâm
- Người khiếu nại: Ông/Bà [họ tên, địa chỉ xóm]
- Người bị khiếu nại: Ông/Bà [họ tên, chức vụ CC]
- Thư ký: [họ tên CC được giao]
- Người chứng kiến (nếu có): [đoàn thể, thôn trưởng]

NỘI DUNG ĐỐI THOẠI:
1. Người chủ trì nêu mục đích, nội dung đối thoại.
2. Người khiếu nại trình bày yêu cầu, lý do:
   [Ghi đầy đủ, nguyên văn]
3. Người bị khiếu nại trình bày ý kiến:
   [Ghi đầy đủ]
4. Người chủ trì kết luận đối thoại:
   [Kết quả: đồng thuận / chưa đồng thuận / hướng giải quyết]

Biên bản được đọc lại cho các bên nghe, các bên thống nhất nội dung.
Biên bản lập thành 03 bản, mỗi bên giữ 01 bản.

Người KN         Người bị KN        Chủ trì          Thư ký
(Ký, họ tên)    (Ký, họ tên)      (Ký, họ tên)    (Ký, họ tên)
```

### 3. Biên bản tiếp công dân
```
BIÊN BẢN TIẾP CÔNG DÂN

Hồi ... giờ ... ngày ... tháng ... năm ...,
tại Phòng tiếp công dân UBND xã Nghĩa Lâm.

Người tiếp: [Họ tên, chức vụ]
Người đến: [Họ tên, năm sinh, CCCD, địa chỉ xóm]
Đại diện cho: [nếu có ủy quyền]

Nội dung trình bày:
[Ghi đầy đủ, trung thực nội dung người dân trình bày]

Ý kiến của người tiếp công dân:
[Hướng dẫn / Tiếp nhận / Chuyển / Từ chối tiếp và lý do]

Biên bản được lập thành 02 bản, mỗi bên giữ 01 bản.

Người tiếp công dân                    Người đến
(Ký, ghi rõ họ tên)                   (Ký, ghi rõ họ tên)
```



---

## VIII. BÁO CÁO ĐỊNH KỲ VÀ THEO DÕI

### Chế độ báo cáo TCD (TT 06/2025/TT-TTCP)

| Báo cáo | Kỳ | Gửi trước | Gửi đến | Nội dung |
|---|---|---|---|---|
| Tình hình TCD, KN, TC | 6 tháng | Ngày 12/6 | Sở Tư pháp + Thanh tra tỉnh | Số lượt tiếp, số đơn, số vụ đã GQ, tồn đọng |
| Tình hình TCD, KN, TC | Năm | Ngày 12/12 | Sở Tư pháp + Thanh tra tỉnh | Tổng kết năm |
| Báo cáo đột xuất | Khi có vụ phức tạp | Ngay | Thanh tra tỉnh | Mô tả vụ việc, biện pháp xử lý |

> Gửi qua hệ thống I-Office theo yêu cầu của TT 06/2025/TT-TTCP.

### Sổ theo dõi TCD — cập nhật bắt buộc

CC được giao nhiệm vụ TCD duy trì 3 loại sổ:
- **Sổ tiếp công dân**: ghi mỗi lượt tiếp (họ tên, địa chỉ, nội dung, kết quả)
- **Sổ theo dõi đơn thư**: ghi từng đơn nhận, phân loại, xử lý, kết quả, thời hạn
- **Hồ sơ từng vụ KN/TC**: lưu toàn bộ văn bản, biên bản, quyết định theo từng vụ

---

## IX. CÂU LỆNH MẪU

- "Soạn biên bản tiếp công dân hôm nay về vụ tranh chấp đất giữa ông A và ông B"
- "Soạn thông báo thụ lý khiếu nại của bà Nguyễn Thị C về quyết định xử phạt vi phạm XD"
- "Đơn KN gửi ngày 10/4, QĐHC ban hành ngày 1/1 — còn trong thời hiệu không?"
- "Soạn quyết định giải quyết khiếu nại — giữ nguyên quyết định xử phạt"
- "Soạn kết luận tố cáo CC địa chính vi phạm trong cấp GCN"
- "Dân kéo 20 người đến UBND — xử lý thế nào?"
- "Chuyển đơn KN về đất cho Sở NN&MT"
- "Người dân vừa KN vừa khởi kiện ra Tòa — UBND xã xử lý thế nào?"

---

## TÀI LIỆU THAM CHIẾU

Đọc thêm khi cần:

- **`references/thoi-han-va-cac-mau-van-ban.md`** — Thời hạn giải quyết chi tiết và các mẫu văn bản: đọc khi cần kiểm tra thời hạn pháp định hoặc soạn mẫu cụ thể
- **`references/bao-cao-chi-dao-nghe-an.md`** — Chế độ báo cáo Nghệ An, chỉ đạo đặc biệt của tỉnh, NQ 15-NQ/ĐU Đảng ủy xã, hướng dẫn UBND tỉnh (CV 9270): đọc khi cần tra cứu yêu cầu báo cáo định kỳ hoặc chỉ đạo đặc thù Nghệ An
