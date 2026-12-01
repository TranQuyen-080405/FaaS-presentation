# 14. Unit Price Comparison

## Ý nghĩa

Slide cho thấy đơn giá tài nguyên serverless có thể cao hơn trong một cấu hình so sánh cụ thể, đồng thời tách đơn giá khỏi tổng chi phí ứng dụng. Các điều kiện ARM, vùng, RAM, storage và invocation fee phải đi cùng biểu đồ.

## Chữ trên slide

- ARM, us-east-2, 1 vCPU; RAM và storage có khác biệt
- Đơn giá chưa bao gồm Lambda invocation fee

## Nội dung nói

Bài chi phí bắt đầu bằng so sánh Lambda, EC2 và Fargate trên phần cứng ARM tại us-east-2. Các cấu hình đều có một vCPU. Tuy nhiên, Lambda có 1.769 MB RAM và 512 MB ephemeral storage, còn EC2 và Fargate trong phép so sánh có hai GB RAM và một GB storage.

Lấy đơn giá Lambda mỗi giây làm baseline 100%, EC2 c6g.medium có giá bằng 41,1% baseline. Con số này mô tả mức giá tài nguyên theo cấu hình và kỳ tính trong paper. Nó chưa cho biết ứng dụng sẽ sử dụng tài nguyên đó trong bao lâu hoặc hiệu quả đến mức nào.

Fargate trong cùng phép so sánh có đơn giá bằng 47,8% Lambda. Paper chưa cộng invocation fee của Lambda vào so sánh này. Vì vậy, khi đọc ba thanh, ta cần giữ đúng ý nghĩa là đơn giá của các cấu hình được chọn, với các khác biệt tài nguyên đã nêu.

Để đi từ đơn giá đến tổng bill, ta còn phải biết thời gian giữ tài nguyên, mức sử dụng, số invocation và các khoản liên quan. Chênh lệch trong hình đặt ra vấn đề cho phần tiếp theo: ngay cả khi đơn giá đã biết, billing model còn quyết định lượng tài nguyên nào được tính phí.

## Nguồn và phạm vi

[A] §1, PDF tr. 1.

Biểu đồ này được dựng từ văn bản §1, không phải Figure 1 của [A]. Không trình bày đây là bảng giá hôm nay hoặc tỷ lệ tổng hóa đơn ứng dụng.

## Hình và diagram gốc

- [14-unit-prices.svg](assets/14-unit-prices.svg)
