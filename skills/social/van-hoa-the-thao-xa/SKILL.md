---
name: van-hoa-the-thao-xa
description: "Hỗ trợ nghiệp vụ quản lý văn hóa, thể thao, du lịch tại UBND xã Nghĩa Lâm: phong trào văn hóa, gia đình văn hóa, xóm văn hóa, thiết chế văn hóa, lễ hội, thể dục thể thao, di tích, hương ước quy ước. Dùng khi hỏi về: kế hoạch công tác văn hóa, phong trào Toàn dân đoàn kết xây dựng đời sống văn hóa, bình xét gia đình văn hóa, xóm văn hóa, nhà văn hóa thôn, sân thể thao, câu lạc bộ văn nghệ, tổ chức lễ hội, quản lý lễ hội, tín ngưỡng dân gian, di tích lịch sử văn hóa, hương ước quy ước xóm, thể dục thể thao quần chúng, giải thể thao, tiêu chí văn hóa NTM, nếp sống văn minh việc cưới việc tang, du lịch cộng đồng, quảng cáo cổ động trực quan. Kích hoạt với: VHXH.VHTTDL, văn hóa, thể thao, du lịch, gia đình văn hóa, xóm văn hóa, thiết chế văn hóa, lễ hội, di tích, hương ước, quy ước, thể dục quần chúng, tiêu chí 16 NTM, tiêu chí văn hóa, Sở VH&TT Nghệ An, phong trào văn hóa."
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


# Văn Hóa, Thể Thao, Du Lịch — Xã Nghĩa Lâm

> **Phụ trách:** Phòng Văn hóa-Xã hội xã Nghĩa Lâm (PCT Nguyễn Huy Anh phụ trách)
> **Căn cứ:** Luật Di sản văn hóa 2001 (sửa đổi) | Luật Thể dục thể thao 2018 | Luật Du lịch 2017 | NĐ 110/2018/NĐ-CP (lễ hội) | NĐ 61/2023/NĐ-CP (gia đình) | Nghị định về PCBLGĐ

---

## 1. PHONG TRÀO TOÀN DÂN XÂY DỰNG ĐỜI SỐNG VĂN HÓA

### 1.1 Bình xét danh hiệu văn hóa hàng năm

**Lịch bình xét:** Tháng 11–12 hàng năm, kết hợp với tổng kết năm.

| Danh hiệu | Cấp công nhận | Tiêu chí chính |
|---|---|---|
| **Gia đình văn hóa** | CT UBND xã | Chấp hành pháp luật; đoàn kết hàng xóm; nuôi dạy con tốt; xây dựng cơ sở |
| **Xóm (thôn) văn hóa** | CT UBND xã | ≥ 70% hộ gia đình văn hóa; không có tệ nạn; ANTT tốt; phong trào VH-TT |
| **Cơ quan, đơn vị văn hóa** | CT UBND xã | Hoàn thành nhiệm vụ; nội bộ đoàn kết; không vi phạm |

### 1.2 Quy trình bình xét gia đình văn hóa [VHXH.VHTTDL.05]

```
Tháng 11: Thôn trưởng + Ban công tác Mặt trận thôn
    họp bình xét, biểu quyết danh sách gia đình văn hóa
    ↓
CC VH-XH tổng hợp danh sách từ 26 thôn
    → Kiểm tra tiêu chí, loại trừ hộ vi phạm pháp luật
    ↓
Trình CT UBND xã ký Quyết định công nhận
    ↓
Tổ chức trao giấy chứng nhận tại Lễ tổng kết
```

> ⚠️ Hộ có người vi phạm pháp luật bị xử lý hình sự, hành chính hoặc có tệ nạn → **không được công nhận** dù đã bình xét đạt.

---

## 2. THIẾT CHẾ VĂN HÓA CƠ SỞ

### 2.1 Hệ thống nhà văn hóa tại Nghĩa Lâm

Xã Nghĩa Lâm (26 thôn, ghép 4 xã cũ) cần duy trì:
- **Nhà văn hóa xã** (trung tâm) — tổ chức hội nghị, sự kiện lớn
- **Nhà văn hóa thôn** — sinh hoạt cộng đồng, họp thôn, văn nghệ thôn
- **Sân thể thao thôn/liên thôn** — bóng chuyền, cầu lông, bóng đá mini

### 2.2 Quản lý nhà văn hóa thôn

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.VHTTDL.06 | Theo dõi, quản lý thiết chế văn hóa cơ sở | Báo cáo/Bảng theo dõi | N3 — 75 |
| VHXH.VHTTDL.07 | Tham mưu đề xuất sửa chữa, nâng cấp | Báo cáo/Tờ trình đề xuất | N3 — 75 |
| VHXH.VHTTDL.08 | Theo dõi hoạt động nhà văn hóa, sân thể thao | Báo cáo/Bảng theo dõi | N3 — 75 |

Nhà văn hóa thôn cần đảm bảo:
- Có Ban quản lý nhà văn hóa thôn (thôn trưởng phụ trách)
- Hoạt động ít nhất **2 buổi/tháng** (họp thôn + sinh hoạt văn hóa)
- CSVC: bàn ghế, loa máy, bảng thông báo, nhà vệ sinh

---

## 3. LỄ HỘI VÀ HOẠT ĐỘNG VĂN HÓA CỘNG ĐỒNG

### 3.1 Các lễ hội/sự kiện văn hóa định kỳ tại Nghĩa Lâm

| Dịp | Hoạt động | Cấp tổ chức |
|---|---|---|
| Tết Nguyên Đán | Chúc Tết, văn nghệ xuân, thể thao mùa xuân | Xã + thôn |
| 8/3 | Hội thi văn nghệ, thể thao cho phụ nữ | Xã |
| 30/4 – 1/5 | Liên hoan văn nghệ, hội thao | Xã |
| Ngày thành lập xã (01/7) | Lễ kỷ niệm, văn nghệ | Xã |
| Tết Trung thu | Hoạt động cho thiếu nhi | Thôn |
| Lễ hội dân gian của người Thái, Thổ | Theo phong tục tập quán | Thôn/Xã phối hợp |

### 3.2 Tổ chức lễ hội đúng quy định [VHXH.VHTTDL.19]

Theo NĐ 110/2018/NĐ-CP:
- Lễ hội dân gian cấp xã: UBND xã phê duyệt kế hoạch
- Lễ hội quy mô lớn hơn: báo cáo Sở VH&TT trước ít nhất 30 ngày
- Không để xảy ra: mê tín dị đoan, cờ bạc, rượu bia mất trật tự, ép buộc dâng lễ

---

## 4. THỂ DỤC THỂ THAO QUẦN CHÚNG

### 4.1 Phong trào thể dục thể thao tại Nghĩa Lâm

Phòng VH-XH phối hợp Đoàn TN, Hội PN, CLB thể thao:
- Duy trì các **Câu lạc bộ thể thao thôn**: bóng chuyền, cầu lông, bóng đá
- Tổ chức **Giải thể thao cấp xã** ít nhất 1 lần/năm [VHXH.VHTTDL.13]
- Tham gia giải thể thao cấp tỉnh khi được mời

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.VHTTDL.12 | Tham mưu phát triển phong trào TDTT quần chúng | Kế hoạch/Báo cáo | N3 — 75 |
| VHXH.VHTTDL.13 | Tham mưu tổ chức giải thể thao cấp xã | Kế hoạch/Hồ sơ giải | N3 — 75 |
| VHXH.VHTTDL.14 | Phối hợp tham gia giải thể thao, hội diễn cấp trên | Báo cáo/Danh sách vận động viên | N3 — 75 |

---

## 5. DI TÍCH, DI SẢN VĂN HÓA

### 5.1 Bảo vệ di tích trên địa bàn

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.VHTTDL.27 | Theo dõi di tích, danh thắng, điểm có giá trị lịch sử | Báo cáo/Danh sách | N3 — 75 |
| VHXH.VHTTDL.28 | Tham mưu bảo vệ, tu bổ, phát huy giá trị di tích | Tờ trình/Kế hoạch | N3 — 75 |

Khi phát hiện di tích bị xâm phạm, hư hỏng:
```
Lập biên bản hiện trạng (kèm ảnh)
→ Báo ngay Sở VH&TT tỉnh Nghệ An
→ Ngăn chặn không để vi phạm tiếp diễn
→ Trình tự phục hồi theo hướng dẫn Sở
```

---

## 6. HƯƠNG ƯỚC, QUY ƯỚC XÓMC

### 6.1 Quy trình xây dựng và công nhận hương ước

```
Thôn soạn thảo dự thảo hương ước/quy ước
    → Lấy ý kiến người dân trong thôn
    → Biểu quyết thông qua (≥ 2/3 hộ đồng ý)
    ↓
Gửi UBND xã thẩm định [trong 5 ngày]
    → CC VH-XH kiểm tra nội dung có phù hợp pháp luật không
    → Không được có nội dung xâm phạm quyền phụ nữ, trẻ em, DTTS
    ↓
CT UBND xã ký Quyết định công nhận hương ước/quy ước
    ↓
Thôn niêm yết, phổ biến đến toàn thể hộ dân
```

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.GĐ.21 | Tham mưu hướng dẫn xây dựng hương ước, quy ước | Báo cáo/Hướng dẫn | N3 — 80 |
| VHXH.GĐ.22 | Tham mưu công nhận, sửa đổi hương ước, quy ước | QĐ công nhận/Văn bản | N3 — 80 |

---

## 7. NẾP SỐNG VĂN MINH TRONG VIỆC CƯỚI, VIỆC TANG

### 7.1 Tiêu chí nếp sống văn minh

**Việc cưới văn minh:**
- Tổ chức lễ cưới không quá 2 ngày
- Không yêu cầu thách cưới quá mức (đặc biệt với DTTS)
- Không uống rượu say, gây ồn ào ban đêm

**Việc tang văn minh:**
- Không để thi hài quá 48 giờ (trừ trường hợp đặc biệt)
- Không tổ chức ăn uống linh đình tốn kém
- Không mời đồng bóng, mê tín dị đoan

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.GĐ.17 | Theo dõi nếp sống văn minh trong việc cưới | Bảng theo dõi | N2 — 45 |
| VHXH.GĐ.18 | Theo dõi nếp sống văn minh trong việc tang | Bảng theo dõi | N2 — 45 |
| VHXH.GĐ.19 | Tham mưu văn bản tuyên truyền, chấn chỉnh | Công văn/Thông báo | N3 — 80 |

---

## 8. TIÊU CHÍ NTM VỀ VĂN HÓA (Tiêu chí 16)

| Chỉ tiêu | Yêu cầu xã nhóm 3 | Hồ sơ minh chứng |
|---|---|---|
| Có ít nhất 1 nhà văn hóa/khu thể thao xã đạt chuẩn | Đạt | QĐ công nhận của Sở VH&TT |
| Tỷ lệ thôn có nhà văn hóa/điểm sinh hoạt văn hóa | ≥ 75% | Danh sách thôn có NVH |
| Tỷ lệ gia đình đạt danh hiệu văn hóa | ≥ 75% hộ | QĐ công nhận + danh sách |
| Tỷ lệ thôn đạt danh hiệu văn hóa | ≥ 70% thôn | QĐ công nhận thôn VH |
| Xã đạt tiêu chuẩn văn minh đô thị hoặc nông thôn | Đạt | Sở VH&TT xác nhận |

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VHXH.VHTTDL.15 | Theo dõi tiêu chí văn hóa trong NTM | Bảng theo dõi | N3 — 75 |
| VHXH.VHTTDL.16 | Rà soát hồ sơ minh chứng tiêu chí VH-TT | Bộ hồ sơ minh chứng | N3 — 75 |

---

## 9. CÂU LỆNH MẪU

- "Soạn kế hoạch bình xét gia đình văn hóa, xóm văn hóa năm 2026"
- "Tổ chức giải bóng chuyền cấp xã nhân dịp 01/7 — soạn kế hoạch"
- "Hương ước thôn Đồng Tân cần sửa đổi — quy trình và thủ tục?"
- "Hồ sơ minh chứng tiêu chí 16 NTM về văn hóa cần chuẩn bị gì?"
- "Phát hiện di tích lịch sử bị xâm phạm — báo cáo và xử lý thế nào?"
- "Soạn thông báo về nếp sống văn minh trong việc cưới việc tang"
- "Lễ hội của người Thái tại thôn A — UBND xã có vai trò gì?"

---

## 10. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`phong-chong-te-nan-xa-hoi-xa`** — tệ nạn xã hội trong lễ hội, cơ sở dịch vụ văn hóa
- **`dan-toc-ton-giao-xa`** — văn hóa truyền thống, lễ hội của đồng bào DTTS
- **`mtqg-ntm-xa`** — tiêu chí 16 văn hóa trong xây dựng NTM
- **`an-ninh-trat-tu-xa`** — ANTT tại lễ hội, biểu diễn nghệ thuật
- **`quan-ly-giao-duc-xa`** — phong trào văn hóa trong trường học
