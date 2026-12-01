# Scheduling Granularity & Quantization

**Mục nội dung:** 20. **Phần:** 3.

### Ý nghĩa và mạch lập luận

Slide giải thích tại sao allocation theo một khoảng thời gian có thể khác lượng CPU nhận được trong một execution ngắn. Nó tách overallocation do task ngắn với overrun do accounting trễ, đồng thời phân biệt period, scheduler tick và billing granularity.

### Nội dung trên slide

- vCPU allocation = CPU quota / CPU period
- CPU period differs from timer tick and billing granularity

### Speaker Script

CPU Bandwidth Control dùng quota Q trong mỗi period P để giới hạn tài nguyên của một nhóm task. Tỷ lệ Q chia P mô tả CPU allocation theo thời gian. Ví dụ trong paper có quota 10 ms trong period 20 ms, tương ứng 0,5 vCPU.

Nếu một task chỉ cần 10 ms CPU, nó có thể chạy liên tục trên một core trong phần quota đầu tiên rồi hoàn tất. Nó không nhất thiết phải chờ đủ 20 ms mới xong. Vì vậy, với một execution ngắn, mức allocation 0,5 vCPU không đồng nghĩa task luôn nhận đúng một nửa core ở mọi thời điểm.

Nếu task dài hơn và đã dùng hết quota, nó có thể bị throttle cho đến khi có quota mới. Bên cạnh đó, runtime accounting không diễn ra với độ chính xác vô hạn. Task có thể chạy quá quota giữa hai lần accounting rồi mới bị throttle; phần vượt đó là overrun. Overallocation của task ngắn và overrun có liên hệ nhưng không phải cùng một hiện tượng.

Qua profiling từ user space, nhóm nghiên cứu suy ra period 20 ms cho AWS, 10 ms cho IBM và chủ yếu 100 ms cho GCP trong snapshot của paper. Period cần được phân biệt với timer tick và đơn vị billing. Những khác biệt ở tầng scheduling giúp giải thích vì sao duration và cost behavior có thể khác nhau dù cùng một mức CPU allocation danh nghĩa.

### Điều khiển diagram và figure

Khi vào slide — Xác định Q, P và tỷ lệ Q/P. Đọc đoạn 1.

Bấm 1 — Theo phần quota 10 ms của ví dụ. Đọc đoạn 2.

Bấm 2 — Đặt throttling và accounting overrun đúng vị trí. Đọc đoạn 3.

Bấm 3 — Phân biệt scheduling period, timer tick và billing interval. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, khung quota và phần chờ được nhấn lần lượt để đọc một period lý tưởng. Tốc độ nhấn chỉ phục vụ giải thích; không phát lại 20 ms thực tế và không mô phỏng một trace đo.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4.2–4.3, Figure 11–12, Table 3, PDF tr. 10–13.

Period khác scheduler tick interval. Table 3 suy ra CONFIG_HZ: AWS/IBM 250 Hz, GCP 1.000 Hz. Không gọi period là latency của function hoặc billing granularity.
