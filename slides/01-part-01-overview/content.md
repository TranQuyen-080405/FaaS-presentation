# Understanding Serverless Computing

## Ý nghĩa

Slide mở đầu phần I, đặt trọng tâm vào mô hình lập trình và cách platform thực thi function. Sơ đồ bên phải nối event, function trong sandbox và backend services để người nghe có một mạch đọc trước khi đi vào abstraction, serving architecture, concurrency và lifecycle.

## Nội dung nói

Phần đầu xây dựng cách hiểu về serverless từ góc nhìn của developer và platform. Developer cung cấp logic ứng dụng và các trigger, còn provider quản lý môi trường thực thi. Sơ đồ bên phải tóm tắt mối liên hệ giữa event, function và backend services.

Từ mạch đó, chúng ta lần lượt xem abstraction FaaS/BaaS, đường thực thi request, isolation, concurrency và vòng đời environment. Khi hiểu các thành phần này phối hợp như thế nào, ta sẽ có cơ sở để phân tích những giới hạn và chi phí ở phần sau.

## Nguồn và phạm vi

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1–3.3.

## Diagram

- [Sơ đồ tổng quan](assets/part-overview.svg)
