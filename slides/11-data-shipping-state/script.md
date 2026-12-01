# Data Shipping & Stateful Computing

**Mục nội dung:** 11. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide giải thích data shipping như một quan hệ giữa vị trí code và vị trí dữ liệu. Sau đó, nó phân biệt tách compute/storage về mặt logic với bắt buộc chúng luôn xa nhau về mặt vật lý. Đây là cơ sở để nối vấn đề state năm 2019 với stateful serverless trong bài khảo sát 2026.

### Nội dung trên slide

- Data shipping bổ sung network I/O
- Logical separation vẫn có thể đi cùng physical colocation

### Speaker Script

Trong data-shipping architecture, code đã được đưa đến một execution environment, rồi dữ liệu được chuyển từ storage đến nơi code đang chạy. Paper chỉ ra rằng function ngắn hạn và khó duy trì affinity với dữ liệu sẽ hạn chế khả năng caching và tái sử dụng state giữa các lần gọi.

Khi workload cần trao đổi dữ liệu thường xuyên, mỗi bước qua external service có thể bổ sung latency và yêu cầu I/O. Vấn đề còn rõ hơn khi nhiều function cần chia sẻ hoặc phối hợp cập nhật state. Khi đó, tổng chi phí xử lý bao gồm cả việc di chuyển và quản lý dữ liệu, bên cạnh computation của từng function.

Đề xuất fluid code and data placement cho phép platform linh hoạt bố trí computation gần dữ liệu khi cần. Compute và storage vẫn có thể tách biệt về mặt logic để cấp phát và scaling độc lập. Sự tách biệt này không nhất thiết cấm provider colocate chúng về mặt vật lý trong những trường hợp phù hợp.

Bài khảo sát năm 2026 tiếp tục đặt stateful serverless trong các hướng nghiên cứu về durability, consistency, resource optimization và workflows. Mối nối ở đây là application cần cả computation lẫn dữ liệu có trạng thái. Muốn mở rộng phạm vi ứng dụng, serverless phải giải quyết quan hệ giữa hai phần đó mà vẫn giữ được khả năng quản lý tự động.

### Điều khiển diagram và figure

Khi vào slide — Xác định vị trí code và external storage. Đọc đoạn 1.

Bấm 1 — Theo đường dữ liệu đến code và hệ quả I/O. Đọc đoạn 2.

Bấm 2 — Giới thiệu đề xuất fluid code/data placement. Đọc đoạn 3.

Bấm 3 — Phân biệt logical separation với physical colocation. Đọc đoạn 4.

### Chuyển động khi giữ slide

Ở các nhịp theo dõi luồng, dấu di chuyển tiếp tục chạy trên đường đã hiện. Những nhịp phân tích còn lại nhấn nhẹ phần đang giải thích. Chuyển động minh họa cơ chế, không mã hóa latency, throughput hoặc số request đo được.

### Nguồn và phạm vi

[C] §3, PDF tr. 3–4; §4, PDF tr. 7; [B] §9.4, PDF tr. 17–18.

Code shipping là hướng thiết kế được [C] đề xuất. Không khẳng định mọi provider đã hỗ trợ placement tùy ý hoặc direct function communication.
