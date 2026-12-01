# Kịch bản thuyết trình Serverless Computing

Mạch lập luận gồm ba phần. Phần I xây dựng cách hiểu về abstraction và execution. Phần II dùng các giới hạn và benchmark để phân tích chi phí. Phần III nối các giới hạn với hướng phát triển và câu hỏi nghiên cứu: stateful data access, runtime, AI/GPU, isolation, scheduling, data-flow và adaptive fusion.

Mỗi slide dưới đây có ý nghĩa trong mạch lập luận, nội dung hiển thị và nội dung nói đầy đủ. Phần Speaker Script là nguồn của speaker notes: Part 1–2 giữ lời nói tiếng Việt; Part 3 giữ nguyên văn English Notes từ file nguồn. Các đoạn điều khiển hình và nguồn không đọc lên.

Hai slide mở đầu Part 1–2 hiện trọn sơ đồ trong một nhịp; bấm tiếp để vào nội dung. Part 3 giữ slide mở đầu theo template cũ, sau đó là đúng chuỗi trạng thái và English Notes của file nguồn, gồm cả phần dẫn nhập. Isolation & Autoscaling có ba nhịp: ban đầu, tạo thêm và thu hồi. Slide Serverless Cost có một nhịp mở đầu và ba lần bấm tích lũy: công thức lớn kèm chú thích, thu gọn thêm đơn giá, rồi gom lại thêm billable resource-time. Người trình bày chủ động bấm; không tự chuyển slide theo thời gian. Chuyển động duy trì chỉ giúp theo dõi quan hệ đang giải thích. Các số đo, trục, độ dài thanh và dữ liệu gốc được giữ nguyên.

Kịch bản giữ phạm vi năm và điều kiện của từng paper. Các duration trong giao diện là thông tin tham khảo, cần diễn tập với lời nói mới để xác định thời lượng thực tế.

Chữ hiển thị trên slide dùng tiếng Anh. Speaker Script và notes của Part 3 giữ nguyên văn tiếng Anh; các phần còn lại giữ tiếng Việt.

Slide Billing Overheads gộp fee/rounding và cold-start billing: hiện phần đầu trước; bấm một lần thu nhỏ sang trái và mở phần thứ hai bên phải. Hai phần cùng hiện, với tám đoạn lời nói tiếng Việt.

Part 3 khôi phục đủ 64 trạng thái gốc trong 16 slide chủ đề. Mỗi lần bấm chuyển đúng một trạng thái nguồn; số trang chỉ tăng khi đổi slide chủ đề. Nhấn C để đổi qua các khung so sánh, R để phát lại và A để bật/tắt chuyển động trong Part 3.

Part 3 giữ slide mở đầu và các trạng thái nguồn còn lại sau chỉnh sửa nội dung theo yêu cầu. Số trang chỉ tăng khi đổi slide chủ đề. C: so sánh; R: phát lại; A: bật/tắt chuyển động.
