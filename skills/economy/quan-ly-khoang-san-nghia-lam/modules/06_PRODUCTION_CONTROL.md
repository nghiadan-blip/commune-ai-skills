# 06_PRODUCTION_CONTROL.md

# KIỂM SOÁT SẢN LƯỢNG, TRẠM CÂN, CAMERA, GPS VÀ SỔ SÁCH KHOÁNG SẢN CẤP XÃ NGHĨA LÂM

> **Phiên bản:** 3.0  
> **Mốc cập nhật:** 06/8/2026  
> **Phạm vi:** Kiểm soát sản lượng khai thác, thu hồi, chế biến, tồn kho, vận chuyển và tiêu thụ khoáng sản trên địa bàn xã Nghĩa Lâm; sử dụng dữ liệu trạm cân, camera, thiết bị định vị, nhật ký và chứng từ để phục vụ quản lý nhà nước, chống thất thu và phát hiện vi phạm.  
> **Tính chất:** Module nghiệp vụ giám sát và đối chiếu dữ liệu; không thay thế chức năng thanh tra, thuế, kiểm định thiết bị hoặc thẩm quyền của Sở Nông nghiệp và Môi trường.

---

## 1. Mục tiêu của module

Module này hướng dẫn AI và cơ quan tham mưu:

- Kiểm soát sản lượng thực tế theo toàn bộ chuỗi khai thác.
- Đối chiếu dữ liệu từ giấy phép, trạm cân, camera, GPS, sổ sách, hóa đơn và kê khai thuế.
- Phát hiện chênh lệch bất thường, khai thác vượt công suất, vượt phạm vi hoặc thất thoát tài nguyên.
- Theo dõi khoáng sản nguyên khai, sản phẩm sau chế biến, đất đá thải và tồn kho.
- Hỗ trợ UBND xã kiểm tra doanh nghiệp nhưng không làm thay cơ quan Thuế hoặc cơ quan cấp phép.
- Xây dựng cơ chế cảnh báo tự động và báo cáo cho Chủ tịch UBND xã.
- Lưu trữ đầy đủ dữ liệu phục vụ kiểm tra, xác minh và xử lý vi phạm.

---

## 2. Nguyên tắc kiểm soát sản lượng

### 2.1. Kiểm soát từ đầu vào đến đầu ra

Phải theo dõi tối thiểu:

1. Khối lượng khoáng sản nguyên khai.
2. Khối lượng đưa vào chế biến.
3. Khối lượng sản phẩm sau chế biến.
4. Khối lượng đất đá thải.
5. Khối lượng nhập kho.
6. Khối lượng xuất kho.
7. Khối lượng tồn kho.
8. Khối lượng vận chuyển.
9. Khối lượng kê khai thuế.
10. Khối lượng tính tiền cấp quyền.

### 2.2. Dữ liệu phải thống nhất

Các nguồn dữ liệu phải có khả năng đối chiếu:

- Trạm cân.
- Camera.
- Nhật ký khai thác.
- Nhật ký kho.
- Sổ theo dõi sản lượng.
- Phiếu xuất, nhập.
- Hóa đơn.
- Chứng từ vận chuyển.
- Báo cáo định kỳ.
- Hồ sơ kê khai thuế, phí.
- Bản đồ hiện trạng và mặt cắt.

### 2.3. Không chỉ dựa vào doanh nghiệp tự báo cáo

Nếu có dấu hiệu bất thường, UBND xã phải:

- Yêu cầu giải trình.
- Kiểm tra thực địa.
- Đối chiếu dữ liệu độc lập.
- Phối hợp cơ quan Thuế, Sở, Công an.
- Không tự kết luận gian lận nếu chưa đủ chứng cứ.

### 2.4. Gắn sản lượng với giấy phép

Phải đối chiếu:

- Công suất năm.
- Trữ lượng được phép.
- Phạm vi, tọa độ.
- Độ sâu.
- Thời gian khai thác.
- Loại khoáng sản.
- Phương pháp khai thác.
- Sản phẩm được phép thu hồi.

---

## 3. Nguồn dữ liệu kiểm soát

## 3.1. Trạm cân

Dữ liệu tối thiểu:

- Thời gian cân.
- Biển số xe.
- Trọng lượng xe không tải.
- Trọng lượng toàn bộ.
- Khối lượng hàng.
- Loại khoáng sản.
- Điểm đi.
- Điểm đến.
- Người vận hành.
- Số phiếu cân.
- Ảnh xe tại thời điểm cân.

### Yêu cầu quản lý

- Trạm cân phải hoạt động ổn định.
- Dữ liệu không được chỉnh sửa không để lại dấu vết.
- Có sao lưu.
- Có đồng bộ thời gian.
- Có danh sách người sử dụng.
- Có chế độ bảo trì.
- Có phương án khi mất điện, mất mạng.
- Không cân ngoài hệ thống để né ghi nhận.

---

## 3.2. Camera giám sát

Vị trí ưu tiên:

- Cổng ra vào mỏ.
- Trạm cân.
- Khu khai thác.
- Khu chế biến.
- Kho, bãi tập kết.
- Tuyến vận chuyển trọng điểm nếu có yêu cầu.

Dữ liệu cần theo dõi:

- Thời gian.
- Biển số xe.
- Chiều xe vào, ra.
- Tình trạng có hàng hay không.
- Hoạt động máy xúc, máy nghiền.
- Hoạt động ngoài giờ.
- Dữ liệu bị mất hoặc che khuất.

### Cảnh báo

- Camera mất tín hiệu.
- Góc quay bị thay đổi.
- Hình ảnh mờ, không đọc được biển số.
- Không lưu đủ thời gian.
- Có xe ra nhưng không có phiếu cân.
- Có hoạt động ban đêm bất thường.

---

## 3.3. Thiết bị định vị GPS

Dùng để theo dõi khi pháp luật, giấy phép, chỉ đạo hoặc phương án quản lý yêu cầu.

Dữ liệu:

- Biển số xe.
- Thời gian.
- Vị trí.
- Tuyến đường.
- Điểm dừng.
- Tốc độ.
- Thời gian vào, ra mỏ.
- Điểm tập kết, tiêu thụ.

### Dấu hiệu bất thường

- Xe đi sai tuyến.
- Xe dừng tại bãi không đăng ký.
- Xe quay đầu nhiều lần.
- Thiết bị mất kết nối.
- Tọa độ không phù hợp.
- Xe hoạt động ngoài khung giờ.

---

## 3.4. Sổ sách và nhật ký

Tối thiểu gồm:

- Sổ theo dõi khoáng sản nguyên khai.
- Sổ theo dõi đất đá thải.
- Sổ chế biến.
- Sổ nhập, xuất kho.
- Sổ vận chuyển.
- Nhật ký khai thác.
- Nhật ký vận hành thiết bị.
- Nhật ký sự cố.
- Nhật ký bảo trì cân, camera.

### Nguyên tắc ghi sổ

- Ghi hằng ngày.
- Không để trống.
- Không ghi dồn vào cuối tháng.
- Có người lập, người kiểm tra.
- Số liệu phải khớp với phiếu cân.
- Sai sót phải có giải trình và dấu vết chỉnh sửa.

---

## 3.5. Bản đồ hiện trạng và mặt cắt

Dùng để kiểm tra:

- Khối lượng đã khai thác.
- Phạm vi.
- Cao độ.
- Độ sâu.
- Trữ lượng còn lại.
- Bãi thải.
- Khu vực bị ảnh hưởng.

Không chỉ dùng bản đồ cấp phép ban đầu; phải cập nhật theo định kỳ hoặc yêu cầu pháp luật.

---

## 3.6. Hồ sơ thuế và tài chính

Dữ liệu đối chiếu:

- Thuế tài nguyên.
- Phí bảo vệ môi trường.
- Tiền cấp quyền.
- Hóa đơn.
- Doanh thu.
- Tồn kho.
- Sản lượng tiêu thụ.
- Khối lượng đã khai thác nhưng chưa bán.

---

## 4. Chu trình kiểm soát sản lượng

### Bước 1. Xác định sản lượng chuẩn

Từ:

- Giấy phép.
- Thiết kế mỏ.
- Kế hoạch năm.
- Trữ lượng còn lại.
- Công suất.
- Thời gian hoạt động.

### Bước 2. Thu thập dữ liệu thực tế

- Trạm cân.
- Camera.
- GPS.
- Nhật ký.
- Kho.
- Chế biến.
- Vận chuyển.
- Hóa đơn.
- Thuế.

### Bước 3. Chuẩn hóa dữ liệu

- Đơn vị tính.
- Thời gian.
- Loại khoáng sản.
- Biển số xe.
- Điểm đi, điểm đến.
- Mã phiếu.
- Mã lô hàng.

### Bước 4. Đối chiếu

- Cân với camera.
- Cân với nhật ký.
- Xuất kho với hóa đơn.
- Vận chuyển với GPS.
- Sản lượng với thuế.
- Sản lượng với công suất.
- Sản lượng với trữ lượng.

### Bước 5. Phân tích chênh lệch

- Chênh lệch số lượng.
- Chênh lệch thời gian.
- Chênh lệch loại khoáng sản.
- Chênh lệch điểm đến.
- Chênh lệch tồn kho.
- Chênh lệch thuế.

### Bước 6. Xử lý

- Yêu cầu giải trình.
- Kiểm tra dữ liệu gốc.
- Kiểm tra hiện trường.
- Phối hợp cơ quan chuyên môn.
- Lập hồ sơ xử lý nếu có vi phạm.

---

## 5. Công thức đối chiếu cơ bản

### 5.1. Tồn kho

`Tồn cuối kỳ = Tồn đầu kỳ + Nhập trong kỳ - Xuất trong kỳ`

### 5.2. Sản lượng thực tế

`Sản lượng thực tế = Tổng khối lượng qua cân hợp lệ + Khối lượng xác định bằng phương pháp đo đạc hợp pháp khác`

### 5.3. Hệ số chênh lệch

`Tỷ lệ chênh lệch (%) = |Số liệu A - Số liệu B| / Số liệu đối chiếu × 100`

### 5.4. Công suất thực hiện

`Tỷ lệ công suất = Sản lượng thực tế năm / Công suất được phép năm × 100`

### 5.5. Khối lượng bình quân chuyến

`Khối lượng bình quân/chuyến = Tổng khối lượng / Tổng số chuyến hợp lệ`

---

## 6. Các phép kiểm tra tự động

Hệ thống nên tự kiểm tra:

- Phiếu cân trùng số.
- Xe xuất hàng nhưng không có phiếu cân.
- Phiếu cân không có ảnh.
- Camera ghi nhận xe ra nhiều hơn số phiếu cân.
- Xe không có trong danh sách phương tiện.
- Xe đi sai điểm đến.
- Tồn kho âm.
- Sản lượng vượt công suất.
- Hoạt động sau ngày giấy phép hết hạn.
- Khai thác loại khoáng sản không có trong giấy phép.
- Mất dữ liệu cân hoặc camera kéo dài.
- Số liệu thuế thấp hơn nhiều so với sản lượng.
- Tỷ lệ đất đá thải bất thường.
- Sản lượng tăng đột biến vào cuối kỳ.

---

## 7. Quản lý khoáng sản tồn kho

Phải theo dõi:

- Loại khoáng sản.
- Nguồn hình thành.
- Vị trí.
- Khối lượng.
- Thời điểm nhập kho.
- Chất lượng.
- Tình trạng tiêu thụ.
- Nghĩa vụ tài chính.
- Biện pháp bảo quản.
- Rủi ro môi trường.

### Cảnh báo

- Tồn kho lớn kéo dài.
- Tồn kho không phù hợp diện tích bãi.
- Tồn kho không kê khai.
- Khoáng sản tồn bị ghi thành chất thải.
- Không có chứng từ nhập.
- Không xác định được nguồn.

---

## 8. Quản lý khoáng sản đi kèm và đất đá thải

Không được mặc định mọi vật chất ngoài sản phẩm chính là chất thải.

Phải xác định:

- Có giá trị sử dụng hay không.
- Có trong giấy phép, dự án, thiết kế không.
- Có khoáng sản đi kèm không.
- Có nghĩa vụ tài chính không.
- Có được phép tiêu thụ không.
- Có phải báo cáo phát hiện mới không.

### Dấu hiệu vi phạm

- Khoáng sản giá trị cao bị kê khai là đất đá thải.
- Bán đất đá thải nhưng không có hồ sơ.
- Đưa cát, đá xây dựng đủ tiêu chuẩn đi san lấp.
- Không ghi nhận khoáng sản đi kèm.

---

## 9. Kiểm soát hồ sơ thu hồi khoáng sản

Đối với hộ gia đình, cá nhân:

- Ghi nhận khối lượng dự kiến.
- Theo dõi số chuyến xe.
- Khối lượng bình quân chuyến.
- Nơi tiếp nhận.
- Thời gian.
- Khối lượng còn lại.
- Khối lượng thực tế kết thúc.
- Chứng từ nghĩa vụ tài chính nếu có.

### Cảnh báo

- Số chuyến vượt phương án.
- Xe đi sai nơi nhận.
- Hoạt động ngoài thời gian.
- Khối lượng thực tế vượt xác nhận.
- Không có nhật ký.
- Không có xác nhận nơi tiếp nhận.

---

## 10. Kiểm tra tính toàn vẹn dữ liệu

### 10.1. Đồng bộ thời gian

- Trạm cân.
- Camera.
- GPS.
- Hệ thống.
- Máy chủ.

Sai lệch thời gian làm giảm giá trị chứng cứ.

### 10.2. Chống chỉnh sửa

- Phân quyền người dùng.
- Lưu lịch sử.
- Khóa dữ liệu kỳ đã chốt.
- Sao lưu.
- Chữ ký số hoặc xác nhận điện tử khi phù hợp.
- Không xóa dữ liệu gốc.

### 10.3. Kiểm tra dữ liệu mất

Phải ghi:

- Thời gian bắt đầu mất.
- Nguyên nhân.
- Biện pháp khắc phục.
- Dữ liệu thay thế.
- Người chịu trách nhiệm.
- Báo cáo cơ quan có thẩm quyền nếu cần.

---

## 11. Quy trình kiểm tra tại mỏ

### Trước kiểm tra

- Xem giấy phép.
- Xem sản lượng.
- Xem cảnh báo.
- Xem dữ liệu cân, camera.
- Xem phản ánh.
- Chuẩn bị biểu mẫu.

### Tại hiện trường

- Kiểm tra trạm cân.
- Kiểm tra camera.
- Kiểm tra kho.
- Đối chiếu sổ.
- Kiểm tra xe.
- Kiểm tra vị trí khai thác.
- Ghi nhận tọa độ.
- Chụp ảnh.
- Lấy bản sao dữ liệu cần thiết.

### Sau kiểm tra

- Lập biên bản.
- Tính chênh lệch.
- Yêu cầu giải trình.
- Đề xuất xử lý.
- Cập nhật cơ sở dữ liệu.
- Theo dõi khắc phục.

---

## 12. Cơ chế cảnh báo

### Mức xanh

- Dữ liệu đầy đủ.
- Không có chênh lệch đáng kể.
- Thiết bị hoạt động bình thường.

### Mức vàng

- Thiếu một số dữ liệu.
- Có chênh lệch nhỏ.
- Thiết bị gián đoạn ngắn.
- Cần theo dõi.

### Mức cam

- Chênh lệch đáng kể.
- Mất dữ liệu kéo dài.
- Sản lượng tăng bất thường.
- Tồn kho không rõ.

### Mức đỏ

- Vượt công suất.
- Hoạt động ngoài giấy phép.
- Dữ liệu bị can thiệp.
- Có dấu hiệu trốn nghĩa vụ tài chính.
- Khai thác trái phép.
- Mất toàn bộ khả năng kiểm soát.

---

## 13. Báo cáo kiểm soát sản lượng

Báo cáo tháng/quý nên có:

- Sản lượng theo giấy phép.
- Sản lượng thực tế.
- Sản lượng qua cân.
- Sản lượng kê khai thuế.
- Tồn kho.
- Số chuyến xe.
- Số ngày hoạt động.
- Thiết bị giám sát.
- Chênh lệch.
- Giải trình.
- Vi phạm.
- Kiến nghị.

---

## 14. Phân công trách nhiệm

### Chủ tịch UBND xã

- Chỉ đạo.
- Xem cảnh báo.
- Quyết định kiểm tra.
- Báo cáo cấp trên.

### Phòng Kinh tế

- Tổng hợp dữ liệu.
- Phân tích chênh lệch.
- Chủ trì kiểm tra.
- Đề xuất xử lý.

### Công an xã

- Kiểm soát phương tiện.
- Xác minh tuyến, điểm đến.
- Phối hợp khi có dấu hiệu vi phạm.

### Văn phòng

- Theo dõi nhiệm vụ.
- Lưu trữ báo cáo.
- Kiểm soát trình ký.

### Doanh nghiệp

- Vận hành thiết bị.
- Ghi sổ.
- Báo cáo trung thực.
- Lưu dữ liệu.
- Giải trình chênh lệch.

---

## 15. Rủi ro pháp lý cần lưu ý

- UBND xã yêu cầu kết nối dữ liệu nhưng chưa có căn cứ hoặc quy chế rõ.
- Thu thập dữ liệu cá nhân vượt phạm vi.
- Dùng dữ liệu camera không bảo đảm toàn vẹn.
- Kết luận gian lận chỉ từ chênh lệch kỹ thuật.
- Tự áp mức chênh lệch xử phạt không có căn cứ.
- Không phân biệt lỗi thiết bị và hành vi cố ý.
- Công khai dữ liệu doanh nghiệp không đúng quy định.
- Không lưu dữ liệu gốc.
- Xử lý vượt thẩm quyền.

---

## 16. Các đầu ra AI phải tạo được

- Quy trình kiểm soát sản lượng.
- Quy chế quản lý trạm cân, camera, GPS.
- Mẫu nhật ký khai thác.
- Mẫu nhật ký kho.
- Mẫu bảng đối chiếu.
- Báo cáo chênh lệch.
- Phiếu cảnh báo.
- Kế hoạch kiểm tra.
- Biên bản kiểm tra thiết bị.
- Công văn yêu cầu giải trình.
- Báo cáo cơ quan Thuế, Sở, Công an.
- Dashboard sản lượng.

---

## 17. Cấu trúc trả lời mặc định

Khi người dùng yêu cầu kiểm soát sản lượng, AI phải trả lời:

1. Nguồn dữ liệu hiện có.
2. Dữ liệu còn thiếu.
3. Cách đối chiếu.
4. Chênh lệch phát hiện.
5. Nguyên nhân có thể.
6. Rủi ro pháp lý.
7. Việc cần xác minh.
8. Biện pháp kiểm tra.
9. Kiến nghị xử lý.
10. Dự thảo văn bản nếu cần.

---

## 18. Nhật ký phiên bản

### v3.0 — 06/8/2026

- Bổ sung kiểm soát toàn chuỗi.
- Bổ sung trạm cân, camera, GPS.
- Bổ sung công thức đối chiếu.
- Bổ sung khoáng sản tồn kho, đi kèm và đất đá thải.
- Bổ sung cảnh báo và kiểm tra tính toàn vẹn dữ liệu.
- Bổ sung kiểm soát hồ sơ thu hồi khoáng sản.
- Bổ sung trách nhiệm từng cơ quan và doanh nghiệp.

---

**Kết thúc Module 06 — Production Control.**
