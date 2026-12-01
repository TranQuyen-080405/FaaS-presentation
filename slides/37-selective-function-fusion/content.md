# Adaptive Function Fusion

### Ý nghĩa và mạch lập luận

Từ các function tách rời, thử gom toàn bộ rồi chuyển sang grouping có chọn lọc. Mạch hình đặt câu hỏi nên nhóm function nào để cân nhắc giao tiếp và khả năng scale; bỏ phần giới thiệu bài báo và các tỷ lệ cost/latency của benchmark.

### Nội dung trên slide

- Separate functions: scale independently
- What if we fuse everything?
- Find a better grouping

### Speaker Script

The final research direction our group will focus on is adaptive function fusion.

As we saw earlier, separating functions allows us to scale each function independently, but it also introduces communication overhead.

So what happens if we fuse all the functions into a single function?

Instead of choosing between fully separate and fully fused functions, can we automatically decide which functions should be grouped together?

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 55: Separate functions: scale independently. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 56: What if we fuse everything?. English Notes: đoạn 3.

Bấm 2 — trạng thái nguồn 59: Find a better grouping. English Notes: đoạn 4.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[FUSIONIZE++: Improving Serverless Application Performance Using Dynamic Task Inlining and Infrastructure Optimization](https://arxiv.org/abs/2311.04875)
