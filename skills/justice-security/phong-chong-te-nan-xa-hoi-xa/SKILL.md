---
name: phong-chong-te-nan-xa-hoi-xa
description: "Hỗ trợ nghiệp vụ phòng chống tệ nạn xã hội, an toàn vệ sinh lao động tại UBND xã Nghĩa Lâm: phòng chống ma túy, cai nghiện, tái hòa nhập cộng đồng, phòng chống mại dâm, mua bán người, an toàn lao động. Dùng khi hỏi về: tệ nạn xã hội, ma túy, người nghiện ma túy, quản lý người nghiện tại cộng đồng, hồ sơ cai nghiện tự nguyện, cai nghiện bắt buộc, người sau cai nghiện tái hòa nhập, phòng chống mại dâm, phòng chống mua bán người, hỗ trợ nạn nhân bị mua bán, an toàn vệ sinh lao động, tai nạn lao động, bệnh nghề nghiệp, xã lành mạnh không tệ nạn. Kích hoạt với: VHXH.TNXH, VHXH.ATVSLD, tệ nạn, ma túy, nghiện, cai nghiện, mại dâm, mua bán người, ATVSLĐ, tai nạn lao động, bệnh nghề nghiệp, Luật Phòng chống ma túy, Luật PCBLGĐ, Luật PCTNN, Sở NN&MT tệ nạn."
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


# Phòng Chống Tệ Nạn Xã Hội và ATVSLĐ — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Văn hóa-Xã hội xã Nghĩa Lâm
> **Phối hợp chính:** Công an xã | Sở NN&MT | Sở LĐTBXH (phần ATVSLĐ)
> **Căn cứ:** Luật Phòng chống ma túy 2021 | NĐ 116/2021/NĐ-CP | Luật Phòng chống mua bán người 2012 | Luật ATVSLĐ 2015

---

## 1. PHÒNG CHỐNG MA TÚY VÀ CỬA NGHIỆN

### 1.1 Quản lý người nghiện tại cộng đồng

**Danh sách quản lý** (CC VH-XH phối hợp Công an xã duy trì):
- Họ tên, năm sinh, địa chỉ, thời gian sử dụng
- Tình trạng: đang sử dụng / đang cai / đã cai thành công / tái nghiện
- Phương án quản lý, hỗ trợ từng trường hợp

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.03 | Theo dõi, tổng hợp người nghiện tại cộng đồng | Bảng theo dõi/Danh sách | N2 — 45 |
| VHXH.TNXH.04 | Phối hợp lập hồ sơ quản lý người nghiện | Hồ sơ quản lý | N3 — 80 |

### 1.2 Quy trình lập hồ sơ cai nghiện tự nguyện

```
Người nghiện (hoặc gia đình) đề nghị cai nghiện tự nguyện
    ↓
CC VH-XH tiếp nhận, hướng dẫn thủ tục
    ↓
Lập hồ sơ gồm:
  • Đơn đề nghị (người nghiện hoặc người giám hộ ký)
  • Bản khai nhân thân
  • Xác nhận của UBND xã về tình trạng nghiện
    ↓
CT UBND xã ký xác nhận hồ sơ
    ↓
Gửi Sở NN&MT hoặc cơ sở cai nghiện được chỉ định
```

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.05 | Tham mưu hỗ trợ, tư vấn người nghiện ma túy | Báo cáo/Văn bản | N3 — 80 |
| VHXH.TNXH.06 | Phối hợp lập hồ sơ cai nghiện tự nguyện, bắt buộc | Hồ sơ cai nghiện | N3 — 80 |

### 1.3 Cai nghiện bắt buộc tại cộng đồng

Khi người nghiện từ chối cai nghiện tự nguyện, thuộc đối tượng cai nghiện bắt buộc:
- CC VH-XH phối hợp Công an xã lập hồ sơ đề nghị
- CT UBND xã ký Quyết định áp dụng biện pháp cai nghiện bắt buộc tại cộng đồng
- Giao Tổ công tác cai nghiện cộng đồng giám sát (thành lập theo NĐ 116/2021)
- Thời hạn: 12 tháng (có thể gia hạn)

---

## 2. HỖ TRỢ NGƯỜI SAU CAI NGHIỆN TÁI HÒA NHẬP

### 2.1 Theo dõi người hoàn thành cai nghiện

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.07 | Theo dõi người đang cai, hoàn thành cai nghiện | Bảng theo dõi | N2 — 45 |
| VHXH.TNXH.08 | Tham mưu quản lý, hỗ trợ người sau cai nghiện | Báo cáo/Hồ sơ | N3 — 80 |
| VHXH.TNXH.09 | Theo dõi, phối hợp phòng chống tái nghiện | Bảng theo dõi | N2 — 45 |

### 2.2 Kết nối việc làm, sinh kế cho người tái hòa nhập

CC VH-XH phối hợp:
- **NHCSXH:** vay vốn tạo việc làm, học nghề
- **Trung tâm CUDVC:** hỗ trợ kỹ thuật sản xuất
- **Doanh nghiệp địa phương:** giới thiệu việc làm
- **Chương trình MTQG giảm nghèo:** hỗ trợ sinh kế nếu là hộ nghèo

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.18 | Kết nối đào tạo nghề, việc làm, sinh kế cho đối tượng | Báo cáo/Danh sách hỗ trợ | N3 — 80 |

---

## 3. PHÒNG CHỐNG MẠI DÂM

### 3.1 Nhiệm vụ UBND xã

UBND xã không có chức năng điều tra, triệt phá tệ nạn mại dâm (thuộc Công an). Vai trò:
- Theo dõi, tổng hợp tình hình mại dâm trên địa bàn
- Phối hợp Công an xã kiểm tra cơ sở kinh doanh dịch vụ nhạy cảm (massage, karaoke, dịch vụ lưu trú)
- Tuyên truyền phòng chống mại dâm

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.11 | Theo dõi, tổng hợp tình hình mại dâm | Bảng theo dõi | N2 — 45 |
| VHXH.TNXH.12 | Phối hợp kiểm tra cơ sở kinh doanh dịch vụ | Biên bản phối hợp | N3 — 80 |
| VHXH.TNXH.13 | Tham mưu tuyên truyền phòng chống mại dâm | Kế hoạch/Tài liệu | N3 — 80 |

---

## 4. PHÒNG CHỐNG MUA BÁN NGƯỜI

### 4.1 Đặc thù tại Nghĩa Lâm

Xã miền núi có đông đồng bào DTTS → nguy cơ mua bán người (đặc biệt phụ nữ và trẻ em) cao hơn bình quân. Các hình thức thường gặp:
- Lừa dối đi làm việc ở tỉnh khác / nước ngoài
- Hôn nhân trá hình với người nước ngoài
- Lao động cưỡng bức

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.TNXH.14 | Theo dõi, phối hợp phòng chống mua bán người | Bảng theo dõi | N2 — 45 |
| VHXH.TNXH.15 | Hỗ trợ nạn nhân bị mua bán trở về địa phương | Hồ sơ/Báo cáo hỗ trợ | N3 — 80 |
| VHXH.TNXH.16 | Tham mưu tuyên truyền phòng chống mua bán người | Kế hoạch/Tài liệu | N3 — 80 |

### 4.2 Hỗ trợ nạn nhân trở về

Khi có nạn nhân mua bán người trở về địa phương:
```
Tiếp nhận thông tin (Công an xã hoặc gia đình báo)
    ↓
CC VH-XH phối hợp Công an xã gặp gỡ, lắng nghe
    ↓
Hỗ trợ ban đầu: nơi ở tạm, thức ăn, chăm sóc y tế
    ↓
Liên hệ Sở NN&MT (phòng phòng chống tệ nạn) để được hỗ trợ chuyên sâu
    ↓
Kết nối với gia đình, hỗ trợ tâm lý, tái hòa nhập
    ↓
Hỗ trợ học nghề, tìm việc làm nếu cần
```

> ⚠️ **Bảo mật thông tin nạn nhân** — không tiết lộ danh tính, địa chỉ của nạn nhân với bất kỳ ai không có thẩm quyền.

---

## 5. AN TOÀN VỆ SINH LAO ĐỘNG (ATVSLĐ)

### 5.1 Nhiệm vụ UBND xã về ATVSLĐ

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.ATVSLD.01 | Theo dõi, tổng hợp công tác ATVSLĐ | Báo cáo/Bảng tổng hợp | N3 — 75 |
| VHXH.ATVSLD.02 | Tham mưu kế hoạch tuyên truyền ATVSLĐ | Kế hoạch/Tài liệu | N3 — 75 |
| VHXH.ATVSLD.04 | Phối hợp kiểm tra ATVSLĐ tại cơ sở | Biên bản/Báo cáo | N3 — 85 |

### 5.2 Xử lý tai nạn lao động

Khi xảy ra tai nạn lao động trên địa bàn:

```
Sơ cứu, gọi cấp cứu 115
    ↓
Bảo vệ hiện trường (nếu nghiêm trọng)
    ↓
CC VH-XH phối hợp Công an xã lập biên bản tai nạn
    ↓
Báo cáo ngay Sở LĐTBXH (qua Sở NN&MT tổng hợp)
→ Tai nạn chết người hoặc nhiều người: báo trong 24 giờ [VHXH.ATVSLD.05]
    ↓
Phối hợp điều tra nguyên nhân
    ↓
Theo dõi giải quyết chế độ cho người bị tai nạn
```

### 5.3 Tháng hành động về ATVSLĐ (tháng 5 hàng năm)

CT UBND xã chỉ đạo tổ chức:
- Phát thanh tuyên truyền về ATVSLĐ
- Kiểm tra 1–2 cơ sở sản xuất về điều kiện an toàn
- Phối hợp đoàn thể hướng dẫn sử dụng BHLĐ đúng cách
- Thông báo số liệu tai nạn lao động (nếu có) trên địa bàn

---

## 6. BÁO CÁO ĐỊNH KỲ

| Báo cáo | Kỳ | Gửi | Nội dung |
|---|---|---|---|
| Phòng chống tệ nạn XH | 6 tháng/năm | Sở NN&MT | Số người nghiện, cai nghiện, tái nghiện; mại dâm; MBN |
| ATVSLĐ | Năm | Sở NN&MT (phần LĐTBXH) | Tai nạn lao động, bệnh nghề nghiệp |
| Phần tệ nạn trong BC KTXH | Tháng/quý | UBND tỉnh | Tổng hợp |

---

## 7. CÂU LỆNH MẪU

- "Gia đình có người nghiện ma túy muốn cai nghiện tự nguyện — thủ tục gì?"
- "Người hoàn thành cai nghiện về địa phương — UBND xã hỗ trợ thế nào?"
- "Phát hiện cơ sở massage có dấu hiệu mại dâm — xử lý thế nào?"
- "Có người phụ nữ bị lừa sang Trung Quốc đã trở về — hỗ trợ gì?"
- "Soạn kế hoạch tuyên truyền phòng chống ma túy tháng 6/2026"
- "Tai nạn lao động tại cơ sở xay xát — báo cáo cơ quan nào?"
- "Kế hoạch Tháng hành động ATVSLĐ tháng 5/2027"

---

## 8. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`an-ninh-trat-tu-xa`** — phối hợp Công an xã trong xử lý tệ nạn
- **`van-hoa-the-thao-xa`** — tệ nạn trong lễ hội, cơ sở dịch vụ văn hóa
- **`lao-dong-viec-lam-xa`** — tái hòa nhập cộng đồng gắn với việc làm
- **`ho-ngheo-can-ngheo-xa`** — người nghiện ma túy, nạn nhân MBN thuộc hộ nghèo
- **`bao-tro-xa-hoi-xa`** — hỗ trợ xã hội cho người sau cai nghiện không nơi nương tựa
- **`dan-toc-ton-giao-xa`** — phòng chống mua bán người trong đồng bào DTTS
