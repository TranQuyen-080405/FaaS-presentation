# Serverless Execution Flow

**Mục nội dung:** 03. **Phần:** 1.

### Ý nghĩa và mạch lập luận


Slide theo nhánh HTTP request để làm rõ chuỗi trách nhiệm từ API Gateway và controller đến execution environment, function và backend services. Màu warm/cold phân biệt khả năng tái sử dụng môi trường với initialization. Đây là nền tảng để đi sâu vào serving architecture và cold-start latency; các trigger khác có thể có đường vào controller khác.

### Nội dung trên slide


- Client / HTTP Request → API Gateway → Controller
- Function instances: warm start hoặc cold start
- Cloud Vendor Services bao ba function; đọc/ghi hai chiều với External Database; Database → Read → Client

### Speaker Script



Luồng trong hình minh họa một request đi qua API Gateway rồi đến controller. Controller đại diện cho phần điều phối: tiếp nhận sự kiện đã được xử lý ở phía platform và xác định function cần thực thi. Với các loại event khác, đường kích hoạt có thể khác nhánh HTTP này; ta không cần giả định mọi trigger đều đi qua API Gateway.

Ở hàng function, ta phân biệt environment đã sẵn sàng với environment cần được khởi tạo. Warm start có thể tái sử dụng một môi trường đang còn được giữ. Cold start cần initialization trước khi thực thi user code, nên có thêm thời gian chuẩn bị. Các ô đặt cạnh nhau thể hiện những trạng thái có thể gặp, không phải các bước bắt buộc chạy lần lượt.

Khung Cloud Vendor Services bao quanh cả ba function để thể hiện phạm vi xử lý ở phía cloud vendor. Controller điều phối request tới các environment trong khung này. Các function thực thi business logic và phối hợp với những backend service khi cần đọc, ghi hoặc trao đổi dữ liệu.

External Database nằm ngoài khung xử lý. Mũi tên Write đi từ Cloud Vendor Services xuống database, còn mũi tên Read đi từ database trở về khung. Đường Read vòng ngoài đi từ database về Client, thể hiện chiều đọc của client. Các mũi tên chỉ minh họa quan hệ đọc và ghi, không biểu diễn thứ tự bắt buộc, latency hoặc một đường kết nối không cần cấu hình. Application vẫn không nên giả định hai invocation luôn dùng cùng environment và giữ nguyên local state.

### Điều khiển diagram và figure


Khi vào slide — Theo nhánh HTTP request qua API Gateway đến controller. Đọc đoạn 1.

Bấm 1 — Phân biệt environment warm và environment phải initialization. Đọc đoạn 2.

Bấm 2 — Đọc khung Cloud Vendor Services bao quanh ba function. Đọc đoạn 3.

Bấm 3 — Theo hai chiều đọc/ghi database và đường đọc về client. Đọc đoạn 4.

### Chuyển động khi giữ slide


Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

### Nguồn và phạm vi

[Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.2, Figure 2, PDF tr. 3–4.

Tái sử dụng environment là khả năng của platform. Application không nên dựa vào bảo đảm hai invocation sẽ dùng cùng local state.
