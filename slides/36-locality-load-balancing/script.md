# Data Locality vs. Load Balancing

### Ý nghĩa và mạch lập luận

Cho thấy tối ưu data locality đơn lẻ có thể làm các request dồn vào một worker. Khi phân phối lại tải, hệ thống phải trả lời thêm câu hỏi về truyền dữ liệu và memory dành cho intermediate state; đây là bài toán cân bằng nhiều mục tiêu.

### Nội dung trên slide

- Schedule near data
- Everyone wants the same worker
- Load balancing becomes a problem
- Balance three objectives

### Speaker Script

However, suppose we always prioritize placing functions on the worker that already holds the data.

What happens if all the functions need data located on the same worker?

At that point, we face another problem: load balancing.

So the research question is not simply how to bring computation closer to data. It is how to balance data locality, load distribution, and the memory needed to store intermediate data.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 51: Schedule near data. English Notes: đoạn 1.

Bấm 1 — trạng thái nguồn 52: Everyone wants the same worker. English Notes: đoạn 2.

Bấm 2 — trạng thái nguồn 53: Load balancing becomes a problem. English Notes: đoạn 3.

Bấm 3 — trạng thái nguồn 54: Balance three objectives. English Notes: đoạn 4.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun); [DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration](https://doi.org/10.1145/3623278.3624755)
