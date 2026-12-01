# From Stateless Functions to Data Locality

### Ý nghĩa và mạch lập luận

Phân biệt function không giữ state bền vững với nhu cầu dữ liệu của toàn bộ ứng dụng. Khi workflow liên tục dùng lại dữ liệu, vấn đề chuyển từ chỉ cấp compute sang tổ chức đường truy cập state và hạn chế truyền dữ liệu qua mạng.

### Nội dung trên slide

- Stateless
- Network bottleneck
- Solution

### Speaker Script

First, let's revisit one of the key characteristics of FaaS: statelessness.

When a function wants to reuse data from a previous invocation, it typically needs to access an external storage system.

But what if our application needs to read and write data continuously? In this case, the network becomes the bottleneck.

The solution is to bring data closer to the functions.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 9: Stateless. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 10: Network bottleneck. English Notes: đoạn 3.

Bấm 2 — trạng thái nguồn 11: Solution. English Notes: đoạn 4.

### Nguồn và phạm vi

English Notes được giữ nguyên văn từ file Serverless_Presentation_part3.html, theo đúng thứ tự trạng thái. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html); [Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun)
