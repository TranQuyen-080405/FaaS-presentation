# Adaptive Scheduling: Wait or Cold Start?

### Ý nghĩa và mạch lập luận

So sánh tạo một container mới với chờ warm container sắp rảnh. Diagram làm rõ chi phí cold start, rủi ro dự đoán sai và bài toán cân bằng waiting time, cold start, lượng tài nguyên duy trì; bỏ phần giới thiệu paper và số liệu thực nghiệm.

### Nội dung trên slide

- All warm containers busy
- Create another container
- Wait for a warm container
- A wrong prediction costs time
- Adaptive scheduling

### Speaker Script

For the first problem, suppose a new request arrives while all the warm containers are busy.

Normally, we could start another container. However, creating a new container may introduce a cold start.

But is that really necessary if one of the existing containers is going to finish its task in just a few milliseconds?

Instead of automatically creating another container, we can weigh the waiting time against the cost of a cold start.

The challenge, however, is knowing how much longer a container will take to finish its current task.

If our prediction is wrong, waiting may actually take longer than starting a new container.

A possible research direction is therefore to build a scheduler that adapts to the workload and balances waiting time, cold starts, and the amount of resources the system needs to maintain.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 41: All warm containers busy. English Notes: đoạn 1.

Bấm 1 — trạng thái nguồn 42: Create another container. English Notes: đoạn 2.

Bấm 2 — trạng thái nguồn 43: Wait for a warm container. English Notes: đoạn 3, 4.

Bấm 3 — trạng thái nguồn 46: A wrong prediction costs time. English Notes: đoạn 5, 6.

Bấm 4 — trạng thái nguồn 47: Adaptive scheduling. English Notes: đoạn 7.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Concurrency-Informed Orchestration for Serverless Functions](https://doi.org/10.1145/3676641.3716253)
