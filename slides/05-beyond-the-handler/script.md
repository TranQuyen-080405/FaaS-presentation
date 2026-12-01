# What Happens Beyond the Handler?

**Thời lượng:** 1:45 · 05:45–07:30.

**Thông điệp:** Cost–performance phụ thuộc cả billing, đường phục vụ request và OS scheduling.

### Speaker Script

Nghiên cứu EuroSys 2026 phân tích chi phí từ cách tính phí của dịch vụ, đến kiến trúc thực thi và cơ chế lập lịch của hệ điều hành.

Về cách tính phí, tác giả phân biệt tài nguyên được cấp phát với tài nguyên thực tế sử dụng. Trong mô hình tính phí theo mức cấp phát và thời gian, người dùng trả cho lượng tài nguyên được giữ trong suốt khoảng thực thi, dù chương trình không sử dụng hết.

Ví dụ, hàm trong hình thực hiện tính toán, chờ phản hồi từ hệ thống lưu trữ rồi tiếp tục tính toán. CPU ít hoạt động trong lúc chờ, nhưng thời gian chờ vẫn có thể được tính phí theo mô hình này.

Về kiến trúc, việc thực thi một hàm còn cần các thành phần tiếp nhận, chuyển yêu cầu, gọi hàm và trả kết quả. Paper khảo sát ba cách tổ chức phổ biến: runtime lấy sự kiện từ API, hàm xử lý qua HTTP server, và thực thi trực tiếp mã chương trình. Mỗi cách có chi phí xử lý riêng ngoài phần mã của người dùng.

Ở mức hệ điều hành, CPU được chia theo hạn mức và các khoảng thời gian lập lịch. Với các hàm chạy ngắn và chỉ được cấp một phần lõi CPU, cách chia này có thể tạo ra những thay đổi hiệu năng theo từng nấc. Một số trường hợp được sử dụng CPU nhiều hơn mức đã cấu hình.

Do đó, độ trễ và chi phí còn phụ thuộc vào đường phục vụ yêu cầu và cách cấp tài nguyên, ngoài phần khởi tạo cold start. Mức ảnh hưởng của từng thành phần thay đổi theo chương trình và cấu hình thực thi.

### Điều khiển hình


Khi vào slide — Giới thiệu ba mức phân tích; chỉ bracket và mô hình tính phí theo cấp phát × thời gian. (đoạn 1, 2).

Bấm 1 — Đến “Ví dụ, hàm trong hình”: hiện Compute → Wait for I/O → Compute; cả khoảng có thể được tính phí. (đoạn 3).

Bấm 2 — Đến “runtime lấy sự kiện từ API”: hiện đường phục vụ API long polling. (đoạn 4).

Bấm 3 — Đến “hàm xử lý qua HTTP server”: hiện đường HTTP request / response. (đoạn 4).

Bấm 4 — Đến “thực thi trực tiếp mã chương trình”: hiện runtime và code / binary. (đoạn 4).

Bấm 5 — Đến “Ở mức hệ điều hành”: hiện quota / throttling; kết luận về nhiều nguồn overhead. (đoạn 5, 6).

**Nguồn:** [C26], §2, Eq. 1; §3.2, Fig. 7; §4–5. Hình là sơ đồ cơ chế, không phải trace đo thực tế.
