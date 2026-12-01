# 21. Provider-side Optimization

## Ý nghĩa

Slide chia rõ bằng chứng quan sát với đề xuất tối ưu ở phía provider. Mục tiêu chung là giảm công việc duy trì environment hoặc làm quota enforcement phù hợp hơn với task ngắn. Không biến một research proposal thành tính năng đã triển khai trên tất cả platform.

## Chữ trên slide

- Freeze/resume cuts idle CPU; reuse reduces initialization
- Balance utilization, latency, and predictability

## Nội dung nói

Ở phía provider, nhóm cơ chế đầu tiên là những hành vi được mô tả hoặc quan sát trong nghiên cứu. Chúng gồm freeze/resume, giảm CPU khi keep-alive, code caching và reuse. Các cơ chế này tác động đến tài nguyên phải duy trì và số lần cần initialization.

Hiệu quả của việc duy trì environment phụ thuộc workload và yêu cầu latency. Giữ nhiều môi trường sẵn sàng có thể giảm cold start, nhưng cũng giữ lại tài nguyên hoặc phát sinh công việc quản lý. Vì vậy, provider cần cân bằng utilization với khả năng phục vụ request khi nó đến.

Ở tầng scheduling, bài chi phí đề xuất quota enforcement theo event, chẳng hạn one-shot timer khi task dùng hết quota và adaptive per-task timer để điều chỉnh accounting. Scheduling với BPF / sched_ext cũng được nêu như hướng áp quota enforcement chi tiết hơn cho những function nhạy với overallocation.

Bài khảo sát còn nêu predictive scaling, warm-pool management và adaptive memory như các hướng nghiên cứu. Những kỹ thuật này hướng đến sử dụng tài nguyên hiệu quả và hành vi dễ dự đoán hơn. Ta cần giữ chúng trong nhóm đề xuất; các paper không chứng minh mọi provider đã triển khai những kỹ thuật đó.

## Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.3, Table 2, PDF tr. 8–9; §4.3, PDF tr. 13; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9.1, tr. 16; §9.3, tr. 17.

Không đặt one-shot timer, BPF/sched_ext hoặc adaptive memory dưới nhãn đã triển khai trên AWS/GCP/Azure nếu paper chỉ đề xuất.

## Hình và diagram gốc

- [21-provider-optimization.svg](assets/21-provider-optimization.svg)
- [A-table02-keep-alive.png](assets/A-table02-keep-alive.png)
