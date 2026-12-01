# Rethinking Function Isolation

### Ý nghĩa và mạch lập luận

Từ việc truyền dữ liệu qua external storage, đặt câu hỏi giảm chi phí giao tiếp bằng cách kết hợp các thành phần và dùng shared address space với cơ chế bảo vệ bộ nhớ. Mạch hình tập trung vào cách tổ chức môi trường thực thi của workflow.

### Nội dung trên slide

- Repeated external storage transfers
- Combine components
- AlloyStack
- Shared address space

### Speaker Script

The final direction concerns how we organize functions.

One problem we face here is the need to repeatedly transfer data between components through external storage.

Eventually, they chose to combine the processing components.

But can we reduce communication overhead while still retaining the benefits of serverless?

In 2025, AlloyStack introduced an interesting approach.

Instead of running functions in the same workflow in completely separate address spaces, AlloyStack allows them to share an address space while using memory protection mechanisms.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 35: Repeated external storage transfers. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 36: Combine components. English Notes: đoạn 3, 4.

Bấm 2 — trạng thái nguồn 37: AlloyStack. English Notes: đoạn 5.

Bấm 3 — trạng thái nguồn 38: Shared address space. English Notes: đoạn 6.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[AlloyStack: A Library Operating System for Serverless Workflow Applications](https://doi.org/10.1145/3689031.3717490)
