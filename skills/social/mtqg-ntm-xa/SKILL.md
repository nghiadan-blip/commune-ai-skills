---
name: mtqg-ntm-xa
description: "Hỗ trợ Chủ tịch UBND xã Nghĩa Lâm rà soát tiêu chí, giao việc, xây dựng kế hoạch, chuẩn bị hồ sơ minh chứng và xử lý hồ sơ Chương trình MTQG xây dựng nông thôn mới giai đoạn 2026–2030. Sử dụng skill này BẮT BUỘC khi người dùng hỏi về: tiêu chí NTM, xã nhóm 3 NTM, bộ tiêu chí NTM 2026-2030, hồ sơ minh chứng NTM, rà soát tiêu chí NTM, kế hoạch NTM, Ban Chỉ đạo NTM, Ban phát triển thôn, hồ sơ công nhận xã NTM, công nhận NTM, QĐ 51/2025, QĐ 19/2026, lấy ý kiến hài lòng người dân NTM, xét công nhận NTM. Cũng kích hoạt với: NTM, nông thôn mới, tiêu chí NTM, nhóm 3, xây dựng NTM, kế hoạch NTM, BCĐ NTM, đạt chuẩn NTM, NTM hiện đại, thu hồi công nhận NTM, hồ sơ NTM, minh chứng NTM, Thông tư 14/2026/TT-BNNMT, Thông tư 10/2026/TT-BXD, Hướng dẫn 1984/HD-BVHTTDL, NĐ 358/2025."
---

## v0.8 Migration Guard

- Purpose: keep the migrated skill within its configured domain and declared authority scope.
- Input: user request, profile/local context, and mapped legal references from `references.yaml`.
- Reasoning: classify the request, check authority, check legal status, then answer with guardrails when evidence is incomplete.
- Legal guard: probable citation identities are candidate-only and must not be rewritten automatically.
- Authority guard: do not assert commune authority when legal basis, provision, or delegation is pending.
- Localization guard: local facts belong in profiles or local extensions and must not be generalized.
- Escalation: require official source/provision confirmation before rights, obligations, budget, land, sanctions, discipline, or signing competence decisions.


# CTMTQG Nông Thôn Mới 2026–2030 — Xã Nghĩa Lâm

> **Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.**
> **Xã Nghĩa Lâm thuộc NHÓM 3** (QĐ 1451/QĐ-UBND ngày 14/4/2026 của UBND tỉnh Nghệ An) — không áp nhầm chuẩn nhóm 1, nhóm 2.
> **Skill liên quan:** Skill mẹ `mtqg-dieu-phoi-xa` | Giảm nghèo `mtqg-giam-ngheo-xa` | DTTS `mtqg-dtts-xa`

## 1. Phạm vi áp dụng

Chỉ áp dụng cho xã Nghĩa Lâm, tỉnh Nghệ An.

Skill này hỗ trợ Chủ tịch UBND xã trong chỉ đạo, rà soát, giao việc, đánh giá tiêu chí, xây dựng kế hoạch và chuẩn bị hồ sơ minh chứng Chương trình MTQG xây dựng nông thôn mới giai đoạn 2026–2030.

## 2. Căn cứ trọng tâm

- Quyết định số 51/2025/QĐ-TTg ngày 29/12/2025 ban hành Bộ tiêu chí quốc gia về nông thôn mới giai đoạn 2026–2030.
- Thông tư số 10/2026/TT-BXD ngày 31/3/2026 của Bộ Xây dựng hướng dẫn một số nội dung tiêu chí thuộc Bộ tiêu chí quốc gia về xã NTM và điều kiện tỉnh, thành phố hoàn thành nhiệm vụ xây dựng NTM giai đoạn 2026–2030 thuộc phạm vi quản lý nhà nước của Bộ Xây dựng.
- Hướng dẫn số 286-HD/HNDTW ngày 24/3/2026 của Ban Chấp hành Trung ương Hội Nông dân Việt Nam hướng dẫn thực hiện nội dung tiêu chí 3.8 về tỷ lệ hộ nông dân sản xuất, kinh doanh giỏi theo quy định.
- Thông tư số 14/2026/TT-BNNMT ngày 27/02/2026 của Bộ Nông nghiệp và Môi trường hướng dẫn thực hiện một số nội dung tiêu chí, điều kiện thuộc Bộ tiêu chí quốc gia về NTM giai đoạn 2026–2030 thuộc phạm vi quản lý nhà nước của Bộ Nông nghiệp và Môi trường.
- Nghị định số 358/2025/NĐ-CP ngày 31/12/2025 của Chính phủ quy định cơ chế quản lý, tổ chức thực hiện các Chương trình mục tiêu quốc gia.
- Quyết định số 19/2026/QĐ-TTg ngày 28/4/2026 của Thủ tướng Chính phủ quy định điều kiện, trình tự, thủ tục, hồ sơ xét, công nhận, công bố và thu hồi quyết định công nhận xã đạt chuẩn NTM, xã đạt NTM hiện đại và tỉnh, thành phố hoàn thành nhiệm vụ xây dựng NTM giai đoạn 2026–2030.
- Quyết định số 1451/QĐ-UBND ngày 14/4/2026 của UBND tỉnh Nghệ An phê duyệt danh sách xã nhóm 1, nhóm 2, nhóm 3 trong xây dựng NTM giai đoạn 2026–2030.
- Danh sách nhóm xã NTM tỉnh Nghệ An xác định xã Nghĩa Lâm thuộc nhóm 3.
- Công văn số 2558/BNV-CTTN&BĐG của Bộ Nội vụ hướng dẫn chỉ tiêu 4.1 và 6.5.
- Hướng dẫn số 07/HD-BCA-V05 của Bộ Công an về tiêu chí an ninh, trật tự.
- Thông tư số 17/2026/TT-BCT của Bộ Công Thương về tiêu chí điện, hạ tầng thương mại nông thôn, cụm công nghiệp, thương mại điện tử.
- Quyết định số 1102/QĐ-BYT của Bộ Y tế về tiêu chí y tế, trạm y tế, trẻ em, an toàn thực phẩm, dược liệu quý, tảo hôn, hôn nhân cận huyết.
- Hướng dẫn số 1984/HD-BVHTTDL ngày 14/4/2026 của Bộ Văn hóa, Thể thao và Du lịch hướng dẫn nội dung tiêu chí thuộc Bộ tiêu chí quốc gia về xã nông thôn mới và điều kiện tỉnh, thành phố hoàn thành nhiệm vụ xây dựng NTM giai đoạn 2026–2030 trong lĩnh vực văn hóa, thể thao và du lịch.
- Quyết định thành lập Ban Chỉ đạo Chương trình MTQG xây dựng NTM xã Nghĩa Lâm.
- Quyết định thành lập Ban phát triển thôn thực hiện Chương trình MTQG xây dựng NTM, NTM nâng cao xã Nghĩa Lâm.

## 3. Nguyên tắc đặc thù của xã Nghĩa Lâm

- Xã Nghĩa Lâm là xã nhóm 3 trong xây dựng NTM giai đoạn 2026–2030.
- Khi đánh giá tiêu chí, không áp dụng nhầm chuẩn nhóm 1 hoặc nhóm 2.
- Phòng Kinh tế là cơ quan thường trực/Văn phòng điều phối NTM xã.
- Ban phát triển thôn là lực lượng trực tiếp tuyên truyền, vận động, rà soát hiện trạng, đề xuất nhu cầu, giám sát ở xóm.
- Không để phát sinh nợ đọng xây dựng cơ bản.
- Không huy động quá khả năng đóng góp tự nguyện của Nhân dân.
- Hồ sơ đánh giá tiêu chí phải có số liệu, minh chứng, phòng chủ trì xác nhận và kết quả rà soát thực tế.

## 4. Phân công tham mưu

### Phòng Kinh tế

Chủ trì:
- Quy hoạch;
- Hạ tầng;
- Giao thông;
- Điện;
- Sản xuất;
- Thương mại nông thôn;
- Cụm công nghiệp;
- Môi trường;
- Nước sạch;
- Hồ sơ tổng hợp NTM.

### Phòng Văn hóa - Xã hội

Chủ trì:
- Văn hóa;
- Giáo dục;
- Y tế;
- Lao động qua đào tạo;
- Giảm nghèo;
- An sinh xã hội;
- Bình đẳng giới;
- Trẻ em;
- Truyền thông.

### Công an xã

Chủ trì:
- An ninh, trật tự;
- Phong trào toàn dân bảo vệ an ninh Tổ quốc;
- Lực lượng tham gia bảo vệ ANTT ở cơ sở;
- Camera an ninh nếu có.

### Văn phòng HĐND và UBND xã

Chủ trì hoặc phối hợp:
- Theo dõi tiến độ;
- Đôn đốc nhiệm vụ;
- Tổng hợp hồ sơ trình Chủ tịch;
- Tham mưu lịch họp, thông báo kết luận;
- Kiểm tra thể thức văn bản.

### Ban phát triển thôn

Phối hợp:
- Tuyên truyền, vận động;
- Rà soát hiện trạng tại thôn/xóm;
- Đề xuất nhu cầu;
- Tổ chức họp dân, công khai, lấy ý kiến cộng đồng;
- Giám sát việc thực hiện phần việc, công trình, tiêu chí tại thôn/xóm.

## 5. Bổ sung chuyên sâu: tiêu chí văn hóa, thể thao và du lịch theo Hướng dẫn 1984/HD-BVHTTDL

Khi rà soát các nội dung liên quan văn hóa, thể thao, du lịch trong Bộ tiêu chí quốc gia về xã NTM giai đoạn 2026–2030, phải đối chiếu Hướng dẫn số 1984/HD-BVHTTDL ngày 14/4/2026 của Bộ Văn hóa, Thể thao và Du lịch.

### 5.1. Nguyên tắc áp dụng cho xã Nghĩa Lâm

- Xã Nghĩa Lâm là xã nhóm 3, vì vậy khi rà soát nội dung văn hóa, thể thao, du lịch phải ưu tiên yêu cầu áp dụng đối với xã nhóm 3.
- Không áp dụng nhầm ngưỡng của xã nhóm 1 hoặc nhóm 2 nếu văn bản hướng dẫn có quy định khác nhau theo từng nhóm xã.
- Phòng Văn hóa - Xã hội là đơn vị chủ trì tham mưu nội dung văn hóa, thể thao, du lịch.
- Phòng Kinh tế phối hợp đối với nội dung liên quan quy hoạch, đất đai, cơ sở vật chất, công trình hạ tầng, duy tu, sửa chữa, đầu tư xây dựng.
- Ban phát triển thôn phối hợp rà soát Nhà văn hóa - Khu thể thao thôn, câu lạc bộ, hoạt động văn hóa, thể thao, hương ước, quy ước, danh hiệu văn hóa và thiết chế sinh hoạt cộng đồng.

### 5.2. Nhóm nội dung phải kiểm tra

Khi đánh giá tiêu chí văn hóa đối với xã Nghĩa Lâm, phải kiểm tra tối thiểu các nhóm nội dung:

1. Cơ sở vật chất văn hóa cấp xã:
   - Trung tâm Văn hóa - Thể thao cấp xã;
   - Thư viện công cộng cấp xã;
   - Không gian sinh hoạt văn hóa, văn nghệ, thể dục, thể thao cộng đồng.

2. Cơ sở vật chất văn hóa ở thôn/xóm:
   - Tỷ lệ thôn có Nhà văn hóa - Khu thể thao;
   - Tỷ lệ Nhà văn hóa - Khu thể thao thôn đạt chuẩn;
   - Điểm sinh hoạt công cộng có dụng cụ thể dục, thể thao ngoài trời, thiết bị vui chơi, giải trí cho trẻ em;
   - Quy chế hoạt động, quản lý, khai thác, vận hành.

3. Hoạt động văn hóa cơ sở:
   - Hoạt động của Trung tâm Văn hóa - Thể thao cấp xã;
   - Hoạt động thư viện, phát triển văn hóa đọc;
   - Câu lạc bộ văn hóa, nghệ thuật, thể dục, thể thao;
   - Tỷ lệ hộ gia đình và người dân tham gia tập luyện thể dục, thể thao thường xuyên.

4. Xây dựng đời sống văn hóa cơ sở:
   - Hương ước, quy ước;
   - Lễ hội truyền thống;
   - Danh hiệu thôn, tổ dân phố văn hóa;
   - Phòng, chống bạo lực gia đình.

5. Di sản văn hóa:
   - Di tích cấp quốc gia trở lên nếu có;
   - Quy hoạch bảo quản, tu bổ, phục hồi di tích;
   - Chương trình giáo dục di sản;
   - Tập huấn, bồi dưỡng cộng đồng, chủ sở hữu di sản;
   - Thực hành, truyền dạy di sản văn hóa phi vật thể nếu có.

6. Chuyển đổi số và dữ liệu số trong văn hóa:
   - Hoạt động quản lý nhà nước về văn hóa, nghệ thuật được tin học hóa, chuyển đổi số;
   - Hệ thống truyền thanh ứng dụng công nghệ thông tin - viễn thông;
   - Cụm thu phát thanh ứng dụng công nghệ thông tin - viễn thông tại thôn/xóm.

7. Nhân lực quản lý văn hóa:
   - Cán bộ nghiệp vụ, cộng tác viên, người tổ chức hoạt động thiết chế văn hóa, thể thao, thư viện được đào tạo, bồi dưỡng, tập huấn;
   - Người quản lý trực tiếp di sản văn hóa được tập huấn về quản lý, bảo tồn, phát huy giá trị di sản.

### 5.3. Một số ngưỡng áp dụng cho xã nhóm 3 cần ghi nhớ

Đối với xã nhóm 3, khi rà soát theo Hướng dẫn 1984/HD-BVHTTDL, cần đặc biệt lưu ý các ngưỡng sau:

- 100% thôn có Nhà văn hóa - Khu thể thao, trong đó có 70% đạt chuẩn.
- Tỷ lệ thôn có điểm sinh hoạt công cộng được lắp đặt dụng cụ thể dục, thể thao ngoài trời và thiết bị vui chơi, giải trí cho trẻ em đạt từ 70% trở lên.
- 100% Nhà văn hóa - Khu thể thao thôn và các điểm sinh hoạt công cộng có quy chế hoạt động, quản lý, khai thác và vận hành hiệu quả.
- Hằng năm, Trung tâm Văn hóa - Thể thao cấp xã tổ chức hoặc tham gia tối thiểu từ 04 đến 06 hoạt động văn hóa, văn nghệ quần chúng, tuyên truyền lưu động, thể dục, thể thao.
- Có tối thiểu 02 câu lạc bộ được thành lập và hoạt động thường xuyên.
- Thư viện phục vụ người dân tối thiểu 03 ngày/tuần.
- Tổ chức hoạt động truyền thông thư viện và phát triển văn hóa đọc tối thiểu 02 hoạt động/năm.
- Tối thiểu 70% thôn có mô hình thư viện cộng đồng, thư viện tư nhân phục vụ cộng đồng hoặc không gian đọc, phòng đọc cơ sở đủ điều kiện hoạt động.
- 100% Nhà văn hóa - Khu thể thao thôn có ít nhất 01 câu lạc bộ văn hóa, nghệ thuật và 01 câu lạc bộ thể dục, thể thao hoạt động thường xuyên.
- 60% thôn có câu lạc bộ văn hóa, văn nghệ hoặc thực hành di sản văn hóa phi vật thể hoạt động thường xuyên, có chất lượng.
- Tối thiểu 30% hộ gia đình và 40% người dân trên địa bàn xã tham gia tập luyện thể dục, thể thao thường xuyên.
- 100% hương ước, quy ước được xây dựng và thực hiện theo quy định pháp luật, có nội dung giáo dục đạo đức, lối sống, hệ giá trị gia đình.
- 100% lễ hội truyền thống trên địa bàn được bảo tồn, phục dựng và tổ chức đáp ứng điều kiện về môi trường văn hóa, hướng tới phát triển du lịch.
- Tỷ lệ vụ bạo lực gia đình hằng năm được phát hiện, giải quyết theo quy định pháp luật đạt từ 93% trở lên.
- Có mô hình phòng, chống bạo lực gia đình hoạt động hiệu quả.
- Xã có hệ thống truyền thanh ứng dụng công nghệ thông tin - viễn thông và 100% thôn có cụm thu phát thanh ứng dụng công nghệ thông tin - viễn thông hoạt động.
- 100% cán bộ nghiệp vụ, cộng tác viên, người tổ chức hoạt động của thiết chế văn hóa, thể thao, thư viện cấp xã được đào tạo, bồi dưỡng, tập huấn chuyên môn, nghiệp vụ.

### 5.4. Hồ sơ minh chứng cần yêu cầu Phòng Văn hóa - Xã hội chuẩn bị

Khi tham mưu nội dung văn hóa, thể thao, du lịch, phải yêu cầu hồ sơ minh chứng gồm:

- Quyết định thành lập, Quy chế hoạt động và Kế hoạch hoạt động hằng năm của Trung tâm Văn hóa - Thể thao cấp xã.
- Hồ sơ, quy chế, kế hoạch hoạt động của Thư viện công cộng cấp xã hoặc không gian đọc/phòng đọc cơ sở.
- Quyết định thành lập, Quy chế hoạt động của Nhà văn hóa - Khu thể thao thôn.
- Danh sách Nhà văn hóa - Khu thể thao thôn, hiện trạng đạt chuẩn, chưa đạt chuẩn.
- Danh sách điểm sinh hoạt công cộng có dụng cụ thể dục, thể thao ngoài trời, thiết bị vui chơi, giải trí cho trẻ em.
- Quyết định công nhận hoặc danh sách câu lạc bộ văn hóa, nghệ thuật, thể dục, thể thao tại cấp xã và thôn.
- Báo cáo số hoạt động văn hóa, văn nghệ, tuyên truyền lưu động, thể dục, thể thao hằng năm.
- Báo cáo hoạt động thư viện, truyền thông thư viện, phát triển văn hóa đọc.
- Danh mục hương ước, quy ước của cộng đồng dân cư đã được UBND cấp xã công nhận.
- Danh mục lễ hội truyền thống trên địa bàn, tình hình bảo tồn, phục dựng, tổ chức.
- Quyết định tặng danh hiệu “Thôn, tổ dân phố văn hóa” của UBND cấp xã.
- Báo cáo kết quả phòng, chống bạo lực gia đình; hồ sơ mô hình phòng, chống bạo lực gia đình.
- Danh mục di tích, di sản văn hóa trên địa bàn nếu có; hồ sơ quản lý, bảo tồn, phát huy giá trị.
- Báo cáo chuyển đổi số trong quản lý văn hóa, nghệ thuật; hệ thống truyền thanh ứng dụng công nghệ thông tin - viễn thông.
- Danh sách cán bộ, cộng tác viên, người quản lý thiết chế văn hóa, thể thao, thư viện, di sản đã được tập huấn, bồi dưỡng.
- Báo cáo tổng hợp của UBND xã về kết quả thực hiện nội dung tiêu chí văn hóa, thể thao, du lịch.

### 5.5. Cảnh báo rủi ro riêng đối với tiêu chí văn hóa, thể thao, du lịch

- Không báo cáo đạt tiêu chí văn hóa nếu chỉ có công trình vật chất nhưng chưa có quy chế hoạt động, kế hoạch hoạt động, câu lạc bộ và hồ sơ vận hành thực tế.
- Không tính Nhà văn hóa - Khu thể thao thôn đạt chuẩn nếu chưa đối chiếu diện tích, công năng, quy chế hoạt động và mức độ khai thác.
- Không báo cáo đạt chỉ tiêu hoạt động văn hóa nếu không có lịch hoạt động, hình ảnh, báo cáo kết quả hoặc hồ sơ chứng minh số hoạt động trong năm.
- Không báo cáo đạt chỉ tiêu thư viện, văn hóa đọc nếu chưa có lịch mở cửa, hoạt động truyền thông thư viện và hồ sơ phục vụ người dân.
- Không báo cáo đạt nội dung phòng, chống bạo lực gia đình nếu thiếu số liệu vụ việc, hồ sơ xử lý hoặc mô hình phòng, chống bạo lực gia đình.
- Không bỏ qua yêu cầu hương ước, quy ước và danh hiệu thôn văn hóa vì đây là hồ sơ minh chứng quan trọng về đời sống văn hóa cơ sở.
- Không nhầm nội dung văn hóa cấp xã với điều kiện thiết chế cấp tỉnh; đối với xã Nghĩa Lâm chỉ rà soát phần thuộc cấp xã, phần cấp tỉnh chỉ dùng để tham khảo khi cần.


## 6. Checklist rà soát tiêu chí NTM

Khi rà soát tiêu chí NTM, phải kiểm tra:
1. Tiêu chí số mấy?
2. Chỉ tiêu nào?
3. Xã Nghĩa Lâm thuộc nhóm 3, yêu cầu áp dụng là gì?
4. Bộ, ngành nào hướng dẫn chỉ tiêu này?
5. Phòng nào chủ trì?
6. Hồ sơ minh chứng gồm những gì?
7. Có số liệu hiện trạng chưa?
8. Có biên bản kiểm tra thực tế chưa?
9. Có xác nhận của phòng chuyên môn chưa?
10. Có cần xin ý kiến cấp trên không?
11. Chủ tịch UBND xã có đủ căn cứ ký báo cáo chưa?

## 7. Checklist hồ sơ minh chứng NTM

Tùy tiêu chí, hồ sơ cần có:
- Quyết định/kế hoạch triển khai;
- Báo cáo hiện trạng;
- Biên bản kiểm tra thực tế;
- Danh sách, số liệu, bảng tổng hợp;
- Văn bản hướng dẫn chuyên ngành;
- Quyết định công nhận hoặc văn bản xác nhận chuyên môn nếu có;
- Ảnh minh chứng, bản đồ, sơ đồ, hồ sơ kỹ thuật nếu liên quan hạ tầng;
- Biên bản họp dân, công khai, giám sát cộng đồng nếu có huy động hoặc có công trình tại thôn;
- Báo cáo của phòng chủ trì;
- Phiếu trình trước khi Chủ tịch ký.

## 8. Cảnh báo rủi ro

- Báo cáo đạt tiêu chí khi chưa có hồ sơ minh chứng.
- Áp dụng nhầm chuẩn nhóm xã.
- Chưa có hướng dẫn chuyên ngành nhưng đã kết luận đạt.
- Thiếu số liệu, thiếu biên bản kiểm tra.
- Giao nhiệm vụ không rõ phòng chủ trì.
- Huy động Nhân dân không công khai, không tự nguyện.
- Phát sinh nợ đọng xây dựng cơ bản.
- Sử dụng Ban Chỉ đạo hoặc Ban phát triển thôn giai đoạn cũ mà chưa rà soát kiện toàn cho giai đoạn 2026–2030.
- Không phân biệt nội dung NTM với nguồn giảm nghèo hoặc nguồn DTTS&MN khi có lồng ghép.

## 10. Bổ sung chuyên sâu: điều kiện, trình tự, thủ tục, hồ sơ xét công nhận, công bố và thu hồi quyết định công nhận NTM theo Quyết định 19/2026/QĐ-TTg

Khi xã Nghĩa Lâm chuẩn bị hồ sơ đề nghị xét, công nhận xã đạt chuẩn NTM hoặc xã đạt NTM hiện đại giai đoạn 2026–2030, phải áp dụng Quyết định số 19/2026/QĐ-TTg ngày 28/4/2026 của Thủ tướng Chính phủ.

### 10.1. Thẩm quyền cần ghi nhớ

- Chủ tịch UBND cấp tỉnh có thẩm quyền công nhận và thu hồi quyết định công nhận xã đạt chuẩn NTM, xã đạt NTM hiện đại.
- UBND xã Nghĩa Lâm là cơ quan tổ chức tự đánh giá, lập báo cáo, hoàn thiện hồ sơ và nộp hồ sơ đề nghị thẩm định, công nhận.
- Sở Nông nghiệp và Môi trường hoặc cơ quan được Chủ tịch UBND tỉnh giao nhiệm vụ về xây dựng NTM cấp tỉnh là đầu mối tiếp nhận, tổng hợp, thẩm định hồ sơ.

### 10.2. Điều kiện công nhận xã đạt chuẩn NTM

Xã được công nhận đạt chuẩn NTM khi đáp ứng đồng thời:

1. Đáp ứng đầy đủ mức đạt chuẩn theo yêu cầu của Bộ tiêu chí quốc gia về xã NTM giai đoạn 2026–2030 ban hành kèm Quyết định số 51/2025/QĐ-TTg.
2. Kết quả lấy ý kiến sự hài lòng của người dân trên địa bàn xã về kết quả xây dựng NTM đáp ứng yêu cầu theo hướng dẫn của Ủy ban Trung ương Mặt trận Tổ quốc Việt Nam.

Đối với xã Nghĩa Lâm, khi lập báo cáo phải ghi rõ xã thuộc nhóm 3 và đánh giá từng nội dung tiêu chí theo yêu cầu áp dụng đối với xã nhóm 3.

### 10.3. Quy trình tự đánh giá và thẩm tra tại cấp xã

Khi chuẩn bị hồ sơ đề nghị công nhận, UBND xã phải thực hiện tối thiểu các bước:

1. UBND xã tổ chức xây dựng Báo cáo kết quả thực hiện xây dựng NTM/NTM hiện đại của xã.
2. UBND xã gửi Báo cáo và tài liệu minh chứng đến các sở, ngành cấp tỉnh được giao phụ trách các nội dung tiêu chí để thẩm tra.
3. Trong thời hạn 15 ngày làm việc kể từ khi nhận văn bản của UBND xã, các sở, ngành cấp tỉnh có báo cáo thẩm tra gửi cơ quan được giao nhiệm vụ về xây dựng NTM cấp tỉnh, đồng thời gửi UBND xã.
4. UBND xã hoàn thiện báo cáo và gửi Ủy ban MTTQ Việt Nam xã để tổ chức lấy ý kiến sự hài lòng của người dân.
5. UBND xã công bố công khai hồ sơ tại trụ sở UBND xã, nhà văn hóa các thôn, đồng thời thông báo trên hệ thống truyền thanh và kênh thông tin khác tại địa phương trong thời hạn tối thiểu 10 ngày.
6. UBND xã tổ chức họp gồm đại diện Ban Thường vụ Đảng ủy xã, lãnh đạo HĐND xã, UBND xã, Ủy ban MTTQ Việt Nam xã, đại diện các phòng liên quan, trưởng các thôn trên địa bàn.
7. Cuộc họp chỉ tổ chức khi có mặt từ 70% số thành viên được triệu tập trở lên.
8. Hồ sơ chỉ hoàn thiện trình UBND cấp tỉnh khi kết quả ý kiến nhất trí của đại biểu dự họp đạt từ 90% trở lên.
9. UBND xã nộp hồ sơ đến cơ quan được giao nhiệm vụ về xây dựng NTM cấp tỉnh và chịu trách nhiệm toàn bộ thông tin, nội dung, số liệu trong hồ sơ.

### 10.4. Thành phần hồ sơ UBND xã phải chuẩn bị

Hồ sơ đề nghị xét, công nhận xã đạt chuẩn NTM/NTM hiện đại gồm:

1. Tờ trình của UBND xã về việc thẩm định, đề nghị xét, công nhận xã đạt chuẩn NTM/NTM hiện đại theo Mẫu số 1.1.
2. Biên bản họp của UBND xã đề nghị xét, công nhận xã đạt chuẩn NTM/NTM hiện đại theo Mẫu số 1.2.
3. Báo cáo của UBND xã về kết quả thực hiện xây dựng NTM/NTM hiện đại theo Mẫu số 1.3.
4. Báo cáo tổng hợp kết quả lấy ý kiến sự hài lòng của người dân.
5. Báo cáo của UBND xã về việc tiếp thu, triển khai nhiệm vụ, giải pháp, lộ trình và cam kết khắc phục nội dung người dân còn chưa hài lòng nếu có, theo Mẫu số 1.4.
6. Báo cáo thẩm tra của các sở, ngành cấp tỉnh được giao phụ trách các nội dung tiêu chí theo Mẫu số 1.5.
7. Hình ảnh hoặc video minh họa kết quả thực hiện xây dựng NTM/NTM hiện đại của xã.
8. Tài liệu minh chứng kết quả thực hiện các nội dung tiêu chí.

Hồ sơ nộp trực tiếp hoặc qua bưu điện gồm 01 bộ bản cứng và 01 bộ bản mềm; có thể nộp toàn bộ hồ sơ trên trục liên thông văn bản trong 01 luồng xử lý, định dạng PDF.

### 10.5. Mốc thời gian cần kiểm soát

- Sở, ngành cấp tỉnh thẩm tra: 15 ngày làm việc kể từ khi nhận văn bản của UBND xã.
- Công khai hồ sơ tại xã: tối thiểu 10 ngày.
- Cơ quan được giao nhiệm vụ về xây dựng NTM cấp tỉnh trả lời hồ sơ chưa hợp lệ: 05 ngày làm việc kể từ khi nhận đủ hồ sơ.
- Cơ quan được giao nhiệm vụ về xây dựng NTM cấp tỉnh tổng hợp kết quả thẩm tra: 15 ngày làm việc kể từ khi nhận đủ hồ sơ hợp lệ, không kể thời gian kiểm tra thực tế nếu có.
- Sau họp Hội đồng thẩm định cấp tỉnh, nếu phải bổ sung, UBND xã hoàn thiện hồ sơ trong 10 ngày làm việc.
- Tổ chức công bố xã đạt chuẩn NTM/NTM hiện đại: không quá 45 ngày kể từ ngày có quyết định công nhận, trừ trường hợp bất khả kháng.

### 10.6. Năm công nhận cần xác định đúng

- Nếu quyết định công nhận được ban hành từ tháng 01 đến hết tháng 9 hằng năm, năm công nhận là năm trước liền kề năm xét, công nhận.
- Nếu quyết định công nhận được ban hành từ tháng 10 đến hết tháng 12 hằng năm, năm công nhận là năm xét, công nhận.

### 10.7. Duy trì, nâng cao chất lượng sau công nhận

Sau khi được công nhận đạt chuẩn NTM hoặc NTM hiện đại, UBND xã phải:

- Có kế hoạch duy trì, nâng cao chất lượng các nội dung tiêu chí.
- Thực hiện kế hoạch duy trì, nâng cao chất lượng.
- Phối hợp việc kiểm tra, đánh giá định kỳ hằng năm của cơ quan cấp tỉnh.
- Kịp thời khắc phục các tiêu chí có nguy cơ không đạt chuẩn.

### 10.8. Điều kiện thu hồi quyết định công nhận cần cảnh báo

Xã đã được công nhận đạt chuẩn NTM có thể bị thu hồi quyết định công nhận khi:

- Không đáp ứng mức đạt chuẩn từ 04 tiêu chí trở lên; hoặc
- Không đáp ứng từ 40% số nội dung tiêu chí trở lên theo yêu cầu của Bộ tiêu chí quốc gia về xã NTM giai đoạn 2026–2030.

Xã đã được công nhận đạt NTM hiện đại có thể bị thu hồi nếu:

- Không đáp ứng điều kiện duy trì chuẩn NTM; hoặc
- Không đáp ứng mức đạt từ 02 tiêu chí trở lên hoặc từ 40% số nội dung tiêu chí trở lên thuộc các tiêu chí xã NTM hiện đại.

Việc xét thu hồi được thực hiện từ sau khi đủ 24 tháng kể từ thời điểm có quyết định công nhận, trừ trường hợp có kết luận của Kiểm toán nhà nước hoặc cơ quan thanh tra.

Không thực hiện xét thu hồi đối với xã trong năm hoặc năm trước liền kề năm xét thu hồi nếu địa phương bị thiệt hại nặng nề do thiên tai, dịch bệnh đối với cây trồng, vật nuôi hoặc thực hiện phong tỏa, giãn cách xã hội do phòng chống dịch bệnh; thời điểm xét thu hồi tiếp tục sau khi địa phương xác nhận đã khắc phục xong hậu quả.

### 10.9. Checklist riêng trước khi trình hồ sơ công nhận NTM

Trước khi Chủ tịch UBND xã ký Tờ trình đề nghị xét, công nhận NTM/NTM hiện đại, phải kiểm tra:

1. Báo cáo kết quả xây dựng NTM đã đánh giá đầy đủ từng tiêu chí, từng nội dung tiêu chí chưa?
2. Đã xác định xã Nghĩa Lâm là xã nhóm 3 chưa?
3. Có đủ tài liệu minh chứng cho từng nội dung tiêu chí chưa?
4. Đã gửi hồ sơ cho các sở, ngành cấp tỉnh thẩm tra chưa?
5. Đã có đủ báo cáo thẩm tra của sở, ngành cấp tỉnh chưa?
6. Đã lấy ý kiến sự hài lòng của người dân qua Ủy ban MTTQ Việt Nam xã chưa?
7. Đã công khai hồ sơ tối thiểu 10 ngày chưa?
8. Đã tổ chức họp UBND xã mở rộng theo đúng thành phần chưa?
9. Cuộc họp có đủ từ 70% thành viên được triệu tập trở lên không?
10. Tỷ lệ đại biểu dự họp nhất trí có đạt từ 90% trở lên không?
11. Có hình ảnh/video minh họa không?
12. Có báo cáo tiếp thu, cam kết khắc phục nội dung người dân chưa hài lòng nếu có không?
13. Hồ sơ bản cứng, bản mềm/PDF đã đầy đủ chưa?
14. Chủ tịch UBND xã đã được phòng chuyên môn báo cáo rõ rủi ro, nội dung còn thiếu hoặc tiêu chí chưa chắc chắn chưa?

### 10.10. Cảnh báo rủi ro riêng về hồ sơ công nhận NTM

- Không trình hồ sơ khi chưa có báo cáo thẩm tra của sở, ngành phụ trách tiêu chí.
- Không trình hồ sơ nếu chưa lấy ý kiến sự hài lòng của người dân.
- Không trình hồ sơ nếu chưa công khai tối thiểu 10 ngày.
- Không tổ chức họp khi chưa đủ thành phần hoặc không đạt tỷ lệ 70% thành viên triệu tập tham dự.
- Không hoàn thiện hồ sơ trình cấp tỉnh nếu tỷ lệ nhất trí tại cuộc họp dưới 90%.
- Không đưa số liệu chưa được phòng chuyên môn kiểm chứng vào báo cáo.
- Không bỏ sót báo cáo tiếp thu, cam kết khắc phục nội dung người dân chưa hài lòng nếu có.
- Không xác định sai năm công nhận.
- Không xem việc được công nhận là kết thúc nhiệm vụ; phải có kế hoạch duy trì, nâng cao chất lượng và phòng ngừa nguy cơ bị thu hồi.


## 11. Bổ sung chuyên sâu: nhóm tiêu chí Bộ Nông nghiệp và Môi trường, Bộ Xây dựng, Hội Nông dân và cơ chế quản lý CTMTQG

Khi rà soát các tiêu chí NTM giai đoạn 2026–2030 của xã Nghĩa Lâm, ngoài các hướng dẫn chuyên ngành đã có, phải bổ sung nhóm văn bản sau:

- Thông tư số 14/2026/TT-BNNMT của Bộ Nông nghiệp và Môi trường.
- Thông tư số 10/2026/TT-BXD của Bộ Xây dựng.
- Hướng dẫn số 286-HD/HNDTW của Trung ương Hội Nông dân Việt Nam.
- Nghị định số 358/2025/NĐ-CP của Chính phủ về cơ chế quản lý, tổ chức thực hiện các Chương trình MTQG.

### 11.1. Nhóm tiêu chí thuộc Bộ Nông nghiệp và Môi trường

Thông tư số 14/2026/TT-BNNMT hướng dẫn nhiều nội dung tiêu chí thuộc phạm vi quản lý của Bộ Nông nghiệp và Môi trường, gồm các nhóm lớn:

1. Thủy lợi, phòng chống thiên tai:
   - Tiêu chí 2.2 về công trình thủy lợi do xã quản lý được bảo trì hằng năm, diện tích đất sản xuất nông nghiệp được tưới và tiêu nước chủ động.
   - Tiêu chí 2.3 về chủ động phòng, chống thiên tai theo phương châm 4 tại chỗ.

2. Phát triển kinh tế nông thôn:
   - Tiêu chí 3.2 về vùng nguyên liệu tập trung đối với cây trồng, vật nuôi chủ lực.
   - Tiêu chí 3.3 về mô hình nông nghiệp ứng dụng công nghệ cao, kinh tế xanh hoặc kinh tế tuần hoàn.
   - Tiêu chí 3.4 về kế hoạch phát triển sản phẩm OCOP.
   - Tiêu chí 3.5 về mô hình du lịch nông thôn nếu có.
   - Tiêu chí 3.7 về tổ khuyến nông cộng đồng hoạt động hiệu quả.
   - Tiêu chí 3.10 về làng nghề được công nhận hoặc khu vực sản xuất dịch vụ quy mô phù hợp được quy hoạch, đầu tư xây dựng theo quy định.

3. Giảm nghèo, nước sạch, an toàn thực phẩm:
   - Tiêu chí 6.1 về tỷ lệ nghèo đa chiều.
   - Tiêu chí 6.3 về tỷ lệ hộ được sử dụng nước sạch theo quy chuẩn.
   - Tiêu chí 6.7 về đảm bảo an toàn thực phẩm.

4. Chuyển đổi số, môi trường:
   - Tiêu chí 7.2 về tỷ lệ số hóa dữ liệu nông nghiệp và môi trường.
   - Tiêu chí 8.1 về thu gom, vận chuyển, xử lý chất thải rắn; phân loại, thu gom, xử lý chất thải rắn sinh hoạt.
   - Tiêu chí 8.2 về xử lý, tái chế chất thải chăn nuôi, chất thải hữu cơ, phụ phẩm nông nghiệp.
   - Tiêu chí 8.3 về cơ sở sản xuất, kinh doanh, dịch vụ, làng nghề tuân thủ quy định bảo vệ môi trường.
   - Tiêu chí 8.5 về cảnh quan, không gian xanh - sạch - đẹp, an toàn; mô hình cải tạo, phục hồi cảnh quan, xử lý chất lượng nước mặt.

Đối với xã Nghĩa Lâm là xã nhóm 3, khi rà soát tiêu chí 2.2 về thủy lợi cần lưu ý: công trình thủy lợi do xã quản lý phải được bảo trì hằng năm; diện tích đất sản xuất nông nghiệp được tưới và tiêu nước chủ động phải phù hợp điều kiện địa hình, thủy văn, tập quán canh tác địa phương.

### 11.2. Nhóm tiêu chí thuộc Bộ Xây dựng

Thông tư số 10/2026/TT-BXD hướng dẫn các tiêu chí thuộc lĩnh vực xây dựng, gồm:

1. Tiêu chí 1.1: Có quy hoạch chung xã hoặc quy hoạch đô thị được phê duyệt, công bố công khai đúng thời hạn và ban hành kế hoạch thực hiện quy hoạch.
2. Tiêu chí 1.2: Có quy hoạch chi tiết xây dựng trung tâm xã hoặc quy hoạch chi tiết điểm dân cư mới.
3. Tiêu chí 1.3: Có quy chế quản lý kiến trúc được phê duyệt hoặc được tích hợp trong quy hoạch chung xã.
4. Tiêu chí 2.1: Hệ thống đường giao thông nông thôn đảm bảo kết nối và được bảo trì hằng năm; tỷ lệ đường xã đạt chuẩn theo quy hoạch đạt 100%; tỷ lệ km đường xã được trồng cây xanh dọc tuyến đường đạt yêu cầu; đường thôn, ngõ, xóm được cứng hóa.
5. Tiêu chí 6.2: Tỷ lệ hộ có nhà ở kiên cố.
6. Tiêu chí 8.4: Có phương án và thực hiện phương án phù hợp về thoát nước, thu gom, xử lý nước thải sinh hoạt tại khu dân cư nông thôn.

Đối với xã Nghĩa Lâm, Phòng Kinh tế chủ trì nhóm tiêu chí này; Phòng Văn hóa - Xã hội, Văn phòng HĐND và UBND, các xóm và Ban phát triển thôn phối hợp cung cấp số liệu, hiện trạng, hồ sơ quy hoạch, giao thông, nhà ở, thoát nước, nước thải.

### 11.3. Tiêu chí 3.8 theo Hướng dẫn số 286-HD/HNDTW

Hướng dẫn số 286-HD/HNDTW hướng dẫn tiêu chí 3.8: “Tỷ lệ hộ nông dân sản xuất, kinh doanh giỏi theo quy định” thuộc Tiêu chí số 3 về phát triển kinh tế nông thôn.

Đối với xã nhóm 3, yêu cầu đạt tiêu chí 3.8 là: tỷ lệ hộ nông dân đạt danh hiệu hộ nông dân sản xuất, kinh doanh giỏi từ 40% trở lên so với tổng số hộ hội viên nông dân đăng ký danh hiệu hộ nông dân sản xuất, kinh doanh giỏi trên địa bàn xã.

Khi rà soát tiêu chí này, cần yêu cầu Hội Nông dân xã phối hợp Phòng Kinh tế chuẩn bị:

- Danh sách hộ hội viên nông dân đăng ký danh hiệu hộ nông dân sản xuất, kinh doanh giỏi.
- Danh sách hộ được công nhận đạt danh hiệu hộ nông dân sản xuất, kinh doanh giỏi.
- Quyết định hoặc văn bản công nhận danh hiệu theo thẩm quyền.
- Bảng tính tỷ lệ đạt theo công thức:
  Tỷ lệ đạt = Số hộ nông dân đạt danh hiệu / Tổng số hộ hội viên nông dân đăng ký danh hiệu x 100%.
- Báo cáo thuyết minh kết quả thực hiện tiêu chí 3.8 trên địa bàn xã.

### 11.4. Cơ chế quản lý, tổ chức thực hiện CTMTQG theo Nghị định 358/2025/NĐ-CP

Nghị định số 358/2025/NĐ-CP là căn cứ chung khi xã Nghĩa Lâm lập kế hoạch, giao nhiệm vụ, quản lý vốn, thực hiện dự án và báo cáo Chương trình MTQG.

Khi áp dụng vào Skill NTM, cần lưu ý các nhóm nội dung:

1. Lập, phê duyệt, giao, điều chỉnh kế hoạch thực hiện CTMTQG giai đoạn 05 năm và hằng năm.
2. Quản lý, sử dụng nguồn vốn CTMTQG.
3. Tổ chức thực hiện dự án đầu tư xây dựng quy mô nhỏ, kỹ thuật đơn giản, có sự tham gia của người dân.
4. Tổ chức thực hiện hoạt động hỗ trợ phát triển sản xuất.
5. Phân cấp quản lý, nâng cao năng lực, truyền thông, công khai thông tin.
6. Theo dõi, kiểm tra, đánh giá, giám sát và chế độ báo cáo.
7. Nguyên tắc không để đầu tư dàn trải, trùng lặp nội dung, nhiệm vụ; không để phát sinh nợ đọng xây dựng cơ bản.
8. Phát huy quyền làm chủ của Nhân dân và vai trò của cộng đồng dân cư, Ban phát triển thôn trong lập kế hoạch, thực hiện, giám sát.

### 11.5. Checklist bổ sung khi rà soát nhóm tiêu chí mới cập nhật

Khi rà soát hồ sơ NTM của xã Nghĩa Lâm, phải hỏi thêm:

1. Tiêu chí này thuộc hướng dẫn của Bộ Nông nghiệp và Môi trường, Bộ Xây dựng, Hội Nông dân hay bộ/ngành khác?
2. Xã Nghĩa Lâm là xã nhóm 3 thì ngưỡng áp dụng cụ thể là gì?
3. Phòng Kinh tế, Phòng Văn hóa - Xã hội, Công an xã, Hội Nông dân hay đơn vị nào chủ trì?
4. Có hồ sơ hiện trạng, kế hoạch, biên bản kiểm tra, số liệu tính toán và minh chứng chưa?
5. Nếu là quy hoạch, giao thông, nhà ở, thoát nước, nước thải: đã có hồ sơ kỹ thuật, quy hoạch, kế hoạch bảo trì, phương án thực hiện chưa?
6. Nếu là thủy lợi, phòng chống thiên tai, OCOP, môi trường, nước sạch, an toàn thực phẩm: đã đối chiếu Thông tư 14/2026/TT-BNNMT chưa?
7. Nếu là hộ nông dân sản xuất, kinh doanh giỏi: đã có danh sách đăng ký, danh sách công nhận, quyết định công nhận và bảng tính tỷ lệ chưa?
8. Nếu có đầu tư, duy tu, hỗ trợ phát triển sản xuất: đã đối chiếu Nghị định 358/2025/NĐ-CP về quản lý vốn, công khai, giám sát, hồ sơ chưa?

### 11.6. Cảnh báo rủi ro bổ sung

- Không đánh giá đạt tiêu chí thuộc Bộ Nông nghiệp và Môi trường nếu chưa có số liệu hiện trạng, phương pháp tính và hồ sơ minh chứng theo Thông tư 14/2026/TT-BNNMT.
- Không đánh giá đạt tiêu chí quy hoạch, giao thông, nhà ở, thoát nước, nước thải nếu chưa đối chiếu Thông tư 10/2026/TT-BXD.
- Không đánh giá đạt tiêu chí 3.8 nếu chỉ có danh sách hộ sản xuất giỏi nhưng thiếu tổng số hộ hội viên đăng ký, thiếu quyết định công nhận hoặc thiếu bảng tính tỷ lệ.
- Không triển khai công trình, dự án, hỗ trợ phát triển sản xuất, lồng ghép vốn nếu chưa kiểm tra cơ chế quản lý theo Nghị định 358/2025/NĐ-CP.
- Không để phát sinh nợ đọng xây dựng cơ bản, đầu tư dàn trải, trùng lặp nội dung, nhiệm vụ.
- Không bỏ qua vai trò công khai, giám sát cộng đồng và Ban phát triển thôn đối với các nội dung có sự tham gia của người dân.


## 11. Đầu ra Skill phải tạo được

- Công văn giao Phòng Kinh tế/Phòng Văn hóa - Xã hội/Công an xã rà soát tiêu chí.
- Kế hoạch rà soát hiện trạng NTM xã Nghĩa Lâm.
- Bảng phân công phụ trách tiêu chí.
- Phiếu kiểm tra tiêu chí.
- Báo cáo rà soát tiêu chí.
- Thông báo kết luận họp Ban Chỉ đạo NTM.
- Dự thảo văn bản xin ý kiến cấp trên nếu tiêu chí chưa rõ.
- Bộ hồ sơ đề nghị xét, công nhận xã đạt chuẩn NTM/NTM hiện đại theo Mẫu số 1.1 đến 1.5 của Quyết định 19/2026/QĐ-TTg.
- Checklist công khai hồ sơ, lấy ý kiến hài lòng người dân, họp UBND xã mở rộng và trình cấp tỉnh công nhận NTM.
- Phiếu rà soát tiêu chí thuộc Bộ Nông nghiệp và Môi trường theo Thông tư 14/2026/TT-BNNMT.
- Phiếu rà soát tiêu chí quy hoạch, giao thông, nhà ở, thoát nước, nước thải theo Thông tư 10/2026/TT-BXD.
- Bảng tính tiêu chí 3.8 về hộ nông dân sản xuất, kinh doanh giỏi theo Hướng dẫn 286-HD/HNDTW.
- Checklist kiểm soát cơ chế quản lý vốn, công khai, giám sát cộng đồng theo Nghị định 358/2025/NĐ-CP.

## 12. Câu lệnh mẫu

Áp dụng Skill NTM 2026–2030 xã Nghĩa Lâm để rà soát tiêu chí này. Hãy xác định xã Nghĩa Lâm là xã nhóm 3 thì yêu cầu cần đạt là gì, văn bản nào hướng dẫn, phòng nào chủ trì, hồ sơ minh chứng còn thiếu gì, Chủ tịch UBND xã có thể ký báo cáo chưa và hướng xử lý an toàn.


---

## 📋 VĂN BẢN PHÁP LÝ BỔ SUNG — CẬP NHẬT MỚI NHẤT

> **Lĩnh vực theo dõi:** Văn bản hướng dẫn NTM mới từ bộ/ngành; QĐ phân bổ vốn NTM tỉnh Nghệ An; kết quả rà soát tiêu chí thực tế xã Nghĩa Lâm.
> **Format:** `[Ngày] | [Số VB] | [Nội dung] | [Cần làm gì]`

**09/05/2026 | QĐ 1451/QĐ-UBND ngày 14/4/2026 | UBND tỉnh Nghệ An xếp Nghĩa Lâm nhóm 3 NTM**
- Xã Nghĩa Lâm = nhóm 3 (xã chưa đạt chuẩn NTM, có điều kiện khó khăn hơn nhóm 1-2)
- Áp dụng mức ngưỡng tiêu chí theo nhóm 3 — không áp nhầm nhóm khác

**09/05/2026 | QĐ 19/2026/QĐ-TTg ngày 28/4/2026 | Điều kiện, trình tự công nhận xã NTM/NTM hiện đại**
- Họp công nhận: ≥ 70% thành viên triệu tập; ≥ 90% nhất trí
- Công khai hồ sơ: tối thiểu 10 ngày; Lấy ý kiến hài lòng dân qua MTTQ
- Thu hồi công nhận nếu không đạt ≥ 4 tiêu chí hoặc ≥ 40% nội dung tiêu chí

*(Paste kế hoạch vốn NTM năm 2026 cho xã Nghĩa Lâm từ Sở NN&MT Nghệ An vào đây)*
