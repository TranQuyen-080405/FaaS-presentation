# RTSFaaS: Affinity-aware Leasing

### Ý nghĩa và mạch lập luận

Giải thích vì sao cache gần worker cần đi cùng cơ chế điều phối quyền truy cập. RDMA giảm chi phí của đường dữ liệu, còn affinity-aware leasing kết hợp quan hệ function–data với quản lý truy cập đồng thời trong transactional stateful workflows.

### Nội dung trên slide

- RTSFaaS
- RDMA
- Affinity-aware leasing
- Higher throughput
- Towards stateful serverless

### Speaker Script

In 2025, a paper on RTSFaaS introduced a different approach.

The researchers take advantage of caches on workers using two mechanisms: RDMA and affinity-aware leasing.

First, RDMA, or Remote Direct Memory Access.

RDMA allows computer A to read from or write directly to the RAM of computer B over a network.

Its advantage is that the data transfer bypasses the remote CPU and operating system's normal data path, allowing direct access to the remote machine's memory.

The second mechanism is affinity-aware leasing.

This approach helps schedule requests on workers with the strongest data affinity. If we introduce a third worker, the mechanism helps determine which worker is the best choice.

The diagram illustrates how the worker that already holds data A is preferred.

To explain this in more detail, let me give a quick example.

[Draw workers 1, 2, and 3 on the board.]

Worker 1 holds cache A, which contains data that workers 2 and 3 need to execute their functions. RDMA is the hardware-supported mechanism that allows workers 2 and 3 to access worker 1's memory directly. Leasing, on the other hand, grants exclusive access rights, controls who can read or write the data, and helps coordinate scheduling and load balancing when multiple workers are involved.

With these mechanisms, the system achieves up to five times the throughput of Boki and twenty times that of Beldi in the reported experiments.

So, one direction for serverless is to support stateful applications more efficiently, rather than focusing only on stateless functions.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 12: RTSFaaS. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 13: RDMA. English Notes: đoạn 3, 4, 5.

Bấm 2 — trạng thái nguồn 14: Affinity-aware leasing. English Notes: đoạn 6, 7, 8, 9, 10, 11.

Bấm 3 — trạng thái nguồn 15: Higher throughput. English Notes: đoạn 12.

Bấm 4 — trạng thái nguồn 16: Towards stateful serverless. English Notes: đoạn 13.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[Towards High-Performance Transactional Stateful Serverless Workflows with Affinity-Aware Leasing](https://www.usenix.org/conference/atc25/presentation/zhao-jianjun)
