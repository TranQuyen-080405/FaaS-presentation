# Serverless AI and Scale to Zero

### Ý nghĩa và mạch lập luận

Đặt lợi ích giải phóng GPU khi idle cạnh chi phí nạp lại trọng số cho request tiếp theo. Các trạng thái cùng một model và GPU làm rõ vì sao cold start của AI không chỉ là khởi tạo một runtime nhỏ.

### Nội dung trên slide

- Specialized hardware
- Load model weights
- Scale to zero
- Reload model weights

### Speaker Script

Another limitation identified in the two 2019 papers was support for specialized hardware resources.

Now, let's consider serverless in the context of an AI workload.

Suppose we want to deploy a large language model using a serverless approach.

Every time we start a new instance, we may need to load tens of gigabytes of model weights into GPU memory.

When there are no requests, the system can release the GPU to avoid paying for idle resources.

As a result, scale-to-zero may no longer be as effective: repeatedly releasing resources and reloading tens of gigabytes of model weights can lead to recurring cold starts.

### Điều khiển diagram và figure

Khi vào slide — trạng thái nguồn 23: Specialized hardware. English Notes: đoạn 1, 2.

Bấm 1 — trạng thái nguồn 24: Load model weights. English Notes: đoạn 3, 4.

Bấm 2 — trạng thái nguồn 25: Scale to zero. English Notes: đoạn 5.

Bấm 3 — trạng thái nguồn 26: Reload model weights. English Notes: đoạn 6.

### Nguồn và phạm vi

English Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.

[ServerlessLLM: Low-Latency Serverless Inference for Large Language Models](https://www.usenix.org/conference/osdi24/presentation/fu); [Torpor: GPU-Enabled Serverless Computing for Low-Latency, Resource-Efficient Inference](https://www.usenix.org/conference/atc25/presentation/yu)
