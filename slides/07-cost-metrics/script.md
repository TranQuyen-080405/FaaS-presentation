# Read the Cost Metric First

**Thời lượng:** 2:15 · 08:45–11:00.

**Thông điệp:** Đơn giá tài nguyên, billable resources và tổng hóa đơn là những metric khác nhau.

### Speaker Script

Trong nghiên cứu EuroSys 2026, tác giả so sánh giá của Lambda, Fargate và EC2 trên phần cứng ARM tại vùng us-east-2. Các cấu hình đều có một vCPU; Lambda có 1.769 MB RAM và 512 MB lưu trữ tạm, còn EC2 và Fargate có 2 GB RAM và 1 GB lưu trữ.

Nếu lấy giá Lambda mỗi giây làm mốc 100%, giá Fargate bằng 47,8% và EC2 bằng 41,1%. So sánh này chưa tính phí gọi hàm của Lambda. Kết quả cho thấy mức chênh lệch đơn giá trong các cấu hình được chọn; chi phí chạy ứng dụng còn phụ thuộc thời gian cấp phát và mức sử dụng tài nguyên.

Tiếp theo, tác giả phân tích 558,74 triệu yêu cầu hợp lệ từ bộ dữ liệu thực thi của Huawei. Họ áp các cách tính phí của nhiều dịch vụ lên cùng dữ liệu này để tính lượng tài nguyên sẽ được đưa vào hóa đơn.

Với cách tính phí của GCP trong phân tích, lượng bộ nhớ được tính phí, quy đổi theo thời gian, trung bình bằng 4,35 lần lượng thực tế sử dụng. Đại lượng này đo bằng GB-giây. Việc tính theo tài nguyên đã cấp phát và làm tròn thời gian có thể làm mức được tính phí cao hơn mức chương trình thực sự sử dụng.

Đây là kết quả tính toán trên dữ liệu Huawei, không phải hóa đơn đo trực tiếp từ các lần chạy trên GCP. Tỷ lệ 4,35 lần nói về bộ nhớ được tính phí, không phải chênh lệch tổng hóa đơn giữa serverless và máy ảo.

Hai kết quả trên vì thế cần được đọc riêng: một bên là đơn giá, một bên là lượng tài nguyên được tính phí. Tổng chi phí phụ thuộc cả hai, cùng các khoản phí liên quan. Paper xuất bản năm 2026, nhưng một số thông tin nền tảng được ghi nhận từ tháng 5/2025; các con số cần được hiểu trong điều kiện của nghiên cứu.

### Điều khiển hình


Khi vào slide — Giới thiệu cấu hình ARM, us-east-2, một vCPU; chỉ các điều kiện so sánh trước khi đọc số. (đoạn 1).

Bấm 1 — Đến “Nếu lấy giá Lambda”: hiện đồng thời ba giá trị 100%, 47,8% và 41,1%. (đoạn 2).

Bấm 2 — Đến “Tiếp theo, tác giả phân tích”: hiện trace Huawei và hai đường CDF gốc. (đoạn 3).

Bấm 3 — Đến “Với cách tính phí của GCP”: hiện mean 4,35×; đơn vị là GB-giây, không phải tỷ số tổng hóa đơn. (đoạn 4).

Bấm 4 — Đến “Đây là kết quả tính toán”: hiện dòng phân biệt ba metric; chốt phạm vi và thời điểm nghiên cứu. (đoạn 5, 6).

**Nguồn:** [C26], §1, PDF trang 1; §2.3/Fig. 2, PDF trang 4. EC2 là c6g.medium. Các số USD/s và điều kiện đầy đủ nằm tại [storyboard.md, mục 5](../../storyboard.md#5-traceability-và-giới-hạn-diễn-giải).
