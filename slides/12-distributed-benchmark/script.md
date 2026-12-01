# Distributed Computing Benchmark

**Mục nội dung:** 12. **Phần:** 2.

### Ý nghĩa và mạch lập luận


Năm thanh độ trễ đặt trên hai diagram dùng cùng thang tuyến tính từ 0 ms; thanh dài hơn thể hiện thời gian lâu hơn. Hai cặp số S3 và DynamoDB cho thấy: khi dùng cùng S3 hoặc cùng DynamoDB, Lambda và EC2 có latency gần bằng nhau. Hai ô bên dưới tiếp tục làm rõ sự khác nhau giữa giao tiếp qua storage trung gian và truyền trực tiếp bằng ZeroMQ trên EC2. Cách đọc đi từ ảnh hưởng của dịch vụ storage đến độ lớn overhead của đường giao tiếp.

### Nội dung trên slide



- Biểu đồ độ trễ truyền 1 KB, thang tuyến tính bắt đầu từ 0 ms; thanh dài hơn nghĩa là lâu hơn.
- Năm thanh: S3/Lambda 108 ms, S3/EC2 106 ms, DynamoDB/Lambda 11 ms, DynamoDB/EC2 11 ms, ZeroMQ/EC2 0.29 ms.
- Có storage: EC2 → Write → S3 → Read → EC2; 106 ms, write+read.
- Không qua storage: EC2 A ↔ EC2 B qua ZeroMQ; 0.29 ms, network round trip.
- Table 1: EC2 I/O qua S3 ~365× latency so với ZeroMQ.

### Speaker Script




Ta đọc biểu đồ thanh phía trên trước. Cả năm thanh dùng cùng một thang tuyến tính, bắt đầu từ 0 ms: thanh càng dài thì thời gian càng lâu. Hai thanh S3 gần bằng nhau, còn hai thanh DynamoDB ngắn hơn rõ rệt. Thanh ZeroMQ rất ngắn vì chỉ mất 0,29 ms; con số bên phải giúp đọc chính xác giá trị này. Với S3, Lambda thực hiện write rồi read một KB trong 108 ms, còn EC2 là 106 ms. Với DynamoDB, cả Lambda và EC2 đều là 11 ms. Như vậy, trong từng dịch vụ storage, kết quả của hai môi trường thực thi gần như bằng nhau. Chuyển từ Lambda sang EC2 mà vẫn giữ cùng đường I/O qua storage không làm độ trễ giảm đáng kể trong phép đo này. Đồng thời, DynamoDB nhanh hơn S3 trong benchmark, nên bản thân lựa chọn dịch vụ storage cũng ảnh hưởng đến latency. Đây là cơ sở để tác giả xét overhead của storage khi dùng nó làm môi trường giao tiếp.

Ô bên trái minh họa hai máy EC2 trao đổi dữ liệu qua S3: máy A ghi dữ liệu vào storage, máy B đọc dữ liệu ra. S3 nằm giữa đường giao tiếp, nên ứng dụng phải thực hiện những lượt I/O qua dịch vụ này. Con số 106 ms ở trên vẫn là latency của phép đo EC2 I/O write+read trong Table 1; sơ đồ hai máy diễn giải cách giao tiếp, không bổ sung một phép đo end-to-end mới.

Ở đường không qua storage, hai EC2 instance trao đổi trực tiếp qua mạng bằng ZeroMQ. Tác giả đo một network round trip của message một KB, với kết quả 290 microsecond, tương đương 0,29 ms. S3 không nằm trên đường này. Vì vậy, phép so sánh tập trung vào hai cách tổ chức communication trên EC2, thay vì chỉ đặt tên Lambda và EC2 cạnh nhau.

Table 1 báo latency của EC2 I/O qua S3 khoảng 365 lần mức ZeroMQ trực tiếp. Đây là chênh lệch giữa write+read qua storage và network round trip trong benchmark năm 2019; các phép đo dùng primitive khác nhau. Nó cho thấy lựa chọn communication medium có thể tạo overhead độ trễ rất lớn trong điều kiện nghiên cứu. Con số này không phải speedup chung của EC2 so với Lambda hoặc một tỷ lệ bảo đảm cho mọi workload.

### Điều khiển diagram và figure



Khi vào slide — Đọc năm thanh cùng thang ms: S3 108/106, DynamoDB 11/11, ZeroMQ 0,29. Đọc đoạn 1.

Bấm 1 — Ô trái minh họa hai máy ghi/đọc qua S3; 106 ms là phép đo EC2 I/O write+read. Đọc đoạn 2.

Bấm 2 — Không qua storage: hai EC2 trao đổi trực tiếp qua ZeroMQ, round trip 0,29 ms. Đọc đoạn 3.

Bấm 3 — So hai cách giao tiếp trên EC2; Table 1 báo khoảng 365 lần độ trễ. Đọc đoạn 4.

### Chuyển động khi giữ slide



Biểu đồ năm thanh ở phía trên và hai ô diagram cùng hiện ngay khi vào slide; các nhịp bấm thêm nhãn Write/Read, nhãn ZeroMQ và phần kết luận. Dấu chuyển động theo chiều Write/Read qua S3 hoặc hai chiều round trip trực tiếp. Con số, tỷ lệ và độ dài thanh giữ nguyên; tốc độ dấu chuyển động không biểu diễn latency thực đo.

### Nguồn và phạm vi


[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3.1, Table 1, PDF tr. 5.

Payload 1 KB, benchmark năm 2019. S3 và DynamoDB là write+read, trung bình 5.000 trials; ZeroMQ là network round trip giữa hai EC2 instance, trung bình 10.000 trials. ~365× là tỷ lệ được Table 1 báo cáo giữa hai cách giao tiếp, không phải speedup chung giữa hai nền tảng. Hai máy trong sơ đồ S3 minh họa vai trò ghi và đọc qua storage. 106 ms vẫn là phép đo EC2 I/O write+read của Table 1, không phải một phép đo end-to-end mới giữa hai máy.

