---
name: ban-giao-ho-so-sap-xep-giao-duc-xa
description: "Hỗ trợ UBND xã Nghĩa Lâm chỉ đạo, đôn đốc, nghiệm thu việc quản lý, chỉnh lý và bàn giao hồ sơ, tài liệu lưu trữ khi sắp xếp cơ sở giáo dục công lập, theo CV 6806/SNV-CCHC&VTLT ngày 18/8/2026 của Sở Nội vụ Nghệ An. Dùng khi hỏi về: bàn giao hồ sơ trường học, sáp nhập giải thể trường, đóng phông lưu trữ, chỉnh lý tài liệu, thống kê đóng gói niêm phong tài liệu, biên bản bàn giao, mục lục hồ sơ, học bạ số, hồ sơ học sinh, CSDL ngành giáo dục, bàn giao tài khoản hệ thống quản lý văn bản, sao lưu trích xuất dữ liệu số, hồ sơ đang giải quyết, hồ sơ nhân sự viên chức, tài liệu tài chính tài sản trường, tài liệu bí mật nhà nước, trách nhiệm hiệu trưởng khi bàn giao. Kích hoạt với: CV 6806, CV 8617/BNV-TCBC, TB 740/TB-UBND, TT 06/2025/TT-BNV, Luật Lưu trữ, phông lưu trữ, chỉnh lý sơ bộ, mét giá tài liệu, bàn giao nguyên trạng, Phụ lục I II III."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.1.0
  updated: 2026-08-20
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# Bàn Giao Hồ Sơ, Tài Liệu Lưu Trữ Khi Sắp Xếp Cơ Sở Giáo Dục — Xã Nghĩa Lâm

> **Văn bản gốc:** Công văn số **6806/SNV-CCHC&VTLT ngày 18/8/2026** của Sở Nội vụ tỉnh Nghệ An
> *(V/v hướng dẫn quản lý, chỉnh lý và bàn giao hồ sơ, tài liệu lưu trữ trong quá trình sắp xếp các cơ sở giáo dục trên địa bàn tỉnh — KT. Giám đốc, Phó Giám đốc Nguyễn Thị Mai Thương ký)*
> **Nơi nhận:** Sở Giáo dục và Đào tạo; **UBND xã, phường** → xã Nghĩa Lâm là đối tượng thực hiện trực tiếp.
> **Đầu mối tham mưu tại xã:** CC Văn thư – Lưu trữ (Văn phòng HĐND&UBND) chủ trì; CC phụ trách Giáo dục (Phòng Văn hóa – Xã hội) phối hợp.

---

## 1. CĂN CỨ PHÁP LÝ

| Văn bản | Nội dung liên quan |
|---|---|
| **CV 6806/SNV-CCHC&VTLT ngày 18/8/2026** — Sở Nội vụ Nghệ An | Văn bản hướng dẫn trực tiếp; 4 nội dung + 3 phụ lục biểu mẫu |
| **CV 8617/BNV-TCBC ngày 08/8/2026** — Bộ Nội vụ | Giải quyết chính sách đối với viên chức lãnh đạo, quản lý và nhân sự hỗ trợ giáo dục; chỉnh lý, quản lý bàn giao hồ sơ, tài liệu lưu trữ khi sắp xếp cơ sở giáo dục |
| **TB 740/TB-UBND ngày 10/8/2026** — UBND tỉnh Nghệ An | Kết luận của Phó Chủ tịch UBND tỉnh Thái Văn Thành về dự thảo Phương án sắp xếp các cơ sở giáo dục mầm non, phổ thông, GDTX và giáo dục nghề nghiệp công lập |
| **TT 06/2025/TT-BNV ngày 15/5/2025** — Bộ Nội vụ, **Chương VII** | Quy định chi tiết một số điều của Luật Lưu trữ; **mẫu Mục lục hồ sơ, tài liệu tại Phụ lục I** |
| **Luật Lưu trữ** và các văn bản hướng dẫn thi hành | Nghiệp vụ chỉnh lý, xác định giá trị, tiêu hủy tài liệu hết giá trị |
| Pháp luật về **bảo vệ bí mật nhà nước** | Áp dụng riêng cho tài liệu chứa BMNN |

> **Định nghĩa cần nắm:** *Phông lưu trữ* là toàn bộ tài liệu lưu trữ hình thành trong quá trình hoạt động của một cơ quan, tổ chức, cá nhân, gia đình, dòng họ, cộng đồng — có mối quan hệ hệ thống và lịch sử.

---

## 2. TRÁCH NHIỆM CỤ THỂ CỦA UBND XÃ

CV 6806 giao UBND xã, phường **ba nhóm việc**:

1. **Chỉ đạo** các cơ sở giáo dục thuộc phạm vi quản lý thực hiện thống kê, quản lý, chỉnh lý và bàn giao hồ sơ, tài liệu theo đúng hướng dẫn.
2. **Đôn đốc** tiến độ thực hiện của từng cơ sở giáo dục.
3. **Phối hợp** với các cơ quan, đơn vị liên quan xử lý khó khăn, vướng mắc phát sinh.

> ⚠️ **Giới hạn thẩm quyền:** UBND xã **không phải là bên giao cũng không phải bên nhận** trong biên bản bàn giao (trừ trường hợp xã là cơ quan cấp trên trực tiếp tiếp nhận). Vai trò của xã là **chỉ đạo, đôn đốc, giám sát và tổng hợp báo cáo**. Khi soạn văn bản, dùng cách diễn đạt "yêu cầu các cơ sở giáo dục…", "giao Văn phòng theo dõi, tổng hợp…", tránh câu chữ tự nhận trách nhiệm bàn giao thay nhà trường.

---

## 3. NĂM NGUYÊN TẮC BẤT DI BẤT DỊCH

Đây là phần phải quán triệt đầu tiên cho các hiệu trưởng — vi phạm nguyên tắc thì mọi việc sau đó đều sai:

1. **Bàn giao nguyên trạng.** Toàn bộ hồ sơ, tài liệu hình thành trong quá trình hoạt động của cơ sở giáo dục cũ phải được thống kê và bàn giao nguyên trạng cho cơ sở giáo dục mới sau sắp xếp hoặc cơ quan, tổ chức cấp trên trực tiếp quản lý.

2. **Không phân tán phông lưu trữ.** Tài liệu của cơ sở giáo dục nào phải được quản lý theo phông lưu trữ của cơ sở giáo dục đó, bảo đảm nguyên tắc tập trung.

3. **Đóng phông đúng thời điểm.** Thực hiện đóng phông lưu trữ của cơ sở giáo dục cũ **kể từ ngày quyết định sắp xếp tổ chức, bộ máy của cơ quan có thẩm quyền chính thức có hiệu lực** — không sớm hơn, không muộn hơn.

4. **Hồ sơ đang giải quyết phải thống kê riêng.** Với công việc, hồ sơ vụ việc chưa hoàn thành, cơ sở giáo dục cũ thống kê cụ thể và bàn giao đầy đủ để bên nhận tiếp tục theo dõi, giải quyết — bảo đảm không đứt gãy công việc.

5. **Nghiêm cấm chiếm giữ, hủy hoại, để thất lạc.** Các cơ sở giáo dục và cá nhân liên quan **tuyệt đối không** được chiếm giữ, tự ý hủy hoại trái phép tài liệu; không để xảy ra hỏng, thất lạc; bảo đảm an toàn, toàn vẹn trong suốt quá trình chuẩn bị, bàn giao, quản lý và đưa vào khai thác sử dụng.

---

## 4. CHỈNH LÝ HỒ SƠ, TÀI LIỆU

### 4.1 Nguyên tắc chỉnh lý

- Thực hiện theo quy định của pháp luật về lưu trữ và hướng dẫn nghiệp vụ hiện hành.
- Căn cứ **tình trạng và khối lượng tài liệu thực tế**, ưu tiên theo thứ tự:
  1. Khối tài liệu có giá trị sử dụng thường xuyên;
  2. Tài liệu cần phục vụ hoạt động của cơ sở giáo dục sau sắp xếp;
  3. Tài liệu thuộc diện cần quản lý, bảo quản theo quy định.
- Tài liệu **đã đủ điều kiện chỉnh lý trước thời điểm bàn giao** → cơ sở giáo dục trước sắp xếp tự tổ chức chỉnh lý.

### 4.2 Xử lý khối tài liệu lớn chưa chỉnh lý

> 🔴 **Đây là điểm dễ sai nhất trên thực tế.**

Với khối tài liệu lớn, chưa được chỉnh lý hoặc chưa đủ điều kiện chỉnh lý trước thời điểm sắp xếp:

- **Không được** vì lý do chưa chỉnh lý mà **giữ lại**, **phân tán** hoặc **tự ý xử lý** tài liệu.
- **Phải** thực hiện: **thống kê → đóng gói → niêm phong → bàn giao nguyên trạng** theo quy định.
- Sau khi tiếp nhận, người đứng đầu cơ sở giáo dục mới (hoặc cơ quan cấp trên trực tiếp) có trách nhiệm **xây dựng Kế hoạch quản lý và xử lý nghiệp vụ** đối với khối tài liệu đã được thống kê, bảo đảm nguồn lực thực hiện công tác văn thư, lưu trữ an toàn, thông suốt trước – trong – sau sắp xếp.

### 4.3 Ranh giới giữa chỉnh lý và tiêu hủy

> ⚠️ **Không được đồng nhất việc chỉnh lý tài liệu với việc tiêu hủy tài liệu.** Việc xử lý tài liệu hết giá trị phải thực hiện theo đúng quy định của pháp luật về lưu trữ (lập danh mục → Hội đồng xác định giá trị → quyết định của người có thẩm quyền → tiêu hủy có giám sát, có biên bản).

Khi đôn đốc, xã cần hỏi rõ nhà trường: *"Trong quá trình chỉnh lý, có loại ra tài liệu nào không? Loại ra rồi xử lý thế nào?"* — Nếu trả lời "bỏ đi cho gọn" thì phải dừng ngay và yêu cầu lập danh mục, giữ nguyên hiện trạng chờ Hội đồng.

---

## 5. QUẢN LÝ, BÀN GIAO THEO TỪNG LOẠI HÌNH

Thực hiện theo **Chương VII Thông tư 06/2025/TT-BNV**, phân theo 5 loại hình:

### a) Hồ sơ, tài liệu giấy và tài liệu trên vật mang tin khác

**Người đứng đầu cơ sở giáo dục cũ** chịu trách nhiệm chỉ đạo bộ phận văn thư, lưu trữ và các tổ chuyên môn:

- Thống kê đầy đủ → phân loại → đóng gói khoa học → **niêm phong** → xác nhận cụ thể khối lượng → bàn giao.
- **Đơn vị tính khối lượng:** hồ sơ, cặp, hộp, thùng **quy ra mét giá**; băng, đĩa, thiết bị lưu trữ.
- **Ba nhóm hồ sơ bắt buộc bàn giao:**
  1. **Hồ sơ nhân sự** (cán bộ, viên chức);
  2. **Tài liệu tài chính, tài sản**;
  3. **Hồ sơ chuyên môn dạy và học**.
- Đơn vị tiếp nhận có thể **quản lý tập trung** hoặc **tạm thời bảo quản tại chỗ** tùy điều kiện thực tế, nhưng phải bảo đảm **an toàn phòng chống cháy nổ, ẩm mốc**.

### b) Tài liệu số và cơ sở dữ liệu trên Hệ thống quản lý văn bản và điều hành

- Cơ sở giáo dục cũ **phối hợp với đơn vị quản lý, vận hành hệ thống** xác định rõ phạm vi hồ sơ, tài liệu số thuộc quyền quản lý **theo tài khoản và mã định danh** của đơn vị.
- Tiến hành **sao lưu, trích xuất dữ liệu**, bảo toàn tính toàn vẹn để phục vụ bàn giao.
- Bàn giao **cùng dữ liệu mô tả, thông tin quản lý** và các thông tin cần thiết để bảo đảm khả năng truy cập, quản lý, khai thác, sử dụng.
- Bàn giao, tích hợp dữ liệu sang **tài khoản của cơ sở giáo dục mới**, bảo đảm **đầy đủ – toàn vẹn – xác thực**, để việc tiếp nhận và xử lý công việc **liên tục, không gián đoạn**.

> 💡 **Lưu ý khi đôn đốc:** đây là phần hay bị bỏ sót vì "không nhìn thấy được". Xã cần yêu cầu nhà trường ghi rõ trong biên bản: tên hệ thống/CSDL, phạm vi dữ liệu, số lượng hồ sơ số, **dung lượng dữ liệu**, hình thức sao lưu/trích xuất, tình trạng dữ liệu sau kiểm tra, tài khoản/hệ thống tiếp nhận.

### c) Hồ sơ, tài liệu chứa bí mật nhà nước

Thực hiện theo quy định của **pháp luật về bảo vệ bí mật nhà nước** — **không** áp dụng quy trình bàn giao thông thường, không đưa vào cùng biên bản với tài liệu thường.

### d) Học bạ số, hồ sơ học sinh và cơ sở dữ liệu chuyên ngành giáo dục

Bao gồm: học bạ số, hồ sơ điện tử của học sinh, dữ liệu tuyển sinh, dữ liệu kiểm định chất lượng giáo dục, cơ sở dữ liệu ngành Giáo dục và các hệ thống thông tin chuyên ngành.

Yêu cầu bàn giao: **chính xác tuyệt đối, liên tục, đồng bộ**, và **không được làm gián đoạn** hoạt động tra cứu, khai thác, sử dụng.

> 🔴 **Mức độ rủi ro cao nhất trong toàn bộ quy trình.** Sai sót ở nhóm này ảnh hưởng trực tiếp đến quyền lợi học sinh (chuyển trường, xét tuyển, cấp bằng). Xã nên yêu cầu nhà trường **đối chiếu số lượng học sinh trên hệ thống với sổ sách giấy** trước khi ký biên bản, và ghi kết quả đối chiếu vào biên bản.

### đ) Việc giao nhận hồ sơ, tài liệu

- Mọi việc giao nhận **đều phải lập thành Biên bản bàn giao**, **kèm theo Mục lục hồ sơ, tài liệu chi tiết** (áp dụng mẫu quy định tại **Phụ lục I ban hành kèm theo TT 06/2025/TT-BNV**).
- **Biên bản bàn giao phải ghi rõ:**
  - Tên phông / khối tài liệu;
  - Thời gian tài liệu;
  - Số lượng hồ sơ / tập / hộp / thùng;
  - Dung lượng dữ liệu;
  - **Tình trạng xử lý nghiệp vụ**, chọn một trong ba mức:
    - *Chỉnh lý hoàn chỉnh*;
    - *Chỉnh lý sơ bộ* (đã lập hồ sơ nhưng chưa hoàn thiện các bước chỉnh lý);
    - *Chưa chỉnh lý tại thời điểm bàn giao*;
  - **Đầy đủ chữ ký, đóng dấu xác nhận** của đại diện bên giao và bên nhận.

---

## 6. BỘ HỒ SƠ BÀN GIAO — BA BIỂU MẪU KÈM CV 6806

| Phụ lục | Tên biểu mẫu | Người lập | Người ký |
|---|---|---|---|
| **Phụ lục I** | Biên bản bàn giao hồ sơ, tài liệu lưu trữ (kèm mục lục hồ sơ, tài liệu bàn giao) | Bộ phận văn thư – lưu trữ nhà trường | Đại diện **bên giao** và **bên nhận** (ký, ghi rõ họ tên, **đóng dấu**) |
| **Phụ lục II** | Thống kê hồ sơ, tài liệu công việc **đã giải quyết xong** | Người lập | Trưởng phòng / Bộ phận |
| **Phụ lục III** | Thống kê hồ sơ, tài liệu công việc **đang giải quyết** | Người lập | Trưởng phòng / Bộ phận |

### 6.1 Cấu trúc Biên bản bàn giao (Phụ lục I)

```
I.   THÀNH PHẦN
     1. Bên giao (ông/bà — chức vụ)
     2. Bên nhận (người đứng đầu cơ quan, tổ chức)
     3. Thành phần chứng kiến / phối hợp (nếu có)

II.  CĂN CỨ BÀN GIAO
     1. Phương án / đề án / quyết định sắp xếp cơ sở giáo dục
     2. CV 8617/BNV-TCBC ngày 08/8/2026 của Bộ Nội vụ
     3. TB 740/TB-UBND ngày 10/8/2026 của UBND tỉnh Nghệ An
     4. CV 6806/SNV-CCHC&VTLT ngày 18/8/2026 của Sở Nội vụ Nghệ An

III. NỘI DUNG BÀN GIAO
     1. Tài liệu giấy và tài liệu trên vật mang tin khác
        - Tên phông / khối tài liệu giao nộp
        - Thời gian tài liệu
        - Tổng số cặp / hộp / bó / thùng / bao
        - Tổng số mét tài liệu
        - Tình trạng xử lý nghiệp vụ
        - Thành phần, nội dung tài liệu (chi tiết theo Phụ lục II)
        - Tình trạng vật lý tài liệu
     2. Tài liệu số và cơ sở dữ liệu
        - Tên hệ thống / cơ sở dữ liệu
        - Phạm vi dữ liệu bàn giao
        - Số lượng hồ sơ / tài liệu số
        - Dung lượng dữ liệu
        - Hình thức sao lưu / trích xuất / bàn giao
        - Tình trạng dữ liệu sau kiểm tra
        - Tài khoản / hệ thống tiếp nhận
     3. Hồ sơ, tài liệu đang giải quyết
        - Số lượng hồ sơ đang giải quyết (chi tiết theo Phụ lục III)

IV.  TRÁCH NHIỆM CỦA BÊN GIAO VÀ BÊN NHẬN
V.   KẾT LUẬN (lập 02 bản, mỗi bên giữ 01 bản)
```

**Phân định trách nhiệm ghi trong biên bản:**

- **Bên giao:** chịu trách nhiệm về tính đầy đủ, chính xác của hồ sơ, tài liệu đã thống kê và bàn giao; chịu trách nhiệm về hồ sơ, tài liệu **cho đến khi hoàn thành việc bàn giao**.
- **Bên nhận:** tiếp nhận, quản lý, bảo quản an toàn; **xây dựng kế hoạch quản lý và xử lý nghiệp vụ** đối với khối tài liệu đã tiếp nhận.

### 6.2 Trường dữ liệu của Phụ lục II và III

| Phụ lục II (đã giải quyết xong) | Phụ lục III (đang giải quyết) |
|---|---|
| STT | STT |
| Lĩnh vực | Lĩnh vực |
| Số mét tài liệu | **Người thực hiện** |
| Số lượng: Hộp/cặp | **Tên công việc** |
| Số lượng: Thùng/bao/bó | Số lượng: Hộp/cặp |
| Ghi chú | Số lượng: Thùng/bao/bó |
| *(có dòng Tổng)* | **Thời hạn giải quyết** |
| | Ghi chú *(có dòng Tổng)* |

> 💡 Phụ lục III có thêm ba trường **Người thực hiện – Tên công việc – Thời hạn giải quyết**. Đây chính là phần bảo đảm công việc không bị đứt gãy sau sắp xếp; khi nghiệm thu, xã phải kiểm tra kỹ ba trường này, không chấp nhận để trống.

---

## 7. QUY TRÌNH TRIỂN KHAI TẠI XÃ

```
Bước 1. Xác định danh sách cơ sở giáo dục thuộc phạm vi quản lý
        chịu tác động của phương án sắp xếp
            ↓
Bước 2. UBND xã ban hành văn bản chỉ đạo, quán triệt CV 6806
        → gửi kèm 3 biểu mẫu Phụ lục I, II, III
        → giao rõ: đầu mối, thời hạn, sản phẩm phải nộp
            ↓
Bước 3. Từng cơ sở giáo dục:
        - Xác định ngày quyết định sắp xếp có hiệu lực → ĐÓNG PHÔNG
        - Thống kê toàn bộ tài liệu giấy (quy ra mét giá)
        - Thống kê tài liệu số, CSDL, tài khoản, mã định danh
        - Tách riêng: tài liệu BMNN | học bạ số, hồ sơ học sinh
        - Lập Phụ lục II (đã giải quyết xong) và Phụ lục III (đang giải quyết)
            ↓
Bước 4. Chỉnh lý theo thứ tự ưu tiên; khối chưa chỉnh lý được
        → thống kê, đóng gói, niêm phong, giữ nguyên trạng
            ↓
Bước 5. Tổ chức bàn giao: lập Biên bản (Phụ lục I) + Mục lục chi tiết
        → hai bên ký, đóng dấu, mỗi bên giữ 01 bản
        → gửi 01 bản sao về UBND xã để theo dõi
            ↓
Bước 6. UBND xã nghiệm thu theo checklist mục 8
        → cơ sở nào thiếu, chưa đạt → yêu cầu bổ sung, ấn định thời hạn
            ↓
Bước 7. Tổng hợp, báo cáo Sở Nội vụ và Sở Giáo dục và Đào tạo;
        phối hợp xử lý vướng mắc phát sinh
```

**Nguyên tắc về thời hạn:** CV 6806 không ấn định mốc thời gian cụ thể mà yêu cầu "triển khai thực hiện kịp thời". Mốc ràng buộc thực tế là **ngày quyết định sắp xếp có hiệu lực**. Khi soạn văn bản chỉ đạo, xã nên tự ấn định thời hạn nội bộ (ví dụ: hoàn thành thống kê trong 10 ngày làm việc kể từ ngày quyết định có hiệu lực; hoàn thành bàn giao trong 20 ngày làm việc) và ghi rõ trong văn bản để có căn cứ đôn đốc.

---

## 8. CHECKLIST NGHIỆM THU CỦA UBND XÃ

Dùng khi kiểm tra hồ sơ bàn giao của từng cơ sở giáo dục:

**Về thủ tục**
- [ ] Có Biên bản bàn giao theo đúng cấu trúc Phụ lục I, đủ 5 phần I–V
- [ ] Biên bản có **đủ chữ ký và con dấu** của cả bên giao và bên nhận
- [ ] Có **Mục lục hồ sơ, tài liệu chi tiết** kèm theo (mẫu Phụ lục I TT 06/2025/TT-BNV)
- [ ] Phần Căn cứ bàn giao viện dẫn đủ 4 văn bản (quyết định sắp xếp, CV 8617, TB 740, CV 6806)
- [ ] Lập đủ 02 bản, mỗi bên giữ 01 bản

**Về tài liệu giấy**
- [ ] Ghi rõ tên phông / khối tài liệu và thời gian tài liệu
- [ ] Có số liệu khối lượng **quy ra mét giá**, không chỉ ghi "một số thùng"
- [ ] Ghi rõ **tình trạng xử lý nghiệp vụ** theo đúng một trong ba mức
- [ ] Ghi tình trạng vật lý tài liệu (ẩm mốc, rách, mối mọt…)
- [ ] Khối chưa chỉnh lý đã được **đóng gói, niêm phong** trước khi bàn giao
- [ ] Có đủ **3 nhóm bắt buộc**: hồ sơ nhân sự – tài chính, tài sản – chuyên môn dạy và học

**Về tài liệu số**
- [ ] Ghi rõ tên hệ thống / CSDL, **tài khoản và mã định danh** của đơn vị
- [ ] Có số lượng hồ sơ số và **dung lượng dữ liệu**
- [ ] Ghi hình thức sao lưu / trích xuất và **tình trạng dữ liệu sau kiểm tra**
- [ ] Ghi rõ tài khoản / hệ thống tiếp nhận
- [ ] Có bàn giao kèm **dữ liệu mô tả, thông tin quản lý**

**Về học bạ số, hồ sơ học sinh**
- [ ] Có mục riêng cho học bạ số, hồ sơ điện tử học sinh, dữ liệu tuyển sinh, dữ liệu kiểm định
- [ ] Có kết quả **đối chiếu số lượng học sinh** giữa hệ thống và sổ sách
- [ ] Có xác nhận không gián đoạn tra cứu, khai thác

**Về hồ sơ đang giải quyết**
- [ ] Có Phụ lục III với đủ trường Người thực hiện – Tên công việc – Thời hạn giải quyết
- [ ] Không có dòng để trống ở cột thời hạn

**Về tài liệu mật**
- [ ] Tài liệu BMNN được tách riêng, bàn giao theo quy định pháp luật về bảo vệ BMNN, **không** ghi chung vào biên bản thường

**Sau bàn giao**
- [ ] Bên nhận đã xây dựng **Kế hoạch quản lý và xử lý nghiệp vụ** đối với khối tài liệu tiếp nhận
- [ ] Điều kiện bảo quản bảo đảm **phòng chống cháy nổ, ẩm mốc**

---

## 9. RỦI RO PHÁP LÝ VÀ PHƯƠNG ÁN AN TOÀN

| Rủi ro | Hệ quả | Phương án an toàn |
|---|---|---|
| Hiệu trưởng cũ giữ lại hồ sơ vì "chưa chỉnh lý xong" | Vi phạm nguyên tắc bàn giao nguyên trạng; **chịu trách nhiệm trước pháp luật** | Quán triệt ngay từ văn bản chỉ đạo: chưa chỉnh lý thì **thống kê – đóng gói – niêm phong – bàn giao**, không giữ lại |
| Tự ý hủy tài liệu trong quá trình "dọn dẹp" | Hủy hoại tài liệu trái phép; không khắc phục được | Nhấn mạnh: chỉnh lý ≠ tiêu hủy; tài liệu hết giá trị phải qua Hội đồng và quyết định của người có thẩm quyền |
| Bỏ sót tài liệu số, chỉ bàn giao giấy | Mất dữ liệu điều hành; đứt gãy công việc; không truy xuất được | Checklist bắt buộc có mục tài liệu số; yêu cầu ghi dung lượng và tài khoản tiếp nhận |
| Học bạ số, hồ sơ học sinh sai lệch, gián đoạn | Ảnh hưởng trực tiếp quyền lợi học sinh; phát sinh khiếu nại của phụ huynh | Bắt buộc đối chiếu số lượng học sinh trước khi ký; ghi kết quả đối chiếu vào biên bản |
| Hồ sơ đang giải quyết không được thống kê | Công việc đứt gãy, quá hạn; công dân, phụ huynh khiếu nại | Phụ lục III là bắt buộc, không chấp nhận nộp thiếu |
| Tài liệu BMNN đưa vào biên bản thường | Vi phạm pháp luật về bảo vệ BMNN | Tách riêng ngay từ khâu thống kê |
| Bàn giao xong nhưng bên nhận không có kế hoạch xử lý | Tài liệu tồn đọng, xuống cấp, mất mát về sau | Đưa vào checklist nghiệm thu; xã đôn đốc bên nhận ban hành kế hoạch |
| Không có bản sao biên bản lưu tại xã | Xã không có căn cứ khi báo cáo hoặc khi phát sinh tranh chấp | Yêu cầu gửi 01 bản sao biên bản về UBND xã ngay sau khi ký |

**Câu chữ an toàn khi xã báo cáo cấp trên:**

- "UBND xã đã chỉ đạo, đôn đốc các cơ sở giáo dục trên địa bàn thực hiện…"
- "Qua kiểm tra, UBND xã nhận thấy… đề nghị Sở Nội vụ hướng dẫn thêm về…"
- "Đề nghị Sở Giáo dục và Đào tạo phối hợp chỉ đạo về nội dung thuộc chuyên môn ngành…"
- "Đề nghị tổng hợp, báo cáo cấp có thẩm quyền xem xét bố trí nguồn lực cho công tác chỉnh lý tài liệu tồn đọng."

---

## 10. NHỮNG ĐIỂM CẦN LƯU Ý KHI VIỆN DẪN CV 6806

Rà soát văn bản gốc cho thấy một số chi tiết cần cẩn trọng khi trích dẫn lại:

- **Đánh số phụ lục chưa thống nhất.** Phần nội dung mục 3.đ ghi *"Mẫu tại Phụ lục 01 kèm theo công văn này"*, mục III.1 của biên bản dẫn *"Phụ lục 02"*, mục III.3 dẫn *"Phụ lục 03"*; trong khi các phụ lục thực tế được đánh số **I, II, III**. Khi soạn văn bản của xã, nên dẫn theo **tên phụ lục** ("Mẫu Biên bản bàn giao hồ sơ, tài liệu"; "Mẫu thống kê hồ sơ, tài liệu công việc đã giải quyết xong"…) thay vì chỉ dẫn số, để tránh nhầm.
- **Lỗi định dạng ngày.** Văn bản có chỗ ghi ngày Thông báo của UBND tỉnh là "10/82026"; ngày đúng là **10/8/2026**.
- **Số và ngày công văn để trống trong phụ lục.** Các phụ lục ghi *"Kèm theo Công văn số …/SNV-CCHC&VTLT ngày …/8/2026"*. Khi phát hành lại cho các trường, xã nên **điền đầy đủ: số 6806, ngày 18/8/2026**.
- **CV 6806 không ấn định thời hạn cụ thể.** Nếu cần mốc để đôn đốc, xã tự ấn định trong văn bản chỉ đạo của mình, không viện dẫn như thể đó là thời hạn do Sở quy định.

---

## 11. MÃ NHIỆM VỤ VÀ HỆ SỐ QUY ĐỔI (phục vụ đánh giá KPI theo NĐ 335/2025)

| Mã | Nhiệm vụ | Sản phẩm | Điểm |
|---|---|---|---|
| VP.BGGD.01 | Rà soát, lập danh sách cơ sở giáo dục thuộc phạm vi quản lý chịu tác động của phương án sắp xếp | Danh sách | N2 — 40 |
| VP.BGGD.02 | Tham mưu văn bản chỉ đạo, quán triệt CV 6806 đến các cơ sở giáo dục | Công văn chỉ đạo | N3 — 60 |
| VP.BGGD.03 | Hướng dẫn nghiệp vụ thống kê, đóng gói, niêm phong tài liệu cho các trường | Văn bản hướng dẫn / Biên bản tập huấn | N3 — 70 |
| VP.BGGD.04 | Đôn đốc tiến độ thực hiện của từng cơ sở giáo dục | Văn bản đôn đốc / Bảng theo dõi | N2 — 45 |
| VP.BGGD.05 | Kiểm tra, nghiệm thu hồ sơ bàn giao của một cơ sở giáo dục | Biên bản kiểm tra | N3 — 75 |
| VP.BGGD.06 | Tham mưu xử lý vướng mắc phát sinh; văn bản xin ý kiến Sở Nội vụ / Sở GD&ĐT | Văn bản xin ý kiến | N3 — 65 |
| VP.BGGD.07 | Tổng hợp, báo cáo kết quả bàn giao hồ sơ, tài liệu toàn địa bàn | Báo cáo tổng hợp | N3 — 80 |
| VP.BGGD.08 | Tiếp nhận, lưu trữ bản sao biên bản bàn giao của các cơ sở giáo dục | Hồ sơ lưu | N1 — 6 |

*(Điểm và nhóm nêu trên là đề xuất, cần đối chiếu với danh mục sản phẩm/công việc đã được ban hành của xã trước khi áp dụng.)*

---

## 12. CÂU LỆNH MẪU

- "Soạn công văn của UBND xã chỉ đạo các trường trên địa bàn thực hiện CV 6806 của Sở Nội vụ"
- "Trường mầm non sáp nhập nhưng chưa chỉnh lý xong hồ sơ — xử lý thế nào?"
- "Hiệu trưởng cũ nói giữ lại hồ sơ để hoàn thiện rồi bàn giao sau — có đúng không?"
- "Kiểm tra giúp biên bản bàn giao này đã đủ nội dung theo CV 6806 chưa"
- "Bàn giao học bạ số và dữ liệu tuyển sinh cần lưu ý gì?"
- "Trường có tài liệu mật thì bàn giao thế nào?"
- "Thống kê hồ sơ đang giải quyết cần những trường thông tin nào?"
- "Đóng phông lưu trữ tính từ thời điểm nào?"
- "Soạn báo cáo tổng hợp kết quả bàn giao hồ sơ các cơ sở giáo dục gửi Sở Nội vụ"
- "Khối tài liệu 40 mét giá chưa chỉnh lý — có được để lại trường cũ không?"

---

## 13. ĐIỀU PHỐI VỚI SKILL KHÁC

- **`sap-xep-nhan-su-giao-duc-xa`** — **song hành, ưu tiên cao**: cơ cấu tổ chức và bố trí nhân sự khi sắp xếp cơ sở giáo dục (CV 2986/SGDĐT-TCCB ngày 18/8/2026, CV 10297/UBND-TH ngày 13/8/2026). Hai nội dung thuộc cùng một cuộc sắp xếp và có mốc thời gian ràng buộc lẫn nhau: người đứng đầu cơ sở giáo dục cũ phải hoàn thành bàn giao hồ sơ **trước hoặc đồng thời** với thời điểm được bố trí sang vị trí mới, nếu không sẽ không còn ai chịu trách nhiệm về khối tài liệu. Khi lập kế hoạch, xã nên gộp hai nội dung vào **một văn bản chỉ đạo và một tổ công tác chung**.
- **`van-thu-luu-tru-xa`** — nghiệp vụ nền: lập hồ sơ, thời hạn bảo quản, tiêu hủy tài liệu hết giá trị, quy trình bàn giao khi thay đổi cán bộ.
- **`quan-ly-giao-duc-xa`** — quản lý nhà nước về giáo dục trên địa bàn, phương án sắp xếp cơ sở giáo dục, số liệu trường lớp, học sinh.
- **`quan-he-cap-tren-ubnd-xa`** — thể thức và câu chữ khi báo cáo, xin ý kiến Sở Nội vụ, Sở Giáo dục và Đào tạo.
- **`quan-ly-can-bo-cong-chuc-xa`** — chính sách đối với viên chức lãnh đạo, quản lý và nhân sự hỗ trợ giáo dục khi sắp xếp (CV 8617/BNV-TCBC).
- **`chuyen-doi-so-xa`** — sao lưu, trích xuất, bảo toàn dữ liệu số; bàn giao tài khoản, mã định danh trên hệ thống.
- **`phong-chong-tham-nhung-xa`** — xử lý tài liệu chứa bí mật nhà nước, bảo mật hồ sơ.
- **`tham-dinh-van-ban-ubnd-xa`** — thẩm định dự thảo công văn chỉ đạo, báo cáo trước khi trình ký.
