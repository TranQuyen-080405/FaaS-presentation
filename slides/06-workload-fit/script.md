# Workload Fit Depends on the System

**Thời lượng:** 1:15 · 07:30–08:45.

**Thông điệp:** Chọn kiến trúc theo dependency, tải và billing của workload.

### Speaker Script

FaaS thuận lợi với các tác vụ có thể thực hiện độc lập, chẳng hạn xử lý từng ảnh hoặc từng sự kiện. Mỗi lần gọi nhận dữ liệu đầu vào, thực hiện tính toán và trả kết quả mà ít cần trao đổi với các lần gọi khác. Khi số yêu cầu tăng, hệ thống có thể chạy thêm các bản thực thi của hàm.

Các tác vụ phụ thuộc lẫn nhau có yêu cầu khác. Huấn luyện phân tán cần trao đổi cập nhật mô hình. Shuffle chuyển dữ liệu giữa các tác vụ tính toán. Một hệ quản trị cơ sở dữ liệu cần duy trì trạng thái và phối hợp truy cập. Hiệu năng khi đó phụ thuộc nhiều hơn vào lưu trữ và giao tiếp.

Các ứng dụng này vẫn có thể sử dụng serverless, nhưng cần cách tổ chức phù hợp. Chẳng hạn, một hàm gọi cơ sở dữ liệu được quản lý sẵn có yêu cầu khác với việc tự xây dựng hệ quản trị cơ sở dữ liệu bằng các hàm.

Về chi phí, cần xét thêm lượng yêu cầu, thời gian thực thi và mức sử dụng tài nguyên. Lợi ích từ tự động co giãn phải được so sánh với đơn giá và các khoản phí của dịch vụ trên chính tải công việc đó.

### Điều khiển hình


Khi vào slide — Giải thích các tác vụ độc lập: ảnh, sự kiện và API; các lần gọi có thể mở rộng riêng. (đoạn 1).

Bấm 1 — Đến “Các tác vụ phụ thuộc lẫn nhau”: hiện các mẫu giao tiếp và ví dụ; tiếp tục phân biệt cách tổ chức ứng dụng. (đoạn 2, 3).

Bấm 2 — Đến “Về chi phí”: hiện Traffic / Utilization / Billing model cho cả hai nhóm. (đoạn 4).

**Nguồn:** [R26], §3.4, §5.4, §7; [C26], §2–3, §5.
