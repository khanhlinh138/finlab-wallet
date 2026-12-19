# TH03 – BÁO CÁO KIỂM THỬ BIỂU MẪU

**Học phần:** CSE703179 – Thiết kế website ứng dụng trong công nghệ tài chính  
**Sinh viên:** Nguyễn Khánh Linh  
**MSSV:** 24108703  
**Ngày kiểm thử:** 19/12/2026

## 1. Mục tiêu kiểm thử

Kiểm tra biểu mẫu mở tài khoản trực tuyến tại `web/mo-tai-khoan.html` theo 10 ca kiểm thử T01–T10 được cung cấp trong bộ dữ liệu `data/customers_form_test.csv`.

Ngoài ra, em xây dựng thêm trang chuyển tiền tại `web/chuyen-tien.html` như một nội dung bổ sung để thực hành thiết kế biểu mẫu HTML.

## 2. Công cụ kiểm thử

- Trình duyệt Google Chrome.
- HTML5 Form Validation.
- Công cụ kiểm tra HTML: `tools/kiem_tra_html.py`.
- Bộ dữ liệu kiểm thử: `data/customers_form_test.csv`.

## 3. Kết quả kiểm tra cấu trúc HTML

Đã chạy lệnh:

```bash
python tools/kiem_tra_html.py web/mo-tai-khoan.html web/chuyen-tien.html
```

Kết quả: Cả hai trang đều đạt các tiêu chí kiểm tra của công cụ. Trang chuyển tiền là nội dung bổ sung, không phải phần bắt buộc của bài.

## 4. Kết quả 10 ca kiểm thử biểu mẫu mở tài khoản

| Ca | Nội dung kiểm thử | Kết quả thực tế | Đánh giá |
|---|---|---|---|
| T01 | Dữ liệu hợp lệ | Hiển thị thông báo thông tin hợp lệ | Đạt |
| T02 | Thiếu họ tên | Trình duyệt yêu cầu nhập họ tên | Đạt |
| T03 | Chưa đủ 18 tuổi | Không cho chọn ngày sinh năm 2012 do giới hạn ngày sinh tối đa | Đạt – chặn ngày vượt giới hạn |
| T04 | Email sai định dạng | Trình duyệt báo email không đúng định dạng | Đạt |
| T05 | Số điện thoại quá ngắn | Biểu mẫu không chấp nhận số điện thoại không đủ 10 chữ số | Đạt |
| T06 | Chuỗi chứa mã kịch bản | Biểu mẫu vẫn chấp nhận dữ liệu | Chưa đạt – cần xử lý phía máy chủ |
| T07 | Ngày sinh không tồn tại | Không thể chọn ngày 30/02 trên trường ngày sinh | Đạt – trình duyệt chặn ngày không hợp lệ |
| T08 | Email trùng | Biểu mẫu chấp nhận thông tin nhưng chưa kiểm tra trùng email | Chưa kiểm tra được – cần xử lý phía máy chủ |
| T09 | Vừa đủ 18 tuổi | Hiển thị thông báo thông tin hợp lệ | Đạt |
| T10 | Khoảng trắng, chữ hoa | Biểu mẫu chấp nhận sau khi sửa số điện thoại thành 10 chữ số liền nhau | Chưa xác nhận đầy đủ chức năng chuẩn hóa |

## 5. Nhận xét và giới hạn

Qua kiểm thử, biểu mẫu mở tài khoản đã thực hiện được một số kiểm tra cơ bản bằng HTML5 như trường bắt buộc, định dạng email, số điện thoại và giới hạn ngày sinh.

Tuy nhiên, biểu mẫu hiện tại mới là giao diện mô phỏng, chưa kết nối máy chủ và chưa lưu thông tin tài khoản.

Hai trường hợp T06 và T08 cần được kiểm tra, xử lý ở phía máy chủ trong các phần thực hành tiếp theo. Với T10, cần bổ sung chức năng chuẩn hóa dữ liệu như cắt khoảng trắng ở họ tên và email, chuyển email về chữ thường.

Trang chuyển tiền được xây dựng thêm nhằm thực hành thiết kế biểu mẫu, không phải nội dung bắt buộc của phần kiểm thử mở tài khoản.

## 6. Kết luận

Em đã hoàn thành biểu mẫu mở tài khoản trực tuyến và kiểm thử 10 trường hợp theo bộ dữ liệu được cung cấp. Kết quả cho thấy biểu mẫu đã đáp ứng được một số kiểm tra cơ bản phía trình duyệt.

Một số chức năng nâng cao như kiểm tra dữ liệu nguy hiểm, email trùng và chuẩn hóa dữ liệu cần tiếp tục hoàn thiện ở phía máy chủ.
