# 19. OS Scheduling & CPU Overallocation

## Ý nghĩa

Slide đưa ra quan sát thực nghiệm cần được giải thích ở tầng OS: duration không đi đúng đường reciprocal scaling và có quantization jumps. Hai panel gốc được giữ để phân biệt expected với empirical trên từng platform. Animation chỉ dẫn cách đọc, không tạo thêm sample hoặc thay đổi dữ liệu.

## Chữ trên slide

- PyAES: measured runtime can beat proportional vCPU scaling
- Quantization changes runtime in discrete steps

## Nội dung nói

Để đi xuống tầng OS, tác giả dùng một CPU-bound function PyAES và thay đổi fractional CPU allocation. Kỳ vọng đơn giản là duration tỷ lệ nghịch với allocation: nếu cấp một nửa vCPU, function sẽ mất khoảng gấp đôi thời gian. Các đường expected được xây dựng từ phép đo tại một vCPU rồi scale theo tỷ lệ đó.

Ở panel AWS, đường empirical average thường thấp hơn đường expected. Kết quả có nghĩa function có thể hoàn thành nhanh hơn dự đoán từ tỷ lệ CPU danh nghĩa. Paper gọi hiện tượng nhận nhiều CPU-time trong một khoảng thực thi ngắn hơn tỷ lệ danh nghĩa là overallocation.

Panel GCP cũng cho thấy kiểu lệch tương tự, với các ngoại lệ ở một số allocation nhỏ nhất. Ngoài khoảng cách expected và empirical, đường duration còn có những bước giảm đột ngột khi thay đổi allocation. Tác giả gọi đó là quantization jumps, thay vì một đường biến thiên trơn liên tục.

Như vậy, thay đổi một ít resource allocation có thể không tạo ra thay đổi duration tương ứng, rồi đến một ngưỡng lại tạo bước nhảy. Điều này ảnh hưởng đến lựa chọn cấu hình và performance predictability. Ta cần giải thích bằng cơ chế quota, period và runtime accounting, thay vì xem CPU danh nghĩa như một tỷ lệ cố định ở mọi thời điểm.

## Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4.1, Figure 10, PDF tr. 9–10.

Không thay đường measured bằng một đường minh họa rồi giữ nhãn benchmark. Không kết luận overallocation luôn làm tổng bill thấp hơn.

## Hình và diagram gốc

- [A-fig10-cpu-overallocation.png](assets/A-fig10-cpu-overallocation.png)
