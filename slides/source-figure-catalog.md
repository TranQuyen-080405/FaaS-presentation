# Hình và diagram để đưa vào slide

`images/` chứa ảnh PNG cắt trực tiếp từ PDF, render ở 216 dpi, giữ nguyên nội dung và trục số. `diagrams/` chứa SVG có thể phóng to, PNG tương ứng và Mermaid source cho các sơ đồ quan hệ. Biểu đồ đơn giá có file JSON dữ liệu riêng. SVG/PNG là hình tĩnh; có thể dùng SVG làm nền để vẽ lại bằng shape nếu cần animation trong slide.

## Hình gốc từ paper

### A Figure 2: Billable vCPU-time và memory-time dưới các billing model

- File: [images/A-fig02-billable-resources.png](../../docs/presentation-content/images/A-fig02-billable-resources.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 2, PDF trang 4. Dùng cho mục 15.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Billable vCPU-time và memory-time dưới các billing model](../../docs/presentation-content/images/A-fig02-billable-resources.png)

### A Figure 3: Resource utilization distribution và correlation

- File: [images/A-fig03-resource-utilization.png](../../docs/presentation-content/images/A-fig03-resource-utilization.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 3, PDF trang 5. Dùng cho mục 15.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Resource utilization distribution và correlation](../../docs/presentation-content/images/A-fig03-resource-utilization.png)

### A Figure 4: Initialization resources so với resources của request sau đó

- File: [images/A-fig04-cold-start-resources.png](../../docs/presentation-content/images/A-fig04-cold-start-resources.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 4, PDF trang 5. Dùng cho mục 17.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Initialization resources so với resources của request sau đó](../../docs/presentation-content/images/A-fig04-cold-start-resources.png)

### A Figure 5: Invocation fee quy đổi theo thời gian và rounded-up resources

- File: [images/A-fig05-invocation-rounding.png](../../docs/presentation-content/images/A-fig05-invocation-rounding.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 5, PDF trang 6. Dùng cho mục 16.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Invocation fee quy đổi theo thời gian và rounded-up resources](../../docs/presentation-content/images/A-fig05-invocation-rounding.png)

### A Figure 6: PyAES duration theo request rate và GCP instance count

- File: [images/A-fig06-concurrency-measurements.png](../../docs/presentation-content/images/A-fig06-concurrency-measurements.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 6, PDF trang 7. Dùng cho mục 06.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![PyAES duration theo request rate và GCP instance count](../../docs/presentation-content/images/A-fig06-concurrency-measurements.png)

### A Figure 7: API long polling, HTTP server, code/binary execution

- File: [images/A-fig07-serving-architectures.png](../../docs/presentation-content/images/A-fig07-serving-architectures.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 7, PDF trang 7. Dùng cho mục 04.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![API long polling, HTTP server, code/binary execution](../../docs/presentation-content/images/A-fig07-serving-architectures.png)

### A Figure 8: Minimal function duration giữa serving architecture

- File: [images/A-fig08-minimal-function-overhead.png](../../docs/presentation-content/images/A-fig08-minimal-function-overhead.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 8, PDF trang 8. Dùng cho mục 04.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Minimal function duration giữa serving architecture](../../docs/presentation-content/images/A-fig08-minimal-function-overhead.png)

### A Figure 9: Cold-start probability theo idle time

- File: [images/A-fig09-cold-start-probability.png](../../docs/presentation-content/images/A-fig09-cold-start-probability.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 9, PDF trang 8. Dùng cho mục 07.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Cold-start probability theo idle time](../../docs/presentation-content/images/A-fig09-cold-start-probability.png)

### A Table 2: Resource behavior trong keep-alive, snapshot 15/05/2025

- File: [images/A-table02-keep-alive.png](../../docs/presentation-content/images/A-table02-keep-alive.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Table 2, PDF trang 9. Dùng cho mục 07, 21.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Resource behavior trong keep-alive, snapshot 15/05/2025](../../docs/presentation-content/images/A-table02-keep-alive.png)

### A Figure 10: Empirical và expected duration theo fractional CPU allocation

- File: [images/A-fig10-cpu-overallocation.png](../../docs/presentation-content/images/A-fig10-cpu-overallocation.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 10, PDF trang 10. Dùng cho mục 19.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Empirical và expected duration theo fractional CPU allocation](../../docs/presentation-content/images/A-fig10-cpu-overallocation.png)

### A Figure 11: Theoretical duration theo CPU bandwidth-control period

- File: [images/A-fig11-theoretical-scheduling.png](../../docs/presentation-content/images/A-fig11-theoretical-scheduling.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 11, PDF trang 11. Dùng cho mục 20.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Theoretical duration theo CPU bandwidth-control period](../../docs/presentation-content/images/A-fig11-theoretical-scheduling.png)

### A Table 3: Scheduling parameters suy ra từ profiling

- File: [images/A-table03-scheduling-parameters.png](../../docs/presentation-content/images/A-table03-scheduling-parameters.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Table 3, PDF trang 12. Dùng cho mục 20.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Scheduling parameters suy ra từ profiling](../../docs/presentation-content/images/A-table03-scheduling-parameters.png)

### A Figure 12: Throttle interval, obtained CPU time và throttle duration

- File: [images/A-fig12-scheduling-distributions.png](../../docs/presentation-content/images/A-fig12-scheduling-distributions.png).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Figure 12, PDF trang 13. Dùng cho mục 20.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Throttle interval, obtained CPU time và throttle duration](../../docs/presentation-content/images/A-fig12-scheduling-distributions.png)

### B Figure 2: Serverless execution model

- File: [images/B-fig02-execution-model.png](../../docs/presentation-content/images/B-fig02-execution-model.png).
- Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277), Figure 2, PDF trang 4. Dùng cho mục 03.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Serverless execution model](../../docs/presentation-content/images/B-fig02-execution-model.png)

### B Figure 6: Traditional cloud computing và serverless computing

- File: [images/B-fig06-traditional-vs-serverless.png](../../docs/presentation-content/images/B-fig06-traditional-vs-serverless.png).
- Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277), Figure 6, PDF trang 9. Dùng cho mục 08.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Traditional cloud computing và serverless computing](../../docs/presentation-content/images/B-fig06-traditional-vs-serverless.png)

### B Figure 9: Research opportunities and future directions

- File: [images/B-fig09-research-opportunities.png](../../docs/presentation-content/images/B-fig09-research-opportunities.png).
- Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277), Figure 9, PDF trang 16. Dùng cho mục 18a, 23.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Research opportunities and future directions](../../docs/presentation-content/images/B-fig09-research-opportunities.png)

### C Table 1: 1 KB communication latency, giữ caption phương pháp đo

- File: [images/C-table01-communication-latency.png](../../docs/presentation-content/images/C-table01-communication-latency.png).
- Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html), Table 1, PDF trang 5. Dùng cho mục 12.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![1 KB communication latency, giữ caption phương pháp đo](../../docs/presentation-content/images/C-table01-communication-latency.png)

### D Figure 1: Applications, Serverless, Base Cloud Platform, Hardware

- File: [images/D-fig01-serverless-abstraction.png](../../docs/presentation-content/images/D-fig01-serverless-abstraction.png).
- Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html), Figure 1, PDF trang 8. Dùng cho mục 01.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Applications, Serverless, Base Cloud Platform, Hardware](../../docs/presentation-content/images/D-fig01-serverless-abstraction.png)

### D Figure 2: Broadcast, aggregation và shuffle, VM/function communication

- File: [images/D-fig02-communication-patterns.png](../../docs/presentation-content/images/D-fig02-communication-patterns.png).
- Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html), Figure 2, PDF trang 16. Dùng cho mục 11.
- Loại: crop hình/bảng gốc, không tái tạo dữ liệu.

![Broadcast, aggregation và shuffle, VM/function communication](../../docs/presentation-content/images/D-fig02-communication-patterns.png)

## Diagram giản lược và biểu đồ dựng lại

### Serverless platforms và frameworks

- Dùng cho mục 02.
- [SVG](../../docs/presentation-content/diagrams/02-platforms.svg) · [PNG](../../docs/presentation-content/diagrams/02-platforms.png) · [Mermaid source](../../docs/presentation-content/diagrams/02-platforms.mmd).
- Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §6.1, PDF tr. 11–12. Giữ tên nền tảng theo bài khảo sát.

![Serverless platforms và frameworks](../../docs/presentation-content/diagrams/02-platforms.png)

### Isolation và autoscaling

- Dùng cho mục 05.
- [SVG](../../docs/presentation-content/diagrams/05-isolation-autoscaling.svg) · [PNG](../../docs/presentation-content/diagrams/05-isolation-autoscaling.png) · [Mermaid source](../../docs/presentation-content/diagrams/05-isolation-autoscaling.mmd).
- Sơ đồ giản lược: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §2.1; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.3. Số sandbox và bố trí chỉ minh họa cơ chế.

![Isolation và autoscaling](../../docs/presentation-content/diagrams/05-isolation-autoscaling.png)

### Single-concurrency và multi-concurrency

- Dùng cho mục 06.
- [SVG](../../docs/presentation-content/diagrams/06-concurrency.svg) · [PNG](../../docs/presentation-content/diagrams/06-concurrency.png) · [Mermaid source](../../docs/presentation-content/diagrams/06-concurrency.mmd).
- Sơ đồ cơ chế theo [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1. Số request là minh họa, không phải concurrency limit của provider.

![Single-concurrency và multi-concurrency](../../docs/presentation-content/diagrams/06-concurrency.png)

### Function lifecycle và keep-alive

- Dùng cho mục 07.
- [SVG](../../docs/presentation-content/diagrams/07-lifecycle.svg) · [PNG](../../docs/presentation-content/diagrams/07-lifecycle.png) · [Mermaid source](../../docs/presentation-content/diagrams/07-lifecycle.mmd).
- Sơ đồ theo [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4 và §3.3. Độ rộng pha không biểu diễn thời gian đo. Reuse không được bảo đảm.

![Function lifecycle và keep-alive](../../docs/presentation-content/diagrams/07-lifecycle.png)

### One Step Forward, Two Steps Back

- Dùng cho mục 09.
- [SVG](../../docs/presentation-content/diagrams/09-trade-offs.svg) · [PNG](../../docs/presentation-content/diagrams/09-trade-offs.png) · [Mermaid source](../../docs/presentation-content/diagrams/09-trade-offs.mmd).
- Sơ đồ tổng hợp từ [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §1.2 và §3. Phạm vi paper: FaaS thế hệ đầu, 2018/2019.

![One Step Forward, Two Steps Back](../../docs/presentation-content/diagrams/09-trade-offs.png)

### Các giới hạn kỹ thuật trong [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html)

- Dùng cho mục 10.
- [SVG](../../docs/presentation-content/diagrams/10-technical-limitations.svg) · [PNG](../../docs/presentation-content/diagrams/10-technical-limitations.png) · [Mermaid source](../../docs/presentation-content/diagrams/10-technical-limitations.mmd).
- Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3, PDF tr. 3. Giới hạn lịch sử của mô hình được khảo sát, không phải mọi platform hiện nay.

![Các giới hạn kỹ thuật trong [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html)](../../docs/presentation-content/diagrams/10-technical-limitations.png)

### Data shipping và fluid code/data placement

- Dùng cho mục 11.
- [SVG](../../docs/presentation-content/diagrams/11-data-shipping.svg) · [PNG](../../docs/presentation-content/diagrams/11-data-shipping.png) · [Mermaid source](../../docs/presentation-content/diagrams/11-data-shipping.mmd).
- Sơ đồ tổng hợp [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3–4. Logical separation vẫn duy trì; physical placement linh hoạt là hướng đề xuất.

![Data shipping và fluid code/data placement](../../docs/presentation-content/diagrams/11-data-shipping.png)

### Đơn vị tính của các economic model

- Dùng cho mục 13.
- [SVG](../../docs/presentation-content/diagrams/13-economic-models.svg) · [PNG](../../docs/presentation-content/diagrams/13-economic-models.png) · [Mermaid source](../../docs/presentation-content/diagrams/13-economic-models.mmd).
- Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.4, Eq. (1), (3), (4). Mô hình giản lược. N ở công thức IaaS là request rate.

![Đơn vị tính của các economic model](../../docs/presentation-content/diagrams/13-economic-models.png)

### Unit price comparison trong [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §1

- Dùng cho mục 14.
- [SVG](../../docs/presentation-content/diagrams/14-unit-prices.svg) · [PNG](../../docs/presentation-content/diagrams/14-unit-prices.png).
- ARM, us-east-2, 1 vCPU; RAM/storage khác nhau như notes. Chưa tính Lambda invocation fee.

![Unit price comparison trong [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §1](../../docs/presentation-content/diagrams/14-unit-prices.png)

### Billing rounding: ví dụ số học 37 ms

- Dùng cho mục 16.
- [SVG](../../docs/presentation-content/diagrams/16-billing-rounding.svg) · [PNG](../../docs/presentation-content/diagrams/16-billing-rounding.png) · [Mermaid source](../../docs/presentation-content/diagrams/16-billing-rounding.mmd).
- Ví dụ từ text người dùng, theo cơ chế [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.5. Chưa tính invocation fee hoặc minimum cutoff.

![Billing rounding: ví dụ số học 37 ms](../../docs/presentation-content/diagrams/16-billing-rounding.png)

### Execution time và turnaround time

- Dùng cho mục 17.
- [SVG](../../docs/presentation-content/diagrams/17-turnaround-billing.svg) · [PNG](../../docs/presentation-content/diagrams/17-turnaround-billing.png) · [Mermaid source](../../docs/presentation-content/diagrams/17-turnaround-billing.mmd).
- Sơ đồ theo [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4. Độ dài pha chỉ minh họa phạm vi; keep-alive không nằm trong hai dải này.

![Execution time và turnaround time](../../docs/presentation-content/diagrams/17-turnaround-billing.png)

### Phạm vi đánh giá serverless trong [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5

- Dùng cho mục 18b.
- [SVG](../../docs/presentation-content/diagrams/18b-evaluation-context.svg) · [PNG](../../docs/presentation-content/diagrams/18b-evaluation-context.png) · [Mermaid source](../../docs/presentation-content/diagrams/18b-evaluation-context.mmd).
- Sơ đồ tổng hợp [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5, PDF tr. 22–23. Không quy đổi thành một tỷ lệ cost saving chung.

![Phạm vi đánh giá serverless trong [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5](../../docs/presentation-content/diagrams/18b-evaluation-context.png)

### Ví dụ CPU quota và CPU period

- Dùng cho mục 20.
- [SVG](../../docs/presentation-content/diagrams/20-cpu-quota-period.svg) · [PNG](../../docs/presentation-content/diagrams/20-cpu-quota-period.png) · [Mermaid source](../../docs/presentation-content/diagrams/20-cpu-quota-period.mmd).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4.2, PDF tr. 11. Sơ đồ một period lý tưởng, không phải trace đo hoặc billing interval.

![Ví dụ CPU quota và CPU period](../../docs/presentation-content/diagrams/20-cpu-quota-period.png)

### Cơ chế được mô tả và hướng cải tiến được đề xuất

- Dùng cho mục 21.
- [SVG](../../docs/presentation-content/diagrams/21-provider-optimization.svg) · [PNG](../../docs/presentation-content/diagrams/21-provider-optimization.png) · [Mermaid source](../../docs/presentation-content/diagrams/21-provider-optimization.mmd).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.3, §4.3; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9.1, §9.3. Đề xuất không đồng nghĩa mọi provider đã triển khai.

![Cơ chế được mô tả và hướng cải tiến được đề xuất](../../docs/presentation-content/diagrams/21-provider-optimization.png)

### User-side optimization theo workload

- Dùng cho mục 22.
- [SVG](../../docs/presentation-content/diagrams/22-user-optimization.svg) · [PNG](../../docs/presentation-content/diagrams/22-user-optimization.png) · [Mermaid source](../../docs/presentation-content/diagrams/22-user-optimization.mmd).
- Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4.3 và §5. Kết quả video-processing là một thí nghiệm, không phải tác động mặc định.

![User-side optimization theo workload](../../docs/presentation-content/diagrams/22-user-optimization.png)

### Các hướng nghiên cứu về serverless

- Dùng cho mục 23.
- [SVG](../../docs/presentation-content/diagrams/23-research-directions.svg) · [PNG](../../docs/presentation-content/diagrams/23-research-directions.png) · [Mermaid source](../../docs/presentation-content/diagrams/23-research-directions.mmd).
- Giản lược năm nhánh của [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) Figure 9, PDF tr. 16. Đây là research directions, không phải product roadmap.

![Các hướng nghiên cứu về serverless](../../docs/presentation-content/diagrams/23-research-directions.png)

## Cách ghi nguồn trên slide

- Hình gốc: `Source: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374), Fig. 7, PDF p. 7.`
- Diagram giản lược: `Source: Adapted from [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4 and §3.3. Schematic, not measured to scale.`
- Biểu đồ đơn giá: `Source: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §1. ARM, us-east-2. Lambda invocation fee excluded.`
- Ví dụ rounding: `Illustrative arithmetic from supplied outline, following [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.5. No invocation fee/minimum cutoff.`

Danh mục chi tiết của crop, trang nguồn và SHA-256 PDF nằm trong `assets-manifest.json`.
