---
name: dat-dai-xa
description: "Hỗ trợ toàn bộ nghiệp vụ đất đai và xây dựng tại UBND xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: cấp sổ đỏ, cấp giấy chứng nhận quyền sử dụng đất, giao đất cho cá nhân, cho thuê đất, chuyển mục đích sử dụng đất, thu hồi đất, bồi thường tái định cư, tranh chấp đất đai, cưỡng chế đất đai, quy hoạch sử dụng đất, kiểm kê đất đai, đăng ký biến động đất đai, hồ sơ địa chính, trích đo bản đồ, xử lý vi phạm đất đai trước 2024, cấp phép xây dựng, nhà ở nông thôn, miễn phép xây dựng, quản lý trật tự xây dựng, quy hoạch đô thị nông thôn. Cũng kích hoạt với: sổ đỏ, GCN, GCNQSDĐ, CMĐSDĐ, thu hồi đất, bồi thường, tái định cư, cưỡng chế, quy hoạch SDĐ, biến động đất, hồ sơ địa chính, dự án liên xã, tổ chức thuê đất, Luật Đất đai 2024, NĐ 151, NĐ 102, NĐ 88, NĐ 49/2026, QĐ 30/2026, QĐ 31/2026, QĐ 676, Sở NN&MT, NQ 29/2026, miễn trách nhiệm đất đai, tháo gỡ dự án tồn đọng, cấp phép XD, NĐ 140/2025, Luật XD 135/2025, Sở Xây dựng quy hoạch, NĐ 145/2025, Luật QH ĐT&NT."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 2.2.0
  updated: 2026-06-14
  merged-from: dat-dai-xay-dung-xa
---


## v0.8 Migration Guard

- Purpose: operate only within đất đai, địa chính, thu hồi, bồi thường và quy hoạch sử dụng đất workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


# Nghiệp Vụ Đất Đai — Xã Nghĩa Lâm

Khung pháp lý: Luật Đất đai 2024 | NĐ 151/2025 | NĐ 102/2024 | NĐ 88/2024 | NĐ 49/2026 | **QĐ 30/2026/QĐ-UBND Nghệ An** (thay khoản 1 Điều 1 QĐ 676, HLực 11/6/2026–01/3/2027) | QĐ 31/2026/QĐ-UBND Nghệ An (HLực 11/6/2026) | CV Sở NN&MT Nghệ An (thay CV 2402/2026)

> ⚠️ **Từ 11/6/2026:** QĐ 676/QĐ-UBND (khoản 1 Điều 1) HẾT HIỆU LỰC. Văn bản nền tảng mới về thẩm quyền đất đai cấp xã tại Nghệ An: **QĐ 30/2026/QĐ-UBND**. Hiệu lực đến 01/3/2027 — sau đó cần theo dõi văn bản thay thế.

---

## A. PHÂN CẤP THẨM QUYỀN ĐẤT ĐAI — THEO QĐ 30/2026/QĐ-UBND (hiệu lực 11/6/2026)

> **Căn cứ nền:** NĐ 151/2025 + NĐ 49/2026 + **QĐ 30/2026/QĐ-UBND Nghệ An** (01/6/2026)  
> **Thay thế:** Khoản 1 Điều 1 QĐ 676/QĐ-UBND từ 11/6/2026  
> **Hiệu lực có thời hạn:** đến **01/3/2027** — sau đó cần văn bản mới

---

### A0. Nguyên tắc vàng — giữ nguyên

- Ai ra quyết định giao đất/CMĐSDĐ → người đó ký GCN (điểm b khoản 2 Điều 14 NĐ 49/2026)
- CT UBND xã ra QĐ → CT UBND xã ký GCN cho cá nhân
- CT UBND tỉnh ra QĐ → Cơ quan quản lý đất đai cấp tỉnh ký GCN

---

### A1. CT UBND xã ĐƯỢC LÀM — Nhóm Thu hồi đất, Bồi thường, TĐC (Điều 3.1 QĐ 30/2026)

**a)** Thành lập **Hội đồng bồi thường, hỗ trợ, TĐC** (điểm c khoản 2 Điều 86 Luật ĐĐ)

**b)** Ban hành **Thông báo thu hồi đất** (điểm a khoản 2 Điều 87 Luật ĐĐ)

**c)** Thành lập **Ban cưỡng chế kiểm đếm bắt buộc** (khoản 1 Điều 36 NĐ 102/2024)

**d)** Ban hành **Quyết định kiểm đếm bắt buộc** (điểm đ khoản 2 Điều 87 Luật ĐĐ)

**đ)** Ban hành **Quyết định cưỡng chế thực hiện kiểm đếm bắt buộc** (khoản 3 Điều 88 Luật ĐĐ)

**e)** ⭐ Thành lập **Hội đồng thẩm định giá đất cụ thể** (khoản 3 Điều 161 Luật ĐĐ) ← MỚI

**g)** ⭐ **Quyết định giá đất cụ thể** (khoản 2 Điều 91 Luật ĐĐ) ← MỚI

**h)** ⭐ **Quyết định giá đất cụ thể** đối với trường hợp điểm b khoản 2 Điều 160 Luật ĐĐ ← MỚI

**i)** Tổ chức thực hiện quyết định giá đất cụ thể (khoản 3 Điều 38 NĐ 71/2024) ← MỚI

**k)** ⭐ **Quyết định giá bán nhà ở TĐC** (khoản 3 Điều 111 Luật ĐĐ) ← MỚI

**l)** Quyết định giá đất tính tiền SDĐ/tiền thuê đất khi bồi thường bằng đất khác loại (khoản 1 Điều 4 NĐ 88/2024) ← MỚI

**m)** **Phê duyệt phương án bồi thường, hỗ trợ, TĐC** (điểm c khoản 3 Điều 87 Luật ĐĐ) ← giữ nguyên

**n)** ⭐ **Quyết định thu hồi đất theo khoản 1 Điều 83** đối với: chấm dứt SDĐ theo pháp luật, tự nguyện trả lại đất, có nguy cơ đe dọa tính mạng, không còn khả năng sử dụng ← MỚI

**o)** ⭐ **Quyết định thu hồi đất** thuộc Điều 78, 79; khoản 2 Điều 83; các trường hợp điểm b khoản 3, khoản 5, điểm b khoản 6 Điều 87 và khoản 7 Điều 91 Luật ĐĐ ← MỚI, MỞ RỘNG ĐÁng KỂ

**p)** **Quyết định cưỡng chế thực hiện quyết định thu hồi đất** (khoản 3 Điều 89); thành lập Ban cưỡng chế thu hồi đất (điểm a khoản 4 Điều 89) ← MỚI

**q)** **Phê duyệt phương án cưỡng chế và kinh phí** (điểm b khoản 5 Điều 89) ← giữ nguyên

---

### A2. CT UBND xã ĐƯỢC LÀM — Nhóm Giao đất, Cho thuê đất, CMĐSDĐ (Điều 3.2 QĐ 30/2026)

**a)** ⭐ **Giao đất, cho thuê đất, CMĐSDĐ theo khoản 1 Điều 123 Luật ĐĐ** (trừ dự án hỗn hợp nhiều hình thức hoặc liên 2 xã trở lên), bao gồm:
- Giao đất **KHÔNG thu tiền** SDĐ (Điều 118 Luật ĐĐ) — kể cả với **tổ chức** ← MỚI
- Cho thuê đất thu tiền thuê **HÀNG NĂM** (khoản 3 Điều 120) — kể cả với **tổ chức kinh tế** ← MỚI, ĐẢO NGƯỢC phân tích cũ
- Giao/thuê/CMĐSDĐ được **miễn TOÀN BỘ** tiền SDĐ/tiền thuê cho **cả thời hạn**

> ⚠️ **Thay đổi lớn so với trước 11/6/2026:** CT UBND xã **có thể** cho tổ chức kinh tế thuê đất trả tiền hàng năm nếu dự án không hỗn hợp và không liên 2 xã. Phân tích loại trừ cũ theo Điều 9.1.d NĐ 151 đã được QĐ 30/2026 phân cấp cụ thể.

**b)** Giao đất, cho thuê đất, CMĐSDĐ theo **khoản 2 Điều 123** Luật ĐĐ (cá nhân, hộ gia đình) ← giữ nguyên

**c)** Quyết định hình thức SDĐ + **cấp GCN** (điểm a khoản 2 Điều 142 Luật ĐĐ) với:
- Đất giao không thu tiền (Điều 118), hoặc
- Thuê đất trả tiền **hàng năm**, hoặc
- Thuê đất trả tiền một lần nhưng **miễn toàn bộ**

**d)** Giao đất, cho thuê đất cảng hàng không, sân bay dân dụng (khoản 2 Điều 208) — ít liên quan Nghĩa Lâm

**đ)** ⭐ **Chuyển hình thức SDĐ** từ giao không thu tiền sang thuê hàng năm và ngược lại ← MỚI

---

### A3. CT UBND xã ĐƯỢC LÀM — Nhóm thẩm quyền khác (Điều 3.3 QĐ 30/2026)

**a)** Phê duyệt phương án góp QSD đất, điều chỉnh lại đất đai để chỉnh trang khu dân cư nông thôn, mở rộng GTNT (điểm b khoản 3 Điều 219 Luật ĐĐ) ← giữ nguyên

**b)** Chấp thuận/không chấp thuận **phương án SDĐ kết hợp** (điểm b khoản 4 Điều 99 NĐ 102/2024) ← MỚI

**c)** Chấp thuận phương án SDĐ nông nghiệp của **tổ chức kinh tế** (khoản 6 Điều 45 Luật ĐĐ); phê duyệt phương án SDĐ lúa của cá nhân (khoản 7 Điều 45) ← MỚI

**d)** Chấp thuận/không chấp thuận phương án SDĐ nông nghiệp (khoản 2 Điều 78 NĐ 102/2024) ← MỚI

**đ)** ⭐ **Phê duyệt phương án đấu giá QSD đất** (điểm a khoản 4 Điều 55 NĐ 102/2024) ← MỚI

**e)** Phê duyệt phương án bố trí lại diện tích đất ở thành khu dân cư (điểm d khoản 2 Điều 142 Luật ĐĐ) ← MỚI

**g)** Tổ chức lập phương án SDĐ đối với diện tích đất thu hồi (điểm đ khoản 1 Điều 181 Luật ĐĐ; khoản 3, 4, 5 Điều 69 NĐ 102/2024) ← MỚI

**h)** Tổ chức thực hiện khoản 2 Điều 181 Luật ĐĐ (quản lý, SDĐ thu hồi) ← MỚI

**i)** ⭐ **Phê duyệt phương án cưỡng chế thi hành quyết định giải quyết tranh chấp đất đai** (điểm b khoản 6 Điều 108 NĐ 102/2024) ← MỚI

**k)** ⭐ **Quyết định trưng dụng đất, gia hạn trưng dụng** (khoản 3 Điều 90 Luật ĐĐ); thành lập Hội đồng xác định mức bồi thường thiệt hại trưng dụng; quyết định mức bồi thường (điểm d khoản 7 Điều 90) ← MỚI

**l)** Xác định mức bồi thường thiệt hại do trưng dụng đất (điểm a khoản 3 Điều 29 NĐ 102/2024) ← MỚI

---

### A4. THUỘC CT UBND TỈNH (ủy quyền) — CT UBND xã KHÔNG CÓ QUYỀN (Điều 4 QĐ 30/2026)

- Giao đất, cho thuê đất, CMĐSDĐ **KHÔNG thuộc** danh sách phân cấp tại A2 (ví dụ: dự án liên xã, dự án hỗn hợp)
- **Thu hồi đất do vi phạm pháp luật** (khoản 1 Điều 83 — trường hợp vi phạm) — không phải các TH tại A1.n
- Quyết định hình thức SDĐ + cấp GCN đối với: giao đất **có thu tiền** hoặc thuê đất trả tiền **một lần** không được miễn
- Chấp thuận thỏa thuận nhận QSD đất để thực hiện dự án đầu tư (điểm c khoản 3 Điều 127 Luật ĐĐ)
- Dự án liên 2 xã trở lên (bất kỳ hình thức nào)
- Dự án hỗn hợp nhiều hình thức giao thuê
- Giao đất, thu hồi đất của công ty nông, lâm nghiệp

---

### A5. BẢNG TRA NHANH THẨM QUYỀN (từ 11/6/2026)

| Tình huống | Thẩm quyền | Ghi chú |
|---|---|---|
| Giao đất nông nghiệp cho cá nhân | CT UBND **xã** | A2.b |
| Cho cá nhân CMĐSDĐ (trong hạn mức) | CT UBND **xã** | A2.b |
| Cho HTX thuê đất trả tiền hàng năm (không liên xã) | CT UBND **xã** | A2.a |
| Cho **doanh nghiệp** thuê đất trả tiền **hàng năm** (không liên xã, không hỗn hợp) | CT UBND **xã** ⭐ MỚI | A2.a |
| Cho doanh nghiệp thuê đất trả tiền **một lần** (không miễn toàn bộ) | CT UBND **tỉnh** | Điều 4.3 |
| Giao đất không thu tiền cho tổ chức (Điều 118) | CT UBND **xã** ⭐ MỚI | A2.a |
| Thu hồi đất hộ gia đình vi phạm (Điều 78, 79) | CT UBND **xã** ⭐ MỚI | A1.o |
| Thu hồi đất **do vi phạm pháp luật** (Điều 83 khoản 1 — vi phạm) | CT UBND **tỉnh** | Điều 4.2 |
| Thu hồi đất tự nguyện trả lại / nguy cơ tính mạng | CT UBND **xã** ⭐ MỚI | A1.n |
| Quyết định **giá đất cụ thể** | CT UBND **xã** ⭐ MỚI | A1.g |
| Phê duyệt phương án **đấu giá** QSD đất | CT UBND **xã** ⭐ MỚI | A3.đ |
| Chuyển hình thức SDĐ (giao ↔ thuê hàng năm) | CT UBND **xã** ⭐ MỚI | A2.đ |
| **Trưng dụng đất** | CT UBND **xã** ⭐ MỚI | A3.k |
| Dự án liên 2 xã trở lên (bất kỳ) | CT UBND **tỉnh** | Điều 3.2.a |
| Thu hồi đất NN khi phần còn lại < DT tối thiểu, dân đồng ý (cây hàng năm/lâu năm/NTTS: <100m²; rừng SX: <500m²) | CT UBND **xã** ⭐ MỚI (QĐ 32/2026) | Điều 3.3 QĐ 32 |
| Dự án hỗn hợp nhiều hình thức giao thuê | CT UBND **tỉnh** | Điều 3.2.a |

---

### A6. ĐIỀU KHOẢN CHUYỂN TIẾP QĐ 30/2026

- Hồ sơ đang thực hiện **trước 11/6/2026**: cơ quan đang giải quyết tiếp tục thực hiện, không chuyển lại
- Người có thẩm quyền theo QĐ 30 cũng là người có thẩm quyền **điều chỉnh** các trường hợp đã quyết định trước đó
- **Sau 01/3/2027**: QĐ 30 hết hiệu lực → cần văn bản mới; nếu chưa có thì áp dụng NĐ 151/2025 và NĐ 49/2026 trực tiếp

---

### A7. CẢNH BÁO AN TOÀN PHÁP LÝ

```text
CẢNH BÁO: Từ 11/6/2026, khi xử lý hồ sơ đất đai tại Nghĩa Lâm:
(1) KHÔNG tham chiếu khoản 1 Điều 1 QĐ 676 — đã hết hiệu lực từ 11/6/2026
(2) Tra cứu theo QĐ 30/2026/QĐ-UBND ngày 01/6/2026 của UBND tỉnh Nghệ An
(3) QĐ 30 chỉ có hiệu lực đến 01/3/2027 — sau đó cần văn bản thay thế
(4) Dự án hỗn hợp hoặc liên 2 xã trở lên: luôn trình CT UBND tỉnh, không tự quyết
(5) Cho thuê đất trả tiền một lần không miễn toàn bộ: CT UBND tỉnh — UBND xã không ký
```

```text
Mẫu câu an toàn khi nhận hồ sơ giao đất/cho thuê đất chưa rõ thẩm quyền:
"UBND xã Nghĩa Lâm đã tiếp nhận hồ sơ. Căn cứ Quyết định số 30/2026/QĐ-UBND ngày 01/6/2026 của UBND tỉnh Nghệ An, UBND xã đang xác định thẩm quyền giải quyết. Trường hợp thuộc thẩm quyền cấp tỉnh, UBND xã sẽ hướng dẫn nộp hồ sơ tại cơ quan có thẩm quyền."
```

---

## B. CẤP GIẤY CHỨNG NHẬN (SỔ ĐỎ)

Trường hợp xã cấp GCN:
1. Hộ gia đình, cá nhân đủ điều kiện đăng ký lần đầu
2. Sau khi CT UBND xã ra QĐ giao đất/CMĐSDĐ cho cá nhân
3. Xác định lại diện tích đất ở

KHÔNG yêu cầu dân nộp thêm xác nhận về quy hoạch, tranh chấp, tính ổn định (Khoản 4 Điều 18 NĐ 151/2025).

Hồ sơ cơ bản: Đơn (Mẫu 04a/ĐK) + giấy tờ QSD đất theo Điều 137 Luật ĐĐ + CCCD + trích đo thửa (CC Địa chính ký xác nhận) + nghĩa vụ tài chính.

---

## C. THU HỒI ĐẤT — BỒI THƯỜNG

CT UBND xã có thẩm quyền (theo QĐ 30/2026 từ 11/6/2026):
- Thành lập Hội đồng bồi thường, hỗ trợ, TĐC; Ban hành Thông báo thu hồi đất
- **Quyết định thu hồi đất** theo Điều 78, 79; khoản 2 Điều 83; tự nguyện trả lại; nguy cơ tính mạng (xem chi tiết A1)
- Phê duyệt phương án bồi thường, hỗ trợ, TĐC
- Phê duyệt phương án cưỡng chế và kinh phí; thành lập Ban cưỡng chế thu hồi đất; ban hành quyết định cưỡng chế
- Thành lập Hội đồng thẩm định giá đất cụ thể; **quyết định giá đất cụ thể**

> ⚠️ CT UBND tỉnh (ủy quyền) giữ thẩm quyền thu hồi đất **do vi phạm pháp luật** (khoản 1 Điều 83 Luật ĐĐ — trường hợp vi phạm).

Quy trình: Thông báo → Họp dân (phối hợp MTTQ) → Kiểm đếm → Lập phương án → CT xã phê duyệt → Chi trả → Bàn giao mặt bằng → Cưỡng chế nếu cần.

> **Hỗ trợ bồi thường, TĐC chi tiết theo QĐ 31/2026:** xem Mục C-BIS bên dưới.

---

## C-BIS. HỖ TRỢ BỒI THƯỜNG, TĐC CHI TIẾT — THEO QĐ 31/2026/QĐ-UBND (HLực 11/6/2026)

### C-BIS.1. Hỗ trợ thuê nhà ở chờ TĐC (Điều 2)

Áp dụng: người có đất ở bị thu hồi, phải di chuyển, thuộc diện được bố trí TĐC nhưng **chưa được giao đất ở/nhà ở TĐC** tại thời điểm bàn giao mặt bằng.

- Mức hỗ trợ tại **xã Nghĩa Lâm** (xã còn lại): **4.000.000 đồng/tháng/hộ**
- Thời gian: từ ngày bàn giao mặt bằng đến ngày được bàn giao đất ở/nhà ở TĐC (không cố định)
- **Chỉ chi trả SAU KHI** đã bàn giao mặt bằng đúng hạn
- Nhiều hộ cùng thửa: hỗ trợ riêng từng hộ đã tách hộ khẩu hoặc đủ điều kiện tách hộ + có nhà ở riêng biệt
- Kinh phí: tính vào kinh phí bồi thường, hỗ trợ, TĐC của dự án

### C-BIS.1b. Điều kiện bồi thường bằng đất ở (QĐ 72/2025, sửa đổi bởi QĐ 32/2026 — HLực 11/6/2026)

Điều kiện để bồi thường bằng đất ở thay vì tiền (Điều 3 QĐ 72/2025, sửa Điều 2.1 QĐ 32/2026):
- Thửa đất bồi thường phù hợp quy hoạch SDĐ cấp huyện trước 01/7/2025 hoặc quy hoạch phân khu đã duyệt, thuộc khu chia lô đất ở có QH chi tiết 1/500; đã GPMB xong
- Địa phương có đủ quỹ đất ở cho tất cả đối tượng đủ điều kiện trên cùng địa bàn xã (ưu tiên vị trí thuận lợi cho người có công)
- Người có đất bị thu hồi đã có GCN hoặc đủ điều kiện cấp GCN hoặc đất nhận chuyển nhượng trước 01/8/2024

**Ngưỡng diện tích đất NN tối thiểu bị thu hồi** (trong 1 dự án hoặc 2+ dự án cùng thời hạn thông báo thu hồi tại 1 xã):
- Đất trồng cây hàng năm / lâu năm / NTTS / làm muối: **3.000 m²**
- Đất NN trong cùng thửa đất ở (thu hồi toàn bộ thửa, không tính phần vi phạm):
  - Tại Nghĩa Lâm (xã còn lại): **1.000 m²**
- Đất rừng sản xuất: **50.000 m²**

> ⚠️ Không đủ ngưỡng diện tích → bồi thường bằng **tiền**, không bồi thường bằng đất ở.

---

### C-BIS.2. TĐC ngoài địa bàn xã (Điều 3)

**TH1 — Dự án mới (cần xin tỉnh):** Nếu không có quỹ đất TĐC đủ điều kiện → phối hợp xã giáp ranh → **đề xuất báo cáo UBND tỉnh xin chủ trương** trước khi thực hiện.

**TH2 — Dự án cũ trước sáp nhập (không cần xin tỉnh lại):** Dự án đã triển khai trước 01/7/2025, đã có chủ trương hoặc bố trí quỹ đất TĐC, nay địa điểm thu hồi và TĐC thuộc 2 xã khác nhau do điều chỉnh địa giới → **hai UBND xã trực tiếp phối hợp**, không cần xin UBND tỉnh.

Phân công: CT UBND xã nơi **có đất thu hồi** phê duyệt phương án bồi thường; CT UBND xã nơi **bố trí TĐC** giao đất, xác định nghĩa vụ tài chính, cấp GCN.

### C-BIS.3. Bồi thường thu hồi một phần nhà ở/công trình (Điều 4)

- Bồi thường phần bị phá dỡ + chi phí sửa chữa hoàn thiện phần còn lại
- **Ràng buộc:** Tổng ≤ giá trị bồi thường toàn bộ công trình
- **CT UBND xã phê duyệt** chi phí sửa chữa từng trường hợp cụ thể
- Phòng Kinh tế phải xác nhận độc lập giá trị bồi thường toàn bộ trước khi trình ký

### C-BIS.4. 7 khoản hỗ trợ khác (Điều 5)

| Khoản | Đối tượng | Mức hỗ trợ |
|---|---|---|
| 1 | Đất vườn ao, đất NN trong thửa đất ở (hoặc đất vườn ao tách thửa trước 01/7/2014 không được công nhận đất ở) — phần trong hạn mức giao đất ở | 70% chênh lệch (giá đất ở − giá đất NN) |
| 1 | Phần vượt hạn mức nhưng ≤ 1 lần hạn mức | 50% chênh lệch |
| 2a | Nhà ở xây trước 01/7/2014, chưa có QH SDĐ hoặc phù hợp QH, không vi phạm hành lang | 80% giá trị XD mới tương đương |
| 2b | Nhà ở xây trước 01/7/2014, vi phạm QH nhưng không bị đình chỉ | 50% giá trị XD mới tương đương |
| 2c | Nhà ở xây sau 01/7/2014 trên đất không đủ điều kiện bồi thường | **Không bồi thường, không hỗ trợ** |
| 3 | Nhà, công trình trái phép trên đất NN trước 01/7/2014 | 50% đơn giá bồi thường vật kiến trúc |
| 4 | Công trình ngoài mốc giới nhưng bị ảnh hưởng trực tiếp, mất khả năng sử dụng | 100% đơn giá bồi thường vật kiến trúc |
| 5 | Hộ SX NN trên đất không đủ điều kiện bồi thường đất và chi phí đầu tư vào đất | 01 lần giá đất NN cùng loại |
| 6 | TĐC bằng đất ở (không thuộc TH khoản 4 Điều 3 NQ 254 và khoản 7 Điều 111 Luật ĐĐ) | 4 triệu/tháng × **06 tháng** (cố định) |
| 7 | Hạ tầng kỹ thuật (viễn thông, điện, nước…) bị ảnh hưởng | 50% giá trị di dời; **CT UBND xã quyết định** |

> **Hỗ trợ ngoài 7 khoản trên:** UBND xã đề xuất → báo cáo UBND tỉnh qua **Sở Tài chính** → xin thống nhất chủ trương TRƯỚC khi quyết định.

### C-BIS.5. Xác định diện tích đất ở trên GCN cũ cấp trước 01/7/2004 (Điều 6)

Áp dụng khi GCN cấp trước 01/7/2004 có ký hiệu chung chưa tách rõ đất ở: *thổ cư, thổ tập trung, làm nhà ở, đất ở + vườn, T, TV, TQ, TTT, XD, TCư, T Vườn*.

- **Diện tích thửa ≤ hạn mức giao đất ở:** Toàn bộ là **đất ở**
- **Diện tích thửa > hạn mức giao đất ở:**
  - Phần = hạn mức → **đất ở**
  - Phần vượt → xác định theo **hiện trạng thực tế**: đã xây nhà ở → đất ở; có công trình SXKD/TM-DV → đất SXKD/TM-DV (phải nộp nghĩa vụ tài chính)

Hạn mức giao đất ở tại Nghệ An: đối chiếu **QĐ 82/2025/QĐ-UBND Nghệ An**.

### C-BIS.6. Điều khoản chuyển tiếp (Điều 7)

- Hồ sơ đang thực hiện trước 11/6/2026: **áp dụng theo quy định hiện hành**, không bắt buộc làm lại
- Chính sách hỗ trợ đã được cấp có thẩm quyền quyết định: tiếp tục áp dụng

```text
CẢNH BÁO: Khi lập phương án bồi thường, hỗ trợ, TĐC từ 11/6/2026: bắt buộc kiểm tra đủ 7 khoản hỗ trợ theo Điều 5 QĐ 31/2026. Hỗ trợ ngoài 7 khoản: phải xin UBND tỉnh qua Sở Tài chính trước. CT UBND xã không tự quyết hỗ trợ ngoài danh mục.
```

---

## D. TRANH CHẤP ĐẤT ĐAI

Không có giấy tờ QSD đất, không đủ điều kiện khởi kiện → CT UBND xã giải quyết lần đầu.
Có giấy tờ chứng minh QSD đất → Tòa án nhân dân (các bên khởi kiện).
Không đồng ý QĐ giải quyết của xã → Khiếu nại lên UBND tỉnh hoặc khởi kiện Tòa.

---


## E. CẤP PHÉP XÂY DỰNG — DẪN CHIẾU

> 📌 **Toàn bộ nội dung cấp giấy phép xây dựng đã được hợp nhất về skill `cap-phep-xay-dung-xa`** (thẩm quyền cấp GPXD, trường hợp miễn phép, thành phần hồ sơ, quy trình thẩm định, gia hạn - điều chỉnh - thu hồi, xử lý vi phạm trật tự xây dựng, phối hợp Sở Xây dựng).
> Skill này **không lặp lại chi tiết GPXD** để tránh hai nơi cùng phủ và lệch nhau khi văn bản thay đổi.
>
> - Hỏi về cấp GPXD, miễn phép, vi phạm trật tự xây dựng → dùng `cap-phep-xay-dung-xa`.
> - Hỏi về quy hoạch chung, quy hoạch chi tiết, chỉ giới, hành lang bảo vệ → dùng `quy-hoach-xay-dung-xa`.
> - Chỉ giữ tại skill này: mối liên hệ đất đai — xây dựng (mục đích sử dụng đất phải phù hợp trước khi cấp GPXD; xem mục B và mục H).

## F. VĂN BẢN TỈNH NGHỆ AN — ĐẤT ĐAI (Cập nhật 6/2026)

- **QĐ 30/2026/QĐ-UBND (01/6/2026, HLực 11/6/2026–01/3/2027):** Phân cấp, ủy quyền thẩm quyền đất đai — **VĂN BẢN NỀN TẢNG MỚI** thay khoản 1 Điều 1 QĐ 676. CT UBND xã được bổ sung nhiều thẩm quyền quan trọng (giá đất cụ thể, đấu giá QSD đất, cho thuê đất tổ chức trả hàng năm, thu hồi đất Điều 78/79, trưng dụng đất…).
- **QĐ 31/2026/QĐ-UBND (01/6/2026, HLực 11/6/2026):** Quy định chi tiết bồi thường, hỗ trợ, TĐC và xác định đất ở GCN cũ trước 01/7/2004 (xem Mục C-BIS).
- **QĐ 676/QĐ-UBND (25/02/2026):** Khoản 1 Điều 1 **HẾT HIỆU LỰC** từ 11/6/2026. Các phần còn lại của QĐ 676 (nếu có) vẫn còn hiệu lực.
- **CV Sở NN&MT (thay CV 2402/2026):** CT UBND xã ký GCN sau CMĐSDĐ cho cá nhân — vẫn còn hiệu lực.
- **QĐ 12/2026/QĐ-UBND (09/3/2026):** Nghĩa Lâm vẫn giữ thẩm quyền chứng thực BĐS.

---

## G. LƯU Ý ĐẶC BIỆT NGHĨA LÂM (Cập nhật 6/2026)

1. Xã mới 01/7/2025 — dùng QH SDĐ huyện Nghĩa Đàn cũ, không lập lại ngay.
2. Hồ sơ dở dang tại huyện trước 01/7/2025 — không làm lại; UBND tỉnh chỉ đạo tiếp.
3. Dự án liên xã hoặc hỗn hợp nhiều hình thức giao thuê — CT UBND xã Nghĩa Lâm **KHÔNG ký**; lập Tờ trình gửi CT UBND tỉnh.
4. **Từ 11/6/2026:** CT UBND xã có thêm thẩm quyền: quyết định giá đất cụ thể, thành lập Hội đồng thẩm định giá đất, phê duyệt đấu giá QSD đất, cho thuê đất tổ chức trả hàng năm (không liên xã), thu hồi đất Điều 78/79, chuyển hình thức SDĐ, trưng dụng đất.
5. Vướng mắc đất đai → Gửi văn bản hỏi Sở NN&MT (Sở phải hướng dẫn ngay).
6. NĐ 151/2025 hiệu lực đến 01/3/2027; QĐ 30/2026 cũng hết hiệu lực 01/3/2027 — **theo dõi văn bản tiếp theo**.
7. Không còn Chi nhánh VPĐKĐĐ cấp huyện từ 01/7/2025 → VPĐKĐĐ tỉnh Nghệ An.

---

## H. QUY TRÌNH ĐĂNG KÝ BIẾN ĐỘNG ĐẤT ĐAI

Các trường hợp phải đăng ký biến động:
- Chuyển nhượng, tặng cho, thừa kế QSD đất
- Thế chấp, xóa thế chấp bằng QSD đất
- Chuyển mục đích sử dụng đất
- Chia tách, hợp thửa đất
- Thay đổi thông tin về người sử dụng đất (đổi tên, địa chỉ...)
- Xây dựng, thay đổi tài sản gắn liền với đất

Hồ sơ đăng ký biến động (cơ bản):
- Đơn đăng ký biến động (Mẫu 09/ĐK)
- GCN đã cấp (bản gốc)
- Hợp đồng/văn bản pháp lý làm phát sinh biến động (công chứng hoặc chứng thực)
- CCCD các bên liên quan
- Giấy tờ xác nhận hoàn thành nghĩa vụ tài chính (nếu có)

Quy trình tại xã Nghĩa Lâm:
- Tiếp nhận hồ sơ tại Trung tâm PVHCC
- CC Địa chính kiểm tra hồ sơ, xác minh thực địa (nếu cần)
- CT UBND xã ký xác nhận biến động (trường hợp thuộc thẩm quyền xã)
- Chuyển VPĐKĐĐ tỉnh Nghệ An cập nhật CSDL và chỉnh lý GCN

Thời hạn giải quyết: Tối đa 10 ngày làm việc (trường hợp phức tạp: 15 ngày).

---

## I. QUẢN LÝ ĐẤT NÔNG NGHIỆP CÔNG ÍCH

UBND xã Nghĩa Lâm quản lý quỹ đất nông nghiệp công ích (đất 5%) theo Khoản 4 Điều 179 Luật Đất đai 2024.

Quyền của UBND xã:
- Cho hộ gia đình, cá nhân trong xã thuê đất công ích thời hạn không quá 5 năm
- Sử dụng nguồn thu từ cho thuê đất công ích cho các công trình công cộng của xã
- Quản lý, bảo vệ quỹ đất công ích theo quy hoạch SDĐ

Nghiêm cấm:
- Cho thuê vượt thời hạn 5 năm
- Sử dụng đất công ích không đúng mục đích
- Tự ý chuyển đổi mục đích đất công ích không được phép

---

## J. XỬ LÝ VI PHẠM ĐẤT ĐAI TRÊN ĐỊA BÀN

> 📌 **Căn cứ bổ sung:** CV 2459/QLĐĐ-KSQLSDDĐ ngày 12/10/2025 của Cục Quản lý đất đai, Bộ NN&MT — hướng dẫn tiêu chí xác định hành vi vi phạm pháp luật đất đai theo Luật Đất đai 2024.

### J.1 Phân loại 2 nhóm hành vi vi phạm

| Nhóm | Chủ thể vi phạm | Căn cứ xử lý |
|---|---|---|
| **Vi phạm về QUẢN LÝ đất đai** | Cơ quan, người có thẩm quyền trong quản lý đất đai | Điều 240 Luật ĐĐ + Điều 109 NĐ 102/2025/NĐ-CP |
| **Vi phạm về SỬ DỤNG đất đai** | Người sử dụng đất (hộ dân, tổ chức) | NĐ 123/2024/NĐ-CP ngày 04/10/2024 |

### J.2 Các hành vi vi phạm sử dụng đất — theo NĐ 123/2024/NĐ-CP

| Điều | Hành vi vi phạm |
|---|---|
| Điều 8–12 | **Sử dụng đất không đúng mục đích** |
| Điều 13 | **Lấn đất hoặc chiếm đất** |
| Điều 14 | **Hủy hoại đất** |
| Điều 15 | Cản trở, gây khó khăn cho người khác sử dụng đất |
| Điều 16 | Không đăng ký đất đai |
| Điều 17 | Chuyển quyền, cho thuê, cho thuê lại, thế chấp bằng QSDĐ không đủ điều kiện |
| Điều 18 | Chuyển quyền đất không thuộc trường hợp được chuyển |
| Điều 19 | Tổ chức kinh tế nhận chuyển nhượng đất NN không có phương án SDĐ |
| Điều 20 | Nhận chuyển nhượng, nhận tặng cho QSDĐ vi phạm khoản 8 Điều 45, khoản 3 Điều 48 |
| Điều 21 | Bán tài sản gắn liền với đất, quyền thuê trong HĐ thuê đất không đủ điều kiện |
| Điều 22 | Chủ đầu tư cho thuê lại đất KCN/CCN trả tiền một lần |
| Điều 23 | Nhận QSDĐ để thực hiện dự án không có văn bản chấp thuận của UBND tỉnh |
| Điều 24 | Không sử dụng đất trong thời hạn quy định |
| Điều 25 | Không làm thủ tục chuyển sang thuê đất theo khoản 3 Điều 255 |
| Điều 27 | Vi phạm về giấy tờ, chứng từ trong sử dụng đất |

### J.3 Tiêu chí xác định từng hành vi phổ biến

#### ① Sử dụng đất KHÔNG ĐÚNG MỤC ĐÍCH

**Căn cứ xác định:** Mục đích sử dụng đất thể hiện trên:
- Giấy chứng nhận QSDĐ đã cấp, **HOẶC**
- Quyết định giao đất, cho thuê đất, **HOẶC**
- Các loại giấy tờ theo Điều 137 Luật Đất đai

**Và** mục đích sử dụng đất thực tế tại thời điểm xem xét khác với mục đích trên giấy tờ.

> ⚠️ **QUAN TRỌNG:** Nếu thửa đất **KHÔNG CÓ GCN**, không có quyết định giao đất, cho thuê đất và không có các giấy tờ theo Điều 137 Luật Đất đai → **KHÔNG XÁC ĐỊNH LÀ HÀNH VI SỬ DỤNG ĐẤT SAI MỤC ĐÍCH.**

**Ví dụ thực tế tại Nghĩa Lâm:**
- Thửa đất có GCN ghi là đất trồng lúa → chủ hộ tự ý xây nhà ở → **CÓ vi phạm** sử dụng đất sai mục đích
- Thửa đất không có GCN, không có quyết định giao đất → chủ hộ xây nhà ở → **KHÔNG xác định** là sử dụng đất sai mục đích

#### ② Lấn đất, chiếm đất

**Căn cứ xác định:** Khoản 9 và khoản 31 Điều 3 Luật Đất đai + Điều 13 NĐ 123/2024.

Trường hợp **chiếm đất chưa sử dụng do UBND xã quản lý** — phải căn cứ:
- Hồ sơ địa chính của xã **có ghi tên UBND xã là người quản lý**, **HOẶC**
- Có văn bản của cơ quan có thẩm quyền giao cho UBND xã quản lý thửa đất đó

> ⚠️ Nếu hồ sơ địa chính của xã **chưa thể hiện** tên UBND xã là người quản lý **VÀ** không có văn bản giao đất để quản lý → **CHƯA ĐỦ CĂN CỨ để xác định đây là hành vi chiếm đất.**

#### ③ Hủy hoại đất

Phải có **ĐỒNG THỜI 2 yếu tố** (thiếu 1 yếu tố → không phải hủy hoại đất):

| Yếu tố | Nội dung |
|---|---|
| **(1) Hành vi tác động vật lý** | Đào, đắp, san gạt, đưa vật liệu không phù hợp vào đất... làm thay đổi hiện trạng đất |
| **(2) Hậu quả xấu với đất** | Làm biến dạng địa hình; làm suy giảm chất lượng đất; gây ô nhiễm đất → **mất hoặc giảm khả năng sử dụng đất theo mục đích đã được xác định** |

**Ví dụ phân biệt:**

| Tình huống | Kết luận |
|---|---|
| San gạt bằng phẳng nhưng **vẫn trồng cây lâu năm được** (không làm biến dạng quá mức, không thay đổi khả năng sử dụng) | **KHÔNG PHẢI** hủy hoại đất |
| Đào ao nuôi trồng thủy sản trên đất trồng cây lâu năm → **không dùng vào mục đích trồng cây lâu năm được nữa** | **CÓ** hủy hoại đất |
| San ủi làm đường, làm nhà trên đất trồng cây lâu năm | **CÓ** hủy hoại đất |

### J.4 Nguyên tắc vàng khi xác định vi phạm

> **"Không đủ căn cứ cụ thể để xác định có hành vi vi phạm thì KHÔNG THỂ KẾT LUẬN là vi phạm pháp luật đất đai."**
> *(CV 2459/QLĐĐ-KSQLSDDĐ ngày 12/10/2025 — Cục Quản lý đất đai, Bộ NN&MT)*

**Thứ tự, thủ tục, thẩm quyền** xác định hành vi vi phạm được quy định trong:
- Luật Thanh tra
- Luật Xử lý vi phạm hành chính
- Luật Khiếu nại, Luật Tố cáo
- Luật Hình sự và các Luật khác có liên quan

### J.5 Quy trình xử lý vi phạm đất đai tại xã

```
CC Địa chính phát hiện vi phạm
    ↓
Bước 1: XÁC ĐỊNH loại vi phạm (theo J.3 ở trên)
    → Đủ căn cứ → tiếp tục
    → Chưa đủ căn cứ → báo cáo CT UBND xã xin ý kiến Sở NN&MT
    ↓
Bước 2: Lập BIÊN BẢN VI PHẠM HÀNH CHÍNH
    → Ghi rõ: hành vi cụ thể, điều khoản vi phạm (NĐ 123/2024), diện tích, vị trí
    ↓
Bước 3: Báo cáo CT UBND xã
    ↓
Bước 4: CT UBND xã ra QUYẾT ĐỊNH XỬ PHẠT (trong thẩm quyền ≤ 5 triệu đồng)
    → Vượt thẩm quyền → chuyển Sở NN&MT xử lý
    ↓
Bước 5: Theo dõi thực hiện QĐ xử phạt + buộc khôi phục hiện trạng
    ↓
Bước 6: Cưỡng chế nếu không tự nguyện chấp hành
```

### J.6 Liên kết: xác định vi phạm trong hồ sơ cấp GCN

Khi gặp hồ sơ cấp GCN đất không có giấy tờ (Điều 137):
- **Xác định KHÔNG vi phạm** → áp dụng **Điều 138** để cấp GCN
- **Xác định CÓ vi phạm** → áp dụng **Điều 139** để xử lý trước khi cấp GCN

> → Xem chi tiết tại skill `cap-giay-chung-nhan-qsd-dat` — Mục xác định vi phạm trong cấp GCN

---

## K. HỒ SƠ ĐỊA CHÍNH — QUẢN LÝ VÀ CẬP NHẬT

CC Địa chính-XD xã Nghĩa Lâm có trách nhiệm:
- Quản lý hồ sơ địa chính gốc của xã
- Cập nhật biến động vào sổ địa chính sau mỗi giao dịch
- Lưu trữ bản sao bản đồ địa chính
- Cung cấp thông tin địa chính cho người dân theo yêu cầu
- Phối hợp VPĐKĐĐ tỉnh trong cập nhật CSDL đất đai

Lưu ý Nghĩa Lâm: Hồ sơ địa chính của 4 xã cũ (trước 01/7/2025) đang được tích hợp. CC Địa chính cần theo dõi và phối hợp với VPĐKĐĐ tỉnh để cập nhật đồng bộ.

---

## L. PHÂN BIỆT CÁC THỦ TỤC ĐẤT ĐAI THƯỜNG GẶP

| Tình huống | Tên thủ tục | Thẩm quyền |
|---|---|---|
| Dân mua đất của nhau | Đăng ký biến động (chuyển nhượng) | UBND xã → VPĐKĐĐ tỉnh cập nhật GCN |
| Dân được thừa kế đất | Đăng ký biến động (thừa kế) | UBND xã → VPĐKĐĐ tỉnh cập nhật GCN |
| Dân muốn chuyển đất ruộng sang đất ở | Cho phép CMĐSDĐ | CT UBND xã (nếu trong hạn mức đất ở) |
| Dân xây nhà trên đất được chuyển mục đích | Cấp phép xây dựng | UBND xã cấp phép |
| Dân có GCN đất nhưng tranh chấp ranh giới | Hòa giải tranh chấp → Giải quyết tranh chấp | UBND xã hòa giải → CT UBND xã giải quyết (nếu không có giấy tờ) |
| Nhà nước cần mở đường qua đất dân | Thu hồi đất → bồi thường | CT UBND xã phê duyệt phương án |
| Dân muốn tách thửa | Chia tách thửa đất | CC Địa chính thực hiện + CT UBND xã ký xác nhận |
| Dân muốn hợp nhiều thửa thành 1 | Hợp thửa đất | CC Địa chính thực hiện + CT UBND xã ký xác nhận |

---

## M. DANH MỤC TTHC ĐẤT ĐAI CHÍNH THỨC TẠI CẤP XÃ

> Căn cứ: QĐ 2304/QĐ-BNNMT ngày 23/6/2025 (hiệu lực 01/7/2025) và QĐ 3380/QĐ-BNNMT ngày 25/8/2025 của Bộ Nông nghiệp và Môi trường — công bố danh mục TTHC lĩnh vực đất đai tại UBND cấp xã.

### M1. TTHC do UBND xã / Chủ tịch UBND xã thực hiện (từ QĐ 2304)

| STT | Mã TTHC | Tên thủ tục | Cơ quan phối hợp |
|---|---|---|---|
| 1 | 1.012817 | **Xác định lại diện tích đất ở** của HGĐ, cá nhân đã được cấp GCN trước 01/7/2004 | UBND xã + CT UBND xã + Chi nhánh VPĐKĐĐ + Cơ quan thuế |
| 2 | 1.012796 | **Đính chính GCN đã cấp lần đầu** có sai sót | UBND xã + CT UBND xã + Chi nhánh VPĐKĐĐ |
| 3 | 1.012818 | **Thu hồi GCN đã cấp không đúng** quy định (do người SDĐ phát hiện) và cấp lại GCN | UBND xã + CT UBND xã + Chi nhánh VPĐKĐĐ |
| 4 | 1.012753 | **Đăng ký đất đai, tài sản, cấp GCN lần đầu đối với tổ chức** đang SDĐ | UBND xã + CT UBND xã + VPĐKĐĐ + Cơ quan thuế |
| 5 | 1.012789 | **Cung cấp thông tin, dữ liệu đất đai** | UBND xã cung cấp thông tin địa chính |
| 6 | 1.012781 | **Đăng ký, cấp GCN đối với thửa đất có diện tích tăng thêm** do thay đổi ranh giới | UBND xã + VPĐKĐĐ + Cơ quan thuế |
| 7 | 1.012782 | **Đăng ký, cấp GCN** đối với HGĐ, cá nhân đã cấp GCN một phần diện tích đất ở trước 01/7/2004, phần còn lại chưa cấp | UBND xã + VPĐKĐĐ + Cơ quan thuế |
| 8 | 1.012786 | **Cấp lại GCN do bị mất** | UBND xã + VPĐKĐĐ |
| 9 | 1.012785 | **Đăng ký, cấp GCN** đối với trường hợp đã chuyển QSD đất trước 01/8/2024 mà bên chuyển quyền đã được cấp GCN nhưng chưa thực hiện thủ tục chuyển quyền | UBND xã + VPĐKĐĐ + Cơ quan thuế |

### M2. TTHC MỚI tại cấp xã (bổ sung từ QĐ 3380 ngày 25/8/2025)

| STT | Mã TTHC | Tên thủ tục | Ghi chú |
|---|---|---|---|
| 1 | 1.013949 | **Giao đất, cho thuê đất, CMĐSDĐ** (không đấu giá, không đấu thầu; thông qua đấu thầu; giao đất và giao rừng; cho thuê đất và cho thuê rừng; gia hạn SDĐ khi hết thời hạn) | CT UBND xã + CC quản lý đất đai cấp xã + VPĐKĐĐ |
| 2 | 1.013950 | **Chuyển hình thức giao đất, cho thuê đất** | CT UBND xã + CC quản lý đất đai cấp xã + VPĐKĐĐ |
| 3 | 1.013952 | **Điều chỉnh QĐ giao đất, cho thuê đất, CMĐSDĐ do thay đổi căn cứ**; điều chỉnh thời hạn SDĐ của dự án đầu tư | CT UBND xã + CC quản lý đất đai cấp xã |
| 4 | 1.013953 | **Điều chỉnh QĐ giao đất, cho thuê đất do sai sót về ranh giới, vị trí, diện tích, mục đích** | CT UBND xã + CC quản lý đất đai cấp xã |
| 5 | 1.013962 | **Giao đất ở có thu tiền SDĐ không qua đấu giá cho cá nhân** (CBCC, viên chức, sĩ quan, người thường trú tại xã chưa có đất ở) | CT UBND xã + CC quản lý đất đai + VPĐKĐĐ |
| 6 | 1.013978 | **Đăng ký đất đai, tài sản, cấp GCN lần đầu** đối với **cá nhân, cộng đồng dân cư, hộ gia đình, người gốc VN định cư ở nước ngoài** | UBND xã + CT UBND xã + Chi nhánh VPĐKĐĐ + Cơ quan thuế |
| 7 | 1.013965 | **Sử dụng đất kết hợp đa mục đích, gia hạn phương án SDĐ kết hợp đa mục đích** | UBND xã + CT UBND xã + VPĐKĐĐ |

> ⚠️ **Phát hiện quan trọng từ QĐ 3380:** TTHC 1.013949 — **Giao đất, cho thuê đất** tại cấp xã (từ 25/8/2025, bổ sung theo NĐ 226/2025/NĐ-CP ngày 15/8/2025) — bao gồm cả "cho thuê đất và cho thuê rừng". Đây là TTHC mới so với QĐ 2304, cần theo dõi thêm về điều kiện áp dụng cụ thể (đặc biệt là đối tượng được phép: cá nhân hay tổ chức kinh tế).

### M3. Phân biệt TTHC xã và TTHC tỉnh — Bảng tra nhanh

| Người dân đến xin | TTHC | Cấp thực hiện |
|---|---|---|
| Cấp GCN lần đầu (cá nhân, HGĐ) | 1.013978 | **Xã** |
| Xác định lại diện tích đất ở | 1.012817 | **Xã** |
| Đính chính GCN sai sót | 1.012796 | **Xã** |
| Cấp lại GCN do mất | 1.012786 | **Xã** (phối hợp VPĐKĐĐ) |
| Giao đất ở cho CBCC, người thường trú chưa có đất | 1.013962 | **Xã** |
| Cung cấp thông tin dữ liệu đất đai | 1.012789 | **Xã** |
| Đăng ký biến động (mua bán, thừa kế, tặng cho) | 1.013831 | **Tỉnh** (VPĐKĐĐ) |
| Cấp đổi GCN | 1.012783 | **Tỉnh** (VPĐKĐĐ) |
| Tách thửa, hợp thửa | 1.012784 | **Tỉnh** (VPĐKĐĐ) |
| Xóa ghi nợ tiền SDĐ, lệ phí trước bạ | 1.012795 | **Tỉnh** (VPĐKĐĐ) |
| Đăng ký biến động CMĐSDĐ không phải xin phép | 1.013992 | **Tỉnh** (VPĐKĐĐ) |

### M4. Văn bản căn cứ mới — NĐ 226/2025/NĐ-CP

QĐ 3380 viện dẫn thêm **Nghị định 226/2025/NĐ-CP ngày 15/8/2025** của Chính phủ sửa đổi, bổ sung một số điều của các nghị định quy định chi tiết thi hành Luật Đất đai — đây là văn bản mới nhất (sau NĐ 151/2025), cần cập nhật vào danh mục căn cứ pháp lý khi soạn văn bản đất đai từ 25/8/2025 trở đi.

---

## N. HỒ SƠ ĐỊA CHÍNH — TIÊU CHUẨN KỸ THUẬT (TT 10/2024/TT-BTNMT)

> Thông tư 10/2024/TT-BTNMT ngày 31/7/2024 của Bộ TN&MT — quy định về hồ sơ địa chính và GCN. Áp dụng trực tiếp cho CC Địa chính-XD-MT xã Nghĩa Lâm.

### N1. Thành phần hồ sơ địa chính

Hồ sơ địa chính gồm 4 thành phần chính:

| STT | Thành phần | Nội dung chính |
|---|---|---|
| 1 | **Bản đồ địa chính** | Tờ bản đồ địa chính + mảnh trích đo — thể hiện thông tin không gian của thửa đất, đường GT, thủy lợi, sông suối |
| 2 | **Sổ mục kê đất đai** | Thể hiện thông tin thuộc tính của thửa đất và đối tượng địa lý hình tuyến |
| 3 | **Sổ địa chính** | Thông tin về thửa đất + người SDĐ + chủ sở hữu tài sản + GCN đã cấp + biến động |
| 4 | **Bản sao GCN** | Bản sao các loại GCN đã cấp theo từng thời kỳ |

### N2. Thông tin bắt buộc trong hồ sơ địa chính (Điều 6, 8 TT 10/2024)

Mỗi thửa đất phải thể hiện đầy đủ:
- **Số hiệu thửa đất**: số tờ bản đồ + số thửa
- **Diện tích**: đơn vị m², làm tròn 1 chữ số thập phân
- **Loại đất**: tên gọi + mã ký hiệu (theo NĐ 102/2024)
- **Hình thức sử dụng đất**: riêng/chung/kết hợp
- **Thời hạn sử dụng đất**
- **Nguồn gốc sử dụng đất**
- **Địa chỉ thửa đất**: số nhà (nếu có) + tên xóm/làng + xã + huyện + tỉnh
- **Nghĩa vụ tài chính**: tiền SDĐ, tiền thuê đất, lệ phí trước bạ

### N3. Nguyên tắc thống nhất thông tin (Điều 7 TT 10/2024)

Quy tắc xử lý khi có mâu thuẫn thông tin:

**Trường hợp bình thường:** Thông tin phải thống nhất giữa bản đồ, sổ mục kê, sổ địa chính, GCN.

**Trường hợp có mâu thuẫn:**
- Kiểm tra đối chiếu tài liệu trong hồ sơ + hồ sơ thực hiện thủ tục đăng ký, cấp GCN
- Xác định thông tin làm cơ sở chỉnh lý thống nhất

**Khi có bản đồ địa chính mới thay thế:**
- Nếu đã cấp đổi GCN theo bản đồ mới → theo kết quả cấp đổi
- Nếu chưa cấp đổi GCN:
  + Thông tin về người SDĐ, quyền SDĐ → theo GCN đã cấp
  + Thông tin về ranh giới, diện tích → theo bản đồ địa chính mới

### N4. Trách nhiệm CC Địa chính xã (Điều 2 TT 10/2024)

CC Địa chính xã Nghĩa Lâm là đối tượng áp dụng trực tiếp của TT 10/2024, có trách nhiệm:

- Lập, chỉnh lý, cập nhật hồ sơ địa chính tại cấp xã
- Quản lý bản sao hồ sơ địa chính tại UBND xã
- Kiểm tra, đối chiếu thông tin khi phát hiện mâu thuẫn
- Cung cấp thông tin địa chính cho người dân theo yêu cầu (TTHC 1.012789)
- Phối hợp VPĐKĐĐ tỉnh trong cập nhật CSDL đất đai quốc gia

### N5. Xử lý trường hợp thửa đất có nhiều loại đất

Nếu thửa đất có nhiều loại đất (ví dụ: vừa đất ở vừa đất trồng cây lâu năm):
- Ghi từng loại đất kèm diện tích: *"Đất ở tại nông thôn 50m²; Đất trồng cây lâu năm 150m²"*
- Trường hợp loại đất hiện trạng khác với loại đất được Nhà nước giao/công nhận → ghi cả 2 vào sổ mục kê và bản đồ địa chính

### N6. Cơ sở dữ liệu đất đai quốc gia (TT 09/2024/TT-BTNMT)

CC Địa chính xã có trách nhiệm phối hợp cập nhật dữ liệu vào hệ thống:
- Dữ liệu địa chính (thửa đất, GCN, người SDĐ)
- Dữ liệu quy hoạch, kế hoạch SDĐ cấp xã
- Dữ liệu thống kê, kiểm kê đất đai

Hệ thống thông tin đất đai quốc gia kết nối từ cấp xã → tỉnh → Trung ương, đảm bảo nhất quán dữ liệu. VPĐKĐĐ tỉnh Nghệ An là đầu mối quản lý CSDL đất đai trên địa bàn tỉnh.

---


---

## R-REF. BẢNG ĐỊNH TUYẾN TÀI LIỆU THAM CHIẾU (thư mục `references/`)

Hợp nhất từ skill `dat-dai-xay-dung-xa` ngày 24/8/2026. Đọc thêm khi câu hỏi rơi vào các nhóm sau:

| Tệp trong `references/` | Nội dung | Khi nào đọc |
|---|---|---|
| `ho-so-dia-chinh-va-tham-quyen-day-du.md` | Mục O (tổng hợp văn bản đất đai), P (trách nhiệm UBND xã trong đăng ký đất đai — NĐ 101/2024), Q (cưỡng chế đất đai — NĐ 102/2024), R (định giá đất — NĐ 226/2025), S (danh mục đầy đủ: HĐND xã 4 nhiệm vụ, UBND xã 45, Chủ tịch UBND xã 44, CC Địa chính 13) | Khi cần tra trách nhiệm/thẩm quyền chi tiết, cưỡng chế kiểm đếm, bảo quản tài sản sau cưỡng chế, định giá đất cụ thể |
| `tham-quyen-cap-xa-chi-tiet.md` | Bảng thẩm quyền đất đai cấp xã chia theo nhóm việc (45 khoản UBND xã, 44 khoản Chủ tịch UBND xã) | Khi cần đối chiếu nhanh "việc này ai ký" |

> ⚠️ Hai tệp trên cập nhật đến 5/2026, **chưa rà lại theo QĐ 30/2026 và QĐ 31/2026**. Khi mâu thuẫn, mục A và C-BIS của tệp này là bản đúng.

---

## TÀI LIỆU THAM CHIẾU

Đọc thêm khi cần tra cứu chi tiết:

- **`references/tham-quyen-cap-xa-chi-tiet.md`** — Danh mục TTHC và thẩm quyền chi tiết: đọc khi cần tra TTHC cụ thể theo mã số
- **`references/ho-so-dia-chinh-va-tham-quyen-day-du.md`** — Hồ sơ địa chính (TT 10/2024), danh mục pháp lý, trách nhiệm UBND xã (NĐ 101), cưỡng chế (NĐ 102), định giá đất (NĐ 226), danh mục đầy đủ 45 nhiệm vụ UBND và 44 thẩm quyền CT UBND xã (Sổ tay Cục QLĐĐ): đọc khi cần tra cứu thẩm quyền cụ thể hoặc giải quyết vụ việc phức tạp
- **`references/quy-hoach-do-thi-nong-thon-xa.md`** — Trách nhiệm UBND xã trong lập, thẩm định, phê duyệt quy hoạch đô thị và nông thôn (quy hoạch chung xã, phân khu, chi tiết, tổng mặt bằng), rà soát điều chỉnh cục bộ, quy định chuyển tiếp từ huyện cũ sang xã: đọc khi liên quan quy hoạch xây dựng trên địa bàn xã

---

## T. NGHỊ QUYẾT 29/2026/QH16 — XỬ LÝ VI PHẠM ĐẤT ĐAI TRƯỚC 01/8/2024

> **Nghị quyết số 29/2026/QH16 ngày 24/4/2026** của Quốc hội — Cơ chế, chính sách đặc thù để xử lý vi phạm pháp luật về đất đai của tổ chức, cá nhân xảy ra **trước khi Luật Đất đai năm 2024 có hiệu lực** và tháo gỡ khó khăn, vướng mắc cho các dự án tồn đọng, kéo dài. **Hiệu lực từ 01/5/2026. Áp dụng đến 01/5/2029 (xử lý vi phạm) và 01/5/2031 (tháo gỡ dự án).**

### T1. Điều kiện được miễn/không truy cứu trách nhiệm hình sự (Điều 5)

Cán bộ, cá nhân vi phạm pháp luật đất đai **KHÔNG bị truy cứu hình sự** nếu đáp ứng **đủ 4 điều kiện**:
1. **Không tham nhũng** (được kết luận bằng văn bản của cơ quan có thẩm quyền)
2. **Vì mục đích phát triển KT-XH hoặc quốc phòng, an ninh**
3. **Dự án đã hoàn thành, mang lại hiệu quả KT-XH** cho địa phương, đất nước
4. **Không có khiếu nại, tố cáo** hoặc đã giải quyết dứt điểm

Nếu có gây thất thoát → phải khắc phục toàn bộ hậu quả thêm vào điều kiện trên.

### T2. Miễn kỷ luật cán bộ, công chức (Điều 10)

CT UBND xã và công chức xã **được miễn kỷ luật** nếu hành vi vi phạm đất đai:
- Vì mục đích phát triển KT-XH, không tham nhũng, dự án đã hoàn thành
- Không gây thất thoát **hoặc** đã khắc phục toàn bộ hậu quả

**Chưa xử lý kỷ luật tối đa 2 năm** nếu đang khắc phục hậu quả, chưa hoàn thành.

### T3. Tháo gỡ dự án tồn đọng liên quan đến cấp xã (Chương III)

| Tình huống | Hướng xử lý |
|---|---|
| Đã cấp GCN không đúng quy định (đất ở sai) | UBND tỉnh rà soát quy hoạch → điều chỉnh GCN sang đúng mục đích (Điều 11) |
| Giao đất không qua đấu giá/đấu thầu, đã thi công | Không phải đấu giá/đấu thầu lại; UBND tỉnh xem xét tháo gỡ (Điều 12) |
| Vi phạm mục đích sử dụng đất, phù hợp quy hoạch | UBND tỉnh điều chỉnh QĐ giao đất; nhà đầu tư nộp đủ nghĩa vụ tài chính (Điều 14) |

### T4. Lưu ý thực tế với xã Nghĩa Lâm

1. **Hồ sơ dở dang trước 01/7/2025** tại huyện Nghĩa Đàn cũ liên quan đất đai có vi phạm → UBND tỉnh xử lý theo NQ 29, xã phối hợp cung cấp thông tin.
2. **Cán bộ cũ 4 xã** có hành vi vi phạm đất đai trước 01/8/2024 → có thể đề xuất áp dụng NQ 29 nếu đủ điều kiện.
3. Nghị quyết **không xem lại bản án, quyết định kỷ luật đã có hiệu lực** — chỉ áp dụng cho vụ việc đang xử lý.



---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực theo dõi:** NĐ 151/2025, NĐ 226/2025, NĐ 49/2026, QĐ 30/2026, QĐ 31/2026, chiến dịch 90 ngày KH965, NQ 29/2026
> **Format:** `[Ngày] | [Số VB] | [Tên] | [Nội dung thay đổi] | [Cần làm gì ở xã]`

### Cập nhật mới nhất (mới nhất trên đầu):

**01/6/2026 | QĐ 30/2026/QĐ-UBND Nghệ An | Phân cấp ủy quyền thẩm quyền đất đai | HLực 11/6/2026–01/3/2027**
- ⚠️ THAY THẾ khoản 1 Điều 1 QĐ 676/QĐ-UBND từ 11/6/2026
- CT UBND xã được phân cấp thêm: quyết định giá đất cụ thể, thành lập HĐTĐ giá đất, phê duyệt đấu giá, cho thuê đất tổ chức trả hàng năm (không liên xã, không hỗn hợp), thu hồi đất Điều 78/79, chuyển hình thức SDĐ, trưng dụng đất
- CT UBND tỉnh (ủy quyền): giữ lại giao/thuê đất có thu tiền một lần không miễn, thu hồi đất vi phạm PL, dự án liên xã
- QĐ 30 có HIỆU LỰC CÓ THỜI HẠN đến 01/3/2027 — cần theo dõi văn bản tiếp theo

**11/6/2026 | QĐ 32/2026/QĐ-UBND Nghệ An | Sửa đổi QĐ 64, 72, 82/2025 về đất đai | HLực 11/6/2026**
- **Sửa QĐ 64/2025** (đất nhỏ hẹp xen kẹp): bỏ yêu cầu phải có kế hoạch SDĐ duyệt trước khi giao/cho thuê; thay bằng "sau khi kết quả rà soát được phê duyệt"
- **Sửa QĐ 72/2025** (bồi thường, TĐC): bổ sung điều kiện bồi thường bằng đất ở — phải đạt ngưỡng DT NN tối thiểu (đất trồng cây/NTTS: 3.000m²; đất NN trong thửa đất ở tại xã còn lại như Nghĩa Lâm: 1.000m²; rừng SX: 50.000m²); UBND xã chủ trì xác định nguồn gốc đất thu hồi
- **Sửa QĐ 82/2025** (tách thửa, hạn mức): bổ sung căn cứ NQ 254/2025/QH15 vào điều kiện tách thửa; bổ sung thẩm quyền **CT UBND xã thu hồi đất NN** khi phần còn lại < DT tối thiểu và dân đồng ý (cây hàng năm/lâu năm/NTTS: <100m²; rừng SX: <500m²); xã báo cáo tỉnh qua Sở NN&MT trước 20/12 hàng năm

**01/6/2026 | QĐ 31/2026/QĐ-UBND Nghệ An | Tháo gỡ Luật Đất đai — Bồi thường, TĐC, hỗ trợ | HLực 11/6/2026**
- Điều 2: Hỗ trợ thuê nhà chờ TĐC — 4 triệu/tháng/hộ tại Nghĩa Lâm, chi sau khi bàn giao mặt bằng
- Điều 3: TĐC ngoài địa bàn xã — phối hợp liên xã; dự án cũ trước sáp nhập không cần xin ý kiến tỉnh lại
- Điều 4: Bồi thường thu hồi một phần nhà ở — CT UBND xã phê duyệt chi phí sửa chữa, tổng không vượt bồi thường toàn bộ
- Điều 5: 7 khoản hỗ trợ khác (vườn ao, nhà trước 01/7/2014, nhà trái phép đất NN, công trình ngoài mốc giới, SX NN, thuê nhà TĐC 6 tháng, hạ tầng kỹ thuật 50%)
- Điều 6: Xác định diện tích đất ở trên GCN cũ trước 01/7/2004 có ký hiệu chung (thổ cư, TV, T, XD…)

**09/05/2026 | NQ 35/2025/NQ-HĐND Nghệ An ngày 12/12/2025 | Bảng giá đất Nghệ An | HLực 01/01/2026**
- Bảng giá đất tất cả 130 xã/phường Nghệ An (Phụ lục 01-130); đất nông nghiệp (Phụ lục 131)
- Đất SXKD phi NN = 20% giá đất ở liền kề; Đất TM-DV = 25%; Đất khai thác KS = 40%
- Bảng giá xã Nghĩa Lâm trong phụ lục khu vực Nghĩa Đàn → xin Sở NN&MT cung cấp bảng tra nhanh

**09/05/2026 | NĐ 49/2026/NĐ-CP ngày 31/01/2026 | Sửa đổi bảng giá đất | HLực 31/01/2026**
- Bổ sung căn cứ áp dụng bảng giá đất theo NQ 254/2025/QH15 — không phải mọi TH đều dùng bảng giá đất
- Từ 31/01/2026: kiểm tra lại trước khi tính tiền SDĐ, tiền bồi thường từng trường hợp cụ thể

**09/05/2026 | QĐ 82/2025/QĐ-UBND Nghệ An ngày 05/11/2025 | Điều kiện tách thửa, hợp thửa**
- Quy định giấy tờ về QSD đất; hạn mức giao đất ở, đất NN tại Nghệ An
- Điều kiện tách thửa, hợp thửa từng loại đất tại Nghệ An
- ⚠️ **Đã được sửa đổi bởi QĐ 32/2026 (HLực 11/6/2026):** bổ sung Điều 9 (tách thửa) thêm căn cứ khoản 3 Điều 11 NQ 254/2025/QH15; sửa Điều 10.2.h (thu hồi đất NN còn lại < DT tối thiểu khi dân đồng ý — xã quyết định); bãi bỏ điểm d khoản 2 Điều 10
- → BẮT BUỘC đọc trước khi giải quyết hồ sơ tách thửa, hợp thửa tại Nghĩa Lâm

**09/05/2026 | QĐ 676/QĐ-UBND Nghệ An ngày 25/02/2026 | Phân định thẩm quyền đất đai 2 cấp**
- ⚠️ Khoản 1 Điều 1 HẾT HIỆU LỰC từ 11/6/2026 (thay bằng QĐ 30/2026)
- Các phần còn lại của QĐ 676 (nếu có) vẫn còn hiệu lực

**09/05/2026 | NQ 254/2025/QH15 | Tháo gỡ vướng mắc Luật Đất đai | HLực 01/01/2026**
- Hệ số điều chỉnh giá đất (hệ số K): UBND tỉnh Nghệ An ban hành áp dụng từ 01/01 hàng năm
- NĐ 226/2025/NĐ-CP: bổ sung yếu tố ảnh hưởng đến giá đất; quy định gia hạn tiến độ SDĐ
