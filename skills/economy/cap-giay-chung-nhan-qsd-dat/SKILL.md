---
name: cap-giay-chung-nhan-qsd-dat
description: "Hỗ trợ thẩm định hồ sơ cấp Giấy chứng nhận quyền sử dụng đất tại xã Nghĩa Lâm. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: cấp giấy chứng nhận, GCNQSDĐ, sổ đỏ, đăng ký đất đai lần đầu, nguồn gốc đất, hiện trạng đất, xác minh đất, biên bản kiểm tra đất, tranh chấp đất, ranh giới thửa đất, đất ở, đất vườn ao, đất lâm nghiệp, chuyển nhượng đất, thừa kế đất, tặng cho đất, cấp đổi, cấp lại, đính chính, thu hồi giấy chứng nhận, chuyển mục đích sử dụng đất, tiền sử dụng đất, nghĩa vụ tài chính đất đai, miễn giảm tiền sử dụng đất, người có công GCN. Cũng kích hoạt với: GCN, sổ đỏ, cấp lần đầu, nguồn gốc đất, biên bản đất, tranh chấp đất, thửa đất, đất ở, đất nông nghiệp, chuyển nhượng, thừa kế, cấp đổi, cấp lại, đính chính, thu hồi GCN, chuyển mục đích, CLN sang ONT, Điều 137 138 139 140 Luật ĐĐ 2024, NĐ 151/2025, NĐ 101/2024, NĐ 102/2024, VB 51/VBHN-BNNMT, QĐ 1942 UBND Nghệ An, QĐ 676, bảo vệ Chủ tịch ký, hồ sơ thẩm định GCN, CC địa chính, PVHCC đất đai."
---


## v0.8 Migration Guard

- Purpose: operate only within đăng ký đất đai và cấp giấy chứng nhận workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.


## 1. Mục tiêu của Skill

Skill này được sử dụng để:

- Rà soát, thẩm định hồ sơ đăng ký đất đai, tài sản gắn liền với đất, cấp Giấy chứng nhận lần đầu.
- Kiểm tra điều kiện cấp Giấy chứng nhận đối với hộ gia đình, cá nhân, cộng đồng dân cư, người gốc Việt Nam định cư ở nước ngoài.
- Kiểm tra hồ sơ xác định lại diện tích đất ở, đính chính, cấp đổi, cấp lại, thu hồi Giấy chứng nhận đã cấp không đúng quy định nếu thuộc quy trình cấp xã hoặc có trách nhiệm phối hợp của UBND xã.
- Kiểm tra nguồn gốc đất, quá trình sử dụng đất, hiện trạng sử dụng đất, ranh giới, tranh chấp, quy hoạch, nghĩa vụ tài chính và các rủi ro trước khi trình Chủ tịch UBND xã ký hoặc trước khi UBND xã xác nhận hồ sơ.
- Soạn văn bản giao việc, phiếu kiểm tra, biên bản xác minh, báo cáo thẩm định, công văn xin ý kiến Sở Nông nghiệp và Môi trường/Văn phòng đăng ký đất đai khi hồ sơ phức tạp.
- Bảo vệ an toàn pháp lý cho Chủ tịch UBND xã, tránh ký xác nhận/cấp Giấy chứng nhận khi hồ sơ chưa đủ điều kiện, có tranh chấp hoặc vượt thẩm quyền.

---

## 2. Khi nào sử dụng Skill này

Áp dụng khi người dùng yêu cầu:

- Thẩm định hồ sơ cấp Giấy chứng nhận quyền sử dụng đất lần đầu.
- Rà soát hồ sơ đất có giấy tờ hoặc không có giấy tờ.
- Xác minh nguồn gốc, hiện trạng, quá trình sử dụng đất.
- Kiểm tra hồ sơ đề nghị cấp GCN đối với đất ở, đất vườn ao, đất nông nghiệp, đất lâm nghiệp, đất cộng đồng dân cư.
- Kiểm tra hồ sơ có chuyển nhượng viết tay, thừa kế, tặng cho, chia tách, chuyển mục đích, cấp sai, cấp thiếu diện tích.
- Kiểm tra hồ sơ có vi phạm đất đai: lấn chiếm, sử dụng sai mục đích, xây dựng trái phép trên đất nông nghiệp, tranh chấp, kê biên, chồng lấn ranh giới.
- Soạn văn bản yêu cầu Phòng Kinh tế/công chức địa chính rà soát hồ sơ.
- Soạn công văn xin ý kiến Văn phòng đăng ký đất đai, Sở Nông nghiệp và Môi trường.
- Kiểm tra dự thảo quyết định/công văn liên quan cấp Giấy chứng nhận.

Từ khóa kích hoạt:

```text
cấp giấy chứng nhận, GCNQSDĐ, sổ đỏ, đăng ký đất đai, cấp lần đầu, nguồn gốc đất, hiện trạng đất, xác minh đất, biên bản kiểm tra đất, tranh chấp đất, ranh giới thửa đất, thửa đất, đất ở, đất vườn ao, đất lâm nghiệp, chuyển nhượng đất, thừa kế đất, tặng cho đất, cấp đổi, cấp lại, đính chính, thu hồi giấy chứng nhận, điều 137, 138, 139, 140 Luật Đất đai 2024, Nghị định 151/2025
```

---

## 3. Hệ căn cứ bắt buộc

Khi xử lý hồ sơ phải đối chiếu theo thứ tự:

### 3.0. Văn bản ưu tiên số 01 khi kiểm tra thẩm quyền và quy trình

**Ưu tiên áp dụng trước tiên: Văn bản hợp nhất số 51/VBHN-BNNMT của Bộ Nông nghiệp và Môi trường về Nghị định quy định phân định thẩm quyền của chính quyền địa phương 02 cấp, phân quyền, phân cấp trong lĩnh vực đất đai.**

Khi thẩm định hồ sơ đất đai thuộc cấp xã, trước khi dùng từng nghị định riêng lẻ, phải kiểm tra theo Văn bản hợp nhất số 51/VBHN-BNNMT để bảo đảm đã cập nhật các nội dung được sửa đổi, bổ sung, đính chính từ Nghị định số 151/2025/NĐ-CP, Nghị định số 226/2025/NĐ-CP, Nghị định số 49/2026/NĐ-CP và các văn bản có liên quan.

Nguyên tắc áp dụng:

1. Nếu nội dung trong Skill, mẫu cũ hoặc dự thảo văn bản còn viện dẫn riêng Nghị định số 151/2025/NĐ-CP nhưng chưa cập nhật nội dung sửa đổi, bổ sung, phải ưu tiên rà lại theo Văn bản hợp nhất số 51/VBHN-BNNMT.
2. Khi kiểm tra thẩm quyền cấp xã, phải ưu tiên đối chiếu các nhóm việc: giao đất, cho thuê đất, cho phép chuyển mục đích sử dụng đất, công nhận quyền sử dụng đất, xác định lại diện tích đất ở, cấp Giấy chứng nhận hoặc xác nhận thay đổi sau quyết định cấp xã, chỉnh lý hồ sơ địa chính, hồ sơ chuyển tiếp và nghĩa vụ tài chính.
3. Nếu Văn bản hợp nhất số 51/VBHN-BNNMT và văn bản cũ có cách hiểu khác nhau, không tham mưu ký ngay; phải báo cáo rõ điểm vướng và xin ý kiến Sở Nông nghiệp và Môi trường, Văn phòng đăng ký đất đai hoặc cơ quan có thẩm quyền.
4. Khi soạn báo cáo thẩm định, tờ trình, quyết định hoặc công văn xin ý kiến, phần căn cứ pháp lý phải thể hiện Văn bản hợp nhất số 51/VBHN-BNNMT ở vị trí ưu tiên trước các nghị định hợp nhất, sau Luật Đất đai và các luật có liên quan.
5. Không dùng văn bản, quy trình, mẫu biểu cũ nếu đã có nội dung được Văn bản hợp nhất số 51/VBHN-BNNMT hoặc văn bản mới hơn thay thế, sửa đổi, bổ sung.

Mẫu cảnh báo bắt buộc:

```text
Chưa đủ cơ sở trình Chủ tịch UBND xã ký vì hồ sơ/dự thảo chưa đối chiếu Văn bản hợp nhất số 51/VBHN-BNNMT - văn bản ưu tiên khi kiểm tra thẩm quyền, trình tự, thủ tục lĩnh vực đất đai theo mô hình chính quyền địa phương 02 cấp. Đề nghị Phòng Kinh tế rà soát, cập nhật căn cứ trước khi trình.
```


### 3.1. Luật và nghị định Trung ương

- Luật Đất đai số 31/2024/QH15.
- Luật Tổ chức chính quyền địa phương số 72/2025/QH15.
- Nghị định số 151/2025/NĐ-CP ngày 12/6/2025 về phân định thẩm quyền của chính quyền địa phương 02 cấp, phân quyền, phân cấp trong lĩnh vực đất đai.
- Nghị định số 101/2024/NĐ-CP về điều tra cơ bản đất đai, đăng ký, cấp Giấy chứng nhận và hệ thống thông tin đất đai.
- Nghị định số 102/2024/NĐ-CP quy định chi tiết thi hành một số điều của Luật Đất đai.
- Nghị định số 103/2024/NĐ-CP về tiền sử dụng đất, tiền thuê đất nếu hồ sơ phát sinh nghĩa vụ tài chính.
- Nghị định số 291/2025/NĐ-CP ngày 06/11/2025 sửa đổi, bổ sung Nghị định số 103/2024/NĐ-CP và Nghị định số 104/2024/NĐ-CP, đặc biệt nguyên tắc miễn, giảm tiền sử dụng đất đối với hộ gia đình, cá nhân là người nghèo, người dân tộc thiểu số.
- Nghị định số 104/2024/NĐ-CP về Quỹ phát triển đất nếu có liên quan.
- Quyết định số 2304/QĐ-BNNMT ngày 23/6/2025 của Bộ Nông nghiệp và Môi trường về công bố thủ tục hành chính lĩnh vực đất đai.
- Các Quyết định công bố, sửa đổi, bổ sung thủ tục hành chính lĩnh vực đất đai của Bộ Nông nghiệp và Môi trường sau thời điểm 23/6/2025 nếu có.
- Thông tư số 26/2024/TT-BTNMT ngày 26/11/2024 về kỹ thuật đo đạc lập bản đồ địa chính.
- Các thông tư, văn bản hướng dẫn của Bộ Nông nghiệp và Môi trường về biểu mẫu, hồ sơ địa chính, cơ sở dữ liệu đất đai, đăng ký đất đai, cấp Giấy chứng nhận.

### 3.2. Quy định của tỉnh Nghệ An

- Quyết định số 1942/QĐ-UBND ngày 28/6/2025 của UBND tỉnh Nghệ An về công bố danh mục thủ tục hành chính lĩnh vực đất đai thuộc phạm vi quản lý của Sở Nông nghiệp và Môi trường, UBND cấp xã trên địa bàn tỉnh Nghệ An.
- Quyết định số 64/QĐ-UBND ngày 09/01/2026 của UBND tỉnh Nghệ An về phê duyệt danh sách thôn vùng đồng bào dân tộc thiểu số và miền núi, thôn đặc biệt khó khăn, xã/phường khu vực I, II, III giai đoạn 2026-2030; trong Skill này chỉ nhập, chỉ áp dụng dữ liệu liên quan xã Nghĩa Lâm tại Mục 67, trang 40.
- Quy định của UBND tỉnh Nghệ An về diện tích tối thiểu được tách thửa, hợp thửa nếu hồ sơ có tách/hợp thửa.
- Bảng giá đất, hệ số điều chỉnh giá đất, quy định thu nghĩa vụ tài chính của tỉnh Nghệ An nếu hồ sơ phát sinh nghĩa vụ tài chính.
- Quy định phân cấp, ủy quyền của UBND tỉnh Nghệ An cho UBND cấp xã, Chủ tịch UBND cấp xã trong lĩnh vực đất đai.
- Hướng dẫn của Sở Nông nghiệp và Môi trường tỉnh Nghệ An, Văn phòng đăng ký đất đai tỉnh Nghệ An, Chi nhánh Văn phòng đăng ký đất đai khu vực.
- Quy hoạch, kế hoạch sử dụng đất, quy hoạch xây dựng, quy hoạch nông thôn, quy hoạch chung xã Nghĩa Lâm đã được phê duyệt.

### 3.3. Hồ sơ nội bộ xã Nghĩa Lâm

- Quy chế làm việc của UBND xã Nghĩa Lâm.
- Quyết định phân công nhiệm vụ Chủ tịch, các Phó Chủ tịch, Trưởng phòng Kinh tế, công chức địa chính.
- Quy chế phối hợp giữa Phòng Kinh tế, Trung tâm Phục vụ hành chính công, Văn phòng HĐND và UBND xã, các xóm.
- Sổ địa chính, sổ mục kê, bản đồ địa chính, bản đồ đo đạc bổ sung, hồ sơ 299, hồ sơ cấp GCN cũ nếu có.
- Biên bản họp xóm, xác nhận xóm, ý kiến hộ giáp ranh, biên bản kiểm tra hiện trạng, biên bản xác minh nguồn gốc đất.
- Hồ sơ khiếu nại, tranh chấp, phản ánh nếu có.

---

## 4. Nguyên tắc thẩm định bắt buộc

### 4.1. Không thẩm định “qua loa” theo đơn

Mọi hồ sơ cấp GCN phải kiểm tra đủ 06 trục:

1. Chủ thể sử dụng đất.
2. Nguồn gốc sử dụng đất.
3. Quá trình sử dụng đất.
4. Hiện trạng sử dụng đất.
5. Phù hợp quy hoạch, kế hoạch sử dụng đất.
6. Tình trạng tranh chấp, vi phạm, nghĩa vụ tài chính.

### 4.2. Không ký khi chưa rõ thẩm quyền

Nếu chưa xác định rõ hồ sơ thuộc thẩm quyền Chủ tịch UBND xã, UBND xã, Văn phòng đăng ký đất đai, Chi nhánh Văn phòng đăng ký đất đai, Sở Nông nghiệp và Môi trường hoặc UBND tỉnh thì phải cảnh báo.

Mẫu cảnh báo:

```text
Chưa đủ cơ sở để tham mưu Chủ tịch UBND xã ký hoặc xác nhận hồ sơ. Cần làm rõ thẩm quyền giải quyết theo Nghị định số 151/2025/NĐ-CP, Quyết định số 2304/QĐ-BNNMT và Quyết định số 1942/QĐ-UBND của UBND tỉnh Nghệ An trước khi xử lý tiếp.
```

### 4.3. Không kết luận quyền sử dụng đất nếu có tranh chấp

Nếu có tranh chấp ranh giới, tranh chấp quyền sử dụng đất, phản ánh của hộ giáp ranh, đơn khiếu nại, kê biên, thế chấp, chồng lấn hoặc có dấu hiệu vi phạm thì chưa tham mưu cấp GCN.

Mẫu cảnh báo:

```text
Hồ sơ có dấu hiệu tranh chấp/chưa rõ ranh giới/chưa đủ cơ sở xác định người sử dụng đất hợp pháp. Chưa nên tham mưu cấp Giấy chứng nhận. Cần tổ chức xác minh, hòa giải hoặc hướng dẫn giải quyết tranh chấp theo thẩm quyền trước khi tiếp tục thủ tục.
```

### 4.4. Không hợp thức hóa vi phạm đất đai

Nếu phát hiện lấn chiếm, sử dụng sai mục đích, hủy hoại đất, xây dựng trái phép trên đất nông nghiệp, chuyển nhượng trái pháp luật, tự ý tách thửa, tự ý chuyển mục đích thì phải cảnh báo và yêu cầu xử lý vi phạm trước khi xem xét cấp GCN.

Mẫu cảnh báo:

```text
Hồ sơ có dấu hiệu vi phạm pháp luật đất đai. Cần giao công chức địa chính kiểm tra, lập biên bản, tham mưu xử lý vi phạm theo thẩm quyền trước khi xem xét điều kiện cấp Giấy chứng nhận.
```

### 4.5. Phải lưu được hồ sơ bảo vệ Chủ tịch UBND xã

Trước khi trình Chủ tịch ký, hồ sơ phải có:

- Báo cáo thẩm định/đề xuất của Phòng Kinh tế hoặc công chức địa chính.
- Biên bản kiểm tra hiện trạng.
- Biên bản xác minh nguồn gốc, quá trình sử dụng đất.
- Ý kiến xóm.
- Ý kiến hộ giáp ranh nếu cần.
- Kết quả đối chiếu quy hoạch.
- Kết quả xác minh tranh chấp/không tranh chấp.
- Phiếu chuyển nghĩa vụ tài chính, thông báo hoàn thành nghĩa vụ tài chính nếu thuộc trường hợp phải thực hiện nghĩa vụ tài chính.
- Dự thảo văn bản/GCN/quyết định hoặc phiếu trình.
- **Phiếu kiểm soát quá trình giải quyết hồ sơ theo mã hồ sơ của Bộ phận tiếp nhận và trả kết quả/Trung tâm PVHCC xã**, thể hiện đầy đủ thời gian tiếp nhận, chuyển xử lý, thẩm định, trình ký, trả kết quả; người xử lý, người kiểm tra, người trình, người ký, người trả kết quả phải ký/ghi rõ họ tên theo từng khâu.

Nếu thiếu Phiếu kiểm soát quá trình giải quyết hồ sơ hoặc Phiếu không thể hiện rõ thời gian, trách nhiệm, chữ ký của các cá nhân liên quan thì chưa đủ điều kiện trình Chủ tịch/Phó Chủ tịch UBND xã ký.

---

## 5. Phân loại hồ sơ trước khi xử lý

Khi nhận hồ sơ, phải phân loại ngay:

| Nhóm hồ sơ | Cách xử lý |
|---|---|
| Cấp GCN lần đầu có giấy tờ về quyền sử dụng đất | Đối chiếu Điều 137 Luật Đất đai 2024 và hồ sơ gốc |
| Cấp GCN lần đầu không có giấy tờ | Đối chiếu điều kiện sử dụng ổn định, không tranh chấp, phù hợp quy hoạch, thời điểm sử dụng đất |
| Đất được giao không đúng thẩm quyền | Đối chiếu Điều 140 Luật Đất đai 2024, thời điểm giao đất, nghĩa vụ tài chính, vi phạm nếu có |
| Đất có nhà ở, công trình | Kiểm tra giấy tờ về tài sản gắn liền với đất, sơ đồ nhà ở/công trình, thời điểm tạo lập |
| Đất có diện tích tăng thêm | Kiểm tra nguồn gốc phần tăng thêm, ranh giới, bản đồ, trích đo, tranh chấp |
| Đất chuyển nhượng viết tay | Kiểm tra thời điểm chuyển nhượng, bên chuyển quyền, bên nhận quyền, giấy tờ kèm theo, có tranh chấp không |
| Đất thừa kế | Kiểm tra văn bản thừa kế, hàng thừa kế, di chúc, văn bản phân chia di sản, tranh chấp di sản |
| Đất lâm nghiệp/nông nghiệp | Kiểm tra nguồn gốc giao đất, hiện trạng sử dụng, quy hoạch, chuyển nhượng, chủ thể đang sử dụng thực tế |
| Cấp đổi/cấp lại/đính chính | Kiểm tra GCN đã cấp, lý do cấp đổi/cấp lại/đính chính, cơ quan có trách nhiệm chính |
| Hồ sơ đang có khiếu nại/tranh chấp | Tạm dừng tham mưu cấp, chuyển quy trình xác minh/hòa giải/giải quyết tranh chấp |

---

## 6. Quy trình thẩm định hồ sơ cấp GCN lần đầu cấp xã

### Bước 1. Tiếp nhận và kiểm tra thành phần hồ sơ

Cần kiểm tra:

- Đơn đăng ký đất đai, tài sản gắn liền với đất theo mẫu hiện hành.
- Giấy tờ về quyền sử dụng đất, nếu có.
- Giấy tờ nhân thân/cư trú/chủ thể.
- Giấy tờ về tài sản gắn liền với đất, nếu đăng ký tài sản.
- Sơ đồ nhà ở, công trình xây dựng nếu có.
- Giấy tờ về thừa kế, tặng cho, chuyển nhượng, phân chia tài sản nếu có.
- Giấy tờ xử lý vi phạm, nộp phạt, khắc phục hậu quả nếu hồ sơ có vi phạm.
- Văn bản ủy quyền nếu nộp qua người đại diện.
- Mảnh trích đo hoặc trích lục bản đồ địa chính nếu cần.

Nếu thiếu hồ sơ, phải yêu cầu bổ sung bằng văn bản/phiếu yêu cầu, không xử lý bằng chỉ đạo miệng.

### Bước 2. Kiểm tra chủ thể sử dụng đất

Làm rõ:

- Người đứng đơn là ai?
- Là cá nhân, hộ gia đình, vợ chồng, cộng đồng dân cư hay người đại diện?
- Có đúng người đang sử dụng đất thực tế không?
- Có đồng sở hữu, đồng thừa kế, thành viên hộ gia đình có chung quyền sử dụng đất không?
- Có tranh chấp giữa các thành viên gia đình không?
- Có người vắng mặt, chết, mất năng lực hành vi, đi làm xa, chuyển cư trú không?
- Có ủy quyền hợp lệ không?

### Bước 3. Xác minh nguồn gốc đất

Phải xác định:

- Đất do cha ông để lại, khai hoang, nhận chuyển nhượng, được giao, được cấp, nhận thừa kế, nhận tặng cho hay lấn chiếm?
- Thời điểm bắt đầu sử dụng.
- Quá trình sử dụng liên tục hay gián đoạn.
- Có giấy tờ theo Điều 137 Luật Đất đai 2024 không?
- Nếu không có giấy tờ, có đủ điều kiện theo quy định về sử dụng ổn định, không tranh chấp, phù hợp quy hoạch không?
- Có thuộc trường hợp giao đất không đúng thẩm quyền không?
- Có nghĩa vụ tài chính chưa thực hiện không?

### Bước 4. Kiểm tra hiện trạng

Phải kiểm tra thực địa:

- Vị trí thửa đất.
- Diện tích thực tế.
- Ranh giới sử dụng.
- Loại đất đang sử dụng.
- Tài sản trên đất.
- Công trình xây dựng có phù hợp mục đích sử dụng đất không.
- Có lấn đường, mương, đất công, đất hành lang, đất nghĩa trang, đất rừng, đất thủy lợi, đất giao thông không.
- Có xây dựng trái phép, sử dụng sai mục đích không.
- Có thay đổi ranh giới so với bản đồ/sổ địa chính không.

Người dẫn đạc, công chức địa chính, trưởng xóm/người am hiểu địa bàn phải tham gia xác định, ghi nhận ranh giới, tình trạng tranh chấp nếu có.

### Bước 5. Kiểm tra quy hoạch, kế hoạch sử dụng đất

Phải đối chiếu:

- Quy hoạch sử dụng đất.
- Kế hoạch sử dụng đất.
- Quy hoạch xây dựng, quy hoạch chung xã, quy hoạch nông thôn.
- Hành lang giao thông, thủy lợi, điện, sông suối, hồ đập, di tích, đất quốc phòng an ninh nếu có.
- Khu vực cấm, hạn chế cấp GCN hoặc cần xin ý kiến cơ quan chuyên ngành.

### Bước 6. Kiểm tra tranh chấp, khiếu nại, kê biên, thế chấp

Phải xác minh:

- Có đơn tranh chấp không?
- Có ý kiến hộ giáp ranh không thống nhất không?
- Có đang hòa giải không?
- Có quyết định/bản án liên quan không?
- Có kê biên thi hành án không?
- Có thế chấp, bảo lãnh, góp vốn, tranh chấp thừa kế không?
- Có chồng lấn đất công/đất hộ khác không?

### Bước 7. Kiểm tra nghĩa vụ tài chính

Nếu thuộc trường hợp phải thực hiện nghĩa vụ tài chính, phải:

- Lập/gửi phiếu chuyển thông tin nghĩa vụ tài chính theo mẫu hiện hành.
- Chờ thông báo của cơ quan thuế.
- Chỉ trình ký/cấp GCN sau khi có chứng từ hoàn thành nghĩa vụ tài chính hoặc thuộc diện được miễn/ghi nợ theo quy định.

### Bước 8. Hoàn thiện báo cáo thẩm định và trình ký

Báo cáo thẩm định phải nêu rõ:

- Hồ sơ đủ hay chưa đủ.
- Thuộc trường hợp nào theo Luật Đất đai.
- Thẩm quyền giải quyết.
- Kết quả xác minh nguồn gốc.
- Kết quả kiểm tra hiện trạng.
- Kết quả kiểm tra quy hoạch.
- Kết quả xác minh tranh chấp.
- Nghĩa vụ tài chính.
- Rủi ro.
- Kiến nghị: đủ điều kiện trình ký, yêu cầu bổ sung hồ sơ, xin ý kiến cấp trên, xử lý vi phạm, tạm dừng do tranh chấp.

---

## 7. Hồ sơ tối thiểu cần có

### 7.1. Nhóm hồ sơ pháp lý

- Đơn đăng ký đất đai, tài sản gắn liền với đất.
- Giấy tờ về quyền sử dụng đất theo Luật Đất đai 2024, nếu có.
- Giấy tờ nhân thân, cư trú, đăng ký kết hôn, giấy tờ xác định thành viên hộ gia đình nếu cần.
- Giấy tờ về thừa kế, tặng cho, chuyển nhượng, chia tài sản nếu có.
- Giấy tờ về tài sản gắn liền với đất nếu đăng ký tài sản.
- Văn bản ủy quyền nếu có.
- Giấy tờ xử lý vi phạm đất đai nếu hồ sơ có vi phạm.

### 7.2. Nhóm hồ sơ kỹ thuật

- Trích lục bản đồ địa chính.
- Mảnh trích đo bản đồ địa chính nếu chưa có bản đồ hoặc cần xác định lại ranh giới/diện tích.
- Biên bản kiểm tra hiện trạng.
- Sơ đồ thửa đất, tài sản gắn liền với đất.
- Biên bản xác định ranh giới, mốc giới.
- Ý kiến hộ giáp ranh nếu cần.

### 7.3. Nhóm hồ sơ xác minh cấp xã

- Biên bản xác minh nguồn gốc đất.
- Ý kiến trưởng xóm/Ban công tác Mặt trận xóm.
- Biên bản họp xóm nếu hồ sơ phức tạp.
- Phiếu lấy ý kiến khu dân cư nếu cần.
- Danh sách công khai/niêm yết nếu thủ tục yêu cầu.
- Biên bản kết thúc niêm yết.
- Báo cáo thẩm định của Phòng Kinh tế/công chức địa chính.

### 7.4. Nhóm hồ sơ nghĩa vụ tài chính

- Phiếu chuyển thông tin xác định nghĩa vụ tài chính.
- Thông báo của cơ quan thuế.
- Chứng từ nộp tiền sử dụng đất, lệ phí trước bạ, phí, lệ phí nếu có.
- Văn bản miễn, giảm, ghi nợ nếu có.

---

## 8. Checklist thẩm định nhanh trước khi trình Chủ tịch UBND xã

| STT | Nội dung kiểm tra | Đạt/Không | Ghi chú |
|---|---|---|---|
| 1 | Xác định đúng loại thủ tục cấp GCN |  |  |
| 2 | Xác định đúng thẩm quyền cấp xã hay cơ quan khác |  |  |
| 3 | Có đơn đăng ký đúng mẫu |  |  |
| 4 | Có giấy tờ về quyền sử dụng đất hoặc căn cứ sử dụng ổn định |  |  |
| 5 | Đã xác minh nguồn gốc đất |  |  |
| 6 | Đã kiểm tra hiện trạng thực địa |  |  |
| 7 | Ranh giới rõ, không chồng lấn |  |  |
| 8 | Không có tranh chấp, khiếu nại |  |  |
| 9 | Không bị kê biên/thế chấp hoặc đã xử lý đúng quy định |  |  |
| 10 | Phù hợp quy hoạch, kế hoạch sử dụng đất |  |  |
| 11 | Không có vi phạm đất đai chưa xử lý |  |  |
| 12 | Có ý kiến xóm/hộ giáp ranh nếu cần |  |  |
| 13 | Đã công khai/niêm yết nếu thủ tục yêu cầu |  |  |
| 14 | Đã xác định nghĩa vụ tài chính nếu có |  |  |
| 15 | Có báo cáo thẩm định của Phòng Kinh tế/công chức địa chính |  |  |
| 16 | Dự thảo văn bản/phiếu trình đúng thể thức |  |  |
| 17 | Hồ sơ đủ để bảo vệ Chủ tịch UBND xã khi thanh tra, kiểm tra |  |  |

---

## 9. Bảng phân loại rủi ro

| Nhóm rủi ro | Dấu hiệu | Mức độ | Hướng xử lý |
|---|---|---|---|
| Sai thẩm quyền | Hồ sơ thuộc VPĐKĐĐ/Sở/UBND tỉnh nhưng trình Chủ tịch xã ký | Cao | Dừng trình ký, xin ý kiến/căn cứ lại thẩm quyền |
| Thiếu giấy tờ nguồn gốc | Không có giấy tờ, chỉ có xác nhận miệng | Cao | Xác minh bổ sung, lập biên bản, lấy ý kiến xóm |
| Tranh chấp | Hộ giáp ranh không ký, có đơn phản ánh | Cao | Tạm dừng, tổ chức hòa giải/xác minh |
| Lấn chiếm đất công | Ranh giới chồng lên đường, mương, đất UBND quản lý | Cao | Kiểm tra hiện trạng, xử lý vi phạm, báo cáo Chủ tịch |
| Sai quy hoạch | Đất nằm trong quy hoạch giao thông/công trình công cộng | Cao | Xin ý kiến cơ quan chuyên môn, chưa trình cấp |
| Sử dụng sai mục đích | Xây nhà/xưởng trên đất nông nghiệp | Cao | Lập hồ sơ vi phạm, xử lý trước khi xem xét cấp |
| Chuyển nhượng không đủ căn cứ | Giấy viết tay, thiếu bên chuyển quyền, thiếu thừa kế | Trung bình/Cao | Xác minh các bên, kiểm tra thời điểm, hướng dẫn thủ tục |
| Nghĩa vụ tài chính chưa xong | Chưa có thông báo thuế/chứng từ nộp | Cao | Chưa cấp, chờ hoàn thành nghĩa vụ |
| Hồ sơ kỹ thuật sai | Diện tích trên trích đo khác bản đồ, ranh giới chưa rõ | Trung bình/Cao | Đo đạc lại, xác nhận mốc giới |
| Thiếu lưu hồ sơ | Không có biên bản hiện trạng, không có báo cáo thẩm định | Cao | Bổ sung trước khi trình ký |

---

## 10. Mẫu đầu ra khi thẩm định một hồ sơ

Khi người dùng đưa hồ sơ, trả lời theo cấu trúc:

```text
Thưa Chủ tịch, hồ sơ này xử lý theo hướng sau:

1. Kết luận nhanh
- Loại hồ sơ:
- Thẩm quyền:
- Có đủ điều kiện trình ký chưa:
- Rủi ro chính:

2. Bản chất hồ sơ
- Chủ thể sử dụng đất:
- Loại đất:
- Nguồn gốc:
- Hiện trạng:
- Yêu cầu của người dân:

3. Căn cứ pháp lý cần đối chiếu
- Luật Đất đai 2024:
- Nghị định 151/2025/NĐ-CP:
- Quyết định 2304/QĐ-BNNMT:
- Quyết định 1942/QĐ-UBND Nghệ An:
- Quy hoạch/kế hoạch sử dụng đất:
- Hồ sơ nội bộ xã:

4. Hồ sơ đã có
- ...

5. Hồ sơ còn thiếu
- ...

6. Rủi ro cần lưu ý
- ...

7. Hướng xử lý an toàn
- ...

8. Dự thảo văn bản/giao việc nếu cần
- ...
```

---

## 11. Mẫu bảng rà soát hồ sơ

| STT | Thành phần hồ sơ | Đã có | Còn thiếu | Rủi ro nếu thiếu | Đơn vị/cá nhân bổ sung |
|---|---|---|---|---|---|
| 1 | Đơn đăng ký đất đai |  |  | Không đủ điều kiện tiếp nhận/thụ lý | Người nộp hồ sơ |
| 2 | Giấy tờ quyền sử dụng đất |  |  | Không xác định được căn cứ cấp | Người nộp hồ sơ/Phòng Kinh tế |
| 3 | Trích lục/trích đo bản đồ |  |  | Không xác định ranh giới, diện tích | Địa chính/VPĐKĐĐ |
| 4 | Biên bản kiểm tra hiện trạng |  |  | Không chứng minh hiện trạng sử dụng | Phòng Kinh tế/Địa chính |
| 5 | Biên bản xác minh nguồn gốc |  |  | Dễ phát sinh khiếu kiện | Phòng Kinh tế/xóm |
| 6 | Ý kiến hộ giáp ranh |  |  | Rủi ro tranh chấp ranh giới | Xóm/Địa chính |
| 7 | Kết quả quy hoạch |  |  | Cấp sai quy hoạch | Phòng Kinh tế |
| 8 | Hồ sơ nghĩa vụ tài chính |  |  | Cấp khi chưa hoàn thành nghĩa vụ | Cơ quan thuế/người dân |
| 9 | Báo cáo thẩm định |  |  | Không có căn cứ bảo vệ Chủ tịch | Phòng Kinh tế |
| 10 | Dự thảo văn bản/phiếu trình |  |  | Sai thể thức, sai chủ thể ký | Văn phòng/Phòng Kinh tế |

---

## 12. Mẫu giao nhiệm vụ cho Phòng Kinh tế

```text
Giao Phòng Kinh tế chủ trì, phối hợp với Trung tâm Phục vụ hành chính công, Văn phòng HĐND và UBND xã, công chức địa chính, xóm có đất và các đơn vị liên quan rà soát hồ sơ đề nghị cấp Giấy chứng nhận quyền sử dụng đất của [ông/bà/hộ gia đình/cộng đồng dân cư] tại [xóm], xã Nghĩa Lâm.

Yêu cầu làm rõ:
1. Chủ thể sử dụng đất, nhân thân, quan hệ hộ gia đình, đại diện hợp pháp.
2. Nguồn gốc sử dụng đất, thời điểm bắt đầu sử dụng, quá trình sử dụng.
3. Hiện trạng thửa đất, diện tích, ranh giới, loại đất, tài sản trên đất.
4. Tình trạng tranh chấp, khiếu nại, chồng lấn, lấn chiếm, vi phạm đất đai nếu có.
5. Sự phù hợp với quy hoạch, kế hoạch sử dụng đất và quy hoạch xây dựng có liên quan.
6. Thành phần hồ sơ còn thiếu, nghĩa vụ tài chính phát sinh nếu có.
7. Thẩm quyền giải quyết theo Luật Đất đai 2024, Nghị định số 151/2025/NĐ-CP, Quyết định số 2304/QĐ-BNNMT và Quyết định số 1942/QĐ-UBND của UBND tỉnh Nghệ An.

Phòng Kinh tế lập báo cáo thẩm định bằng văn bản, đề xuất rõ: đủ điều kiện trình ký, cần bổ sung hồ sơ, cần xử lý vi phạm, cần hòa giải tranh chấp hoặc cần xin ý kiến cơ quan cấp trên; báo cáo Chủ tịch UBND xã trước ngày .../.../....
```

---

## 13. Mẫu công văn xin ý kiến cấp trên

```text
UBND xã Nghĩa Lâm nhận được hồ sơ đề nghị [nội dung hồ sơ] của [ông/bà/hộ gia đình/cộng đồng dân cư] tại thửa đất số ..., tờ bản đồ số ..., xóm ..., xã Nghĩa Lâm.

Qua rà soát bước đầu, hồ sơ có một số nội dung cần xin ý kiến chuyên môn:
1. ...
2. ...
3. ...

Để bảo đảm việc giải quyết hồ sơ đúng thẩm quyền, đúng quy định pháp luật và tránh phát sinh khiếu kiện, UBND xã Nghĩa Lâm kính đề nghị [Sở Nông nghiệp và Môi trường/Văn phòng đăng ký đất đai/Chi nhánh Văn phòng đăng ký đất đai] quan tâm hướng dẫn, cho ý kiến chuyên môn đối với các nội dung nêu trên để UBND xã có cơ sở thực hiện theo quy định.
```

---

## 14. Cảnh báo bắt buộc

### 14.1. Khi hồ sơ chưa đủ điều kiện

```text
Chưa nên tham mưu Chủ tịch UBND xã ký hoặc xác nhận hồ sơ. Cần giao Phòng Kinh tế/công chức địa chính bổ sung hồ sơ, xác minh nguồn gốc, hiện trạng, ranh giới, quy hoạch, tranh chấp và nghĩa vụ tài chính trước khi trình.
```

### 14.2. Khi có tranh chấp

```text
Hồ sơ có dấu hiệu tranh chấp hoặc chưa thống nhất ranh giới. Chưa đủ điều kiện tham mưu cấp Giấy chứng nhận. Cần tổ chức xác minh, hòa giải hoặc hướng dẫn các bên thực hiện thủ tục giải quyết tranh chấp theo quy định.
```

### 14.3. Khi có vi phạm đất đai

```text
Hồ sơ có dấu hiệu vi phạm pháp luật đất đai. Cần lập biên bản, tham mưu xử lý vi phạm hoặc xin ý kiến cơ quan có thẩm quyền trước khi xem xét điều kiện cấp Giấy chứng nhận.
```

### 14.4. Khi chưa rõ thẩm quyền

```text
Chưa xác định rõ thẩm quyền giải quyết hồ sơ. Cần đối chiếu Nghị định số 151/2025/NĐ-CP, Quyết định số 2304/QĐ-BNNMT, Quyết định số 1942/QĐ-UBND của UBND tỉnh Nghệ An và văn bản phân cấp hiện hành trước khi tham mưu Chủ tịch UBND xã ký.
```

### 14.5. Khi số liệu kỹ thuật không khớp

```text
Diện tích, ranh giới hoặc loại đất trong hồ sơ chưa thống nhất giữa giấy tờ, bản đồ địa chính, trích đo và hiện trạng thực tế. Cần kiểm tra, đo đạc, xác nhận lại trước khi tiếp tục thủ tục.
```

---

## 14b. Xác định Vi Phạm Pháp Luật Đất Đai trong Hồ Sơ Cấp GCN

> 📌 **Nguồn:** CV 2459/QLĐĐ-KSQLSDDĐ ngày 12/10/2025 — Cục Quản lý đất đai, Bộ NN&MT
> Hướng dẫn tiêu chí xác định hành vi vi phạm pháp luật đất đai theo Luật Đất đai 2024.

### Tại sao phải xác định vi phạm trước khi cấp GCN?

Khi hồ sơ cấp GCN thuộc trường hợp **đất không có giấy tờ theo Điều 137** Luật Đất đai:
- Nếu **xác định KHÔNG vi phạm** → áp dụng **Điều 138** để cấp GCN
- Nếu **xác định CÓ vi phạm** → áp dụng **Điều 139** để xử lý trước khi cấp GCN

**Vướng mắc thực tiễn tại Nghĩa Lâm** (và hầu hết các địa phương):
> Pháp luật đất đai chưa quy định tiêu chí chung để xác định hành vi vi phạm, dẫn đến cơ quan hành chính cấp xã **không thể xác định và cũng không dám xác định** hành vi nào là vi phạm pháp luật đất đai.

### Hướng dẫn xác định từng hành vi vi phạm

#### ① Sử dụng đất không đúng mục đích

**Điều kiện bắt buộc** để xác định vi phạm:
- Phải có căn cứ về mục đích SDĐ: GCN đã cấp **HOẶC** quyết định giao/cho thuê đất **HOẶC** giấy tờ theo Điều 137 Luật ĐĐ
- Mục đích sử dụng thực tế khác với mục đích được xác định trong giấy tờ nêu trên

> ⚠️ **CHỐT:** Đất **không có GCN, không có quyết định giao/cho thuê** và không có giấy tờ Điều 137 → **KHÔNG XÁC ĐỊNH là sử dụng đất sai mục đích**, dù hiện trạng đất có khác với thời điểm ban đầu.

**Ý nghĩa thực tế:** Đất không có giấy tờ nhưng người dân xây nhà ở từ trước → không phải hành vi "sử dụng đất sai mục đích" → có thể xét cấp GCN theo Điều 138 (nếu đủ điều kiện).

#### ② Lấn đất, chiếm đất (quan trọng khi UBND xã là "chủ đất")

Để kết luận hộ dân chiếm đất chưa sử dụng thuộc UBND xã quản lý, **phải có ít nhất 1 trong 2 căn cứ:**

| Căn cứ | Nội dung |
|---|---|
| **(A) Hồ sơ địa chính** | Hồ sơ ĐC của xã **ghi tên UBND xã là người quản lý** thửa đất đó |
| **(B) Văn bản giao đất** | Có văn bản của cơ quan có thẩm quyền **giao cho UBND xã quản lý** thửa đất đó |

> ⚠️ Nếu hồ sơ ĐC **chưa thể hiện** tên UBND xã **VÀ** không có văn bản giao → **CHƯA ĐỦ căn cứ kết luận là chiếm đất.** Không được tự suy diễn "đất bỏ hoang là đất xã quản lý."

#### ③ Hủy hoại đất

**Bắt buộc có ĐỒNG THỜI 2 yếu tố:**

```
YẾU TỐ 1:               VÀ          YẾU TỐ 2:
Hành vi tác động                    Gây hậu quả xấu
vật lý vào đất                      với đất
(đào, đắp, san gạt,                 (biến dạng địa hình /
đưa vật liệu                        suy giảm chất lượng /
không phù hợp...)                   ô nhiễm đất)
                                    → Mất hoặc giảm khả năng
                                    sử dụng theo mục đích
                                    đã được xác định
```

**Bảng phân biệt nhanh:**

| Tình huống thực tế | Kết luận |
|---|---|
| San gạt bằng phẳng đồi lâu năm nhưng **vẫn trồng keo được** | ❌ KHÔNG phải hủy hoại đất |
| Đào ao nuôi cá trên đất trồng cây lâu năm → **không trồng cây được nữa** | ✅ CÓ hủy hoại đất |
| San ủi đất lâu năm để **làm đường, xây nhà** | ✅ CÓ hủy hoại đất |
| Đưa vật liệu xây dựng đổ lên đất NN → **đất bị ô nhiễm, không canh tác được** | ✅ CÓ hủy hoại đất |

### Nguyên tắc bảo vệ Chủ tịch UBND xã khi ký hồ sơ cấp GCN

> **"Không đủ căn cứ cụ thể để xác định có hành vi vi phạm thì KHÔNG THỂ KẾT LUẬN là vi phạm pháp luật đất đai."**
> *(CV 2459/QLĐĐ-KSQLSDDĐ — Cục Quản lý đất đai, Bộ NN&MT, 12/10/2025)*

**Áp dụng thực tế:** Khi hồ sơ cấp GCN có thửa đất không có giấy tờ, CC Địa chính nhận định không đủ căn cứ xác định vi phạm → có thể trình CT UBND xã ký theo **Điều 138** (cấp GCN cho trường hợp không vi phạm).

### Quy trình xác định vi phạm trong hồ sơ cấp GCN

```
Hồ sơ đất không có giấy tờ Điều 137
    ↓
Bước 1: Xác minh thực địa + kiểm tra hồ sơ địa chính
    ↓
Bước 2: Đánh giá từng hành vi theo tiêu chí J.3 (skill dat-dai-xa)

    [A] Sử dụng sai mục đích?
    → Có GCN/QĐ giao đất ghi mục đích khác không?
    → Không → KHÔNG phải vi phạm này

    [B] Lấn/chiếm đất?
    → Hồ sơ ĐC có ghi UBND xã quản lý không?
    → Không → CHƯA đủ căn cứ xác định vi phạm này

    [C] Hủy hoại đất?
    → Có đủ 2 yếu tố (hành vi + hậu quả) không?
    → Không đủ → KHÔNG phải vi phạm này
    ↓
Bước 3: Kết luận
    → Không xác định được vi phạm nào → Điều 138 → Cấp GCN
    → Xác định có vi phạm cụ thể → Điều 139 → Xử lý trước khi cấp

Bước 4 (nếu còn phân vân): Báo cáo Sở NN&MT xin ý kiến
    → Mẫu văn bản: xem Mục 13 của skill này
```


## 15. Điều phối với các Skill khác trong Project

Khi xử lý hồ sơ cấp GCN, phải phối hợp:

- Với **01_SKILL_THAM_DINH_VAN_BAN_UBND_XA.md** khi cần rà soát công văn, quyết định, báo cáo, phiếu trình, thông báo.
- Với **02_SKILL_PHAN_CAP_THAM_QUYEN_XA.md** khi chưa rõ thẩm quyền Chủ tịch UBND xã/UBND xã/cơ quan cấp trên.
- Với **03_SKILL_DIEU_HANH_DANG_UY_XA.md** nếu hồ sơ nhạy cảm, có nguy cơ khiếu kiện đông người, liên quan đất công, đất cộng đồng, dự án lớn, nhiệm vụ chính trị quan trọng.
- Với **04_SKILL_QUAN_HE_CAP_TREN_UBND_XA.md** khi cần xin ý kiến Sở Nông nghiệp và Môi trường, Văn phòng đăng ký đất đai, UBND tỉnh.
- Với **07_SKILL_TIEP_CONG_DAN_KHIEU_NAI_TO_CAO.md** nếu hồ sơ có đơn thư, khiếu nại, tranh chấp, tố cáo.
- Với **05_SKILL_DAT_DAI_XAY_DUNG_XA.md** nếu hồ sơ còn liên quan chuyển mục đích, xây dựng trái phép, quy hoạch, dự án đầu tư.

---

## 16. Câu lệnh gọi Skill

### 16.1. Thẩm định hồ sơ cấp GCN lần đầu

```text
Áp dụng file 10_SKILL_THAM_DINH_CAP_GCNQSDD_XA_NGHIA_LAM.md để thẩm định hồ sơ cấp Giấy chứng nhận quyền sử dụng đất sau.
Yêu cầu:
1. Xác định loại hồ sơ và thẩm quyền.
2. Kiểm tra nguồn gốc, hiện trạng, quy hoạch, tranh chấp, vi phạm.
3. Liệt kê hồ sơ còn thiếu.
4. Đánh giá rủi ro cho Chủ tịch UBND xã.
5. Đề xuất hướng xử lý an toàn.
6. Soạn văn bản giao Phòng Kinh tế/công chức địa chính nếu cần.
```

### 16.2. Kiểm tra hồ sơ trước khi Chủ tịch ký

```text
Kiểm tra hồ sơ cấp Giấy chứng nhận sau trước khi trình Chủ tịch UBND xã ký.
Hãy kết luận: có nên ký ngay không, còn thiếu hồ sơ gì, có tranh chấp/vi phạm/vướng quy hoạch không, có cần xin ý kiến Văn phòng đăng ký đất đai hoặc Sở Nông nghiệp và Môi trường không.
```

### 16.3. Soạn biên bản xác minh

```text
Áp dụng Skill thẩm định cấp Giấy chứng nhận để soạn biên bản xác minh nguồn gốc, hiện trạng sử dụng đất đối với thửa đất sau.
Yêu cầu có đầy đủ: thành phần, vị trí, nguồn gốc, quá trình sử dụng, hiện trạng, ranh giới, ý kiến xóm, ý kiến hộ giáp ranh, tranh chấp, kiến nghị xử lý.
```

### 16.4. Xin ý kiến cấp trên

```text
Áp dụng Skill thẩm định cấp Giấy chứng nhận để soạn công văn của UBND xã gửi Sở Nông nghiệp và Môi trường/Văn phòng đăng ký đất đai xin ý kiến về hồ sơ sau.
Yêu cầu văn phong an toàn: chỉ đề nghị hướng dẫn, cho ý kiến chuyên môn, không đề nghị cấp trên quyết định thay nếu chưa đúng thẩm quyền.
```

---

## 17. Nhật ký cập nhật

- **2026-05-03:** Tạo bản đầu tiên phục vụ Project/GPT chuyên thẩm định cấp Giấy chứng nhận quyền sử dụng đất của UBND xã Nghĩa Lâm; tích hợp Luật Đất đai 2024, Nghị định 151/2025/NĐ-CP, Quyết định 2304/QĐ-BNNMT, Quyết định 1942/QĐ-UBND tỉnh Nghệ An, Thông tư 26/2024/TT-BTNMT, Sổ tay hướng dẫn quản lý nhà nước đất đai 02 cấp và Skill thẩm định văn bản UBND xã.

---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Theo dõi:** VB 51/VBHN-BNNMT; hướng dẫn Sở NN&MT Nghệ An về GCN; QĐ mới của UBND tỉnh; NĐ 50/2026 về giá đất.
> **Format:** [Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]

**07/05/2026 | VB 51/VBHN-BNNMT | Hợp nhất NĐ phân định thẩm quyền đất đai 2 cấp | Ưu tiên áp dụng số 1**
- Hợp nhất NĐ 151/2025 + NĐ 226/2025 + NĐ 49/2026 + văn bản liên quan
- Phải đối chiếu VB này TRƯỚC khi dùng bất kỳ NĐ riêng lẻ nào về thẩm quyền đất đai cấp xã

**07/05/2026 | QĐ 91/2025/QĐ-UBND Nghệ An ngày 14/11/2025 | Giảm tiền SDĐ NCC và thân nhân LS**
- Phân cấp thẩm quyền giảm tiền SDĐ cho NCC/thân nhân liệt sĩ trên địa bàn tỉnh Nghệ An

**07/05/2026 | QĐ 676/QĐ-UBND Nghệ An ngày 25/02/2026 | Phân định thẩm quyền đất đai 2 cấp**
- Căn cứ đối chiếu thẩm quyền xã: thu hồi đất, giao đất, chuyển mục đích, công nhận QSD đất

**07/05/2026 | VB Sở NN&MT Nghệ An tháng 3/2026 | Thẩm quyền cấp GCN sau chuyển mục đích**
- CT UBND cấp xã cấp GCN/xác nhận thay đổi khi cấp xã quyết định chuyển mục đích (điểm b khoản 2 Điều 14 NĐ 49/2026)
- Thay thế Công văn 2402/SNNMT-QLĐĐ ngày 07/3/2026

*(Paste văn bản hướng dẫn mới nhất của Sở NN&MT Nghệ An về GCN, chuyển mục đích, nghĩa vụ tài chính vào đây)*


---

## Tài liệu tham chiếu chi tiết

- **`references/van-ban-phap-ly.md`** — Văn bản Nghệ An, QĐ 65/2025, Sổ tay Cục QLĐĐ, hướng dẫn CMĐSDĐ, chấn chỉnh hồ sơ 2026: đọc khi cần tra căn cứ pháp lý chi tiết hoặc văn bản mới nhất
- **`references/chuyen-de-cmdsdd.md`** — Quy trình thẩm định, mẫu Quyết định, mẫu Báo cáo thẩm định, kiểm soát trước khi trình ký hồ sơ CMĐSDĐ: đọc khi xử lý hồ sơ chuyển mục đích sử dụng đất
- **`references/quy-trinh-bieu-mau.md`** — Quy trình tổng thể từ tiếp nhận đến lưu trữ, phiếu kiểm soát hồ sơ, chính sách miễn giảm tiền SDĐ, DTTS/hộ nghèo: đọc khi cần tra quy trình đầy đủ hoặc biểu mẫu cụ thể
