# ServerlessLLM: Fast Model Startup

### Ý nghĩa và mạch lập luận

Nối ba cơ chế của ServerlessLLM: nạp checkpoint hiệu quả từ các tầng gần GPU, di chuyển phiên suy luận và lập lịch dựa trên thời gian khởi tạo. Mục tiêu là tận dụng vị trí dữ liệu model khi tổ chức thực thi.

### Nội dung trên slide

- ServerlessLLM
- Multi-tier loading
- Locality-aware scheduling

### Speaker Script

In 2024, ServerlessLLM addressed this problem by taking advantage of multi-tier storage on GPU servers and prioritizing scheduling based on the location of model data.

First, fast multi-tier loading: the system stores models on the server's local storage and uses a new file format to read data in parallel, allowing models to load several times faster.

Second, live migration: it quickly moves an ongoing AI inference session to another machine by transferring tokens rather than the entire memory state, freeing the GPU for another request.

Third, optimized scheduling: the system automatically estimates which server can start the model fastest and directs the request to that server.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 27: ServerlessLLM. English Notes: đoạn 1.

Bấm 1 — trạng thái nguồn 28: Multi-tier loading. English Notes: đoạn 2, 3.

Bấm 2 — trạng thái nguồn 29: Locality-aware scheduling. English Notes: đoạn 4.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[ServerlessLLM: Low-Latency Serverless Inference for Large Language Models](https://www.usenix.org/conference/osdi24/presentation/fu)
