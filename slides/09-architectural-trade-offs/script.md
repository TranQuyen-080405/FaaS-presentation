# One Step Forward

**Mục nội dung:** 09. **Phần:** 2.

### Ý nghĩa và mạch lập luận


Trang này chỉ giải thích bước tiến autoscaling: workload dẫn dắt cấp phát/thu hồi tài nguyên, provider quản lý execution environment và developer giảm việc quản lý VM thủ công. Những giới hạn được tập trung ở trang Some Steps Back kế tiếp.

### Nội dung trên slide



- One Step Forward — Autoscaling.
- Workload → Provider-managed autoscaler → Function instances.
- Developer tập trung logic; provider lo provisioning và scaling.

### Speaker Script



Paper One Step Forward, Two Steps Back nhìn nhận autoscaling là một bước tiến của cloud programming. Điểm tác giả nhấn mạnh là workload tự dẫn dắt việc phân bổ tài nguyên. Khái niệm này đi xa hơn việc người dùng có thể tự tăng hoặc giảm số VM bằng thao tác thủ công hay script riêng cho từng application.

Trong hình, các request đại diện cho workload đi vào phần provider quản lý. Autoscaler là khối điều phối được vẽ ở mức khái quát để thể hiện trách nhiệm đó. Khi nhu cầu thay đổi, provider xử lý việc cấp phát và thu hồi execution environment thay vì yêu cầu developer trực tiếp theo dõi và điều chỉnh từng VM.

Các function instance bên phải minh họa phần năng lực thực thi được provider bố trí. Khi cần thêm capacity, platform có thể bổ sung môi trường; khi không còn cần, platform có thể thu hồi hoặc quản lý chúng theo lifecycle policy. Số instance và tốc độ chuyển động trong hình chỉ minh họa cơ chế, không phải ngưỡng hoặc latency scaling đã đo.

Lợi ích là developer tập trung hơn vào logic ứng dụng, còn provider đảm nhận provisioning và scaling. Đây là bước tiến mà tác giả muốn giữ lại khi phát triển serverless. Sang trang tiếp theo, ta gom những trở ngại còn lại thành bốn giới hạn kỹ thuật để xem vì sao autoscaling vẫn chưa đủ cho mọi dạng workload.

### Điều khiển diagram và figure



Khi vào slide — Nhìn workload và phân biệt autoscaling với việc cấp phát thủ công. Đọc đoạn 1.

Bấm 1 — Theo workload tới autoscaler do provider vận hành. Đọc đoạn 2.

Bấm 2 — Theo provider bố trí execution environments và điều chỉnh capacity. Đọc đoạn 3.

Bấm 3 — Chốt lợi ích giảm quản lý VM; chuyển sang các giới hạn ở trang sau. Đọc đoạn 4.

### Chuyển động khi giữ slide



Các request, autoscaler và execution environment hiện theo từng nhịp. Dấu chuyển động nối workload với provider rồi tới các instance; viền nhấn tiếp tục khi giữ slide. Hình không mã hóa tốc độ scaling, latency hoặc số instance đo được.

### Nguồn và phạm vi



[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §1.1–1.2, PDF tr. 1–2.

One Step Forward là cách đặt trọng tâm cho lợi ích autoscaling trong phần trình bày này. Paper gốc có tên One Step Forward, Two Steps Back. Sơ đồ tự diễn giải; số request/instance và chuyển động là minh họa.

