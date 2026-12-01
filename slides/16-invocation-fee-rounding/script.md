# Billing Overheads: Fees, Rounding & Cold Starts

**Mục nội dung:** 16–17. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide gộp nối ba yếu tố làm tăng chi phí ngoài execution thuần túy: invocation fee, làm tròn duration và đưa initialization vào billing. Fee và rounding hiện trước ở khung lớn. Khi bấm một lần, khung này thu nhỏ sang trái để timeline cold start hiện bên phải; hai phần cùng được giữ trên màn hình.

### Nội dung trên slide

- Invocation fees are added to duration charges.
- 37 ms execution rounded to 100 ms adds 63 ms; 100 / 37 ≈ 2.70×.
- Execution time excludes initialization; turnaround time includes it.
- Huawei trace: 388,955 cold starts. In 42.1%, initialization resource-time is at least the total of later requests in the same sandbox.

### Speaker Script

Ngoài phần resource-time nhân đơn giá, platform còn có thể thu một khoản cố định theo invocation. Khi function chạy rất ngắn, phần computation ít nên khoản cố định này có thể chiếm tỷ trọng đáng kể. Vì vậy, việc chia ứng dụng thành nhiều function nhỏ cũng cần xét số lần gọi phát sinh.

Trong ví dụ của paper, invocation fee Lambda là 0,0000002 USD mỗi request. Với cấu hình 128 MB, khoản phí đó tương đương khoảng 96 ms billable wall-clock time. Tác giả đặt con số này cạnh execution duration trung bình 58,19 ms trong trace Huawei để cho thấy quy mô tương đối của fee đối với các function ngắn.

Phần tiếp theo là rounding. Ví dụ minh họa dùng execution duration 37 ms và bước tính phí 100 ms. Làm tròn lên theo bước đó cho kết quả billable duration 100 ms, tức có thêm 63 ms. Tỷ lệ 100 chia 37 xấp xỉ 2,70 lần chỉ diễn tả tác động số học của rounding trong ví dụ.

Ví dụ 37 ms chưa có invocation fee hoặc minimum cutoff, nên không thể xem 2,70 lần là hệ số tổng hóa đơn. Billing granularity cũng khác minimum billing cutoff: một bên quy định các bước làm tròn, một bên đặt ngưỡng tối thiểu. Tách các thành phần này giúp ta thấy vì sao rút ngắn execution chưa chắc làm tổng cost giảm tương ứng.

Khi cần một execution environment mới, platform phải thực hiện initialization trước khi user function xử lý request. Khoảng chuẩn bị này làm tăng thời gian chờ. Do đó, một request có cold start có đường đi dài hơn phần execution mà developer thường tập trung tối ưu trong code.

Paper phân biệt execution-time billing với turnaround-time billing. Execution time chỉ phần xử lý request; turnaround time gồm cả initialization và execution. Keep-alive xuất hiện sau đó và là một khái niệm khác. Những dải trên hình cho biết phạm vi thời gian được xét, không biểu diễn một trace có thời lượng đo được.

Tác giả phân tích 388.955 cold start truy vết được trong trace Huawei. Ở 42,1% trường hợp, lượng tài nguyên cấp phát theo thời gian cho initialization lớn hơn hoặc bằng tổng billable resources của những request tiếp theo trong cùng sandbox. Kết quả này cho thấy initialization có thể là phần đáng kể khi nhìn trên cả vòng đời environment.

Từ góc nhìn đó, tác giả giải thích vì sao provider có động cơ đưa initialization vào billing. Paper cũng ghi nhận thay đổi của AWS từ tháng 8/2025, như một thông tin lịch sử của nghiên cứu. Tỷ lệ 42,1% không phải xác suất cold start của toàn bộ invocation và cũng không phải mức tăng hóa đơn; nó mô tả mối quan hệ resource-time trong tập cold-start cases được phân tích.

### Điều khiển diagram và figure

Khi vào slide — Giải thích invocation fee và ví dụ rounding 37 ms thành 100 ms. Đọc đoạn 1–4.

Bấm 1 — Giữ fee/rounding ở bên trái, mở timeline cold-start billing và kết quả 42,1% bên phải. Đọc đoạn 5–8.

Bấm tiếp — Chuyển sang phần Modern Serverless Optimization. Bấm lùi quay về fee/rounding ở khung lớn.

### Chuyển động khi giữ slide

Khung fee/rounding thu nhỏ để thêm cold-start billing; nội dung cũ vẫn hiện. Viền phần rounding hoặc khoảng turnaround và khung thống kê được nhấn nhẹ khi giữ slide. Số liệu, tỷ lệ thanh và công thức giữ nguyên. Reduced motion bỏ chuyển động; PDF hiện cả hai phần.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.5, Figure 5, PDF tr. 6; ví dụ 37 ms từ text người dùng.

Phân biệt billing granularity với minimum billing cutoff. Snapshot invocation fee trong Figure 5 là 15/05/2025.

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, Figure 4, PDF tr. 5; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9.3, PDF tr. 17.

42,1% là tỷ lệ cold-start cases trong tập phân tích, không phải tỷ lệ toàn bộ invocation, không phải mức tăng hóa đơn 42,1%. Provider cost ở đây được xem qua resource allocation, không phải chi phí nội bộ USD đã kiểm toán.
