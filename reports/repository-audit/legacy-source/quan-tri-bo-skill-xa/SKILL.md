---
name: quan-tri-bo-skill-xa
description: "Skill quản trị nội bộ — giữ cho thư viện skill xã Nghĩa Lâm đúng, không mục nát theo thời gian, không phục vụ nghiệp vụ hành chính. Dùng khi cần: duy trì Sổ đăng ký skill, kiểm tra toàn vẹn cấu trúc một skill hoặc toàn thư viện, rà soát căn cứ pháp lý hết hiệu lực còn sót, phát hiện trùng lặp phạm vi và xung đột từ khóa kích hoạt, quy trình tạo skill mới, nạp văn bản pháp luật mới, sao lưu trước khi sửa, phục hồi khi mất dữ liệu, xóa hoặc hợp nhất skill trùng lặp, kiểm chứng nội dung đã ghi thật vào đĩa. Kích hoạt với: quản trị skill, sổ đăng ký skill, rà soát thư viện skill, kiểm tra toàn vẹn skill, căn cứ hết hiệu lực, QĐ 676, trùng lặp skill, hợp nhất skill, xóa skill, backup skill, phục hồi dữ liệu, nạp văn bản mới, checklist skill, phiên bản skill, đĩa reset. KHÔNG dùng cho: câu hỏi nghiệp vụ hành chính (đất đai, ngân sách, hộ tịch, giáo dục…) — chuyển sang skill chuyên ngành."
metadata:
  author: UBND xã Nghĩa Lâm
  version: 1.1.0
  updated: 2026-08-24
---

# QUẢN TRỊ BỘ SKILL — XÃ NGHĨA LÂM

**Phòng chủ trì:** ………  **Chức danh trực tiếp:** người được giao quản trị hệ thống skill (do Chủ tịch UBND xã phân công)
**Cấp phê duyệt cuối:** Chủ tịch UBND xã Nghĩa Lâm
**Căn cứ khung:** Không viện dẫn văn bản quy phạm pháp luật — đây là skill quản trị nội bộ, căn cứ áp dụng là các chuẩn nội bộ nêu tại Mục 10.
**Cập nhật gần nhất:** 24/8/2026 | **Phiên bản:** 1.1.0

---

## LÝ DO TỒN TẠI

Bộ skill của xã đã gặp 4 sự cố thật, lặp lại nhiều lần trong quá trình xây dựng:

1. **Mất dữ liệu giữa các phiên làm việc** — thư mục skill trên môi trường máy chủ đã reset ít nhất 5 lần. Mỗi lần, toàn bộ nội dung đã tích hợp trước đó biến mất, skill quay về bản gốc.
2. **Bản ghi nói một đằng, đĩa một nẻo** — nhiều lần ghi nhận "đã tích hợp văn bản X vào skill Y", nhưng kiểm tra thật thì file trên đĩa không có chữ nào về văn bản đó. Có lần 3/3 skill kiểm tra đều sai phiên bản.
3. **Căn cứ hết hiệu lực tồn tại âm thầm** — đã phát hiện 21 chỗ còn viện dẫn QĐ 676 (đã bị thay thế) nằm rải ở 5 skill khác nhau, không ai biết cho đến khi rà soát chủ động.
4. **Trùng lặp làm loãng định tuyến** — 4 cặp skill từng chồng phạm vi, hệ thống có thể chọn nhầm bản cũ mang căn cứ lỗi thời.

Skill này tồn tại để 4 sự cố trên không lặp lại.

---

## 1. PHẠM VI VÀ RANH GIỚI THẨM QUYỀN

### 1.1. Skill này làm

- Duy trì Sổ đăng ký skill: danh sách, phiên bản, ngày cập nhật, người sửa, trạng thái.
- Kiểm tra tính toàn vẹn cấu trúc của từng skill theo checklist tại Mục 7.
- Rà soát căn cứ pháp lý hết hiệu lực trên toàn thư viện.
- Phát hiện trùng lặp phạm vi và xung đột từ khóa kích hoạt giữa các skill.
- Quy định quy trình nạp văn bản mới, quy trình sao lưu, quy trình xóa hoặc hợp nhất skill.
- Kiểm chứng sau khi sửa — xác nhận nội dung đã ghi thật vào đĩa, không chỉ dựa vào bản ghi hội thoại.

### 1.2. Skill này KHÔNG có thẩm quyền — phải chuyển

| Nội dung | Cơ quan/skill xử lý | Cách diễn đạt an toàn |
|---|---|---|
| Câu hỏi nghiệp vụ hành chính bất kỳ lĩnh vực nào (đất đai, ngân sách, hộ tịch, giáo dục, khoáng sản…) | Skill chuyên ngành tương ứng — xem bảng định tuyến Mục 12 | "Nội dung này thuộc phạm vi skill `<tên skill chuyên ngành>`, đề nghị chuyển câu hỏi sang skill đó." |
| Quyết định nội dung pháp lý bên trong một skill chuyên ngành (ví dụ: xã có thẩm quyền cấp phép hay không) | Skill chuyên ngành đó, sau khi đã đọc văn bản gốc | Không tự khẳng định; chỉ báo cáo phát hiện, đề nghị người phụ trách skill chuyên ngành xác minh lại |
| Ban hành văn bản hành chính chính thức của UBND xã | Skill `tao-van-ban-hanh-chinh-xa` (khi có) hoặc người soạn thảo trực tiếp | Skill này chỉ tạo báo cáo và biểu mẫu nội bộ nêu tại Mục 5 |

### 1.3. Vùng xám — chưa rõ, phải xin ý kiến trước khi làm

- Khi phát hiện một skill có nội dung mâu thuẫn với văn bản pháp luật hiện hành nhưng chưa rõ ai là người có thẩm quyền sửa (người phụ trách chuyên ngành hay Chủ tịch trực tiếp) → dừng lại, báo cáo Chủ tịch UBND xã quyết định trước khi sửa.
- Khi phát hiện hai skill cùng phạm vi nhưng chưa rõ skill nào là "bản chính" → không tự chọn, xem Mục 6 điểm 6.

---

## 2. BỐI CẢNH XÃ NGHĨA LÂM (DỮ LIỆU NỀN DÙNG CHO SKILL NÀY)

- Thành lập 01/7/2025 từ hợp nhất 04 xã cũ; mô hình chính quyền 02 cấp theo Luật 72/2025/QH15.
- Diện tích 121,75 km²; 13 xóm sau sắp xếp.
- Ba phòng chuyên môn (NĐ 150/2025): Văn phòng HĐND và UBND; Phòng Kinh tế; Phòng Văn hóa - Xã hội.

**Dữ liệu riêng của skill quản trị:**

- Quy mô thư viện tính đến 24/8/2026: 54 skill đã viết, sau đợt hợp nhất 4 cặp trùng lặp còn **52 skill**, mục tiêu cuối cùng theo lộ trình đã duyệt là **79 skill**.
- Thư viện chia thành 8 khối: A. Công tác Đảng, B. Hoạt động HĐND, C. Điều hành UBND - nội vụ - hành chính, D. Kinh tế - hạ tầng - đầu tư, E. Văn hóa - xã hội, F. Nội chính - QP-AN - tư pháp, G. MTTQ và đoàn thể, H. Công cụ dùng chung.
- **Nơi lưu chính thức của bộ skill là thư mục dự án trên máy của Chủ tịch UBND xã** (`skills/`, `chuan/`, `vanban-goc/`, `backup/`, `outputs/`), **không phải môi trường máy chủ của phiên làm việc Cowork** — vì môi trường máy chủ đã được ghi nhận reset nhiều lần (xem "Lý do tồn tại", sự cố 1).
- Tại thời điểm khởi tạo skill này (24/8/2026, phiên bản 1.0.0), thư mục `skills/` trên máy của Chủ tịch **chỉ có 6 thư mục skill thật sự tồn tại trên đĩa**, 46 skill còn lại chỉ nằm trong gói `outputs/don-trung-lap-20260824.zip`, chưa giải nén — đây chính là ví dụ sống của sự cố 1 và 2 nêu trên, và cũng là lý do QT-6 được bổ sung ở phiên bản 1.1.0 (xem Mục 4).
- **Cập nhật đến phiên bản 1.1.0 (cùng ngày 24/8/2026):** đã giải nén đầy đủ gói zip vào `skills/` và bổ sung đủ 16/16 module của `quan-ly-khoang-san-nghia-lam`. Thư mục `skills/` hiện có **53 thư mục, cả 53 đều có `SKILL.md` thật**. Tuy nhiên rà soát cho thấy **toàn bộ 52 skill nghiệp vụ (trừ chính skill này) đều chưa dùng đúng cấu trúc 12 mục** của khuôn mẫu — số liệu đầy đủ và cập nhật nhất luôn nằm trong `SO-DANG-KY-SKILL.md`, không lặp lại số liệu chi tiết ở đây để tránh hai nơi lệch nhau.

---

## 3. PHÂN CÔNG NỘI BỘ

| Việc | Người phụ trách | Người phối hợp | Sản phẩm | Thời hạn |
|---|---|---|---|---|
| Giữ và cập nhật Sổ đăng ký skill | ……… (người được giao quản trị hệ thống skill) | ……… | `SO-DANG-KY-SKILL.md` cập nhật | Sau mỗi lần tạo/sửa/xóa skill |
| Sửa nội dung một skill chuyên ngành | Người phụ trách skill chuyên ngành đó | Người quản trị hệ thống skill (kiểm chứng) | Skill đã sửa + bản sao lưu | Theo yêu cầu công việc |
| Duyệt trước khi xóa hoặc hợp nhất skill | Chủ tịch UBND xã | Người quản trị hệ thống skill (đề xuất) | Văn bản/ý kiến phê duyệt (có thể là ghi chú nội bộ) | Trước khi thực hiện QT-4 |
| Chạy rà soát định kỳ (toàn vẹn, căn cứ hết hiệu lực, trùng lặp) | Người được giao quản trị hệ thống skill | ……… | Báo cáo rà soát thư viện | Theo lịch tại QT-3 |
| Quyết định cuối cùng khi có vùng xám hoặc xung đột giữa các skill | Chủ tịch UBND xã | Người quản trị hệ thống skill (báo cáo, không tự quyết) | Ý kiến chỉ đạo | Khi phát sinh |

---

## 4. QUY TRÌNH NGHIỆP VỤ CHUẨN

Đây là mục dài nhất — gồm 6 quy trình con (QT-1 đến QT-6) bao trùm toàn bộ vòng đời một skill: từ lúc sinh ra, được cập nhật, được rà soát định kỳ, đến lúc bị xóa/hợp nhất, cần phục hồi sau sự cố mất dữ liệu, hoặc bị phát hiện thiếu file thật giữa chừng.

### QT-1. Tạo skill mới

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Xác định khoảng trống — đối chiếu nhu cầu nghiệp vụ với danh mục 8 khối, xác nhận chưa có skill nào phủ nội dung này | Người quản trị hệ thống skill | ……… | Ghi chú xác định khoảng trống |
| 2 | Kiểm tra trùng với skill hiện có — tra Sổ đăng ký và mô tả (`description`) của các skill cùng khối | Người quản trị hệ thống skill | ……… | Kết luận không trùng hoặc danh sách skill gần giống cần phân định ranh giới |
| 3 | Viết dàn ý nội dung, lưu vào `chuan/dan-y-<tên-slug>.md` | Người phụ trách chuyên ngành liên quan | ……… | File dàn ý đã chốt |
| 4 | Thu thập văn bản gốc liên quan, lưu vào `vanban-goc/` | Người phụ trách chuyên ngành liên quan | ……… | Danh sách văn bản gốc đã có trong thư mục |
| 5 | Viết SKILL.md theo đúng khuôn mẫu 12 mục | Cowork, theo chỉ đạo của Chủ tịch UBND xã | ……… | `skills/<tên-slug>/SKILL.md` |
| 6 | Tự kiểm bằng checklist toàn vẹn tại Mục 7.2 | Cowork, sau đó người quản trị hệ thống skill xác nhận lại | ……… | Kết quả tự kiểm — đạt/chưa đạt từng điểm |
| 7 | Ghi vào Sổ đăng ký skill | Người quản trị hệ thống skill | Ngay sau khi hoàn tất bước 6 | `SO-DANG-KY-SKILL.md` đã cập nhật dòng mới |

### QT-2. Nạp văn bản pháp luật mới vào skill đang có

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Đọc toàn văn văn bản mới — nếu là bản scan chưa có lớp chữ, OCR bằng tesseract với gói tiếng Việt trước khi đọc | Người quản trị hệ thống skill hoặc người phụ trách chuyên ngành | ……… | Xác nhận đã đọc toàn văn (không chỉ đọc tiêu đề) |
| 2 | Xác định văn bản mới thay thế hoặc bãi bỏ nội dung nào của văn bản cũ | Người thực hiện bước 1 | ……… | Ghi chú "thay thế/bãi bỏ Điều … của văn bản …" |
| 3 | Lập danh sách các skill bị ảnh hưởng — tra cứu bằng từ khóa số hiệu văn bản cũ trên toàn thư mục `skills/` | Người quản trị hệ thống skill | ……… | Danh sách skill cần sửa |
| 4 | **Dừng lại, xin duyệt** — trình danh sách skill bị ảnh hưởng cho Chủ tịch UBND xã trước khi sửa bất kỳ file nào | Người quản trị hệ thống skill | Trước khi sang bước 5 | Ý kiến phê duyệt danh sách sửa |
| 5 | Sao lưu từng skill liên quan vào `backup/<slug>_SKILL.md.bak_<ngày>`, sau đó mới sửa nội dung | Người phụ trách từng skill | Sau khi có duyệt | Bản sao lưu + skill đã sửa |
| 6 | Kiểm chứng — tìm số hiệu văn bản mới trong file vừa sửa, xác nhận đã xuất hiện đúng chỗ | Người quản trị hệ thống skill | Ngay sau bước 5 | Kết quả kiểm chứng, cập nhật Mục 11 của skill đã sửa |

### QT-3. Rà soát định kỳ

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Rà soát toàn vẹn cấu trúc từng skill (checklist Mục 7.2) | Người quản trị hệ thống skill | Hằng tuần | Danh sách skill đạt/chưa đạt |
| 2 | Rà soát căn cứ pháp lý hết hiệu lực trên toàn thư viện, đối chiếu `DANH-SACH-CAN-CU-HET-HIEU-LUC.md` | Người quản trị hệ thống skill | Hằng quý | Danh sách vị trí còn dẫn văn bản hết hiệu lực |
| 3 | Rà soát trùng lặp phạm vi và xung đột từ khóa kích hoạt giữa các `description` | Người quản trị hệ thống skill | Hằng quý | Danh sách cặp skill nghi trùng, cần phân định |
| 4 | Soát toàn bộ thư viện, đề xuất loại bỏ skill không còn dùng | Người quản trị hệ thống skill, trình Chủ tịch quyết | Hằng năm | Báo cáo rà soát thư viện năm |

### QT-4. Xóa hoặc hợp nhất skill

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Trích cứu phần nội dung chỉ có ở bản sẽ bị xóa mà bản giữ lại chưa có, ghép vào skill giữ lại hoặc lưu riêng | Người quản trị hệ thống skill | Trước khi chuyển bước 2 | Nội dung đã trích, có ghi rõ nguồn |
| 2 | Chuyển thư mục skill bị xóa vào `backup/da-xoa/`, **không xóa hẳn** | Người quản trị hệ thống skill | Ngay sau bước 1 | Thư mục nằm trong `backup/da-xoa/` |
| 3 | Cập nhật Sổ đăng ký skill — đổi trạng thái thành "đã dừng sử dụng", ghi ngày và lý do | Người quản trị hệ thống skill | Ngay sau bước 2 | `SO-DANG-KY-SKILL.md` đã cập nhật |
| 4 | Sửa mọi dòng dẫn chiếu đến skill đã xóa ở các skill khác, thay bằng dẫn chiếu tới skill còn lại | Người quản trị hệ thống skill | Trong cùng đợt xử lý | Danh sách skill đã sửa dòng dẫn chiếu |

**Ghi chú liên kết giữa 5 quy trình:** QT-1 và QT-2 đều kết thúc bằng cập nhật Sổ đăng ký skill (QT-1 bước 7, QT-2 bước 6 cập nhật Mục 11 của skill liên quan) — người quản trị hệ thống skill phải đối chiếu hai nơi này khớp nhau. QT-3 là nguồn phát sinh việc cho QT-2 (khi phát hiện căn cứ hết hiệu lực) và cho QT-4 (khi phát hiện trùng lặp). QT-5 chạy song song, độc lập với 4 quy trình còn lại, nhưng bước 1 của QT-5 là điều kiện bắt buộc trước khi thực hiện QT-2 bước 5 và QT-4 bước 2.

### QT-5. Sao lưu và phục hồi

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Sao lưu một skill trước mỗi lần sửa, đặt tên `backup/<slug>_SKILL.md.bak_<ngày>` | Người sửa skill đó | Trước khi sửa | Bản sao lưu theo ngày |
| 2 | Sao lưu toàn bộ thư mục `skills/` ra vị trí ngoài môi trường phiên làm việc (ổ đĩa của Chủ tịch, không phải máy chủ Cowork) | Người quản trị hệ thống skill | Hằng tháng | Bản sao lưu toàn bộ theo tháng |
| 3 | Khi phát hiện mất dữ liệu (skill quay về bản gốc, hoặc bản ghi nói đã sửa nhưng đĩa không có) — đối chiếu bản sao lưu gần nhất, không tự viết lại theo trí nhớ | Người quản trị hệ thống skill | Ngay khi phát hiện | Báo cáo sự cố mất dữ liệu |
| 4 | Phục hồi từ bản sao lưu gần nhất còn hợp lệ, kiểm chứng lại bằng checklist Mục 7.3 | Người quản trị hệ thống skill | Ngay sau bước 3 | Skill đã phục hồi, có ghi vào Mục 11 của skill đó |

### QT-6. Xử lý skill thiếu file thật

Bổ sung tại phiên bản 1.1.0, sau khi rà soát ngày 24/8/2026 phát hiện 46/52 skill từng chỉ tồn tại trong file nén, chưa có mặt thật trong `skills/`, và `quan-ly-khoang-san-nghia-lam` thiếu 15/16 module dù SKILL.md vẫn mô tả như đã có đủ.

| Bước | Nội dung | Người thực hiện | Thời hạn | Hồ sơ đầu ra |
|---|---|---|---|---|
| 1 | Phát hiện — qua QT-3 bước 1, qua báo cáo của người dùng, hoặc qua đối chiếu số file thực tế trên đĩa với số file skill tự mô tả (ví dụ SKILL.md nói "16 module" nhưng thư mục `modules/` chỉ có 1 file) | Người quản trị hệ thống skill | Ngay khi phát hiện | Ghi nhận cụ thể: skill nào, thiếu file/module gì |
| 2 | Chuyển ngay trạng thái skill đó thành **"Tạm đình chỉ"** trong Sổ đăng ký, không chờ khôi phục xong mới đổi | Người quản trị hệ thống skill | Ngay sau bước 1 | `SO-DANG-KY-SKILL.md` cập nhật trạng thái |
| 3 | Ghi lý do cụ thể vào Sổ đăng ký (cột Ghi chú) — thiếu file gì, phát hiện lúc nào, do đâu | Người quản trị hệ thống skill | Ngay sau bước 2 | Dòng ghi chú trong Sổ đăng ký |
| 4 | Khôi phục từ bản sao lưu gần nhất còn hợp lệ (ưu tiên) hoặc viết lại phần thiếu nếu không còn bản sao lưu nào đủ tin cậy | Người phụ trách skill đó, phối hợp người quản trị hệ thống skill | Theo mức độ khẩn cấp của skill | File đã khôi phục/viết lại |
| 5 | Kiểm chứng đủ file — đối chiếu số file, số dòng với mô tả trong SKILL.md, mở đọc lại từng file vừa khôi phục | Người quản trị hệ thống skill | Ngay sau bước 4 | Kết quả kiểm chứng, đúng theo checklist Mục 7.3 |
| 6 | Mở lại trạng thái "Hoạt động" hoặc "Hạn chế dùng" (tùy skill đã đủ 12 mục hay chưa) trong Sổ đăng ký, ghi rõ ngày mở lại | Người quản trị hệ thống skill | Ngay sau bước 5 | `SO-DANG-KY-SKILL.md` cập nhật; Mục 11 của skill đó ghi thêm dòng nhật ký |

**Ghi chú liên kết QT-6 với các quy trình khác:** QT-6 dùng lại toàn bộ QT-5 (sao lưu/phục hồi) ở bước 4, và checklist Mục 7.3 ở bước 5 — không tạo checklist riêng. Cổng chặn số 11 tại Mục 6 áp dụng trực tiếp cho khoảng thời gian giữa bước 2 và bước 6 của QT-6.

---

## 5. SOẠN THẢO VĂN BẢN

Skill quản trị này không sinh văn bản hành chính trình ký — nó phục vụ nội bộ hệ thống skill. Chỉ có 3 loại sản phẩm nội bộ:

1. **Báo cáo rà soát thư viện** — kết quả các bước của QT-3, dùng khi báo cáo Chủ tịch UBND xã tình trạng thư viện skill.
2. **Báo cáo nạp văn bản mới** — kết quả các bước của QT-2, dùng khi xin duyệt danh sách skill cần sửa.
3. **Sổ đăng ký skill** (`SO-DANG-KY-SKILL.md`) — cập nhật thường xuyên theo QT-1 và QT-4.

Địa danh, thể thức trình bày báo cáo (nếu phải trình ký chính thức) áp dụng theo NĐ 30/2020/NĐ-CP như mọi văn bản hành chính khác của xã; còn báo cáo/sổ nội bộ dùng cho nội bộ hệ thống skill không bắt buộc theo thể thức này.

**Bộ văn bản mẫu của lĩnh vực này:** Báo cáo rà soát thư viện; Báo cáo nạp văn bản mới; Sổ đăng ký skill — dùng khi cần báo cáo hoặc xin ý kiến Chủ tịch về tình trạng thư viện.

---

## 6. ⚠️ CỔNG CHẶN — KHÔNG THỰC HIỆN THAY ĐỔI KHI

1. Chưa sao lưu bản hiện tại của skill (hoặc toàn bộ thư mục `skills/` nếu sửa nhiều skill) trước khi bắt đầu sửa.
2. Chưa đọc toàn văn văn bản gốc mà chỉ dựa vào tiêu đề, trích dẫn gián tiếp qua skill khác, hoặc kết quả tra cứu trên web.
3. Văn bản gốc là bản scan chưa được OCR, tức là chưa đọc được nội dung thật của văn bản đó.
4. Chưa xác định rõ văn bản mới bãi bỏ hoặc thay thế những điều khoản, văn bản nào.
5. Định sửa từ 2 skill trở lên trong cùng một đợt mà chưa có danh sách skill được Chủ tịch UBND xã phê duyệt.
6. Chưa biết chắc skill nào là "bản chính" khi phát hiện 2 skill cùng phạm vi — trong trường hợp này dừng lại, báo cáo, không tự chọn.
7. Định xóa hoặc chuyển một skill vào `backup/da-xoa/` mà chưa trích cứu phần nội dung chỉ có ở bản đó theo QT-4 bước 1.
8. Sau khi sửa xong mà chưa kiểm chứng lại trên đĩa (mở đọc lại đoạn vừa ghi, không chỉ dựa vào thông báo "đã lưu thành công").
9. Văn bản dùng làm căn cứ chỉ có bản dự thảo, chưa cấp số hiệu, chưa ghi ngày ban hành — phải chờ bản chính thức.
10. Số hiệu, ngày ban hành trên bản scan bị mờ, đọc không chắc chắn — không được đoán số hiệu.
11. **Không sử dụng skill đang ở trạng thái "Tạm đình chỉ" để trả lời nghiệp vụ; phải báo người quản trị hệ thống skill trước.** Nếu người dùng hỏi một nội dung mà skill phù hợp nhất đang "Tạm đình chỉ" theo QT-6, phải dừng lại, nêu rõ lý do đình chỉ, và báo người quản trị hệ thống skill xử lý theo QT-6 trước khi trả lời — không tự ý dùng tạm nội dung cũ hoặc chuyển sang skill khác không đúng phạm vi để "vẫn có câu trả lời".

**Mặc định khi lưỡng lự:** dừng lại và báo cáo Chủ tịch UBND xã, không tự quyết định.

---

## 7. HỒ SƠ, BIỂU MẪU BẮT BUỘC

### 7.1. Sổ đăng ký skill

Cấu trúc bảng bắt buộc (chi tiết xem phụ lục `SO-DANG-KY-SKILL.md`):

| STT | Tên slug | Khối | Phiên bản | Ngày cập nhật | Số dòng | Số căn cứ ❌ | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|---|---|

**Giải thích cột:** "Số căn cứ ❌" đếm số dòng ở Mục 10 của skill đó đang đánh dấu ❌ (chưa có file gốc) — cột này giúp nhận biết ngay skill nào còn thiếu văn bản gốc mà chưa cần mở file; skill nào chưa có Mục 10 theo đúng khuôn mẫu thì ghi "N/A", không suy đoán ý nghĩa các ký tự ❌ nếu có xuất hiện vì mục đích khác.

**Cột "Trạng thái" — 4 giá trị (thay cho 3 giá trị cũ kể từ phiên bản 1.1.0):**

| Giá trị | Ý nghĩa |
|---|---|
| **Hoạt động** | Đủ file thật, đủ 12 mục theo đúng khuôn mẫu, căn cứ pháp lý còn hiệu lực |
| **Hạn chế dùng** | Dùng được nhưng có căn cứ hết hiệu lực chưa rà xong, hoặc thiếu mục so với khuôn mẫu 12 mục |
| **Tạm đình chỉ** | Thiếu file thật, thiếu module, hoặc căn cứ lõi đã bị thay thế — xử lý theo QT-6, không dùng để trả lời nghiệp vụ (xem cổng chặn số 11 tại Mục 6) |
| **Lưu trữ** | Đã hợp nhất hoặc thay thế bởi skill khác, giữ lại trong `backup/`, không còn dùng |

### 7.2. Checklist toàn vẹn một skill (10 điểm)

Mỗi điểm dưới đây kết luận theo một trong hai cách: **"đạt"**, hoặc **"không áp dụng — lý do: …"** khi điểm đó không có ý nghĩa với một skill đặc biệt (ví dụ skill quản trị nội bộ không viện dẫn VBQPPL thì điểm 6 không áp dụng theo đúng nghĩa "bảng căn cứ pháp lý"). Không được bỏ trống hoặc ghi "không đạt" chung chung mà không nêu lý do.

1. Frontmatter hợp lệ, có đủ trường `name` và `description` — đạt, hoặc ghi rõ lý do không áp dụng.
2. Tên thư mục khớp với trường `name` trong frontmatter — đạt, hoặc ghi rõ lý do không áp dụng.
3. Tên file đúng là `SKILL.md` — đạt, hoặc ghi rõ lý do không áp dụng.
4. Có đủ 12 mục theo khuôn mẫu `KHUON-MAU-SKILL-NGHIA-LAM.md` — đạt, hoặc ghi rõ lý do không áp dụng.
5. Mục 6 (cổng chặn) có tối thiểu 8 trường hợp cụ thể của lĩnh vực, không dùng nguyên văn ví dụ trong khuôn mẫu — đạt, hoặc ghi rõ lý do không áp dụng.
6. Mục 10 — mọi căn cứ đều ghi đủ số hiệu, ngày ban hành, ngày hiệu lực, và trạng thái xác minh (✅/⚠️/❌) — đạt, hoặc ghi rõ lý do không áp dụng (ví dụ: skill quản trị nội bộ không viện dẫn VBQPPL, Mục 10 thay bằng "Chuẩn nội bộ áp dụng").
7. Mục 11 có ít nhất một dòng nhật ký cập nhật — đạt, hoặc ghi rõ lý do không áp dụng.
8. Không còn câu khẳng định vượt thẩm quyền cấp xã — đạt, hoặc ghi rõ lý do không áp dụng.
9. `description` dài 600–900 ký tự, có từ khóa đặc thù Nghệ An và Nghĩa Lâm — đạt, hoặc ghi rõ lý do không áp dụng (ví dụ: skill quản trị nội bộ không gắn với địa danh hay văn bản cấp tỉnh nào, nên không có từ khóa đặc thù Nghệ An).
10. Độ dài toàn skill trong khoảng 250–500 dòng (vượt quá thì đã tách module con) — đạt, hoặc ghi rõ lý do không áp dụng.

### 7.3. Checklist kiểm chứng sau khi sửa

- Tìm số hiệu văn bản mới trong file vừa sửa — xác nhận có xuất hiện, đếm số lần xuất hiện.
- So sánh số dòng trước và sau khi sửa — chênh lệch phải khớp với nội dung đã thêm/bớt.
- Mở đọc lại đúng đoạn vừa ghi trên đĩa — không suy đoán qua thông báo của công cụ.

---

## 8. CÂU LỆNH MẪU (giao việc quản trị)

- "Rà soát toàn thư viện skill, liệt kê những skill còn viện dẫn ………, chỉ báo cáo, không tự sửa."
- "Kiểm tra tính toàn vẹn của skill `………` theo checklist 10 điểm, báo cáo từng điểm đạt hay chưa đạt."
- "So sánh Sổ đăng ký skill với thực tế trên đĩa, chỉ ra chỗ nào bản ghi nói khác với file thật."
- "Trước khi sửa skill `………`, sao lưu bản hiện tại vào `backup/` theo đúng quy trình QT-5, sau đó báo lại đường dẫn bản sao lưu."
- "Đối chiếu hai skill `………` và `………`, xác định có trùng phạm vi hay không, đề xuất phương án phân định ranh giới — chưa tự sửa."
- "Lập danh sách skill bị ảnh hưởng nếu văn bản `………` thay thế văn bản `………`, dừng lại xin duyệt trước khi sửa."
- "Cập nhật Sổ đăng ký skill sau khi tạo xong skill mới `………`, ghi đúng số dòng và ngày cập nhật đọc được từ file thật."

---

## 9. TÌNH HUỐNG KHÓ VÀ CÁCH XỬ LÝ AN TOÀN

Năm tình huống dưới đây đều là dạng sự cố đã từng xảy ra thật hoặc có nguy cơ cao xảy ra trong quá trình xây dựng thư viện skill, không phải tình huống giả định.

**Tình huống 1:** Bản ghi hội thoại của phiên làm việc trước ghi "đã tích hợp văn bản X vào skill Y", nhưng mở file trên đĩa không thấy nội dung đó.
**Rủi ro:** Nếu tin theo bản ghi mà không kiểm tra lại, Chủ tịch có thể dẫn chiếu một nội dung thực ra chưa từng được ghi vào skill.
**Phương án an toàn nhất:** Luôn coi bản ghi hội thoại là chưa xác thực cho đến khi mở file thật và tìm thấy nội dung đó. Nếu không thấy, ghi nhận đây là trường hợp "bản ghi nói một đằng, đĩa một nẻo" (sự cố 2), báo cáo và làm lại từ đầu theo QT-1 hoặc QT-2.

**Tình huống 2:** Hai skill khác nhau đưa ra kết luận khác nhau về cùng một thẩm quyền của UBND xã.
**Rủi ro:** Nếu không phát hiện, người dùng có thể được trả lời hai kết quả trái ngược nhau tùy vào skill nào được gọi.
**Phương án an toàn nhất:** Không tự chọn skill nào đúng. Báo cáo Chủ tịch UBND xã cả hai nội dung kèm số hiệu văn bản mỗi bên dẫn chiếu, đề nghị xác minh lại văn bản gốc trước khi quyết định skill nào là bản chính.

**Tình huống 3:** Văn bản mới ghi đè tạm thời một nghị định đang có hiệu lực, chỉ áp dụng trong một khoảng thời gian nhất định.
**Rủi ro:** Nếu sửa thẳng vào nội dung gốc của skill, khi hết thời hạn áp dụng tạm thời mà quên khôi phục, skill sẽ sai theo hướng ngược lại.
**Phương án an toàn nhất:** Ghi bổ sung dưới dạng "áp dụng tạm thời từ ngày … đến ngày …, căn cứ văn bản …", không xóa nội dung gốc. Đặt lịch nhắc rà soát lại đúng thời điểm hết hạn áp dụng tạm thời.

**Tình huống 4:** Một skill đã vượt quá 500 dòng, cần tách module con.
**Rủi ro:** Nếu tách không cẩn thận, có thể làm mất liên kết nội dung hoặc trùng lặp giữa SKILL.md và module con.
**Phương án an toàn nhất:** Theo đúng mô hình đã áp dụng cho `quan-ly-khoang-san-nghia-lam` — SKILL.md giữ vai trò điều phối, chỉ dẫn tới từng module; nội dung chi tiết chuyển hẳn vào module, không để trùng ở cả hai nơi; ghi bảng định tuyến module trong SKILL.md.

**Tình huống 5:** Văn bản gốc chỉ có bản scan mờ, số hiệu hoặc ngày ban hành đọc không chắc chắn.
**Rủi ro:** Nếu đoán số hiệu để kịp tiến độ, căn cứ ghi vào skill có thể sai hoàn toàn, ảnh hưởng đến giá trị pháp lý của skill chuyên ngành sử dụng căn cứ đó.
**Phương án an toàn nhất:** Không đoán. Đánh dấu ❌ tại Mục 10 của skill liên quan kèm ghi chú "số hiệu/ngày đọc không chắc từ bản scan, cần bổ sung bản rõ hơn", và liệt kê vào danh sách dữ liệu cần bổ sung.

---

## 10. CHUẨN NỘI BỘ ÁP DỤNG

Skill này **không viện dẫn văn bản quy phạm pháp luật**. Đây là skill quản trị nội bộ, các chuẩn dưới đây là chuẩn nội bộ do Chủ tịch UBND xã Nghĩa Lâm ban hành để điều hành công tác xây dựng thư viện skill, **không phải văn bản pháp luật**, không dùng để dẫn chiếu trong bất kỳ văn bản hành chính trình ký nào.

| Chuẩn nội bộ | Nơi lưu | Vai trò | Trạng thái |
|---|---|---|---|
| Khuôn mẫu chuẩn viết skill xã Nghĩa Lâm (12 mục) | `chuan/KHUON-MAU-SKILL-NGHIA-LAM.md` | Quy định cấu trúc bắt buộc cho mọi skill | ✅ Đã đọc toàn văn |
| Danh mục skill cần tạo cấp xã | `chuan/danh-muc-skill-can-tao-cap-xa.md` | Bản đồ chức năng 8 khối, danh sách 27 skill cần tạo, lộ trình 7 đợt | ✅ Đã đọc toàn văn |
| Hướng dẫn chung của dự án (Project Instructions) | Cấu hình dự án Cowork | Quy tắc bắt buộc về ngôn ngữ, nơi lưu file, sao lưu, không bịa dữ liệu | ✅ Đã đọc toàn văn |
| Bộ câu lệnh giao việc Cowork cho quản trị skill | Mục 8 của chính skill này | Mẫu câu lệnh chuẩn hóa khi giao việc rà soát/sửa skill | ✅ Đã đọc toàn văn (tự tạo trong skill này) |

---

## 11. NHẬT KÝ CẬP NHẬT

| Ngày | Phiên bản | Nội dung thay đổi | Văn bản đã tích hợp |
|---|---|---|---|
| 24/8/2026 | 1.0.0 | Tạo mới theo dàn ý `chuan/dan-y-quan-tri-bo-skill-xa.md` | Không có văn bản pháp luật |
| 24/8/2026 | 1.1.0 | Phát hiện 46/52 skill chưa giải nén vào `skills/` (chỉ nằm trong `outputs/don-trung-lap-20260824.zip`) và `quan-ly-khoang-san-nghia-lam` thiếu 15/16 module — đã giải nén đủ 53 skill và đủ 16 module. Bổ sung QT-6 "Xử lý skill thiếu file thật" tại Mục 4; bổ sung cổng chặn số 11 tại Mục 6; sửa lời văn checklist Mục 7.2 thành "đạt, hoặc ghi rõ lý do không áp dụng"; bổ sung cột Trạng thái (4 giá trị) và cột Ghi chú vào mẫu Sổ đăng ký tại Mục 7.1; lập lại toàn bộ `SO-DANG-KY-SKILL.md` từ đầu, đọc thật cả 53 skill | Không có văn bản pháp luật |

---

## PHỤ LỤC ĐI KÈM

Hai phụ lục dưới đây nằm cùng thư mục với skill này (`skills/quan-tri-bo-skill-xa/`), được khởi tạo cùng lúc với SKILL.md:

- **`SO-DANG-KY-SKILL.md`** — Sổ đăng ký skill theo đúng cấu trúc Mục 7.1 (đã có cột Trạng thái 4 giá trị và cột Ghi chú từ phiên bản 1.1.0), lập lại từ đầu ngày 24/8/2026 sau khi giải nén đủ 53 skill, đọc thật từng thư mục để lấy tên slug, số dòng và các trường phiên bản/ngày cập nhật (nếu có trong frontmatter); nơi nào không xác định được từ file thì để "………", không suy đoán.
- **`DANH-SACH-CAN-CU-HET-HIEU-LUC.md`** — danh sách khởi tạo 11 nhóm văn bản đã biết là hết hiệu lực hoặc đã có thay đổi thẩm quyền liên quan, dùng làm danh mục đối chiếu khi thực hiện QT-3 bước 2.

Cả hai phụ lục là tài liệu sống — cập nhật thường xuyên theo QT-1, QT-2, QT-3, QT-4, không phải viết một lần rồi để nguyên.

---

## 12. RANH GIỚI VỚI SKILL KHÁC

| Nếu câu hỏi về | Chuyển sang skill |
|---|---|
| Công tác Đảng (tổ chức đảng viên, kiểm tra giám sát, văn bản Đảng, đại hội…) | Các skill khối A (đang xây dựng theo lộ trình) |
| Hoạt động HĐND (kỳ họp, giám sát, nghị quyết HĐND) | Các skill khối B (đang xây dựng theo lộ trình) |
| Điều hành UBND, nội vụ, hành chính, cải cách hành chính, chuyển đổi số | `dieu-hanh-ubnd-xa`, `cchc-chuyen-doi-so-xa`, `chuyen-doi-so-xa`, `bo-may-phong-chuyen-mon-xa`, `quan-ly-can-bo-cong-chuc-xa` và các skill khối C khác |
| Kinh tế, tài chính - ngân sách, đầu tư công, đất đai, xây dựng, khoáng sản | `tai-chinh-ngan-sach-xa`, `dau-tu-cong-xa`, `dat-dai-xa`, `cap-phep-xay-dung-xa`, `quy-hoach-xay-dung-xa`, `quan-ly-khoang-san-nghia-lam` và các skill khối D khác |
| Văn hóa - xã hội (giáo dục, y tế, lao động, hộ nghèo, bảo trợ xã hội…) | Các skill khối E |
| Nội chính, quốc phòng - an ninh, tư pháp - hộ tịch | `an-ninh-trat-tu-xa`, `tu-phap-ho-tich-xa`, `tiep-cong-dan-khieu-nai-to-cao` và các skill khối F khác |
| MTTQ và các đoàn thể | Các skill khối G (đang xây dựng theo lộ trình) |
| Soạn thảo/thẩm định văn bản hành chính, lưu trữ | `tham-dinh-van-ban-ubnd-xa`, `van-thu-luu-tru-xa` |
| Bất kỳ nội dung nào không thuộc quản trị vòng đời skill | Không dùng skill này — chuyển sang skill chuyên ngành tương ứng nêu trên |
