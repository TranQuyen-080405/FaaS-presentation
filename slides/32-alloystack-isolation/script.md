# Rethinking Function Isolation

### Ý nghĩa và mạch lập luận

Tách ranh giới logic giữa các function khỏi yêu cầu phải dùng những address space riêng biệt. AlloyStack kết hợp reference passing trong shared address space với MPK để giảm overhead dữ liệu, giữ đúng phạm vi ranh giới bảo vệ giữa user functions và LibOS.

### Nội dung trên slide

- Repeated external storage transfers
- Combine components
- AlloyStack
- Shared address space
- Workflow speedup

### Speaker Script

The final direction concerns how we organize functions.

One problem we face here is the need to repeatedly transfer data between components through external storage.

Eventually, they chose to combine the processing components.

But can we reduce communication overhead while still retaining the benefits of serverless?

In 2025, AlloyStack introduced an interesting approach.

Instead of running functions in the same workflow in completely separate address spaces, AlloyStack allows them to share an address space while using memory protection mechanisms.

In some of the tested workflows, the system achieved a speedup of up to 78.3 times.

This opens up another direction: functions do not necessarily need separate execution environments just because they are defined as separate functions.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 35: Repeated external storage transfers. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 36: Combine components. English Notes: đoạn 3, 4.

Bấm 2 — trạng thái nguồn 37: AlloyStack. English Notes: đoạn 5.

Bấm 3 — trạng thái nguồn 38: Shared address space. English Notes: đoạn 6.

Bấm 4 — trạng thái nguồn 39: Workflow speedup. English Notes: đoạn 7, 8.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[AlloyStack: A Library Operating System for Serverless Workflow Applications](https://doi.org/10.1145/3689031.3717490)
