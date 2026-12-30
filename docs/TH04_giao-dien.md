BÁO CÁO THỰC HÀNH TH04 – GIAO DIỆN VÍ ĐIỆN TỬ

- Học phần:nCSE703179 – Thiết kế website ứng dụng trong công nghệ tài chính
- Sinh viên: Nguyễn Khánh Linh
- MSSV: 24108703
- Ngày thực hiện: 28/12/2026

1. Mục tiêu

- Xây dựng giao diện ví điện tử bằng HTML và CSS.
- Sử dụng một tệp CSS chung cho các trang của dự án.
- Hiển thị số dư và lịch sử giao dịch từ dữ liệu được cung cấp.
- Kiểm tra giao diện trên máy tính và điện thoại.
- Kiểm tra khả năng sử dụng bàn phím và độ tương phản màu sắc.

2. Các tệp thực hiện

| Tệp | Nội dung |
|---|---|
| `web/css/style.css` | CSS dùng chung cho các trang |
| `web/vi.html` | Giao diện ví điện tử |
| `web/index.html` | Trang chủ |
| `web/mo-tai-khoan.html` | Trang mở tài khoản |
| `web/chuyen-tien.html` | Trang chuyển tiền |
| `tools/xem_tai_khoan.py` | Công cụ xem thông tin tài khoản |

3. Kết quả xây dựng giao diện ví

Trang ví hiển thị các thông tin:

- Số dư khả dụng: 71.504.000 ₫.
- Chủ tài khoản: Hoàng Đức Hiếu.
- Số tài khoản được che, chỉ hiển thị 4 số cuối: 4620.
- Hạn mức ngày: 20.000.000 ₫.
- Danh sách 8 giao dịch gần đây.
- Trạng thái giao dịch: Thành công.

3.1. Đối chiếu dữ liệu giao dịch

| STT | Ngày giao dịch | Nội dung | Số tiền |
|---:|---|---|---:|
| 1 | 22/10/2026 | Cửa hàng điện thoại FinLab 093 | -2.283.000 ₫ |
| 2 | 19/10/2026 | Trung tâm ngoại ngữ FinLab 077 | -8.350.000 ₫ |
| 3 | 17/10/2026 | Nhà thuốc FinLab 050 | -102.000 ₫ |
| 4 | 16/10/2026 | Học phí FinLab 102 | -3.213.000 ₫ |
| 5 | 01/10/2026 | Quán phở FinLab 052 | -39.000 ₫ |
| 6 | 26/09/2026 | Nhà thuốc FinLab 051 | -88.000 ₫ |
| 7 | 14/09/2026 | Điện máy FinLab 099 | -3.797.000 ₫ |
| 8 | 11/09/2026 | Nhận chuyển khoản | +2.705.000 ₫ |

Dữ liệu trên trang được đối chiếu với kết quả chạy công cụ `tools/xem_tai_khoan.py` và tệp giao dịch của bài thực hành.

4. Kiểm tra giao diện

| Nội dung kiểm tra | Kết quả |
|---|---|
| Giao diện trên máy tính | Đã kiểm tra |
| Giao diện trên màn hình rộng 390px | Đã kiểm tra |
| Hiển thị số dư và thông tin tài khoản | Đạt |
| Hiển thị 8 giao dịch gần đây | Đạt |
| Che số tài khoản, chỉ hiện 4 số cuối | Đạt |
| Các trang sử dụng CSS chung | Đã kiểm tra đường dẫn CSS |
| Kiểm tra điều hướng bằng bàn phím Tab | Có hiển thị viền vàng khi focus |

5. Kiểm tra HTML và khả năng truy cập

Đã chạy công cụ kiểm tra HTML cho trang ví:

```bash
python tools/kiem_tra_html.py web/vi.html
```

Kết quả kiểm tra:

- Có khai báo `DOCTYPE`.
- Có thuộc tính `lang="vi"`.
- Có meta charset và viewport.
- Có đúng một thẻ `h1`.
- Có đầy đủ các vùng ngữ nghĩa header, nav, main và footer.
- Các hình ảnh có thuộc tính alt.
- Các ID không bị trùng lặp.

Kết quả công cụ hiển thị: KẾT LUẬN: đạt.

Đã kiểm tra thao tác bàn phím Tab và quan sát thấy viền vàng khi các liên kết, nút được focus.

6. Kiểm tra độ tương phản màu sắc

Đã kiểm tra tỷ lệ tương phản của các cặp màu chữ và màu nền trong tệp `web/css/style.css` theo tiêu chí WCAG 4,5:1 đối với văn bản thông thường.

| Cặp màu chữ / nền | Tỷ lệ tương phản | Kết quả |
|---|---:|---|
| Navy / trắng | 14,68:1 | Đạt |
| Navy-2 / trắng | 11,34:1 | Đạt |
| Burgundy / trắng | 10,75:1 | Đạt |
| Gold / trắng | 2,45:1 | Không đạt |
| Ink / trắng | 18,85:1 | Đạt |
| Ink-2 / trắng | 11,30:1 | Đạt |
| OK / nền OK | 5,58:1 | Đạt |
| Warn / nền Warn | 5,23:1 | Đạt |
| Err / nền Err | 6,18:1 | Đạt |

Màu Gold (`#D99A00`) được sử dụng làm viền focus bàn phím, không sử dụng làm màu chữ trên nền trắng. Vì vậy, không dùng cặp Gold / trắng làm màu chữ thông thường.

Kết quả cho thấy các cặp màu chữ và nền được kiểm tra, ngoại trừ Gold / trắng, đạt ngưỡng tương phản 4,5:1.

7. Kết luận

Đã xây dựng trang ví điện tử FinLab Wallet và sử dụng tệp CSS chung cho các trang trong dự án. Trang ví hiển thị thông tin tài khoản, số dư và 8 giao dịch gần đây. Giao diện đã được kiểm tra trên máy tính, màn hình điện thoại và thao tác điều hướng bằng bàn phím.

Sản phẩm phục vụ mục đích học tập trong học phần CSE703179. Dữ liệu hiển thị là dữ liệu mô phỏng, không phải thông tin của tổ chức tài chính thực tế.
8. Minh chứng giao diện

- Giao diện Ví của tôi trên máy tính: `02_MINHCHUNG/TH04_vi_desktop.png`.
- Giao diện Ví của tôi trên điện thoại (390px): `02_MINHCHUNG/TH04_vi_mobile.png`.
