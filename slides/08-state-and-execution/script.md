# Design for State and Efficient Execution

**Thời lượng:** 2:00 · 11:00–13:00.

**Thông điệp:** Cải thiện state, locality và thực thi trong khi vẫn giữ elasticity.

### Speaker Script

Các paper đề xuất cải thiện kiến trúc serverless ở cả phần lưu trữ, giao tiếp và quản lý tài nguyên.

Về lưu trữ, cần phân biệt dữ liệu trung gian của một công việc với dữ liệu phải được giữ lâu dài. Dữ liệu trung gian cần truy cập nhanh và có thể được thu hồi khi công việc kết thúc. Dữ liệu lâu dài cần được bảo đảm độ bền và khả năng khôi phục sau sự cố. Hai nhu cầu này không nhất thiết phải dùng cùng một loại lưu trữ.

Về vị trí thực thi, hệ thống có thể đưa chương trình đến gần dữ liệu hoặc giữ dữ liệu thường dùng gần nơi tính toán. Compute và storage vẫn được quản lý riêng để mở rộng độc lập, nhưng cách bố trí vật lý có thể thay đổi nhằm giảm truyền dữ liệu qua mạng. Paper One Step Forward gọi hướng này là fluid code and data placement.

Paper cũng đề xuất các thành phần xử lý có định danh ổn định và tồn tại qua nhiều yêu cầu. Định danh được tách khỏi tài nguyên vật lý để hệ thống có thể di chuyển thành phần đó mà vẫn duy trì khả năng giao tiếp.

Review 2026 tiếp tục xem quản lý trạng thái và cấp phát tài nguyên là những vấn đề nghiên cứu. Kết quả EuroSys bổ sung rằng cần xem xét cả mức đồng thời, cơ chế lập lịch và cách ghi nhận tài nguyên sử dụng.

Các số đo về thời gian xử lý, thời gian chờ và tài nguyên thực dùng giúp đánh giá những thay đổi này. Một cải tiến kiến trúc cần được kiểm tra về cả hiệu năng lẫn chi phí, đồng thời duy trì khả năng tự co giãn và sự cô lập giữa các ứng dụng.

### Điều khiển hình


Khi vào slide — Giới thiệu graph ứng dụng và runtime; đây là tổng hợp hướng nghiên cứu. (đoạn 1).

Bấm 1 — Đến “Về lưu trữ”: hiện working state, durable storage và đường persist. (đoạn 2).

Bấm 2 — Đến “Về vị trí thực thi”: hiện ranh giới placement, đường cấp phát và truy cập state gần compute. (đoạn 3).

Bấm 3 — Đến “Paper cũng đề xuất”: hiện agent B, thông điệp và định danh logic. (đoạn 4).

Bấm 4 — Đến “Review 2026 tiếp tục”: hiện resource, concurrency, accounting và isolation. (đoạn 5).

Bấm 5 — Đến “Các số đo”: hiện telemetry quay về runtime để đánh giá hiệu năng và chi phí. (đoạn 6).

**Nguồn:** [R26], §9.1–9.5; [C26], §4–5; [B19]/[S19], §4 cho locality, placement và addressable agents. Sơ đồ là tổng hợp hướng thiết kế, không phải kiến trúc đã được đo trong paper mới.
