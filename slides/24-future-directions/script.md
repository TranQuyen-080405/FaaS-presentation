# Future of Serverless Computing

**Mục nội dung:** 23. **Phần:** 3.

### Ý nghĩa và mạch lập luận

Slide kết nối câu chuyện từ abstraction, giới hạn, billing và scheduling với những hướng nghiên cứu tiếp theo. Đối chiếu 2019 và 2026 chỉ ra các nhóm vấn đề có liên hệ, không phải một phép đo tiến bộ hoặc roadmap sản phẩm.

### Nội dung trên slide

- Retain autoscaling and simpler cloud programming
- Improve data/state support, performance, and cost predictability

### Speaker Script

Nhìn lại toàn bộ bài, serverless giúp developer sử dụng tài nguyên cloud thông qua một abstraction đơn giản hơn và autoscaling. Những giới hạn đã phân tích đặt ra câu hỏi tiếp theo: làm sao giữ những lợi ích đó khi application cần xử lý nhiều dữ liệu, duy trì state hoặc phối hợp phân tán.

Bài năm 2019 đề xuất fluid code/data placement, heterogeneous hardware và virtual agents có identity để giao tiếp. Nó còn nêu distributed programming, common intermediate representation và service-level objectives. Các đề xuất hướng đến một môi trường cloud programming có thể biểu đạt nhiều yêu cầu hơn ở mức cao.

Khảo sát năm 2026 nhóm research opportunities thành resource management, serverless modeling, cold-start mitigation, stateful serverless và testing, debugging, benchmarking. Các nhánh này liên hệ với các vấn đề ta đã gặp: phân bổ tài nguyên, dự đoán hành vi, chuẩn bị environment, quản lý state và đo lường hệ thống.

Điểm kết thúc là serverless cần được đánh giá và phát triển như một môi trường thực thi hoàn chỉnh, gồm code, dữ liệu, runtime và cách tính phí. Các nghiên cứu hướng đến khả năng xử lý dữ liệu và state hiệu quả hơn, đồng thời làm hiệu năng và chi phí dễ dự đoán hơn. Việc đối chiếu hai giai đoạn nghiên cứu cho thấy mạch vấn đề cần giải quyết, không khẳng định mọi đề xuất đã trở thành tính năng của provider.

### Điều khiển diagram và figure

Khi vào slide — Nối lại lợi ích autoscaling với các yêu cầu ứng dụng. Đọc đoạn 1.

Bấm 1 — Đọc resource management và modeling trong bối cảnh các đề xuất 2019. Đọc đoạn 2.

Bấm 2 — Đi qua cold start và stateful serverless. Đọc đoạn 3.

Bấm 3 — Chốt testing/benchmarking và mục tiêu cloud programming. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

### Nguồn và phạm vi

[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §4, PDF tr. 7–8; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9, Figure 9, PDF tr. 15–18; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §6, PDF tr. 23–24.

Năm xuất bản khác thời điểm đo. Đối chiếu 2019/2026 là tổng hợp biên soạn dựa trên hai nhóm nội dung, không phải benchmark tiến bộ hoặc roadmap sản phẩm chính thức.
