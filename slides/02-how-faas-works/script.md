# How FaaS Works

**Thời lượng:** 1:00 · 01:00–02:00.

**Thông điệp:** Event kích hoạt handler; dữ liệu và trạng thái bền vững nằm ở backend.

### Speaker Script

Ví dụ trong hình là một hàm tạo ảnh thu nhỏ. Khi người dùng tải ảnh lên S3, S3 gửi thông báo đến Lambda. Thông báo chứa thông tin về ảnh vừa tải lên để hàm xác định dữ liệu cần xử lý.

Lambda có thể dùng lại một môi trường đang có hoặc khởi tạo môi trường mới. Việc chuẩn bị môi trường và nạp chương trình tạo ra độ trễ cold start trước khi hàm bắt đầu xử lý.

Hàm đọc ảnh từ S3, tạo ảnh thu nhỏ rồi ghi sang bucket đầu ra. Hai bucket được tách riêng để ảnh kết quả không kích hoạt lại chính hàm đó.

Sau khi thực thi, môi trường có thể được giữ lại cho yêu cầu tiếp theo. Tuy nhiên, lần gọi sau không được bảo đảm chạy trong cùng môi trường. Dữ liệu cần lưu qua nhiều lần gọi vì thế phải được đưa vào hệ thống lưu trữ bên ngoài.

### Điều khiển hình


Khi vào slide — Đọc ví dụ tải ảnh: Upload → S3 → thông báo metadata đến Lambda. (đoạn 1).

Bấm 1 — Đến “Lambda có thể dùng lại”: hiện hai khả năng Init / Reuse và handler. (đoạn 2).

Bấm 2 — Đến “Hàm đọc ảnh từ S3”: hiện dữ liệu ảnh, pseudocode và bucket kết quả. (đoạn 3).

Bấm 3 — Đến “Sau khi thực thi”: hiện vòng đời môi trường; nhấn mạnh việc dùng lại không được bảo đảm. (đoạn 4).

**Nguồn:** [R26], §3.2/Fig. 2; [C26], §3.2/Fig. 7; [A1]–[A2].
