# Serverless Platforms & Use Cases

**Mục nội dung:** 02. **Phần:** 1.

### Ý nghĩa và mạch lập luận

Slide đặt các thuật ngữ vừa giới thiệu vào hai nhóm triển khai có trong bài khảo sát: managed FaaS và open-source frameworks. Danh sách use case giúp hình dung phạm vi nghiên cứu, nhưng chưa được dùng để kết luận workload nào cũng chạy hiệu quả. Sự phân biệt này chuẩn bị cho việc phân tích execution model thay vì chỉ kể tên sản phẩm.

### Nội dung trên slide

- Managed FaaS or self-hosted frameworks
- The right choice depends on the workload

### Speaker Script

Bài khảo sát chia các giải pháp thành commercial FaaS và open-source frameworks. Ở nhóm managed, những tên được bài báo đề cập gồm AWS Lambda, Azure Functions, Google Cloud Functions và IBM Cloud Functions. Người dùng triển khai function, còn provider cung cấp môi trường vận hành và đảm nhận phần lớn công việc quản lý hạ tầng.

Ở nhóm open-source, các framework như OpenWhisk, OpenFaaS, Fn và Fission cho phép triển khai môi trường FaaS trên hạ tầng được lựa chọn. Vì vậy, cùng một ý tưởng thực thi theo function có thể xuất hiện dưới những cách tổ chức và quản lý khác nhau. Tên trong hình được giữ theo bài khảo sát, để ta phân biệt mô hình triển khai với đặc điểm của một dịch vụ cụ thể.

Các nghiên cứu sử dụng serverless cho web service, xử lý ảnh và video, big data, machine learning và IoT. Bài khảo sát còn đề cập security, mathematical computing và data access. Danh sách này cho thấy nhiều loại ứng dụng đã được tìm hiểu, không phải một bảng xếp hạng về hiệu năng hay thị phần của các nền tảng.

Muốn đánh giá một use case, ta vẫn phải xem cách task sử dụng CPU, memory, dữ liệu và giao tiếp. Các task độc lập có yêu cầu khác với những task phải chia sẻ state hoặc trao đổi thường xuyên. Để hiểu sự khác nhau đó, trước hết cần theo dõi một event đi vào platform và kích hoạt function như thế nào.

### Điều khiển diagram và figure

Khi vào slide — Giới thiệu nhóm managed FaaS trong khảo sát. Đọc đoạn 1.

Bấm 1 — Đối chiếu nhóm open-source frameworks. Đọc đoạn 2.

Bấm 2 — Nêu các nhóm ứng dụng đã được nghiên cứu. Đọc đoạn 3.

Bấm 3 — Kết nối use case với đặc điểm workload và execution model. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

### Nguồn và phạm vi

[Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.4, PDF tr. 5–7; §6.1, PDF tr. 11–12.

Không dùng Figure 8 của [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) làm thị phần nền tảng. Hình đó thống kê framework trong tập nghiên cứu được khảo sát.
