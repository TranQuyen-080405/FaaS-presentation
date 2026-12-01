# Torpor: Share GPUs Across Models

### Ý nghĩa và mạch lập luận

Giải thích cách chia sẻ GPU giữa nhiều model bằng late binding và model swapping. Model ở host memory, GPU chỉ giữ model cần cho request; kết quả pilot được dùng để minh họa ý nghĩa chi phí trong điều kiện được báo cáo.

### Nội dung trên slide

- Torpor
- Torpor: model A
- Torpor: model B
- GPU provisioning cost
- Beyond simple events

### Speaker Script

In 2025, Torpor took another step toward addressing the cost of GPUs.

Torpor keeps multiple models in main memory and loads the required model onto the GPU only when a request arrives.

This allows multiple models to share a GPU instead of requiring a dedicated GPU for every model.

In a pilot deployment, the system reduced GPU provisioning costs for users by 70 percent.

So, serverless is gradually expanding beyond simple event-processing tasks toward more complex workloads such as AI.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 30: Torpor. English Notes: đoạn 1.

Bấm 1 — trạng thái nguồn 31: Torpor: model A. English Notes: đoạn 2.

Bấm 2 — trạng thái nguồn 32: Torpor: model B. English Notes: đoạn 3.

Bấm 3 — trạng thái nguồn 33: GPU provisioning cost. English Notes: đoạn 4.

Bấm 4 — trạng thái nguồn 34: Beyond simple events. English Notes: đoạn 5.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Torpor: GPU-Enabled Serverless Computing for Low-Latency, Resource-Efficient Inference](https://www.usenix.org/conference/atc25/presentation/yu)
