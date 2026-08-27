---
name: quan-ly-moi-truong-xa
description: "Hỗ trợ nghiệp vụ quản lý môi trường tại UBND xã Nghĩa Lâm theo Luật BVMT 2020, NĐ 45/2022, NĐ 131/2025 và NĐ 136/2025. Dùng khi hỏi về: bảo vệ môi trường khu dân cư, thu gom rác thải sinh hoạt, phân loại rác tại nguồn 3 loại, xử lý điểm rác tự phát, nước thải sinh hoạt và chăn nuôi, hầm biogas xử lý chất thải, vệ sinh hộ gia đình, nhà tiêu hợp vệ sinh, kiểm soát ô nhiễm từ cơ sở sản xuất nhỏ, xác nhận cam kết BVMT hộ kinh doanh, xử phạt vi phạm môi trường ≤5 triệu đồng, bảo vệ nguồn nước nhà máy Núi Tiên, bảo vệ rừng và môi trường rừng, sử dụng thuốc BVTV an toàn, tiêu chí 8 NTM về môi trường tỷ lệ thu gom rác và nhà tiêu HVS, báo cáo môi trường quý/năm, xử lý sự cố môi trường khẩn cấp, tuyên truyền Ngày môi trường thế giới 5/6. Kích hoạt với: BVMT, ô nhiễm, rác thải, đốt rác, xả thải, mùi hôi chăn nuôi, NĐ 45/2022, NĐ 131/2025, NĐ 136/2025, TT 14/2026/TT-BNNMT, Sở NN&MT, tiêu chí 8 NTM."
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


# Quản Lý Môi Trường — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> Căn cứ: **Luật BVMT 2020** | **NĐ 08/2022/NĐ-CP** (hướng dẫn Luật BVMT) | **NĐ 45/2022/NĐ-CP** (xử phạt VPHC MT) | **NĐ 131/2025/NĐ-CP** (phân định thẩm quyền NN&MT) | **NĐ 136/2025/NĐ-CP** (phân quyền NN&MT) | **TT 14/2026/TT-BNNMT** (tiêu chí NTM)

> ⚠️ **Sở quản lý chuyên ngành:** Sở Nông nghiệp và Môi trường tỉnh Nghệ An (hợp nhất từ 01/7/2025 — thay Sở TNMT + Sở NN cũ). Mọi vấn đề vượt thẩm quyền xã → báo cáo Sở NN&MT.

---

## 1. PHÂN ĐỊNH THẨM QUYỀN MÔI TRƯỜNG CẤP XÃ

### 1.1 CT UBND xã CÓ THẨM QUYỀN

| Nhiệm vụ | Căn cứ |
|---|---|
| Tổ chức vận động nhân dân giữ gìn vệ sinh môi trường khu dân cư | Luật BVMT + NĐ 136/2025 |
| Quản lý, vận hành điểm tập kết rác, bãi rác tạm cấp xã | NĐ 136/2025 |
| Kiểm tra, phát hiện và lập biên bản vi phạm môi trường trên địa bàn | NĐ 45/2022 |
| **Xử phạt VPHC** vi phạm môi trường trong thẩm quyền (đến 5 triệu đồng) | NĐ 45/2022 Điều 4 |
| Yêu cầu dừng hoạt động gây ô nhiễm nghiêm trọng (tạm thời) | Luật BVMT Điều 163 |
| Xác nhận cam kết BVMT / ĐTM dự án quy mô nhỏ trong thẩm quyền | NĐ 08/2022 |
| Quản lý nghĩa trang, bãi mộ theo phân cấp | NĐ 131/2025 |
| Theo dõi, báo cáo tình hình môi trường định kỳ lên Sở NN&MT | NĐ 136/2025 |
| Phối hợp Sở NN&MT trong kiểm tra cơ sở sản xuất trên địa bàn | |

### 1.2 THUỘC TỈNH (Sở NN&MT) — Xã không có thẩm quyền

- Cấp/thu hồi **Giấy phép môi trường** (doanh nghiệp, trang trại lớn)
- Xử phạt vi phạm vượt 5 triệu đồng
- Kiểm tra, xử lý cơ sở sản xuất lớn có nguy cơ ô nhiễm cao
- Xử lý sự cố môi trường nghiêm trọng, ô nhiễm nguồn nước liên vùng
- Phê duyệt ĐTM dự án nhóm I, II

### 1.3 Mức xử phạt CT UBND xã được phạt (NĐ 45/2022)

| Hành vi | Mức phạt tối đa xã được phạt |
|---|---|
| Đốt rác, đốt chất thải không đúng nơi quy định | 5.000.000 đồng |
| Vứt rác, xả rác bừa bãi tại khu vực công cộng | 5.000.000 đồng |
| Hộ gia đình không phân loại rác theo quy định | 500.000 đồng |
| Chôn lấp chất thải không đúng nơi quy định | 5.000.000 đồng |
| Nuôi gia súc, gia cầm gây mùi hôi thối, ô nhiễm khu dân cư | 3.000.000 đồng |
| Không có nhà tiêu hợp vệ sinh (hộ gia đình) | Vận động, không xử phạt cưỡng chế |

> ⚠️ Vi phạm vượt mức phạt của xã → lập biên bản, chuyển Sở NN&MT xử lý. Không tự ý xử phạt vượt thẩm quyền.

---

## 2. QUẢN LÝ CHẤT THẢI RẮN SINH HOẠT

### 2.1 Hệ thống thu gom rác tại Nghĩa Lâm

Trách nhiệm của UBND xã:
- **Bố trí điểm tập kết rác** tại mỗi thôn (thùng rác tập trung hoặc điểm tập kết)
- **Ký hợp đồng** với đơn vị vận chuyển rác (nếu có) hoặc tổ chức tự vận chuyển
- **Quy định lịch thu gom** và thông báo đến người dân
- **Kiểm tra định kỳ** điểm tập kết rác tại các thôn

Phân công:
- Phòng Kinh tế: tham mưu hợp đồng thu gom, ngân sách
- Phòng Văn hóa-Xã hội: vận động, tuyên truyền người dân phân loại rác
- Thôn trưởng: giám sát thu gom tại thôn, phản ánh vi phạm

### 2.2 Phân loại rác tại nguồn (Luật BVMT 2020 — bắt buộc từ 2025)

| Loại rác | Màu thùng | Xử lý |
|---|---|---|
| Rác hữu cơ (thức ăn thừa, rau củ...) | **Xanh lá** | Ủ compost hoặc cho gia súc |
| Rác tái chế (nhựa, giấy, kim loại...) | **Vàng** | Thu gom bán phế liệu |
| Rác còn lại (không tái chế được) | **Xám/Đen** | Xe thu gom vận chuyển |
| Rác nguy hại (pin, bóng đèn, thuốc...) | **Đỏ** | Thu gom riêng, giao đơn vị xử lý |

> ⚠️ **Tại Nghĩa Lâm hiện tại:** Chưa có hệ thống phân loại rác hoàn chỉnh. UBND xã cần lập kế hoạch từng bước, ưu tiên thôn trung tâm xã trước.

### 2.3 Xử lý điểm ô nhiễm rác thải tự phát

```
Phát hiện điểm đổ rác tự phát
    ↓
CC Địa chính-XD + Phòng Kinh tế lập biên bản hiện trạng (kèm ảnh)
    ↓
Xác định chủ thể vi phạm (nếu có)
    ↓ Xác định được
CT UBND xã ra QĐ xử phạt VPHC + buộc dọn dẹp
    ↓ Không xác định được
UBND xã tổ chức dọn dẹp (huy động cộng đồng hoặc dùng ngân sách)
    ↓
Đặt biển cấm, rào chắn ngăn đổ rác tái diễn
    ↓
Thôn trưởng theo dõi, phản ánh ngay nếu tái phạm
```

---

## 3. QUẢN LÝ NƯỚC THẢI VÀ VỆ SINH MÔI TRƯỜNG

### 3.1 Nước thải sinh hoạt khu dân cư

Trách nhiệm UBND xã:
- Vận động hộ dân xây dựng **hầm biogas** hoặc **hố xử lý nước thải** hợp vệ sinh
- Khuyến khích, hỗ trợ hộ dân xây dựng nhà tiêu hợp vệ sinh
- Giám sát các tuyến mương, cống thoát nước thải không chảy ra nguồn nước sinh hoạt

Tiêu chí hộ gia đình hợp vệ sinh:
- Có **nhà tiêu hợp vệ sinh**: tự hoại, thấm dội, sinh thái hoặc hầm ủ
- Nước thải chăn nuôi được xử lý qua **hầm biogas** hoặc ao lắng
- Không xả trực tiếp nước thải ra đường công cộng, mương tưới

### 3.2 Nước thải chăn nuôi — trọng điểm tại Nghĩa Lâm

Nghĩa Lâm có nhiều hộ và trang trại chăn nuôi trâu bò, lợn, gà. Yêu cầu:

| Quy mô | Yêu cầu xử lý nước thải |
|---|---|
| **Hộ gia đình nhỏ** (< 10 con lợn / < 20 con trâu bò) | Hố ủ phân + rãnh thu gom; không xả ra mương công cộng |
| **Trang trại vừa** (10–50 con lợn / 20–100 con trâu bò) | Hầm biogas + ao lắng; có kế hoạch BVMT |
| **Trang trại lớn** (> 50 con lợn / > 100 con trâu bò) | Phải có **Giấy phép môi trường** (Sở NN&MT cấp) |

> ⚠️ Trang trại lớn không có Giấy phép môi trường mà đang hoạt động → UBND xã lập biên bản, báo cáo Sở NN&MT xử lý. Không tự xử phạt quá thẩm quyền.

### 3.3 Nhà máy nước sạch Núi Tiên — bảo vệ nguồn nước

Xã Nghĩa Lâm có nhà máy nước sạch Núi Tiên. UBND xã có trách nhiệm:
- Bảo vệ **vùng bảo hộ vệ sinh khu vực lấy nước** (không để hoạt động gây ô nhiễm trong hành lang bảo vệ)
- Phối hợp đơn vị vận hành nhà máy khi có sự cố nguồn nước
- Xử lý nghiêm hành vi xả thải, đổ chất độc hại vào nguồn nước thượng lưu
- Báo cáo ngay Sở NN&MT khi phát hiện dấu hiệu ô nhiễm nguồn nước cấp

---

## 4. KIỂM SOÁT Ô NHIỄM TỪ CƠ SỞ SẢN XUẤT

### 4.1 Phân loại cơ sở sản xuất theo mức độ tác động

| Loại | Đặc điểm | Văn bản MT cần có | Xã làm gì |
|---|---|---|---|
| **Hộ gia đình sản xuất nhỏ** | Làm miến, đậu phụ, nước mắm... | Cam kết BVMT (xã xác nhận) | Xác nhận cam kết, kiểm tra định kỳ |
| **Cơ sở nhỏ** (dưới ngưỡng ĐTM) | Xưởng mộc, xay xát, sửa chữa... | Đăng ký môi trường (xã tiếp nhận) | Tiếp nhận đăng ký, theo dõi |
| **Dự án/cơ sở trung bình** | Trang trại lớn, cơ sở chế biến... | ĐTM hoặc Giấy phép MT (tỉnh) | Phối hợp kiểm tra, báo cáo |
| **Nhà máy Núi Tiên (nước sạch)** | Dự án đã có ĐTM | Giấy phép MT (tỉnh cấp) | Phối hợp bảo vệ nguồn nước |

### 4.2 Xác nhận cam kết BVMT — thẩm quyền xã

Đối tượng: hộ gia đình, cơ sở sản xuất nhỏ dưới ngưỡng phải lập ĐTM.

**Hồ sơ xin xác nhận:**
- Đơn cam kết BVMT (theo mẫu)
- Bản mô tả dự án/hoạt động sản xuất
- Biện pháp giảm thiểu ô nhiễm dự kiến
- Bản đồ vị trí

**Quy trình xử lý tại xã:**
```
Tiếp nhận hồ sơ (PVHCC)
    ↓
CC Địa chính-XD kiểm tra hồ sơ + xác minh thực địa [5 ngày]
    ↓
Đánh giá: hoạt động có gây ô nhiễm đáng kể không?
    ↓ Không đáng kể
CT UBND xã ký xác nhận cam kết BVMT
    ↓ Có nguy cơ đáng kể
Hướng dẫn chủ cơ sở trình Sở NN&MT (không xác nhận)
```

### 4.3 Quy trình xử lý khiếu nại ô nhiễm từ cơ sở sản xuất

```
Người dân phản ánh / khiếu nại ô nhiễm
    ↓
UBND xã tiếp nhận, lập phiếu theo dõi [trong ngày]
    ↓
CC Địa chính-XD kiểm tra thực địa [trong 3 ngày làm việc]
    ↓
Xác định nguồn gây ô nhiễm + mức độ
    ↓ Thuộc thẩm quyền xã
CT UBND xã ra văn bản yêu cầu cơ sở khắc phục
+ Lập biên bản + Ra QĐ xử phạt (nếu đủ căn cứ)
    ↓ Vượt thẩm quyền xã
Báo cáo Sở NN&MT + đề nghị phối hợp kiểm tra
    ↓
Thông báo kết quả cho người phản ánh [trong 15 ngày]
```

---

## 5. MÔI TRƯỜNG TRONG SẢN XUẤT NÔNG LÂM NGHIỆP

### 5.1 Quản lý thuốc bảo vệ thực vật (BVTV)

UBND xã vận động và giám sát:
- **Không phun thuốc BVTV** gần nguồn nước sinh hoạt (< 50m), kênh mương (< 20m)
- Thu gom vỏ bao bì thuốc BVTV tại **bể chứa tập trung** (mỗi cánh đồng 1 bể)
- Không đốt vỏ bao bì thuốc BVTV tại ruộng
- Phòng Kinh tế phụ trách tổ chức tập huấn sử dụng thuốc an toàn

### 5.2 Quản lý chất thải trong chăn nuôi — hỗ trợ hầm biogas

Chính sách hỗ trợ hầm biogas (nếu có từ chương trình MTQG hoặc ngân sách tỉnh):
- UBND xã lập danh sách hộ đề nghị hỗ trợ
- Ưu tiên hộ có quy mô chăn nuôi từ 5 con lợn trở lên
- Phòng Kinh tế phối hợp đơn vị kỹ thuật hướng dẫn xây dựng

### 5.3 Bảo vệ rừng và môi trường rừng

Nghĩa Lâm có diện tích rừng lớn. UBND xã:
- Phối hợp **Kiểm lâm tỉnh** tuần tra, bảo vệ rừng
- Xử lý ngay khi phát hiện chặt phá rừng, đốt rừng, khai thác lâm sản trái phép
- Báo cáo Sở NN&MT khi có cháy rừng, phá rừng quy mô lớn
- Quản lý đất lâm nghiệp theo phân cấp, không để lấn chiếm

---

## 6. TIÊU CHÍ NTM VỀ MÔI TRƯỜNG (TT 14/2026/TT-BNNMT)

### 6.1 Tiêu chí 8 — Môi trường và an toàn thực phẩm

| Tiêu chí | Nội dung | Tình trạng Nghĩa Lâm |
|---|---|---|
| **8.1** | Tỷ lệ hộ được sử dụng nước sạch/nước hợp vệ sinh đạt chuẩn | Cần cập nhật số liệu từ Phòng Kinh tế |
| **8.2** | Tỷ lệ cơ sở sản xuất, kinh doanh, dịch vụ, làng nghề tuân thủ quy định BVMT | Phòng Kinh tế kiểm tra, lập danh sách |
| **8.3** | Tỷ lệ hộ có nhà tiêu hợp vệ sinh | Điều tra, thống kê từng thôn |
| **8.4** | Có phương án và thực hiện phương án thoát nước, thu gom, xử lý nước thải sinh hoạt | Xây dựng phương án, thực hiện từng bước |
| **8.5** | Tỷ lệ chất thải rắn sinh hoạt được thu gom, vận chuyển đúng quy định | Hợp đồng thu gom, thống kê tỷ lệ |

### 6.2 Tiêu chí 17 — Môi trường (nếu có trong bộ tiêu chí NTM áp dụng)

Một số địa phương có tiêu chí 17 về an toàn thực phẩm và môi trường — đối chiếu bộ tiêu chí cụ thể UBND tỉnh Nghệ An công bố cho xã nhóm 3.

### 6.3 Hồ sơ minh chứng tiêu chí 8 cần chuẩn bị

- Số liệu tỷ lệ hộ dùng nước sạch (có xác nhận của đơn vị cấp nước)
- Danh sách cơ sở sản xuất, kinh doanh + kết quả kiểm tra BVMT
- Danh sách hộ có nhà tiêu hợp vệ sinh (có ký xác nhận của thôn)
- Phương án thu gom rác + hợp đồng thu gom (nếu có)
- Biên bản các buổi tuyên truyền BVMT trong năm
- Ảnh chụp điểm tập kết rác, hầm biogas, hệ thống thoát nước

---

## 7. XỬ LÝ SỰ CỐ MÔI TRƯỜNG

### 7.1 Phân loại sự cố và xử lý ban đầu

| Sự cố | Xử lý ban đầu | Báo cáo |
|---|---|---|
| **Đốt rác gây khói, cháy lan** | Huy động dân dập tắt; lập biên bản | Báo cáo CT UBND xã ngay |
| **Chất thải chăn nuôi tràn ra mương** | Yêu cầu hộ dân xử lý ngay; cô lập nguồn | Báo cáo Sở NN&MT nếu lan rộng |
| **Ô nhiễm nguồn nước sinh hoạt** | Cảnh báo người dân không dùng; lấy mẫu | Báo cáo Sở NN&MT + Sở Y tế ngay |
| **Hóa chất, dầu tràn vào nguồn nước** | Cô lập khu vực; cảnh báo nguy hiểm | Báo cáo ngay Sở NN&MT + PCCC |
| **Cháy rừng** | Huy động dân chữa cháy; báo kiểm lâm | Báo cáo ngay Sở NN&MT + UBND tỉnh |

### 7.2 Mẫu câu thông báo khẩn khi sự cố môi trường

```
Thông báo khẩn — UBND xã Nghĩa Lâm

Lúc [giờ] ngày [ngày], tại [địa điểm] xảy ra sự cố [mô tả ngắn].
UBND xã đang phối hợp xử lý và đã báo cáo Sở NN&MT tỉnh Nghệ An.

Yêu cầu người dân: [hành động cụ thể — không dùng nước giếng / tránh xa khu vực...].
UBND xã sẽ thông tin tiếp khi có kết quả.

Hotline UBND xã: [số điện thoại]
```

---

## 8. BÁO CÁO MÔI TRƯỜNG ĐỊNH KỲ

### 8.1 Báo cáo UBND xã phải lập

| Báo cáo | Kỳ | Gửi đến | Nội dung chính |
|---|---|---|---|
| Báo cáo tình hình BVMT | Hàng quý | Sở NN&MT | Số vụ vi phạm, kết quả xử lý, sự cố |
| Báo cáo tiêu chí môi trường NTM | Theo yêu cầu | Sở NN&MT | Tỷ lệ hộ nước sạch, nhà tiêu HVS, rác |
| Báo cáo thu gom rác | 6 tháng/năm | Sở NN&MT | Khối lượng, điểm tập kết, tỷ lệ thu gom |
| Báo cáo KT-XH (phần môi trường) | Tháng/quý/năm | UBND tỉnh | Tổng hợp tình hình MT trên địa bàn |

### 8.2 Số liệu cần thống kê thường xuyên

Phòng Kinh tế tham mưu duy trì cập nhật:
- Số hộ được cấp nước sạch / tổng số hộ
- Số hộ có nhà tiêu hợp vệ sinh / tổng số hộ
- Số cơ sở sản xuất, kinh doanh trên địa bàn
- Số cơ sở đã đăng ký môi trường / có cam kết BVMT
- Số điểm tập kết rác, tần suất thu gom
- Số vụ vi phạm MT phát hiện, xử lý trong năm

---

## 9. TUYÊN TRUYỀN VÀ VẬN ĐỘNG CỘNG ĐỒNG

### 9.1 Các hình thức tuyên truyền BVMT

- **Họp thôn**: lồng ghép nội dung BVMT vào các cuộc họp thôn định kỳ
- **Loa truyền thanh xã**: phát thanh hàng tuần về vệ sinh môi trường
- **Ngày môi trường thế giới (5/6)**: tổ chức tổng vệ sinh, dọn rác toàn xã
- **Phong trào "Ngày Chủ nhật xanh"**: vận động dọn vệ sinh thôn xóm hàng tuần
- **Tiêu chí thôn văn hóa**: gắn BVMT với tiêu chí thôn văn hóa, gia đình văn hóa

### 9.2 Vai trò các tổ chức đoàn thể

| Tổ chức | Vai trò BVMT |
|---|---|
| **Hội Phụ nữ** | Vận động hộ gia đình phân loại rác, có nhà tiêu HVS |
| **Đoàn Thanh niên** | Tổ chức ra quân dọn vệ sinh, trồng cây xanh |
| **Hội Nông dân** | Hướng dẫn sử dụng thuốc BVTV an toàn, hầm biogas |
| **Mặt trận Tổ quốc** | Giám sát cộng đồng, phản ánh vi phạm MT |
| **Thôn trưởng** | Kiểm tra vệ sinh thôn xóm, phản ánh vi phạm |

---

## 10. LƯU Ý ĐẶC THÙ NGHĨA LÂM

1. **Xã miền núi, có rừng lớn:** Bảo vệ rừng = bảo vệ nguồn nước + ngăn sạt lở. Ưu tiên phối hợp Kiểm lâm tỉnh trong tuần tra rừng.

2. **Nhà máy nước Núi Tiên:** Nguồn nước cấp cho nhiều hộ dân — bất kỳ ô nhiễm nào ở thượng nguồn đều tác động trực tiếp. Xây dựng quy chế phối hợp bảo vệ vùng lấy nước với đơn vị vận hành.

3. **Chăn nuôi trâu bò quy mô lớn:** Đây là thế mạnh kinh tế nhưng cũng là nguồn ô nhiễm chính. UBND xã cần có kế hoạch vận động hộ chăn nuôi xây hầm biogas, không để nước thải chăn nuôi chảy tự do ra mương.

4. **Xã ghép từ 4 xã cũ:** Hệ thống điểm tập kết rác, cơ sở hạ tầng VSMT chưa đồng bộ. Ưu tiên rà soát và lập kế hoạch thống nhất hệ thống thu gom rác toàn xã.

5. **Sở NN&MT Nghệ An:** Từ 01/7/2025, mọi vấn đề môi trường liên hệ **Sở NN&MT** (không còn Sở TNMT riêng). Cán bộ xã cần cập nhật số điện thoại đường dây nóng môi trường của Sở.

---

## 11. CÂU LỆNH MẪU

- "Hộ dân đổ rác ra suối, xử lý như thế nào?"
- "Trang trại lợn gây mùi hôi, dân khiếu nại — hướng xử lý?"
- "Xã phải làm gì để đạt tiêu chí 8 NTM về môi trường?"
- "Soạn biên bản vi phạm môi trường — đốt rác không đúng nơi quy định"
- "Cơ sở xay xát lúa cần làm cam kết BVMT như thế nào?"
- "Lập kế hoạch tổng vệ sinh Ngày môi trường thế giới 5/6"
- "Báo cáo tình hình môi trường quý 2 cần những nội dung gì?"

---

## 12. VĂN BẢN PHÁP LÝ TRỌNG TÂM

| Văn bản | Nội dung |
|---|---|
| **Luật BVMT 2020 (số 72/2020/QH14)** | Khung pháp lý tổng thể BVMT |
| **NĐ 08/2022/NĐ-CP** | Hướng dẫn Luật BVMT — ĐTM, cam kết, giấy phép MT |
| **NĐ 45/2022/NĐ-CP** | Xử phạt VPHC lĩnh vực MT — mức phạt, thẩm quyền |
| **NĐ 131/2025/NĐ-CP** | Phân định thẩm quyền NN&MT 2 cấp |
| **NĐ 136/2025/NĐ-CP** | Phân quyền, phân cấp NN&MT — nhiệm vụ cụ thể của xã |
| **TT 14/2026/TT-BNNMT** | Tiêu chí NTM thuộc Bộ NN&MT (tiêu chí 8) |
| **TT 02/2022/TT-BTNMT** | Phân loại chất thải rắn sinh hoạt |

---

## 13. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`mtqg-ntm-xa`** — rà soát tiêu chí 8 NTM về môi trường, hồ sơ minh chứng
- **`an-ninh-trat-tu-xa`** — khi vi phạm môi trường kéo theo mâu thuẫn, khiếu kiện phức tạp
- **`tiep-cong-dan-khieu-nai-to-cao`** — khi người dân khiếu nại về ô nhiễm
- **`dang-ky-kinh-doanh-kinh-te-xa`** — khi cơ sở kinh doanh cần xác nhận cam kết BVMT
- **`bao-cao-kt-xh-xa`** — khi tổng hợp phần môi trường vào báo cáo KT-XH định kỳ
- **`quan-ly-du-an-xay-dung-xa`** — khi dự án xây dựng cần đánh giá tác động MT
