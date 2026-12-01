# Serverless vs. IaaS & PaaS

**Mục nội dung:** 08. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide làm rõ đơn vị triển khai và mức kiểm soát trong IaaS, PaaS và FaaS. Hình so sánh cho thấy provider có thể bố trí function độc lập với application host, nhưng không dùng điều đó để xếp hạng chi phí. Phần này tạo tiêu chí để đọc các trade-off tiếp theo.

### Nội dung trên slide



- IaaS: VM / infrastructure; developer quản application, runtime và guest OS.
- PaaS: application; provider vận hành platform, runtime/OS và infrastructure.
- FaaS: function; provider bố trí runtime và execution environments.
- Màu xanh dương: Developer; xanh lá: Provider. Đơn vị VM → Application → Function.

### Speaker Script



Điểm đầu tiên để phân biệt ba mô hình là đơn vị developer triển khai và phần môi trường phải quản lý. Với IaaS, hình dùng VM làm ví dụ cho infrastructure resource. Developer quản lý application, runtime và guest OS trong VM; provider vận hành hạ tầng vật lý bên dưới. Vì vậy, cột này để các lớp bên trong VM cùng màu xanh dương.

Với PaaS, developer triển khai một application lên platform. Application vẫn là phần developer xây dựng, còn runtime, OS và các lớp hạ tầng bên dưới được platform cung cấp và vận hành. Khung xanh lá thể hiện phần provider quản lý. Sự khác biệt với IaaS nằm ở việc developer làm việc ở mức application thay vì trực tiếp quản lý toàn bộ môi trường trong VM.

Với FaaS, đơn vị triển khai nhỏ hơn là từng function. Ba ô Fn minh họa các function được cung cấp độc lập, rồi chạy trên managed runtime và execution environment do provider bố trí. Developer tập trung vào logic cùng cách kích hoạt function; provider phụ trách provisioning và scaling của môi trường thực thi. Các ô không biểu diễn một placement cố định trên host.

Hai màu tóm tắt trách nhiệm trong mô hình: xanh dương cho phần developer quản lý hoặc cung cấp, xanh lá cho các lớp provider vận hành. Mạch VM, application rồi function cho thấy sự thay đổi về đơn vị triển khai và mức kiểm soát trực tiếp. Đây là bản so sánh abstraction, không đủ để kết luận mô hình nào luôn rẻ hơn; đánh giá chi phí và hiệu năng vẫn cần cùng workload, điều kiện và yêu cầu phục vụ.

### Điều khiển diagram và figure



Khi vào slide — IaaS: triển khai VM và quản lý các lớp guest OS/runtime/application. Đọc đoạn 1.

Bấm 1 — PaaS: triển khai application lên platform do provider vận hành. Đọc đoạn 2.

Bấm 2 — FaaS: triển khai từng function; provider bố trí môi trường thực thi. Đọc đoạn 3.

Bấm 3 — Đọc hai màu trách nhiệm và chốt đơn vị VM → application → function. Đọc đoạn 4.

### Chuyển động khi giữ slide


Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

### Nguồn và phạm vi

[Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.2, Figure 6, Table 2, PDF tr. 8–9.

Không chép dòng xếp hạng Cost của Table 2 thành kết luận phổ quát. [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) phân tích đơn giá và overhead trong cấu hình cụ thể.
