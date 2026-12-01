# Serverless Abstraction & FaaS

**Mục nội dung:** 01. **Phần:** 1.

### Ý nghĩa và mạch lập luận

Slide mở đầu xác lập serverless như một mức abstraction của cloud programming. Người nghe cần phân biệt phần logic mà developer cung cấp với phần hạ tầng provider vận hành, đồng thời hiểu FaaS và BaaS phối hợp để tạo thành ứng dụng. Đây là nền tảng để các giới hạn và chi phí ở phần sau có chỗ quy chiếu.

### Nội dung trên slide

- Applications: Web APIs, Event Processing.
- Serverless Layer: Cloud Functions, Object Storage, Key-Value DB, Messaging, Big Data Query, Data Transform.
- Base Cloud Platform: VM, VPC, Block Storage, IAM, Billing, Monitoring.
- Hardware: Server, Network, Storage, Accelerator.

### Speaker Script

Khi nói đến serverless, điều thay đổi trước hết là cách lập trình viên sử dụng hạ tầng cloud. Developer tập trung vào logic ứng dụng và khai báo những sự kiện cần xử lý. Những việc như cấp phát môi trường, bố trí nơi chạy và điều chỉnh tài nguyên được chuyển xuống phía cloud provider. Vì vậy, ta vẫn cần hiểu các lớp bên dưới để giải thích hành vi của hệ thống.

Theo cách định nghĩa trong bài Berkeley, serverless gồm FaaS và BaaS. FaaS cung cấp khả năng thực thi code dưới dạng cloud function. BaaS cung cấp các dịch vụ chuyên biệt như object storage, database và messaging. Một ứng dụng sử dụng function để thực hiện logic, rồi phối hợp với các backend service để đọc, ghi hoặc trao đổi dữ liệu.

Ở lớp Base Cloud Platform, ta vẫn thấy VM, VPC, block storage, IAM, billing và monitoring. Đây là những thành phần của nền tảng cloud bên dưới các dịch vụ serverless. Abstraction serverless chuyển phần lớn công việc quản lý và vận hành các thành phần đó sang provider. Vì thế, cách provider tổ chức nền tảng vẫn ảnh hưởng đến hiệu năng, khả năng scaling và chi phí mà ứng dụng nhận được.

Dưới cùng là lớp Hardware, gồm server, network, storage và accelerator. Các lớp này cho thấy serverless vẫn dựa trên hạ tầng vật lý; điều thay đổi là mức abstraction mà developer làm việc. Berkeley nhấn mạnh ba đặc điểm: compute và storage được tách biệt, tài nguyên được cấp phát tự động, và cách tính phí gắn với quá trình sử dụng. Từ đây, ta có thể xem serverless như một môi trường lập trình cloud gồm cả computation lẫn backend services, trước khi đi vào các nền tảng và ứng dụng cụ thể.

### Điều khiển diagram và figure

Khi vào slide — Nhìn bốn lớp của sơ đồ, bắt đầu từ Applications. Đọc đoạn 1.

Bấm 1 — Giải thích Cloud Functions (FaaS) và các backend service (BaaS). Đọc đoạn 2.

Bấm 2 — Đọc sáu thành phần trong Base Cloud Platform. Đọc đoạn 3.

Bấm 3 — Đọc lớp Hardware rồi chốt ý nghĩa của abstraction serverless. Đọc đoạn 4.

### Chuyển động khi giữ slide

Bốn khung lớp và tên lớp luôn hiện để giữ mạch đọc. Các ô xuất hiện lần lượt theo Applications, Serverless Layer, Base Cloud Platform và Hardware. Khi dừng ở mỗi nhịp, viền các ô đang giải thích được nhấn nhẹ; ở nhịp cuối, lớp Hardware và Serverless Layer cùng được nhấn. Các vị trí và quan hệ trong sơ đồ giữ cố định.

### Nguồn và phạm vi

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2, Figure 1, PDF tr. 6–8.

Đây là cách định nghĩa của Berkeley. Không đồng nhất mọi dịch vụ gắn nhãn serverless với riêng FaaS.
