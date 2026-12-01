# Inflation of Billable Resources

**Mục nội dung:** 15. **Phần:** 2.

### Ý nghĩa và mạch lập luận


Slide so sánh mean billable resource-time với actual usage trên cùng trace Huawei. Hai nhóm thanh giữ cùng baseline actual usage bằng một để đọc riêng CPU-time và memory-time. Hai khung utilization giải thích vì sao allocation có thể vượt consumption. Các kết quả này mô tả lượng tài nguyên theo billing model; muốn suy ra tổng tiền còn phải kết hợp đơn giá và các khoản phí khác.

### Nội dung trên slide


- 558,74 triệu request hợp lệ từ Huawei trace; actual usage = 1,00×
- CPU-time: Cloudflare 1,01×; AWS Lambda 2,49×; GCP 3,63×
- Memory-time: Azure 1,57×; AWS Lambda 2,72×; GCP 4,35×
- Trên 65% request dùng < 50% CPU; khoảng 76% dùng < 50% memory được cấp
- Mean resource-time theo billing model; chưa phải tỷ lệ tổng hóa đơn USD

### Speaker Script


Để nhìn rõ khoảng cách giữa tài nguyên được dùng và tài nguyên được tính phí, tác giả áp các billing model lên 558,74 triệu request hợp lệ từ trace Huawei. Trong hai nhóm thanh, actual usage được chuẩn hóa bằng một. Thanh của từng model cho biết mean billable resource-time lớn gấp bao nhiêu lần lượng thực tế sử dụng trên cùng tập request.

Nhóm đầu tiên xét CPU-time. Mean billable CPU-time của Cloudflare bằng 1,01 lần actual usage, AWS Lambda bằng 2,49 lần và GCP bằng 3,63 lần. Cách đọc là so lượng CPU-time được model tính phí với lượng CPU thực sự tiêu thụ. Vì đầu vào là cùng một trace, phép so sánh này giúp tách ảnh hưởng của billing model khỏi khác biệt về đơn giá.

Nhóm tiếp theo xét memory-time. Các hệ số mean được báo cáo là 1,57 lần với Azure, 2,72 lần với AWS Lambda và 4,35 lần với GCP. Đây là lượng bộ nhớ gắn với thời gian sử dụng, không chỉ là dung lượng RAM tại một thời điểm. Dưới allocation-based wall-clock billing, function có thể giữ allocation trong lúc chờ remote API hoặc khi sử dụng ít tài nguyên hơn mức đã cấp.

Figure 3 giúp giải thích khoảng cách đó: hơn 65 phần trăm request dùng dưới một nửa CPU được cấp, và khoảng 76 phần trăm request dùng dưới một nửa memory được cấp. Các tỷ lệ này cho thấy allocation và consumption có thể khác nhau đáng kể. Tuy nhiên, đây là kết quả khi áp billing model lên trace Huawei, không phải hóa đơn thực đo trên từng provider. Muốn so tổng tiền, ta vẫn phải kết hợp resource-time với đơn giá và các khoản phí khác.

### Điều khiển diagram và figure


Khi vào slide — Đọc trace Huawei và baseline actual usage bằng 1. Đọc đoạn 1.

Bấm 1 — So sánh mean billable CPU-time với actual CPU-time. Đọc đoạn 2.

Bấm 2 — So sánh mean billable memory-time với actual memory-time. Đọc đoạn 3.

Bấm 3 — Đọc tỷ lệ request dùng dưới nửa allocation và giữ phạm vi resource-time. Đọc đoạn 4.

### Chuyển động khi giữ slide


Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ. Độ dài thanh, tỷ lệ và con số giữ nguyên; không đếm số hoặc thay đổi dữ liệu. Hai khung utilization hiện ở nhịp cuối.

### Nguồn và phạm vi


[A] §2.3, Figure 2–3, PDF tr. 4–5.

Các tỷ lệ là mean inflation khi áp billing model lên cùng trace Huawei. Không diễn giải thành tỷ lệ tổng hóa đơn USD hoặc thành kết quả giống nhau cho mọi request. Trace gốc có 947,97 triệu request; tác giả loại các bản ghi không hợp lệ theo §2.3.

