# 05. Isolation & Autoscaling

## Ý nghĩa

Slide giải thích hai điều kiện hỗ trợ serverless vận hành trên hạ tầng dùng chung: isolation giữa các môi trường và khả năng điều chỉnh số lượng môi trường theo tải. Warm pool và reuse nối autoscaling với vấn đề startup overhead. Số sandbox trong hình chỉ minh họa cơ chế.

## Chữ trên slide

- Isolation enables shared hardware
- Scale out with demand; scale in when idle

## Nội dung nói



Provider có thể phục vụ nhiều function trên cùng hạ tầng vật lý. Để làm được điều đó, hệ thống cần isolation về bảo mật và hiệu năng giữa các môi trường thực thi. Mỗi sandbox trong hình là một đơn vị được tách biệt để platform có thể bố trí công việc trên tài nguyên dùng chung.

Bài Berkeley đề cập Firecracker, gVisor và browser sandboxing như những cách tiếp cận isolation tại thời điểm nghiên cứu. Các cách tiếp cận này có chi phí tạo và duy trì môi trường khác nhau. Vì vậy, chất lượng abstraction phía trên còn dựa vào việc provider quản lý những môi trường này hiệu quả đến đâu.

Khi nhu cầu tăng, autoscaling cấp phát thêm execution environment. Trong cùng một pool ở giữa, khung nở ra, C và D xuất hiện bên cạnh A và B, còn nhãn Tạo thêm xác định bước cấp phát. Số sandbox, kích thước khung và thời gian chuyển động chỉ minh họa cơ chế; phản ứng scaling thực tế phụ thuộc vào platform, workload và cấu hình.

Khi nhu cầu giảm, provider có thể thu hồi các môi trường không còn cần thiết. Khung thu gọn, nhãn đổi thành Thu hồi và C/D mờ đi nhưng vẫn giữ hình để người nghe theo dõi phần năng lực vừa được thu hồi. A/B tiếp tục được giữ. Provider cũng có thể giữ một phần môi trường trong warm pool để hỗ trợ reuse và giảm chi phí khởi tạo. Tiếp theo, ta sẽ xét số request cùng chia sẻ một sandbox.

## Nguồn và phạm vi

[Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §2.1, PDF tr. 9; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.3, PDF tr. 5.

Không suy ra isolation loại bỏ hoàn toàn performance interference. Không gắn tốc độ scaling định lượng nếu chưa có phép đo tương ứng.

## Hình và diagram gốc

- [05-isolation-autoscaling.svg](assets/05-isolation-autoscaling.svg)

## Diagram đang dùng

- [Một pool tự co giãn](assets/autoscaling-pool.html)
