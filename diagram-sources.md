# Nguồn hình của bản 35 slide

Mỗi thư mục slide có content.md, script.md và assets/. Các hình PNG nguồn được giữ nguyên. Các sơ đồ tổng quan part là bản tóm tắt các nội dung trong project. Biểu đồ billable resources thể hiện các hệ số mean trong [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.3; Figure 2–3 gốc vẫn được giữ trong assets.

## Slide 2. Roadmap

Tóm tắt ba phần theo thứ tự: understanding → cost and architectural trade-offs → future research.

## Slide 3. Understanding Serverless Computing

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1–3.3.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.

[Nội dung và hình](slides/01-part-01-overview/content.md).

## Slide 4. Serverless Abstraction & FaaS

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2, Figure 1, PDF tr. 6–8.

Đây là cách định nghĩa của Berkeley. Không đồng nhất mọi dịch vụ gắn nhãn serverless với riêng FaaS.

[Nội dung và hình](slides/01-serverless-abstraction/content.md).

## Slide 5. Serverless Platforms & Use Cases

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.4, PDF tr. 5–7; §6.1, PDF tr. 11–12.

Không dùng Figure 8 của [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) làm thị phần nền tảng. Hình đó thống kê framework trong tập nghiên cứu được khảo sát.

[Nội dung và hình](slides/02-platforms-use-cases/content.md).

## Slide 6. Serverless Execution Flow

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.2, Figure 2, PDF tr. 3–4.

Tái sử dụng environment là khả năng của platform. Application không nên dựa vào bảo đảm hai invocation sẽ dùng cùng local state.

[Nội dung và hình](slides/03-execution-flow/content.md).

## Slide 7. Request Serving Architectures

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.2, Figure 7, PDF tr. 7–8.

Tên provider và kết quả đo phản ánh cấu hình trong nghiên cứu. Không biến phân loại này thành mô tả bảo đảm cho mọi plan/runtime hiện hành.

[Nội dung và hình](slides/04-request-serving-architectures/content.md).

## Slide 8. Isolation & Autoscaling

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §2.1, PDF tr. 9; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.3, PDF tr. 5.

Không suy ra isolation loại bỏ hoàn toàn performance interference. Không gắn tốc độ scaling định lượng nếu chưa có phép đo tương ứng.

[Nội dung và hình](slides/05-isolation-autoscaling/content.md).

## Slide 9. Concurrency Model

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1, Figure 6, PDF tr. 6–7.

9,65× và 1,43× thuộc hai thử nghiệm khác nhau. Không diễn giải là mọi ứng dụng multi-concurrency đều chậm theo các tỷ lệ này.

[Nội dung và hình](slides/06-concurrency-model/content.md).

## Slide 10. Function Lifecycle & Keep-alive

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, PDF tr. 5; §3.3, Figure 9 và Table 2, PDF tr. 8–9.

Table 2 và Figure 9 ghi snapshot 15/05/2025. Freeze/resume không có nghĩa mọi request đều được reuse hoặc local state luôn tồn tại.

[Nội dung và hình](slides/07-function-lifecycle/content.md).

## Slide 11. Cost Analysis & Architectural Trade-offs

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2–3; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.4; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.

[Nội dung và hình](slides/08-part-02-overview/content.md).

## Slide 12. Serverless vs. IaaS & PaaS

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.2, Figure 6, Table 2, PDF tr. 8–9.

Không chép dòng xếp hạng Cost của Table 2 thành kết luận phổ quát. [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) phân tích đơn giá và overhead trong cấu hình cụ thể.

[Nội dung và hình](slides/08-service-model-comparison/content.md).

## Slide 13. One Step Forward

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §1.1–1.2, PDF tr. 1–2.

One Step Forward là cách đặt trọng tâm cho lợi ích autoscaling trong phần trình bày này. Paper gốc có tên One Step Forward, Two Steps Back. Sơ đồ tự diễn giải; số request/instance và chuyển động là minh họa.

[Nội dung và hình](slides/09-architectural-trade-offs/content.md).

## Slide 14. Some Steps Back

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3, PDF tr. 3.

Mốc 15 phút, các hạn chế và bandwidth thuộc mô tả AWS Lambda cuối năm 2018 / bài CIDR 2019. Bandwidth 538 Mbps và 28,7 Mbps/function được [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) trích dẫn từ nghiên cứu [27]. Các topology còn lại là sơ đồ diễn giải, không phải phép đo hoặc figure gốc của paper.

[Nội dung và hình](slides/10-technical-limitations/content.md).

## Slide 15. Distributed Computing Benchmark

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3.1, Table 1, PDF tr. 5.

Các cột không đo cùng một primitive ở mọi hàng: invocation trung bình 1.000 lần, storage 5.000 trials, ZeroMQ 10.000 trials. Không gán 303/0,29 thành speedup chung của EC2 so với Lambda.

[Nội dung và hình](slides/12-distributed-benchmark/content.md).

## Slide 16. Serverless Cost: Model, Price & Billing

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.4; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §1, §2.3, Figure 2–3. Ba nội dung hiển thị sau ba lần bấm.

[Nội dung và hình](slides/13-economic-model/content.md).

## Slide 17. Billing Overheads: Fees, Rounding & Cold Starts

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, Figure 4, PDF tr. 5; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9.3, PDF tr. 17

[Nội dung và hình](slides/16-invocation-fee-rounding/content.md).







## Slide 18. Future Directions & Open Research Problems

Slide mở đầu Part 3 được giữ theo bản trước: tiêu đề bên trái và diagram nhỏ bên phải. Sau đó mới tới chuỗi 64 trạng thái nguồn và English Notes.

## Slide 19. Future Directions & Open Research Problems

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/17-part-03-overview/assets/original-scenes.json).

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html); [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html)


## Slide 20. From Vision to Research

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/25-vision-and-research/assets/original-scenes.json).

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html); [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html)


## Slide 21. From Stateless Functions to Data Locality

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/26-stateful-data-locality/assets/original-scenes.json).

[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html); [Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun)


## Slide 22. RTSFaaS: Affinity-aware Leasing

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/27-rtsfaas-leasing/assets/original-scenes.json).

[Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun)


## Slide 23. Specialized FaaS Orchestration

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/28-specialized-orchestration/assets/original-scenes.json).

[Dirigent: Lightweight Serverless Orchestration](https://www.research-collection.ethz.ch/entities/publication/1b954a8c-a89d-4208-99fd-9a17d0d8b25b)


## Slide 24. Serverless AI and Scale to Zero

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/29-serverless-ai-lifecycle/assets/original-scenes.json).

[ServerlessLLM: Low-Latency Serverless Inference for Large Language Models](https://www.usenix.org/conference/osdi24/presentation/fu); [Torpor: GPU-Enabled Serverless Computing for Low-Latency, Resource-Efficient Inference](https://www.usenix.org/conference/atc25/presentation/yu)


## Slide 25. ServerlessLLM: Fast Model Startup

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/30-serverlessllm-startup/assets/original-scenes.json).

[ServerlessLLM: Low-Latency Serverless Inference for Large Language Models](https://www.usenix.org/conference/osdi24/presentation/fu)


## Slide 26. Torpor: Share GPUs Across Models

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/31-torpor-gpu-sharing/assets/original-scenes.json).

[Torpor: GPU-Enabled Serverless Computing for Low-Latency, Resource-Efficient Inference](https://www.usenix.org/conference/atc25/presentation/yu)


## Slide 27. Rethinking Function Isolation

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/32-alloystack-isolation/assets/original-scenes.json).

[AlloyStack: A Library Operating System for Serverless Workflow Applications](https://doi.org/10.1145/3689031.3717490)


## Slide 28. Three Levels of Research

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/33-research-levels/assets/original-scenes.json).

[Concurrency-Informed Orchestration for Serverless Functions](https://doi.org/10.1145/3676641.3716253); [DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration](https://doi.org/10.1145/3623278.3624755); [FUSIONIZE++: Improving Serverless Application Performance Using Dynamic Task Inlining and Infrastructure Optimization](https://arxiv.org/abs/2311.04875)


## Slide 29. CIDRE: Wait or Cold Start?

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/34-cidre-scheduling/assets/original-scenes.json).

[Concurrency-Informed Orchestration for Serverless Functions](https://doi.org/10.1145/3676641.3716253)


## Slide 30. DataFlower: Trigger on Data Readiness

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/35-dataflower-orchestration/assets/original-scenes.json).

[DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration](https://doi.org/10.1145/3623278.3624755)


## Slide 31. Data Locality vs. Load Balancing

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/36-locality-load-balancing/assets/original-scenes.json).

[Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun); [DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration](https://doi.org/10.1145/3623278.3624755)


## Slide 32. Function Fusion: Selective Grouping

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/37-selective-function-fusion/assets/original-scenes.json).

[FUSIONIZE++: Improving Serverless Application Performance Using Dynamic Task Inlining and Infrastructure Optimization](https://arxiv.org/abs/2311.04875)


## Slide 33. AdaFuse: Adapt to Workload Changes

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/38-adafuse-adaptation/assets/original-scenes.json).

[AdaFuse: Adaptive Function Fusion for Dynamic Serverless Workflows](https://doi.org/10.1145/3859287); [FUSIONIZE++: Improving Serverless Application Performance Using Dynamic Task Inlining and Infrastructure Optimization](https://arxiv.org/abs/2311.04875)


## Slide 34. From Autoscaling to Intelligent Execution

Nội dung và chuyển động từ Serverless_Presentation_part3.html; template trắng của bộ hiện tại. [Dữ liệu các trạng thái gốc](slides/39-intelligent-execution/assets/original-scenes.json).

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html); [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html); [DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration](https://doi.org/10.1145/3623278.3624755); [AdaFuse: Adaptive Function Fusion for Dynamic Serverless Workflows](https://doi.org/10.1145/3859287)

## Slide 35. Thank you for your listening

Trang cảm ơn kết thúc bài trình bày.
