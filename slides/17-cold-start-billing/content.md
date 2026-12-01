# 17. Cold Start & Turnaround Billing

## Ý nghĩa

Slide giải thích phạm vi thời gian được đưa vào billing khi có cold start. Kết quả 42,1% hỗ trợ lập luận về chi phí khởi tạo ở phía provider, chứ không đo mức tăng bill của user. Keep-alive được đặt ngoài hai khoảng execution và turnaround để tránh lẫn khái niệm.

## Chữ trên slide

- Analysis of 388,955 cold starts in the Huawei trace
- 42.1%: initialization resource-time ≥ all later requests combined in the same sandbox

## Nội dung nói

Khi cần một execution environment mới, platform phải thực hiện initialization trước khi user function xử lý request. Khoảng chuẩn bị này làm tăng thời gian chờ. Do đó, một request có cold start có đường đi dài hơn phần execution mà developer thường tập trung tối ưu trong code.

Paper phân biệt execution-time billing với turnaround-time billing. Execution time chỉ phần xử lý request; turnaround time gồm cả initialization và execution. Keep-alive xuất hiện sau đó và là một khái niệm khác. Những dải trên hình cho biết phạm vi thời gian được xét, không biểu diễn một trace có thời lượng đo được.

Tác giả phân tích 388.955 cold start truy vết được trong trace Huawei. Ở 42,1% trường hợp, lượng tài nguyên cấp phát theo thời gian cho initialization lớn hơn hoặc bằng tổng billable resources của những request tiếp theo trong cùng sandbox. Kết quả này cho thấy initialization có thể là phần đáng kể khi nhìn trên cả vòng đời environment.

Từ góc nhìn đó, tác giả giải thích vì sao provider có động cơ đưa initialization vào billing. Paper cũng ghi nhận thay đổi của AWS từ tháng 8/2025, như một thông tin lịch sử của nghiên cứu. Tỷ lệ 42,1% không phải xác suất cold start của toàn bộ invocation và cũng không phải mức tăng hóa đơn; nó mô tả mối quan hệ resource-time trong tập cold-start cases được phân tích.

## Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, Figure 4, PDF tr. 5; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9.3, PDF tr. 17.

42,1% là tỷ lệ cold-start cases trong tập phân tích, không phải tỷ lệ toàn bộ invocation, không phải mức tăng hóa đơn 42,1%. Provider cost ở đây được xem qua resource allocation, không phải chi phí nội bộ USD đã kiểm toán.

## Hình và diagram gốc

- [A-fig04-cold-start-resources.png](assets/A-fig04-cold-start-resources.png)
- [17-turnaround-billing.svg](assets/17-turnaround-billing.svg)
