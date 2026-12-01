# 23. Future of Serverless Computing

## Ý nghĩa

Slide kết nối câu chuyện từ abstraction, giới hạn, billing và scheduling với những hướng nghiên cứu tiếp theo. Đối chiếu 2019 và 2026 chỉ ra các nhóm vấn đề có liên hệ, không phải một phép đo tiến bộ hoặc roadmap sản phẩm.

## Chữ trên slide

- Retain autoscaling and simpler cloud programming
- Improve data/state support, performance, and cost predictability

## Nội dung nói

Nhìn lại toàn bộ bài, serverless giúp developer sử dụng tài nguyên cloud thông qua một abstraction đơn giản hơn và autoscaling. Những giới hạn đã phân tích đặt ra câu hỏi tiếp theo: làm sao giữ những lợi ích đó khi application cần xử lý nhiều dữ liệu, duy trì state hoặc phối hợp phân tán.

Bài năm 2019 đề xuất fluid code/data placement, heterogeneous hardware và virtual agents có identity để giao tiếp. Nó còn nêu distributed programming, common intermediate representation và service-level objectives. Các đề xuất hướng đến một môi trường cloud programming có thể biểu đạt nhiều yêu cầu hơn ở mức cao.

Khảo sát năm 2026 nhóm research opportunities thành resource management, serverless modeling, cold-start mitigation, stateful serverless và testing, debugging, benchmarking. Các nhánh này liên hệ với các vấn đề ta đã gặp: phân bổ tài nguyên, dự đoán hành vi, chuẩn bị environment, quản lý state và đo lường hệ thống.

Điểm kết thúc là serverless cần được đánh giá và phát triển như một môi trường thực thi hoàn chỉnh, gồm code, dữ liệu, runtime và cách tính phí. Các nghiên cứu hướng đến khả năng xử lý dữ liệu và state hiệu quả hơn, đồng thời làm hiệu năng và chi phí dễ dự đoán hơn. Việc đối chiếu hai giai đoạn nghiên cứu cho thấy mạch vấn đề cần giải quyết, không khẳng định mọi đề xuất đã trở thành tính năng của provider.

## Nguồn và phạm vi

[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §4, PDF tr. 7–8; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9, Figure 9, PDF tr. 15–18; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §6, PDF tr. 23–24.

Năm xuất bản khác thời điểm đo. Đối chiếu 2019/2026 là tổng hợp biên soạn dựa trên hai nhóm nội dung, không phải benchmark tiến bộ hoặc roadmap sản phẩm chính thức.

## Hình và diagram gốc

- [B-fig09-research-opportunities.png](assets/B-fig09-research-opportunities.png)
- [23-research-directions.svg](assets/23-research-directions.svg)
