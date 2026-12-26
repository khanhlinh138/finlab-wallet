# TH01 – BÁO CÁO QUAN SÁT WEB BẰNG CHROME DEVTOOLS

**Người thực hiện:** Nguyễn Khánh Linh
**MSSV:** 24108703
**Ngày khảo sát:** 13/12/2026
**Trình duyệt:** Google Chrome

## 1. Môi trường thực hiện

| Phần mềm | Lệnh kiểm tra | Kết quả |
|---|---|---|
| Python | python3 --version | 3.14.4 |
| Git | git --version | 2.53.0 |
| VS Code | code --version | 1.150.0 |
| Node.js | node --version | 22.22.1 |
| Kiểm tra dữ liệu | Chưa thực hiện | Chưa thực hiện |
## 2. Kết quả quan sát 5 website

| Website | Status | Giao thức | Size | HSTS | CSP | Timing |
|---|---|---|---|---|---|---|
| NAPAS | 200 | HTTP/2 | 175912 bytes | Có | Có | Chưa ghi nhận |
| NHNN | 200 | HTTP/1.1 | 423 kB | Có | Chưa thấy | 2,85 giây |
| Vietcombank | 200 | HTTP/2 | 39 kB | Có | Có | 216 ms |
| VietinBank | 200 | HTTP/1.1 | 38,6 kB | Có | Có | 207 ms |
| MoMo | 200 | HTTP/2 | 70,3 kB | Chưa thấy | Có | 92 ms |
## 3. Đối chiếu bằng dòng lệnh

### 3.1. Lệnh curl

Lệnh sử dụng:

curl -sI https://napas.com.vn

Kết quả:
- HTTP Status: 200
- Giao thức: HTTP/2
- Content-Length: 175912 bytes
- Content-Encoding: gzip
- HSTS: Có
- CSP: Có

### 3.2. Lệnh dig

Lệnh sử dụng:

dig napas.com.vn +noall +answer

Kết quả:
- Domain: napas.com.vn
- DNS Record: A
- IP Address: 123.30.53.40
- TTL lần đo đầu: 61 giây
- TTL lần đo thứ hai: 47 giây
## 4. Kết luận

Em đã thực hành kiểm tra website bằng Chrome DevTools, curl và dig.
