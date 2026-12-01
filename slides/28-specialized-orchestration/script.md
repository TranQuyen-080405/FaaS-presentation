# Specialized FaaS Orchestration

### Ý nghĩa và mạch lập luận

Chỉ ra nút thắt có thể nằm ở hệ thống điều phối phía dưới function code. Vòng đời FaaS ngắn và churn cao làm các lớp điều phối tổng quát trở nên đắt; Dirigent minh họa hướng thiết kế control plane riêng cho đặc tính đó.

### Nội dung trên slide

- FaaS built on K8s
- Short-lived functions
- Orchestration bottleneck
- Dirigent
- Sandbox startup throughput
- Specialized runtime

### Speaker Script

The second direction concerns the platform that runs serverless applications.

Today, many FaaS systems are built on container orchestration tools such as Kubernetes. However, Kubernetes was originally designed with long-running workloads in mind, so it includes multiple complex layers of abstraction.

In contrast, FaaS workloads involve tasks that can start and finish very frequently.

This leads to two major issues: orchestration latency and cold start bursts.

So why not design an orchestration system specifically for these characteristics?

This is the approach taken by Dirigent, a paper published at SOSP in 2024.

The researchers redesigned the orchestrator from the ground up. It acts like a specialized operating system for serverless and FaaS, aiming to eliminate the complexity of Kubernetes and address the latency associated with bursts of cold starts.

In their experiments, Dirigent could start 2,500 sandboxes per second, achieving 1,250 times the startup throughput of Knative in the corresponding experiment.

In other words, rather than optimizing only the functions, we can also optimize the underlying system that executes them.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 17: FaaS built on K8s. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 18: Short-lived functions. English Notes: đoạn 3.

Bấm 2 — trạng thái nguồn 19: Orchestration bottleneck. English Notes: đoạn 4, 5.

Bấm 3 — trạng thái nguồn 20: Dirigent. English Notes: đoạn 6, 7.

Bấm 4 — trạng thái nguồn 21: Sandbox startup throughput. English Notes: đoạn 8.

Bấm 5 — trạng thái nguồn 22: Specialized runtime. English Notes: đoạn 9.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Dirigent: Lightweight Serverless Orchestration](https://www.research-collection.ethz.ch/entities/publication/1b954a8c-a89d-4208-99fd-9a17d0d8b25b)
