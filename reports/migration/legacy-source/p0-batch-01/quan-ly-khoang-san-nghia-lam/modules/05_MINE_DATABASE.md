# 05_MINE_DATABASE.md

# CƠ SỞ DỮ LIỆU MỎ, ĐIỂM KHOÁNG SẢN VÀ HỒ SƠ QUẢN LÝ CẤP XÃ NGHĨA LÂM

> **Phiên bản:** 3.0  
> **Mốc cập nhật:** 06/8/2026  
> **Phạm vi:** Thiết lập, vận hành và cập nhật cơ sở dữ liệu phục vụ quản lý mỏ, khu vực có khoáng sản, điểm nguy cơ khai thác trái phép, hồ sơ thu hồi khoáng sản, doanh nghiệp, phương tiện, bãi tập kết, tuyến vận chuyển và các nghĩa vụ liên quan trên địa bàn xã Nghĩa Lâm.  
> **Tính chất:** Module dữ liệu nền, dùng chung cho quản lý địa bàn, kiểm tra, giám sát, báo cáo, cảnh báo và tham mưu Chủ tịch UBND xã.

---

## 1. Mục tiêu của module

Module này hướng dẫn AI và cơ quan tham mưu:

- Xây dựng một nguồn dữ liệu thống nhất về khoáng sản trên địa bàn.
- Tránh quản lý rời rạc bằng nhiều bảng, nhiều sổ không liên thông.
- Theo dõi đầy đủ vòng đời của mỏ, hồ sơ thu hồi, vi phạm và nghĩa vụ tài chính.
- Tạo dữ liệu đầu vào cho dashboard Chủ tịch UBND xã.
- Phát hiện sớm giấy phép sắp hết hạn, sản lượng bất thường, điểm nóng và hồ sơ quá hạn.
- Phục vụ đối chiếu với Sở Nông nghiệp và Môi trường, cơ quan Thuế, Công an và các cơ quan liên quan.
- Bảo đảm truy vết được người nhập, thời điểm cập nhật và nguồn tài liệu.

---

## 2. Nguyên tắc quản trị dữ liệu

### 2.1. Một đối tượng, một mã quản lý

Mỗi đối tượng phải có mã duy nhất:

- Mỏ.
- Khu vực thu hồi.
- Doanh nghiệp.
- Giấy phép.
- Điểm nguy cơ.
- Bãi tập kết.
- Tuyến vận chuyển.
- Vụ vi phạm.
- Cuộc kiểm tra.
- Nghĩa vụ tài chính.
- Phương tiện.

Không tạo nhiều bản ghi cho cùng một đối tượng nếu chỉ thay đổi trạng thái; phải cập nhật lịch sử thay đổi.

### 2.2. Dữ liệu phải có nguồn

Mọi trường dữ liệu quan trọng phải gắn với nguồn:

- Giấy phép.
- Quyết định.
- Báo cáo.
- Biên bản kiểm tra.
- Bản đồ.
- Hình ảnh.
- Dữ liệu trạm cân.
- Chứng từ thuế.
- Thông tin do cơ quan có thẩm quyền cung cấp.

Không nhập số liệu ước đoán như số liệu chính thức.

### 2.3. Không thay thế hồ sơ pháp lý

Cơ sở dữ liệu chỉ là công cụ quản lý.

Khi giải quyết vụ việc phải đối chiếu với:

- Bản gốc hoặc bản sao hợp lệ.
- Văn bản còn hiệu lực.
- Hồ sơ lưu.
- Dữ liệu chuyên ngành của cơ quan có thẩm quyền.

### 2.4. Lưu lịch sử thay đổi

Mỗi lần cập nhật phải có:

- Người cập nhật.
- Ngày giờ.
- Nội dung trước.
- Nội dung sau.
- Lý do.
- Tài liệu chứng minh.

Không được ghi đè làm mất dữ liệu lịch sử.

---

## 3. Kiến trúc dữ liệu tổng thể

Hệ thống gồm các nhóm bảng hoặc collection:

1. `MINES` – Mỏ, khu vực khai thác.
2. `MINERAL_SITES` – Điểm khoáng sản, điểm nguy cơ.
3. `LICENSES` – Giấy phép và văn bản pháp lý.
4. `ORGANIZATIONS` – Doanh nghiệp, tổ chức, cá nhân.
5. `RECOVERY_CASES` – Hồ sơ thu hồi khoáng sản.
6. `INSPECTIONS` – Kiểm tra, giám sát.
7. `PRODUCTION` – Sản lượng.
8. `FINANCIALS` – Tiền cấp quyền, thuế, phí.
9. `TRANSPORT` – Phương tiện, tuyến vận chuyển.
10. `STOCKYARDS` – Bãi tập kết, kho chứa.
11. `VIOLATIONS` – Vi phạm và xử lý.
12. `ENVIRONMENT` – Môi trường, sự cố.
13. `DOCUMENTS` – Tài liệu số hóa.
14. `ALERTS` – Cảnh báo.
15. `TASKS` – Nhiệm vụ, thời hạn, người phụ trách.

---

## 4. Bảng dữ liệu mỏ `MINES`

### 4.1. Trường định danh

- `mine_id`: Mã mỏ.
- `mine_name`: Tên mỏ.
- `local_name`: Tên gọi tại địa phương.
- `mineral_type`: Loại khoáng sản.
- `mineral_group`: Nhóm khoáng sản.
- `status`: Tình trạng.
- `risk_level`: Mức rủi ro.
- `commune`: Xã.
- `village`: Xóm.

### 4.2. Trường pháp lý

- `license_id`.
- `license_number`.
- `license_date`.
- `issuing_authority`.
- `effective_date`.
- `expiry_date`.
- `license_status`.
- `investment_project`.
- `mine_design`.
- `land_document`.
- `environment_document`.
- `closure_document`.

### 4.3. Trường không gian

- `area_m2`.
- `coordinate_system`.
- `central_meridian`.
- `projection_zone`.
- `boundary_points`.
- `maximum_depth`.
- `minimum_elevation`.
- `maximum_elevation`.
- `map_file`.
- `cross_section_file`.

### 4.4. Trường trữ lượng và công suất

- `approved_reserve`.
- `remaining_reserve`.
- `licensed_capacity_year`.
- `planned_capacity_year`.
- `actual_capacity_year`.
- `extraction_method`.
- `processing_method`.
- `associated_minerals`.

### 4.5. Trường giám sát

- `weighbridge_installed`.
- `camera_installed`.
- `gps_required`.
- `data_connection_status`.
- `last_data_received`.
- `last_inspection_date`.
- `next_inspection_date`.
- `complaint_count`.
- `violation_count`.

---

## 5. Trạng thái vòng đời mỏ

Mỏ phải có một trong các trạng thái:

- Đề xuất.
- Đang hoàn thiện thủ tục.
- Đang xây dựng cơ bản mỏ.
- Đang khai thác.
- Tạm dừng.
- Sắp hết hạn.
- Hết hạn.
- Đang đóng cửa mỏ.
- Đã đóng cửa.
- Bị đình chỉ.
- Bị thu hồi giấy phép.
- Không hoạt động nhưng còn nghĩa vụ.

### Quy tắc cảnh báo

- Còn 180 ngày đến hết hạn: cảnh báo vàng.
- Còn 90 ngày: cảnh báo cam.
- Còn 30 ngày: cảnh báo đỏ.
- Hết hạn nhưng còn hoạt động: cảnh báo đỏ khẩn cấp.
- Đã đóng cửa nhưng còn khai thác: lập tức đề xuất kiểm tra.

---

## 6. Bảng giấy phép `LICENSES`

Mỗi giấy phép hoặc văn bản pháp lý phải lưu:

- Mã văn bản.
- Loại văn bản.
- Số, ký hiệu.
- Ngày ban hành.
- Cơ quan ban hành.
- Đối tượng.
- Nội dung chính.
- Ngày hiệu lực.
- Ngày hết hiệu lực.
- Văn bản sửa đổi.
- Văn bản thay thế.
- Tình trạng hiệu lực.
- Tệp đính kèm.
- Ghi chú pháp lý.

### Loại văn bản

- Giấy phép thăm dò.
- Giấy phép khai thác.
- Giấy phép khai thác tận thu.
- Giấy xác nhận thu hồi khoáng sản.
- Quyết định tiền cấp quyền.
- Quyết định phê duyệt trữ lượng.
- Quyết định thuê đất.
- Hồ sơ môi trường.
- Quyết định đóng cửa mỏ.
- Văn bản đình chỉ.
- Văn bản xử lý vi phạm.

---

## 7. Bảng tổ chức, cá nhân `ORGANIZATIONS`

### 7.1. Thông tin chung

- Mã đối tượng.
- Tên.
- Loại chủ thể.
- Mã số thuế.
- Người đại diện.
- Địa chỉ.
- Điện thoại.
- Email.
- Tình trạng hoạt động.

### 7.2. Vai trò

Một chủ thể có thể có nhiều vai trò:

- Chủ giấy phép.
- Đơn vị khai thác.
- Đơn vị chế biến.
- Đơn vị vận chuyển.
- Chủ bãi tập kết.
- Chủ đầu tư công trình.
- Người đề nghị thu hồi.
- Đơn vị nhận khoáng sản.
- Đơn vị tư vấn đo đạc.
- Đơn vị thi công.

### 7.3. Hồ sơ tuân thủ

- Lịch sử vi phạm.
- Lịch sử kiểm tra.
- Nghĩa vụ tài chính.
- Công nợ.
- Phản ánh.
- Tình trạng khắc phục.
- Điểm rủi ro.

---

## 8. Bảng hồ sơ thu hồi `RECOVERY_CASES`

### 8.1. Thông tin tiếp nhận

- Mã hồ sơ.
- Mã TTHC.
- Ngày tiếp nhận.
- Ngày hẹn trả.
- Người nộp.
- Bộ phận tiếp nhận.
- Chuyên viên xử lý.
- Trạng thái hồ sơ.

### 8.2. Thông tin đất

- Chủ sử dụng đất.
- Số giấy chứng nhận.
- Thửa đất.
- Tờ bản đồ.
- Diện tích.
- Loại đất.
- Địa chỉ.
- Tình trạng tranh chấp.
- Quy hoạch.
- Hạn chế pháp lý.

### 8.3. Thông tin công trình

- Tên công trình.
- Quy mô.
- Diện tích xây dựng.
- Giấy phép xây dựng.
- Căn cứ miễn giấy phép.
- Cao độ thiết kế.
- Tiến độ.
- Biện pháp an toàn.

### 8.4. Thông tin khoáng sản

- Loại khoáng sản.
- Diện tích thu hồi.
- Tọa độ.
- Mức sâu.
- Cao độ.
- Phương pháp tính.
- Khối lượng đăng ký.
- Khối lượng thẩm định.
- Khối lượng thực tế.
- Thời gian thực hiện.

### 8.5. Nơi sử dụng và vận chuyển

- Sử dụng tại chỗ.
- Địa điểm tiếp nhận.
- Chủ thể tiếp nhận.
- Khối lượng tiếp nhận.
- Tuyến vận chuyển.
- Cự ly.
- Số phương tiện.
- Khung giờ.
- Biện pháp vệ sinh đường.

### 8.6. Trạng thái hồ sơ

- Mới tiếp nhận.
- Đang kiểm tra.
- Chờ bổ sung.
- Đang thẩm định.
- Xin ý kiến Sở.
- Báo cáo Đảng ủy.
- Đủ điều kiện trình ký.
- Không đủ điều kiện.
- Đã xác nhận.
- Đang thực hiện.
- Tạm dừng.
- Đã kết thúc.
- Có vi phạm.
- Đã đóng hồ sơ.

---

## 9. Bảng kiểm tra `INSPECTIONS`

Mỗi cuộc kiểm tra phải có:

- Mã kiểm tra.
- Loại kiểm tra.
- Căn cứ.
- Đối tượng.
- Thời gian.
- Thành phần.
- Nội dung.
- Kết quả.
- Vi phạm.
- Yêu cầu khắc phục.
- Thời hạn.
- Người theo dõi.
- Kết quả kiểm tra lại.
- Biên bản.
- Ảnh, video.
- Tọa độ hiện trường.

### Loại kiểm tra

- Định kỳ.
- Đột xuất.
- Trước xác nhận.
- Trong quá trình thu hồi.
- Kết thúc thu hồi.
- Theo phản ánh.
- Theo chỉ đạo cấp trên.
- Kiểm tra môi trường.
- Kiểm tra sản lượng.
- Kiểm tra vận chuyển.

---

## 10. Bảng sản lượng `PRODUCTION`

### 10.1. Trường dữ liệu

- Mã mỏ.
- Ngày.
- Ca.
- Khoáng sản nguyên khai.
- Khối lượng chế biến.
- Sản phẩm sau chế biến.
- Đất đá thải.
- Tồn đầu kỳ.
- Nhập kỳ.
- Xuất kỳ.
- Tồn cuối kỳ.
- Số chuyến xe.
- Dữ liệu cân.
- Dữ liệu camera.
- Số liệu doanh nghiệp báo cáo.
- Số liệu kê khai thuế.

### 10.2. Quy tắc kiểm tra

Hệ thống phải tự tính:

- Chênh lệch giữa cân và báo cáo.
- Chênh lệch giữa báo cáo và thuế.
- Chênh lệch tồn kho.
- Công suất thực tế so với giấy phép.
- Sản lượng bình quân ngày.
- Số xe bình quân.
- Dấu hiệu vượt công suất.

### 10.3. Cảnh báo

- Chênh lệch trên ngưỡng do pháp luật hoặc quy trình quy định.
- Dữ liệu cân mất liên tục.
- Camera không có hình.
- Số xe tăng đột biến.
- Tồn kho âm.
- Sản lượng khai thác bằng 0 nhưng có xe xuất hàng.
- Có xuất hàng nhưng không có chứng từ.

---

## 11. Bảng nghĩa vụ tài chính `FINANCIALS`

Lưu:

- Loại nghĩa vụ.
- Kỳ tính.
- Khối lượng tính.
- Đơn giá.
- Hệ số.
- Tỷ lệ.
- Số tiền phải nộp.
- Số tiền đã nộp.
- Còn phải nộp.
- Ngày thông báo.
- Hạn nộp.
- Chứng từ.
- Cơ quan quản lý.
- Tình trạng.

### Loại nghĩa vụ

- Tiền cấp quyền.
- Thuế tài nguyên.
- Phí bảo vệ môi trường.
- Tiền thuê đất.
- Nghĩa vụ phục hồi môi trường.
- Tiền phạt.
- Chi phí khắc phục.
- Nghĩa vụ khác.

---

## 12. Bảng phương tiện và vận chuyển `TRANSPORT`

### 12.1. Phương tiện

- Biển số.
- Chủ phương tiện.
- Đơn vị quản lý.
- Loại xe.
- Tải trọng.
- Trạng thái.
- Lịch sử vi phạm.

### 12.2. Chuyến vận chuyển

- Ngày giờ.
- Điểm đi.
- Điểm đến.
- Loại khoáng sản.
- Khối lượng.
- Phiếu cân.
- Hóa đơn, chứng từ.
- Tuyến đường.
- Thời gian dự kiến.
- GPS nếu có.
- Hình ảnh camera.

### 12.3. Cảnh báo

- Xe không đăng ký.
- Xe đi sai tuyến.
- Xe hoạt động ngoài giờ.
- Xe vượt tải.
- Xe không che chắn.
- Nhiều chuyến dùng cùng chứng từ.
- Điểm đến không phù hợp.

---

## 13. Bảng bãi tập kết `STOCKYARDS`

Lưu:

- Mã bãi.
- Tên bãi.
- Chủ bãi.
- Vị trí.
- Tọa độ.
- Diện tích.
- Loại đất.
- Hồ sơ đất đai.
- Hồ sơ xây dựng.
- Hồ sơ môi trường.
- Loại khoáng sản.
- Nguồn khoáng sản.
- Tồn kho.
- Lịch sử nhập, xuất.
- Vi phạm.
- Phản ánh.

### Cảnh báo

- Bãi không phù hợp mục đích đất.
- Không có hồ sơ môi trường.
- Khoáng sản không rõ nguồn gốc.
- Tồn kho vượt diện tích.
- Tập kết gần khu dân cư gây ô nhiễm.
- Nhập khoáng sản từ nguồn không hợp pháp.

---

## 14. Bảng vi phạm `VIOLATIONS`

Mỗi vụ việc phải có:

- Mã vụ việc.
- Ngày phát hiện.
- Địa điểm.
- Hành vi.
- Đối tượng.
- Tang vật.
- Phương tiện.
- Khối lượng.
- Căn cứ pháp lý.
- Thẩm quyền xử lý.
- Biên bản.
- Quyết định xử phạt.
- Biện pháp khắc phục.
- Tình trạng chấp hành.
- Cơ quan chuyển hồ sơ.
- Dấu hiệu tội phạm nếu có.

### Trạng thái

- Mới phát hiện.
- Đang xác minh.
- Đã lập biên bản.
- Đang xử lý.
- Đã chuyển cấp.
- Đã xử phạt.
- Đang khắc phục.
- Đã hoàn thành.
- Không đủ căn cứ.
- Có khiếu nại.

---

## 15. Bảng môi trường `ENVIRONMENT`

Theo dõi:

- Bụi.
- Tiếng ồn.
- Rung.
- Nước thải.
- Bùn thải.
- Sạt lở.
- Hư hỏng đường.
- Nứt nhà.
- Khiếu nại.
- Sự cố.
- Biện pháp khắc phục.
- Kết quả quan trắc.
- Trách nhiệm bồi thường.

---

## 16. Bảng tài liệu `DOCUMENTS`

Mỗi tài liệu số hóa cần có:

- Mã tài liệu.
- Tên.
- Loại.
- Số, ký hiệu.
- Ngày.
- Cơ quan ban hành.
- Đối tượng liên kết.
- Tệp.
- Phiên bản.
- Tình trạng hiệu lực.
- Mức độ bảo mật.
- Người tải lên.
- Ngày tải lên.

### Quy tắc đặt tên

`[NĂM]_[LOẠI]_[SỐ]_[ĐỐI TƯỢNG]_[PHIÊN BẢN].pdf`

Ví dụ:

`2026_GPXKS_123_MO_DAT_NGHIA_LAM_BAN_GOC.pdf`

---

## 17. Bảng cảnh báo `ALERTS`

Cảnh báo phải có:

- Mã.
- Loại.
- Mức độ.
- Đối tượng.
- Nội dung.
- Ngày phát sinh.
- Hạn xử lý.
- Người nhận.
- Trạng thái.
- Kết quả xử lý.

### Nhóm cảnh báo

- Hết hạn giấy phép.
- Quá hạn hồ sơ.
- Chênh lệch sản lượng.
- Nợ nghĩa vụ tài chính.
- Camera, cân mất kết nối.
- Vi phạm chưa khắc phục.
- Phản ánh chưa xử lý.
- Hồ sơ thiếu tài liệu.
- Nguy cơ sạt lở.
- Hoạt động ngoài phạm vi.

---

## 18. Bảng nhiệm vụ `TASKS`

Mỗi nhiệm vụ có:

- Mã nhiệm vụ.
- Nội dung.
- Căn cứ giao.
- Người chủ trì.
- Người phối hợp.
- Ngày giao.
- Hạn hoàn thành.
- Mức ưu tiên.
- Trạng thái.
- Sản phẩm đầu ra.
- Kết quả.
- Lý do chậm.

### Trạng thái

- Chưa thực hiện.
- Đang thực hiện.
- Chờ phối hợp.
- Chờ tài liệu.
- Quá hạn.
- Hoàn thành.
- Hủy.
- Tạm dừng.

---

## 19. Chuẩn hóa dữ liệu không gian

### 19.1. Hệ tọa độ

Ưu tiên:

- VN-2000.
- Ghi rõ kinh tuyến trục.
- Ghi rõ múi chiếu.
- Không trộn tọa độ địa lý và tọa độ phẳng.
- Không nhập tọa độ thiếu đơn vị.

### 19.2. Dữ liệu bản đồ

Mỗi đối tượng phải có:

- Điểm.
- Đường.
- Vùng.
- Diện tích.
- Ranh giới.
- Lớp nền địa chính.
- Lớp quy hoạch.
- Lớp đất rừng.
- Lớp giao thông.
- Lớp sông, suối.
- Lớp khu dân cư.
- Lớp điểm vi phạm.

### 19.3. Kiểm tra chất lượng

- Vùng phải khép kín.
- Không tự cắt.
- Diện tích phải phù hợp hồ sơ.
- Điểm góc phải đúng thứ tự.
- Không gian phải nằm đúng thửa đất.
- Phải lưu cả file nguồn và file xuất bản đồ.

---

## 20. Chất lượng dữ liệu

### 20.1. Mức độ tin cậy

Gắn nhãn:

- Chính thức.
- Đã xác minh.
- Chưa xác minh.
- Do tổ chức, cá nhân cung cấp.
- Ước tính.
- Lịch sử.

### 20.2. Kiểm tra trùng

Hệ thống phải phát hiện:

- Trùng số giấy phép.
- Trùng thửa đất.
- Trùng đối tượng.
- Trùng biển số xe.
- Trùng văn bản.
- Trùng hồ sơ thu hồi.

### 20.3. Kiểm tra logic

Ví dụ:

- Ngày hết hạn không thể trước ngày cấp.
- Khối lượng thực tế không thể âm.
- Tồn cuối kỳ phải phù hợp công thức.
- Khu vực thu hồi không được vượt thửa đất.
- Sản lượng năm không được bỏ trống nếu mỏ đang hoạt động.
- Hồ sơ đã đóng phải có biên bản kết thúc.

---

## 21. Phân quyền dữ liệu

### 21.1. Chủ tịch, Phó Chủ tịch

- Xem toàn bộ.
- Phê duyệt báo cáo.
- Theo dõi cảnh báo.
- Không chỉnh sửa dữ liệu kỹ thuật trực tiếp nếu không qua người phụ trách.

### 21.2. Phòng Kinh tế

- Nhập, cập nhật dữ liệu chuyên môn.
- Tạo hồ sơ kiểm tra.
- Lập báo cáo.
- Đề xuất cảnh báo.

### 21.3. Văn phòng

- Quản lý văn bản, trạng thái nhiệm vụ, trình ký, lưu trữ.
- Không thay đổi số liệu kỹ thuật nếu không có tài liệu của Phòng Kinh tế.

### 21.4. Công an xã

- Cập nhật thông tin tuần tra, phương tiện, vi phạm theo phân quyền.
- Không truy cập dữ liệu tài chính không cần thiết.

### 21.5. Xóm

- Chỉ gửi phản ánh, hình ảnh, vị trí.
- Không được chỉnh sửa hồ sơ chính thức.

---

## 22. Bảo mật và an toàn dữ liệu

Phải bảo vệ:

- Thông tin cá nhân.
- Số CCCD.
- Hồ sơ doanh nghiệp.
- Tài liệu kiểm tra.
- Dữ liệu camera.
- Tọa độ khu vực nhạy cảm.
- Tài liệu có mức độ mật.

Yêu cầu:

- Phân quyền.
- Nhật ký truy cập.
- Sao lưu.
- Khôi phục.
- Mã hóa khi cần.
- Không gửi tài liệu nhạy cảm qua kênh không an toàn.
- Không công khai dữ liệu cá nhân vượt phạm vi pháp luật cho phép.

---

## 23. Quy trình nhập dữ liệu ban đầu

### Giai đoạn 1. Kiểm kê nguồn

- Hồ sơ giấy.
- Văn bản điện tử.
- Bản đồ.
- Danh sách doanh nghiệp.
- Hồ sơ mỏ.
- Hồ sơ thu hồi.
- Biên bản kiểm tra.
- Dữ liệu vi phạm.

### Giai đoạn 2. Chuẩn hóa

- Đặt mã.
- Chuẩn hóa tên.
- Chuẩn hóa địa chỉ.
- Chuẩn hóa số văn bản.
- Chuẩn hóa tọa độ.
- Xác định hiệu lực.

### Giai đoạn 3. Nhập dữ liệu

Ưu tiên:

1. Mỏ đang hoạt động.
2. Điểm nguy cơ cao.
3. Hồ sơ thu hồi còn hiệu lực.
4. Vi phạm chưa xử lý.
5. Nghĩa vụ tài chính.
6. Mỏ đã đóng cửa.

### Giai đoạn 4. Kiểm tra chéo

- Phòng Kinh tế kiểm tra.
- Văn phòng kiểm tra văn bản.
- Lãnh đạo phê duyệt danh mục chính thức.
- Sai lệch phải lập danh sách chỉnh sửa.

---

## 24. Báo cáo từ cơ sở dữ liệu

Hệ thống phải xuất được:

- Danh mục mỏ.
- Danh mục giấy phép sắp hết hạn.
- Danh mục hồ sơ thu hồi.
- Danh mục điểm nguy cơ.
- Danh sách vi phạm.
- Danh sách nghĩa vụ tài chính chưa hoàn thành.
- Danh sách camera, cân mất kết nối.
- Báo cáo sản lượng.
- Báo cáo kiểm tra.
- Báo cáo phản ánh.
- Báo cáo nhiệm vụ quá hạn.

---

## 25. Dashboard Chủ tịch

### 25.1. Nhóm tổng quan

- Tổng số mỏ.
- Mỏ đang hoạt động.
- Mỏ tạm dừng.
- Mỏ sắp hết hạn.
- Hồ sơ thu hồi đang thực hiện.
- Điểm nguy cơ cao.
- Vi phạm chưa xử lý.

### 25.2. Nhóm cảnh báo

- Hết hạn.
- Quá hạn.
- Mất dữ liệu.
- Chênh lệch sản lượng.
- Nợ nghĩa vụ.
- Khiếu nại.
- Sự cố môi trường.

### 25.3. Nhóm bản đồ

- Mỏ.
- Khu vực thu hồi.
- Bãi tập kết.
- Tuyến vận chuyển.
- Điểm vi phạm.
- Hộ dân phản ánh.

---

## 26. Đầu ra AI phải tạo được

- Thiết kế danh mục trường dữ liệu.
- Biểu mẫu nhập liệu.
- File Excel kiểm kê dữ liệu.
- Quy chế quản trị dữ liệu.
- Quy trình cập nhật.
- Báo cáo chất lượng dữ liệu.
- Dashboard mô tả.
- Danh sách cảnh báo.
- Phiếu đối chiếu dữ liệu.
- Biên bản xác minh sai lệch.
- Kế hoạch số hóa hồ sơ.

---

## 27. Cấu trúc trả lời mặc định

Khi người dùng yêu cầu xây dựng hoặc rà soát dữ liệu khoáng sản, AI phải trả lời:

1. Mục tiêu dữ liệu.
2. Đối tượng quản lý.
3. Nguồn dữ liệu.
4. Cấu trúc bảng.
5. Trường bắt buộc.
6. Quy tắc kiểm tra.
7. Phân quyền.
8. Cảnh báo.
9. Báo cáo đầu ra.
10. Rủi ro dữ liệu.
11. Kế hoạch triển khai.

---

## 28. Nhật ký phiên bản

### v3.0 — 06/8/2026

- Thiết lập mô hình dữ liệu 15 nhóm bảng.
- Bổ sung quản lý vòng đời mỏ.
- Bổ sung hồ sơ thu hồi, sản lượng, tài chính, phương tiện, bãi tập kết.
- Bổ sung cảnh báo và nhiệm vụ.
- Bổ sung chuẩn hóa tọa độ, bản đồ và tài liệu số.
- Bổ sung phân quyền, bảo mật và nhật ký thay đổi.
- Bổ sung dashboard Chủ tịch UBND xã.

---

**Kết thúc Module 05 — Mine Database.**
