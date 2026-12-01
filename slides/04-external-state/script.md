# Stateless Compute, External State

**Thời lượng:** 1:45 · 04:00–05:45.

**Thông điệp:** State cần tồn tại qua nhiều invocation phải có cơ chế lưu và khôi phục độc lập với môi trường thực thi.

### Speaker Script

Trong ứng dụng chạy trên một tiến trình tồn tại lâu dài, nhiều yêu cầu có thể sử dụng lại dữ liệu đang có trong bộ nhớ. Khi cần lưu dữ liệu qua sự cố, ứng dụng ghi dữ liệu đó xuống hệ thống lưu trữ bền vững.

Ở mô hình FaaS, môi trường thực thi có thể bị thu hồi sau một lần gọi. Lần gọi tiếp theo không được bảo đảm chạy trên cùng môi trường, nên chương trình phải lưu trạng thái cần dùng lại ở bên ngoài.

Trong hình, hàm A cập nhật trạng thái vào hệ thống lưu trữ. Hàm B đọc trạng thái đó khi tiếp tục xử lý. Việc tách trạng thái khỏi môi trường thực thi cho phép hệ thống tạo thêm hoặc thay thế các môi trường chạy hàm khi tải thay đổi.

Tuy nhiên, truy cập trạng thái lúc này có thể cần truyền dữ liệu qua mạng. Với các tác vụ liên tục trao đổi và cập nhật dữ liệu nhỏ, độ trễ và số thao tác I/O có thể chiếm phần đáng kể trong thời gian xử lý. Paper năm 2019 mô tả vấn đề này bằng thuật ngữ data shipping: đưa dữ liệu đến nơi chạy chương trình.

Các hàm vẫn có thể tận dụng dữ liệu được giữ trong bộ nhớ khi môi trường được dùng lại, nhưng không được phụ thuộc vào khả năng đó để bảo đảm chương trình chạy đúng.

Stateful serverless nghiên cứu cách duy trì trạng thái qua nhiều lần gọi mà vẫn hỗ trợ tự động co giãn. Những vấn đề cần giải quyết gồm tính nhất quán, tính bền vững của dữ liệu và khả năng khôi phục khi môi trường thực thi thay đổi.

### Điều khiển hình


Khi vào slide — Giải thích tiến trình tồn tại lâu dài: bộ nhớ cục bộ và checkpoint khi cần độ bền. (đoạn 1).

Bấm 1 — Đến “Ở mô hình FaaS”: hiện hai invocation độc lập và nơi lưu trạng thái bên ngoài. (đoạn 2).

Bấm 2 — Đến “hàm A cập nhật”: hiện đường ghi trạng thái. (đoạn 3).

Bấm 3 — Đến “Hàm B đọc”: hiện đường đọc; tiếp tục giải thích data shipping và chi phí mạng. (đoạn 3, 4).

Bấm 4 — Đến “Các hàm vẫn có thể tận dụng”: hiện cache tùy chọn và giới hạn của việc dùng lại. (đoạn 5).

Bấm 5 — Đến “Stateful serverless”: hiện managed state / workflows. (đoạn 6).

**Nguồn:** [R26], §3.2–3.3, §7.1, §9.4; [S19], §3 cho lập luận lịch sử về data shipping.
