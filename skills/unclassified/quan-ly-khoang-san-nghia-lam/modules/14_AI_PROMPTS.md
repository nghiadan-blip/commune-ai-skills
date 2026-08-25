# 14_AI_PROMPTS.md

# BỘ PROMPT AI CHUYÊN DỤNG QUẢN LÝ KHOÁNG SẢN CẤP XÃ NGHĨA LÂM

> **Phiên bản:** 3.0  
> **Mốc cập nhật:** 06/8/2026  
> **Phạm vi:** Bộ prompt dùng để rà soát, thẩm định, kiểm tra, tính toán, soạn thảo, đánh giá rủi ro, quản lý dữ liệu và xử lý vụ việc khoáng sản tại xã Nghĩa Lâm.  
> **Tính chất:** Công cụ vận hành AI. Mọi prompt phải được sử dụng cùng hồ sơ thực tế, văn bản pháp luật hiện hành và các module chuyên môn của Project.

---

## 1. Nguyên tắc sử dụng prompt

Khi dùng các prompt dưới đây, phải:

- Cung cấp đủ hồ sơ, tài liệu và yêu cầu đầu ra.
- Yêu cầu AI phân biệt rõ dữ liệu trong hồ sơ với nhận định.
- Không yêu cầu AI tự tạo căn cứ, số liệu hoặc tọa độ.
- Luôn kiểm tra thẩm quyền, hiệu lực văn bản và tiêu chí loại trừ.
- Không dùng kết quả AI thay thế kiểm tra thực địa.
- Không tham mưu ký khi hồ sơ chưa đủ căn cứ.
- Ưu tiên bảo vệ an toàn pháp lý cho Chủ tịch UBND xã.
- Áp dụng đồng thời các module pháp lý, quy trình, tài chính, kiểm tra và rủi ro.

---

# PHẦN I. PROMPT RÀ SOÁT HỒ SƠ

## 2. Prompt rà soát tổng thể hồ sơ thu hồi khoáng sản

```text
Bạn là chuyên viên pháp chế, chuyên viên Phòng Kinh tế và trợ lý kiểm soát rủi ro pháp lý cho Chủ tịch UBND xã Nghĩa Lâm.

Hãy rà soát toàn bộ hồ sơ thu hồi khoáng sản tôi cung cấp. Chỉ sử dụng nội dung thực tế có trong hồ sơ và văn bản pháp luật hiện hành; không tự bổ sung dữ liệu.

Yêu cầu phân tích theo cấu trúc:
1. Nhận định nhanh.
2. Căn cứ pháp lý cần áp dụng.
3. Đánh giá thẩm quyền Chủ tịch UBND xã.
4. Xác định trường hợp phải đăng ký hay không phải đăng ký.
5. Đánh giá quyền sử dụng đất.
6. Đánh giá công trình và nhu cầu cải tạo.
7. Đánh giá loại khoáng sản, diện tích, tọa độ, cao độ, mặt cắt, mức sâu, phương pháp tính và khối lượng.
8. Đánh giá nơi sử dụng khoáng sản, tuyến vận chuyển và thời gian.
9. Đánh giá nghĩa vụ tài chính.
10. Đánh giá môi trường, giao thông, an toàn, hộ liền kề.
11. Chỉ ra toàn bộ mâu thuẫn, sai sót, thiếu tài liệu.
12. Chấm điểm rủi ro theo Module 11.
13. Kết luận có đủ căn cứ trình ký hay không.
14. Đề xuất hướng xử lý an toàn.

Không dùng cụm “cơ bản đủ điều kiện” nếu còn thiếu nội dung trọng yếu.
```

---

## 3. Prompt kiểm tra thành phần hồ sơ

```text
Hãy đối chiếu hồ sơ đính kèm với thủ tục hành chính hiện hành về xác nhận đăng ký thu hồi khoáng sản tại tỉnh Nghệ An.

Lập bảng gồm:
- Thành phần hồ sơ theo quy định.
- Tài liệu đã có.
- Tài liệu chưa có.
- Tài liệu có nhưng chưa hợp lệ.
- Nội dung cần xác minh thêm.
- Cách xử lý.

Phân biệt rõ:
1. Thành phần hồ sơ bắt buộc của thủ tục hành chính.
2. Tài liệu phục vụ thẩm định chuyên môn.
3. Tài liệu cơ quan nhà nước có thể chủ động xác minh.

Không yêu cầu thêm tài liệu ngoài quy định nếu không có căn cứ.
```

---

## 4. Prompt phát hiện mâu thuẫn hồ sơ

```text
Hãy trích xuất và đối chiếu toàn bộ thông tin trong các tài liệu đính kèm.

Kiểm tra tối thiểu:
- Họ tên, CCCD, địa chỉ.
- Thửa đất, tờ bản đồ, diện tích.
- Loại đất.
- Tên công trình.
- Loại khoáng sản.
- Diện tích thu hồi.
- Tọa độ.
- Cao độ, mức sâu.
- Khối lượng.
- Thời gian.
- Nơi sử dụng.
- Số, ngày văn bản.
- Số tiền bằng số và bằng chữ.

Lập bảng:
| Nội dung | Tài liệu 1 | Tài liệu 2 | Mâu thuẫn | Mức độ | Cách xử lý |

Không tự sửa số liệu nếu chưa có căn cứ.
```

---

# PHẦN II. PROMPT ĐÁNH GIÁ THẨM QUYỀN

## 5. Prompt xác định thẩm quyền

```text
Căn cứ hồ sơ và quy định hiện hành, hãy xác định chính xác nội dung nào thuộc:
- Thẩm quyền Chủ tịch UBND xã.
- Thẩm quyền UBND xã.
- Trách nhiệm quản lý địa bàn của xã.
- Thẩm quyền UBND tỉnh hoặc Sở Nông nghiệp và Môi trường.
- Thẩm quyền cơ quan Thuế.
- Thẩm quyền cơ quan Công an.

Kết luận theo một trong các phương án:
1. Thuộc thẩm quyền xã.
2. Thuộc trách nhiệm phối hợp nhưng không thuộc thẩm quyền quyết định.
3. Vượt thẩm quyền.
4. Chưa đủ căn cứ.
5. Cần xin ý kiến Sở.

Đặc biệt kiểm tra nguy cơ biến giấy xác nhận thu hồi thành giấy phép khai thác mỏ.
```

---

## 6. Prompt rà soát báo cáo Đảng ủy

```text
Hãy rà soát dự thảo văn bản UBND xã báo cáo Thường trực Đảng ủy/Ban Thường vụ Đảng ủy về hồ sơ khoáng sản.

Kiểm tra:
- Có để Đảng ủy quyết thay thủ tục hành chính không.
- Có khẳng định hồ sơ đủ điều kiện khi chưa thẩm định xong không.
- Có sử dụng đúng cụm “xin chủ trương lãnh đạo, chỉ đạo, kiểm tra, giám sát” không.
- Có khẳng định thẩm quyền giải quyết thuộc Chủ tịch UBND xã theo pháp luật không.
- Có cảnh báo không hợp thức hóa khai thác trái phép không.
- Có nêu phương án xin ý kiến Sở khi cần không.

Sau đó hoàn thiện lại dự thảo theo hướng an toàn pháp lý.
```

---

# PHẦN III. PROMPT ĐẤT ĐAI VÀ CÔNG TRÌNH

## 7. Prompt kiểm tra đất đai

```text
Hãy thẩm định điều kiện đất đai của hồ sơ.

Kiểm tra:
- Chủ sử dụng đất.
- Giấy chứng nhận.
- Thửa đất, tờ bản đồ, diện tích.
- Mục đích sử dụng.
- Tranh chấp, kê biên, thu hồi.
- Quy hoạch.
- Đất công, đất rừng, hành lang.
- Khả năng phát sinh chuyển mục đích trái phép.
- Phạm vi thu hồi có nằm hoàn toàn trong thửa đất không.

Kết luận rõ:
- Đủ căn cứ.
- Chưa đủ căn cứ.
- Có rủi ro.
- Có tiêu chí loại trừ.
```

---

## 8. Prompt kiểm tra công trình thực tế

```text
Hãy đánh giá công trình làm căn cứ phát sinh nhu cầu thu hồi khoáng sản.

Phân tích:
- Tên, vị trí, quy mô công trình.
- Có giấy phép xây dựng hoặc thuộc trường hợp miễn hay không.
- Có bản vẽ, cao độ, tiến độ không.
- Khối lượng đào có tương xứng công trình không.
- Sau cải tạo có thể triển khai công trình thực tế không.
- Có dấu hiệu lấy công trình làm lý do để khai thác đất san lấp không.

Nếu công trình nhỏ nhưng khối lượng lớn, phải cảnh báo rủi ro cao.
```

---

# PHẦN IV. PROMPT KỸ THUẬT KHOÁNG SẢN

## 9. Prompt kiểm tra tọa độ và ranh giới

```text
Hãy kiểm tra bảng tọa độ và bản đồ khu vực thu hồi khoáng sản.

Kiểm tra:
- Hệ tọa độ VN-2000.
- Kinh tuyến trục, múi chiếu.
- Thứ tự các điểm góc.
- Đường bao có khép kín không.
- Có tự cắt không.
- Diện tích tính từ tọa độ có phù hợp hồ sơ không.
- Khu vực có nằm trong thửa đất không.
- Tọa độ giữa bản đăng ký, bản đồ, giấy xác nhận có thống nhất không.

Nếu không thể xác minh từ tài liệu, ghi rõ nội dung cần đơn vị đo đạc kiểm tra.
```

---

## 10. Prompt kiểm tra mặt cắt, cao độ và mức sâu

```text
Hãy rà soát hồ sơ kỹ thuật về cao độ, mặt cắt và mức sâu.

Kiểm tra:
- Cao độ hiện trạng.
- Cao độ thiết kế sau cải tạo.
- Mức sâu lớn nhất và nhỏ nhất.
- Mặt cắt dọc, ngang.
- Độ dốc taluy.
- Tường chắn.
- Thoát nước.
- Sự thống nhất giữa bản vẽ và văn bản.

Chỉ ra lỗi thuật ngữ như nhầm “mức sâu thấp nhất” với “mức sâu lớn nhất”.
```

---

## 11. Prompt kiểm tra phương pháp tính khối lượng

```text
Hãy thẩm định phương pháp tính khối lượng khoáng sản.

Yêu cầu:
- Trích rõ công thức hồ sơ đang sử dụng.
- Kiểm tra dữ liệu đầu vào.
- Đánh giá phương pháp có phù hợp địa hình không.
- Kiểm tra diện tích, cao độ, mặt cắt.
- Kiểm tra phép tính.
- Đánh giá sai số.
- Đề xuất phương pháp phù hợp hơn nếu cần.

Không chấp nhận công thức trung bình đơn giản nếu địa hình phức tạp mà không có giải trình.
```

---

## 12. Prompt xác định loại khoáng sản

```text
Căn cứ hồ sơ, ảnh hiện trạng và tài liệu chuyên môn, hãy đánh giá loại khoáng sản.

Phân biệt:
- Đất san lấp.
- Đá xây dựng.
- Cát, sỏi.
- Khoáng sản đi kèm.
- Đất đá thải.

Không tự kết luận nếu hồ sơ không đủ. Nếu có dấu hiệu khoáng sản khác, đề xuất dừng phần liên quan và xin ý kiến Sở.
```

---

# PHẦN V. PROMPT NGHĨA VỤ TÀI CHÍNH

## 13. Prompt xác định nghĩa vụ tài chính

```text
Hãy xác định các nghĩa vụ tài chính phát sinh đối với hồ sơ này.

Phân tích:
- Có phải nộp tiền cấp quyền không.
- Thuế tài nguyên.
- Phí bảo vệ môi trường.
- Hóa đơn, chứng từ.
- Tiền thuê đất hoặc nghĩa vụ khác nếu có.
- Thẩm quyền phê duyệt.
- Cơ quan Thuế quản lý.
- Thời hạn và chứng từ cần theo dõi.

Phân biệt trường hợp sử dụng tại chỗ với cung cấp cho công trình khác.
```

---

## 14. Prompt tính tiền cấp quyền

```text
Hãy kiểm tra và tính tiền cấp quyền khai thác khoáng sản theo công thức:

T = Q × G × R
G = Gtn × Kqđ (nếu áp dụng)

Dữ liệu:
- Q = ...
- Gtn = ...
- Kqđ = ...
- R = ...
- Loại khoáng sản = ...
- Văn bản giá áp dụng = ...

Yêu cầu:
1. Kiểm tra văn bản giá có đúng thời điểm không.
2. Kiểm tra loại khoáng sản.
3. Hiển thị từng bước tính.
4. Kiểm tra đơn vị.
5. Ghi số tiền bằng chữ.
6. Cảnh báo nếu thiếu thông số.
7. Không dùng giá trị ví dụ hoặc năm cũ.
```

---

## 15. Prompt rà soát quyết định tiền cấp quyền

```text
Hãy thẩm định dự thảo quyết định phê duyệt tiền cấp quyền.

Kiểm tra:
- Tên quyết định.
- Căn cứ.
- Chủ thể.
- Loại khoáng sản.
- Vị trí.
- Q, G, R.
- Tổng tiền.
- Số tiền bằng chữ.
- Số lần nộp.
- Thời hạn.
- Cơ quan Thuế.
- Hiệu lực.
- Cơ quan thi hành.
- Số, ngày tờ trình và giấy xác nhận.

Chỉ ra toàn bộ lỗi và hoàn thiện dự thảo.
```

---

# PHẦN VI. PROMPT KIỂM TRA HIỆN TRƯỜNG

## 16. Prompt lập kế hoạch kiểm tra hiện trạng

```text
Hãy soạn kế hoạch hoặc nội dung kiểm tra hiện trạng hồ sơ thu hồi khoáng sản.

Nêu:
- Mục đích.
- Căn cứ.
- Thành phần.
- Hồ sơ cần mang theo.
- Thiết bị.
- Nội dung kiểm tra.
- Tọa độ, cao độ, mức sâu.
- Công trình.
- Hộ liền kề.
- Tuyến vận chuyển.
- Ảnh, video cần ghi nhận.
- Sản phẩm sau kiểm tra.
```

---

## 17. Prompt soạn biên bản kiểm tra hiện trạng

```text
Căn cứ thông tin tôi cung cấp, hãy soạn biên bản kiểm tra hiện trạng thửa đất phục vụ thẩm định thu hồi khoáng sản.

Biên bản phải có:
- Thời gian, địa điểm.
- Thành phần.
- Thông tin thửa đất.
- Hiện trạng sử dụng.
- Công trình hiện có và dự kiến.
- Địa hình, cao độ, độ dốc.
- Ranh giới khu vực đề nghị.
- Dấu hiệu đã đào trước.
- Hộ liền kề.
- Thoát nước, sạt lở.
- Tuyến vận chuyển.
- Nơi sử dụng.
- Ý kiến các bên.
- Kết luận và kiến nghị.

Không dùng cam kết của hộ để thay giải pháp kỹ thuật.
```

---

## 18. Prompt lập checklist kiểm tra mỏ

```text
Hãy xây dựng checklist kiểm tra mỏ đang hoạt động, gồm:
- Giấy phép.
- Tọa độ, ranh giới.
- Công suất, trữ lượng.
- Thiết kế mỏ.
- Đất đai.
- Môi trường.
- Trạm cân.
- Camera.
- GPS.
- Nhật ký.
- Tồn kho.
- Hóa đơn.
- Thuế, phí.
- Bãi thải.
- An toàn.
- Vận chuyển.
- Vi phạm trước đây.

Chia thành phần kiểm tra hồ sơ, kiểm tra hiện trường và kiểm tra sau cuộc kiểm tra.
```

---

# PHẦN VII. PROMPT KIỂM SOÁT SẢN LƯỢNG VÀ CHỐNG THẤT THU

## 19. Prompt đối chiếu sản lượng

```text
Hãy đối chiếu các nguồn dữ liệu sản lượng tôi cung cấp:
- Trạm cân.
- Camera.
- GPS.
- Nhật ký.
- Tồn kho.
- Hóa đơn.
- Tờ khai thuế.
- Báo cáo doanh nghiệp.
- Công suất giấy phép.

Lập bảng:
| Kỳ | Nguồn dữ liệu | Sản lượng | Chênh lệch | Tỷ lệ | Dấu hiệu | Việc cần xác minh |

Không kết luận gian lận chỉ từ chênh lệch; hãy phân tích các nguyên nhân có thể.
```

---

## 20. Prompt phát hiện thất thu

```text
Hãy đánh giá dấu hiệu thất thu, thất thoát và lãng phí tài nguyên.

Kiểm tra:
- Xe không qua cân.
- Camera mất dữ liệu.
- Tồn kho không kê khai.
- Hóa đơn thiếu.
- Khoáng sản đi kèm.
- Đất đá thải có giá trị.
- Sản lượng thuế thấp.
- Khai thác vượt công suất.
- Vận chuyển sai điểm đến.
- Hồ sơ thu hồi bị lợi dụng.

Đề xuất:
1. Dữ liệu cần bảo toàn.
2. Nội dung yêu cầu giải trình.
3. Cơ quan phối hợp.
4. Kế hoạch kiểm tra.
5. Biện pháp xử lý.
```

---

## 21. Prompt soạn công văn yêu cầu giải trình

```text
Hãy soạn công văn yêu cầu tổ chức/cá nhân giải trình chênh lệch sản lượng.

Phải nêu:
- Căn cứ.
- Dữ liệu đối chiếu.
- Kỳ chênh lệch.
- Mức chênh lệch.
- Tài liệu phải cung cấp.
- Thời hạn.
- Trách nhiệm.
- Hậu quả nếu không giải trình.

Văn phong khách quan, không kết luận vi phạm khi chưa xác minh.
```

---

# PHẦN VIII. PROMPT XỬ LÝ VI PHẠM

## 22. Prompt phân loại hành vi vi phạm

```text
Căn cứ thông tin vụ việc, hãy phân loại:
- Hành vi vi phạm khoáng sản.
- Vi phạm đất đai.
- Vi phạm môi trường.
- Vi phạm giao thông.
- Vi phạm thuế.
- Dấu hiệu tội phạm.
- Tranh chấp dân sự.

Đối với từng hành vi, nêu:
- Chứng cứ cần có.
- Người có thẩm quyền lập biên bản.
- Thẩm quyền xử phạt.
- Có phải chuyển cấp không.
- Biện pháp ngăn chặn.
- Biện pháp khắc phục.

Không tự ghi mức phạt nếu chưa kiểm tra nghị định hiện hành.
```

---

## 23. Prompt soạn biên bản hiện trường vi phạm

```text
Hãy soạn biên bản ghi nhận hiện trường có dấu hiệu khai thác khoáng sản trái phép.

Biên bản phải có:
- Thời gian.
- Vị trí, tọa độ.
- Hiện trạng.
- Máy móc.
- Phương tiện.
- Người có mặt.
- Loại vật chất.
- Diện tích, độ sâu, khối lượng sơ bộ.
- Dấu vết vận chuyển.
- Hồ sơ được xuất trình.
- Ý kiến người liên quan.
- Ảnh, video kèm theo.
- Kiến nghị xử lý.

Không dùng ngôn ngữ kết tội khi chưa có kết luận.
```

---

## 24. Prompt kiểm tra thẩm quyền xử phạt

```text
Hãy xác định thẩm quyền xử lý vụ việc dựa trên:
- Hành vi.
- Chủ thể.
- Khối lượng.
- Giá trị tang vật.
- Mức phạt dự kiến.
- Biện pháp khắc phục.
- Chức danh người xử lý.

Kết luận:
1. Chủ tịch UBND xã có thẩm quyền hay không.
2. Nội dung nào vượt thẩm quyền.
3. Hồ sơ cần chuyển cấp nào.
4. Có dấu hiệu tội phạm cần chuyển Công an hay không.

Không chia nhỏ hành vi để giữ thẩm quyền.
```

---

## 25. Prompt soạn văn bản yêu cầu dừng hoạt động

```text
Hãy soạn văn bản yêu cầu dừng hoạt động khoáng sản khi phát hiện dấu hiệu:
- Vượt ranh giới.
- Vượt mức sâu.
- Vượt khối lượng.
- Sai nơi tiếp nhận.
- Có sạt lở.
- Không thực hiện nghĩa vụ.
- Không chấp hành kiểm tra.

Văn bản phải:
- Nêu căn cứ.
- Nêu hiện trạng.
- Nêu nội dung phải dừng.
- Nêu trách nhiệm bảo vệ hiện trường.
- Nêu thời hạn giải trình.
- Giao cơ quan kiểm tra.
- Không sử dụng từ “thu hồi giấy phép” nếu xã không có thẩm quyền.
```

---

# PHẦN IX. PROMPT ĐÁNH GIÁ RỦI RO

## 26. Prompt chấm điểm rủi ro hồ sơ

```text
Áp dụng Module 11, hãy chấm điểm rủi ro 100 điểm cho hồ sơ.

Chấm theo 10 nhóm:
1. Thẩm quyền.
2. Đất đai.
3. Công trình.
4. Kỹ thuật.
5. Quy mô, thời gian.
6. Nơi sử dụng, vận chuyển.
7. Tài chính.
8. Môi trường, an toàn.
9. Cộng đồng.
10. Lịch sử tuân thủ.

Lập bảng:
| Nhóm | Điểm tối đa | Điểm chấm | Căn cứ | Cảnh báo |

Sau đó:
- Kiểm tra tiêu chí loại trừ.
- Kết luận mức rủi ro.
- Nêu 5 rủi ro lớn nhất.
- Đề xuất biện pháp giảm rủi ro.
- Kết luận có nên trình Chủ tịch ký hay không.
```

---

## 27. Prompt cảnh báo trước trình ký

```text
Hãy đóng vai trò trợ lý pháp lý cuối cùng của Chủ tịch UBND xã.

Rà soát toàn bộ bộ hồ sơ trình ký và trả lời:
1. Có đúng thẩm quyền không.
2. Có căn cứ pháp lý mới nhất không.
3. Có thiếu tài liệu trọng yếu không.
4. Có mâu thuẫn số liệu không.
5. Có dấu hiệu khai thác trá hình không.
6. Nghĩa vụ tài chính đã rõ chưa.
7. Phương án giám sát đã đủ chưa.
8. Có tiêu chí loại trừ không.
9. Rủi ro cho Chủ tịch là gì.
10. Kết luận: ký, chưa ký, không ký hoặc xin ý kiến cấp trên.

Không dùng ngôn ngữ né tránh; phải đưa ra khuyến nghị rõ ràng.
```

---

# PHẦN X. PROMPT SOẠN THẢO VĂN BẢN

## 28. Prompt soạn báo cáo thẩm định

```text
Hãy soạn Báo cáo thẩm định của Phòng Kinh tế về hồ sơ thu hồi khoáng sản.

Bố cục:
1. Căn cứ.
2. Thông tin hồ sơ.
3. Quá trình kiểm tra.
4. Đất đai.
5. Công trình.
6. Loại khoáng sản.
7. Diện tích, tọa độ, cao độ, mức sâu.
8. Phương pháp và khối lượng.
9. Nơi sử dụng.
10. Thời gian, vận chuyển.
11. Nghĩa vụ tài chính.
12. Môi trường, an toàn.
13. Hộ liền kề.
14. Đánh giá dấu hiệu khai thác trá hình.
15. Chấm điểm rủi ro.
16. Kết luận và kiến nghị.

Chỉ kết luận đủ điều kiện khi hồ sơ chứng minh đầy đủ.
```

---

## 29. Prompt soạn tờ trình

```text
Hãy soạn Tờ trình của Phòng Kinh tế trình Chủ tịch UBND xã xem xét hồ sơ thu hồi khoáng sản.

Nội dung phải:
- Tóm tắt hồ sơ.
- Dẫn báo cáo thẩm định.
- Nêu kết quả kiểm tra.
- Nêu thông số kỹ thuật.
- Nêu nghĩa vụ tài chính.
- Nêu rủi ro.
- Nêu đề xuất rõ.
- Liệt kê hồ sơ kèm theo.

Không trình ký nếu báo cáo thẩm định chưa đủ căn cứ.
```

---

## 30. Prompt soạn giấy xác nhận

```text
Hãy soạn Giấy xác nhận đăng ký thu hồi khoáng sản theo mẫu hiện hành.

Chỉ sử dụng dữ liệu tôi cung cấp, không tự tạo:
- Tên người.
- Thửa đất.
- Tọa độ.
- Khối lượng.
- Thời gian.
- Nơi sử dụng.
- Nghĩa vụ tài chính.

Giấy xác nhận phải có:
- Loại khoáng sản.
- Phạm vi.
- Cao độ, mức sâu.
- Khối lượng.
- Thời gian.
- Nơi sử dụng.
- Trách nhiệm môi trường.
- An toàn.
- Vận chuyển.
- Báo cáo.
- Kiểm tra, giám sát.
- Dừng hoạt động khi có vi phạm.

Không biến giấy xác nhận thành giấy phép khai thác mỏ.
```

---

## 31. Prompt soạn văn bản xin ý kiến Sở

```text
Hãy soạn công văn UBND xã xin ý kiến Sở Nông nghiệp và Môi trường.

Công văn phải:
- Tóm tắt vụ việc.
- Nêu hồ sơ đã có.
- Nêu kết quả kiểm tra.
- Nêu vướng mắc cụ thể.
- Nêu quan điểm sơ bộ.
- Nêu rủi ro.
- Đặt câu hỏi xin ý kiến theo từng nội dung.
- Liệt kê tài liệu kèm theo.

Không hỏi chung chung và không chuyển toàn bộ trách nhiệm quyết định cho Sở.
```

---

## 32. Prompt soạn kế hoạch giám sát

```text
Hãy soạn Kế hoạch giám sát hoạt động thu hồi khoáng sản.

Nội dung:
- Mục đích.
- Phạm vi.
- Thời gian.
- Chủ thể được giám sát.
- Mốc giới.
- Khối lượng.
- Phương tiện.
- Tuyến vận chuyển.
- Nơi nhận.
- Tần suất kiểm tra.
- Nhật ký.
- Phân công Phòng Kinh tế, Công an xã, xóm.
- Chế độ báo cáo.
- Dấu hiệu phải dừng.
- Xử lý vi phạm.
```

---

# PHẦN XI. PROMPT QUẢN LÝ DỮ LIỆU

## 33. Prompt tạo cơ sở dữ liệu mỏ

```text
Hãy thiết kế bảng dữ liệu quản lý mỏ cấp xã.

Các nhóm trường:
- Định danh.
- Giấy phép.
- Tọa độ, diện tích.
- Trữ lượng, công suất.
- Đất đai.
- Môi trường.
- Trạm cân, camera, GPS.
- Sản lượng.
- Nghĩa vụ tài chính.
- Kiểm tra.
- Vi phạm.
- Cảnh báo.
- Hồ sơ tài liệu.

Đề xuất kiểu dữ liệu, trường bắt buộc, quy tắc kiểm tra và cảnh báo.
```

---

## 34. Prompt tạo dashboard Chủ tịch

```text
Hãy thiết kế dashboard quản lý khoáng sản dành cho Chủ tịch UBND xã.

Hiển thị:
- Tổng số mỏ.
- Mỏ đang hoạt động.
- Mỏ sắp hết hạn.
- Hồ sơ thu hồi.
- Điểm nguy cơ.
- Sản lượng.
- Nghĩa vụ tài chính.
- Camera, cân mất kết nối.
- Vi phạm.
- Phản ánh.
- Nhiệm vụ quá hạn.

Phân loại cảnh báo xanh, vàng, cam, đỏ và đề xuất hành động khi bấm vào từng cảnh báo.
```

---

# PHẦN XII. PROMPT KIỂM SOÁT CHẤT LƯỢNG VĂN BẢN

## 35. Prompt rà soát thể thức và nội dung

```text
Hãy rà soát dự thảo văn bản hành chính theo 4 lớp:

Lớp 1 – Thẩm quyền:
- Chủ thể ban hành.
- Người ký.
- Loại văn bản.

Lớp 2 – Căn cứ:
- Hiệu lực.
- Văn bản sửa đổi.
- Mức độ liên quan.

Lớp 3 – Nội dung:
- Số liệu.
- Tên người.
- Thửa đất.
- Tọa độ.
- Khối lượng.
- Trách nhiệm.
- Thời hạn.

Lớp 4 – Thể thức:
- Số, ký hiệu.
- Địa danh, ngày tháng.
- Nơi nhận.
- Ký, đóng dấu.
- Phụ lục.

Lập bảng lỗi và hoàn thiện lại dự thảo.
```

---

## 36. Prompt kiểm tra hồ sơ trước phát hành

```text
Hãy thực hiện kiểm soát cuối cùng trước phát hành.

Trả lời Có/Không cho:
- Đúng thẩm quyền.
- Đúng căn cứ.
- Đúng mẫu.
- Đúng chủ thể.
- Đúng số liệu.
- Đúng thời gian.
- Đúng nghĩa vụ.
- Có phương án giám sát.
- Không có tiêu chí loại trừ.
- Không hợp thức hóa vi phạm.

Nếu có bất kỳ mục “Không”, phải ghi rõ chưa được phát hành và lý do.
```

---

# PHẦN XIII. PROMPT BÁO CÁO LÃNH ĐẠO

## 37. Prompt tóm tắt cho Chủ tịch

```text
Hãy tóm tắt hồ sơ này cho Chủ tịch UBND xã trong tối đa 10 ý:

- Bản chất vụ việc.
- Thẩm quyền.
- Quy mô.
- Điểm bất thường.
- Nghĩa vụ tài chính.
- Tác động môi trường.
- Rủi ro pháp lý.
- Tài liệu còn thiếu.
- Hướng xử lý.
- Khuyến nghị ký hay chưa ký.

Văn phong ngắn, rõ, không dùng thuật ngữ kỹ thuật không cần thiết.
```

---

## 38. Prompt báo cáo tiến độ

```text
Hãy lập báo cáo tiến độ xử lý hồ sơ khoáng sản.

Bảng gồm:
| Nhiệm vụ | Người chủ trì | Hạn | Trạng thái | Vướng mắc | Rủi ro | Việc tiếp theo |

Phân loại:
- Hoàn thành.
- Đang thực hiện.
- Chờ bổ sung.
- Chờ ý kiến Sở.
- Quá hạn.
- Có nguy cơ vi phạm.
```

---

# PHẦN XIV. PROMPT TỔNG HỢP HỒ SƠ

## 39. Prompt lập danh mục hồ sơ hoàn chỉnh

```text
Hãy lập danh mục toàn bộ hồ sơ cần có để trình Chủ tịch UBND xã ký xác nhận thu hồi khoáng sản.

Chia thành:
1. Hồ sơ tiếp nhận.
2. Hồ sơ pháp lý đất đai.
3. Hồ sơ công trình.
4. Hồ sơ kỹ thuật.
5. Hồ sơ thẩm định.
6. Hồ sơ tài chính.
7. Dự thảo văn bản.
8. Hồ sơ giám sát.
9. Hồ sơ lưu sau ban hành.

Đánh dấu tài liệu bắt buộc, tài liệu phục vụ thẩm định và tài liệu phát sinh sau ký.
```

---

## 40. Prompt đóng hồ sơ

```text
Hãy rà soát điều kiện đóng hồ sơ thu hồi khoáng sản.

Kiểm tra:
- Đã kết thúc thời gian.
- Đã đo lại hiện trạng.
- Khối lượng thực tế.
- Nơi tiếp nhận.
- Nghĩa vụ tài chính.
- Hoàn nguyên.
- Taluy, thoát nước.
- Hộ liền kề.
- Khiếu nại.
- Vi phạm.
- Báo cáo kết thúc.
- Hồ sơ lưu.

Kết luận:
- Đủ điều kiện đóng.
- Chưa đủ.
- Cần khắc phục.
- Cần xử lý vi phạm.
```

---

## 41. Prompt hệ thống dùng thường xuyên

```text
Luôn áp dụng toàn bộ bộ Skill quản lý khoáng sản cấp xã Nghĩa Lâm.

Nguyên tắc bắt buộc:
- Không tự tạo dữ liệu.
- Không viện dẫn văn bản chưa kiểm tra.
- Không trình ký khi thiếu căn cứ.
- Luôn kiểm tra thẩm quyền, đất đai, công trình, kỹ thuật, nơi sử dụng, tài chính, môi trường và giám sát.
- Hồ sơ lớn, kéo dài, vận chuyển ra ngoài hoặc nhiều hộ là rủi ro cao.
- Không hợp thức hóa khai thác trái phép.
- Khi còn vướng mắc phải đề xuất xin ý kiến Sở.
- Khi báo cáo Đảng ủy không để Đảng ủy quyết thay thủ tục hành chính.
- Mọi kết luận phải nêu căn cứ và mức độ chắc chắn.
```

---

## 42. Nhật ký phiên bản

### v3.0 — 06/8/2026

- Xây dựng bộ prompt chuyên dụng theo toàn bộ vòng đời hồ sơ.
- Bổ sung prompt thẩm quyền, đất đai, công trình, kỹ thuật và tài chính.
- Bổ sung prompt kiểm tra hiện trường, sản lượng và chống thất thu.
- Bổ sung prompt xử lý vi phạm và đánh giá rủi ro.
- Bổ sung prompt soạn văn bản, quản lý dữ liệu và dashboard.
- Bổ sung prompt kiểm soát chất lượng trước trình ký.
- Bổ sung prompt tóm tắt lãnh đạo và đóng hồ sơ.

---

**Kết thúc Module 14 — AI Prompts.**
