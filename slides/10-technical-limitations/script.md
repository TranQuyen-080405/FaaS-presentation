# Some Steps Back

**Mục nội dung:** 10. **Phần:** 2.

### Ý nghĩa và mạch lập luận


Trang này gom các bước lùi vào bốn giới hạn kỹ thuật mà paper phân tích: lifetime/local state, I/O, communication và specialized hardware. Đây là phần tiếp nối duy nhất sau lợi ích autoscaling ở trang trước; mỗi giới hạn được minh họa bằng cơ chế và hệ quả.

### Nội dung trên slide


- Limited lifetimes: mốc 15 phút; invocation sau không được bảo đảm dùng lại local state.
- I/O bottlenecks: network dùng chung; 1 Fn 538 Mbps, 20 Fn 28.7 Mbps/function theo nghiên cứu được [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) dẫn.
- Communication: Fn A → Write → Storage → Read → Fn B; direct link bị chặn.
- Hardware: Function → CPU/RAM; không có API chọn GPU/accelerator trong mô hình được nghiên cứu.

### Speaker Script


Sau bước tiến autoscaling, ta xét bốn giới hạn kỹ thuật của mô hình trong paper. Giới hạn đầu tiên là limited lifetimes. Trong mô tả AWS Lambda cuối năm 2018 của paper, một invocation kết thúc khi chạm giới hạn 15 phút. Timeline riêng bên dưới Invocation 1 đánh dấu giới hạn tối đa 15 phút; đường nét đứt giữa hai invocation chỉ thể hiện thứ tự lần gọi. Khi có một invocation tiếp theo, platform không bảo đảm nó chạy trên cùng VM. Vì thế, dấu hỏi giữa hai ô state thể hiện việc application không được dựa vào local state còn nguyên từ lần gọi trước; nó không khẳng định mọi lần gọi đều mất state.

Giới hạn thứ hai là I/O bottleneck. Dữ liệu đi từ storage qua network dùng chung đến các function. Hai thanh phía dưới giữ đúng số liệu được paper trích dẫn: bandwidth trung bình 538 Mbps với một function, còn 28,7 Mbps trên mỗi function khi có 20 function trong cấu hình được khảo sát. Các function vẽ phía trên chỉ minh họa việc dùng chung đường mạng. Kết quả lịch sử này cho thấy thêm compute không tự bảo đảm mỗi function nhận thêm bandwidth tương ứng.

Giới hạn thứ ba là communication through slow storage. Hai function ở hình dưới không có đường address trực tiếp trong mô hình tác giả phân tích; dấu gạch chéo đánh dấu hạn chế đó. Fn A phải ghi vào storage trung gian, rồi Fn B đọc dữ liệu ra. Vì vậy, những thao tác phối hợp cần nhiều message nhỏ và thường xuyên phải thực hiện thêm các lượt write và read qua dịch vụ trung gian.

Giới hạn cuối là khả năng dùng specialized hardware. Sơ đồ cho thấy function làm việc với CPU và RAM, trong khi đường chọn GPU hoặc accelerator bị chặn vì mô hình lúc đó không cung cấp API cấp phát những tài nguyên này. Paper còn lưu ý lựa chọn CPU và RAM có quan hệ với nhau trong Lambda. Cả bốn cảnh đều thuộc bối cảnh nghiên cứu cuối 2018/2019; chúng giúp giải thích khả năng giữ state, truyền dữ liệu, phối hợp và chọn tài nguyên của FaaS thế hệ đầu.

### Điều khiển diagram và figure


Khi vào slide — Đọc timeline riêng ≤15 phút, rồi VM chưa được bảo đảm cho lần gọi sau. Đọc đoạn 1.

Bấm 1 — Theo network dùng chung rồi đọc hai bandwidth trên mỗi function. Đọc đoạn 2.

Bấm 2 — Theo đường ghi và đọc qua storage; đường trực tiếp bị chặn. Đọc đoạn 3.

Bấm 3 — Đọc CPU/RAM và đường GPU bị chặn; chốt phạm vi 2018/2019. Đọc đoạn 4.

### Chuyển động khi giữ slide


Bốn cơ chế hiện lần lượt theo lời nói. Timeline và local state được dẫn đọc bằng viền nhấn; những luồng I/O, storage và CPU/RAM có dấu di chuyển. Đường direct link và đường GPU bị chặn không có dấu di chuyển. Hai thanh bandwidth giữ nguyên số và độ dài; chuyển động không mô phỏng tốc độ truyền hay thời gian thực.

### Nguồn và phạm vi


[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3, PDF tr. 3.

Mốc 15 phút, các hạn chế và bandwidth thuộc mô tả AWS Lambda cuối năm 2018 / bài CIDR 2019. Bandwidth 538 Mbps và 28,7 Mbps/function được [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) trích dẫn từ nghiên cứu [27]. Các topology còn lại là sơ đồ diễn giải, không phải phép đo hoặc figure gốc của paper.

