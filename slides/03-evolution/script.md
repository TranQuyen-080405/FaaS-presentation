# Evolution of Cloud Computing

**Thời lượng:** 2:00 · 02:00–04:00.

**Thông điệp:** Các mô hình nâng mức trừu tượng bằng cách thay đổi đơn vị triển khai và trách nhiệm vận hành.

### Speaker Script

Với IaaS, người dùng thuê máy ảo thay vì tự vận hành máy chủ vật lý. EC2 mở beta năm 2006 là một ví dụ. Môi trường máy ảo giúp triển khai các ứng dụng sẵn có, nhưng người dùng vẫn phải chọn cấu hình, cài phần mềm và tổ chức mở rộng.

PaaS cung cấp sẵn môi trường triển khai ứng dụng. App Engine ra mắt bản preview năm 2008, chuyển thêm công việc quản lý hạ tầng sang nhà cung cấp.

Năm 2014, Kubernetes bắt đầu hỗ trợ điều phối container. Cùng năm, Lambda được giới thiệu dưới dạng preview và khả dụng chính thức năm 2015. Với FaaS, lập trình viên đăng ký hàm và sự kiện kích hoạt; hệ thống cấp phát môi trường khi cần thực thi.

Năm 2017, Fargate cho phép chạy container mà không phải tự quản lý cụm máy chủ bên dưới. Người dùng vẫn xác định CPU, bộ nhớ và cấu hình ứng dụng. Mô hình serverless vì vậy còn được áp dụng cho container, bên cạnh thực thi từng hàm.

Năm 2022, Lambda SnapStart được giới thiệu cho Java. Dịch vụ chụp lại môi trường đã khởi tạo và khôi phục bản chụp khi cần, nhằm giảm độ trễ khởi động. Đây là một ví dụ về cải thiện hiệu năng thực thi sau giai đoạn hình thành FaaS.

Mốc 2026 tổng hợp hai nghiên cứu dùng trong bài trình bày. Review của Kumari và cộng sự phân tích quản lý trạng thái và cấp phát tài nguyên. Nghiên cứu EuroSys của Lin và cộng sự xem xét chi phí qua cách tính phí, kiến trúc phục vụ yêu cầu và lập lịch hệ điều hành. Đây là mốc nghiên cứu, không phải ngày ra mắt một nền tảng mới.

Các mô hình này vẫn cùng tồn tại vì đáp ứng những nhu cầu khác nhau về kiểm soát và triển khai. Với FaaS, trạng thái, vòng đời thực thi và cách các hàm phối hợp tiếp tục ảnh hưởng đến hiệu năng và chi phí. Các phần tiếp theo sẽ phân tích những vấn đề đó.

### Điều khiển hình


Khi vào slide — Mở đầu với máy chủ vật lý và EC2 beta 2006. (đoạn 1).

Bấm 1 — Đến “PaaS cung cấp”: hiện App Engine preview 2008. (đoạn 2).

Bấm 2 — Đến “Năm 2014”: hiện hai nhánh Kubernetes và Lambda; GA 2015. (đoạn 3).

Bấm 3 — Đến “Năm 2017”: hiện Fargate và serverless containers. (đoạn 4).

Bấm 4 — Đến “Năm 2022”: hiện Lambda SnapStart cho Java. (đoạn 5).

Bấm 5 — Đến “Mốc 2026”: hiện tổng hợp nghiên cứu về state, cost và scheduling. (đoạn 6).

Bấm 6 — Đến “Các mô hình này vẫn cùng tồn tại”: hiện đơn vị triển khai và kết luận. (đoạn 7).

**Nguồn:** [R26], §2–3, §5; [B19], §2. Mốc lịch sử: [EC2](https://aws.amazon.com/about-aws/whats-new/2006/08/24/announcing-amazon-elastic-compute-cloud-amazon-ec2---beta/), [App Engine](https://developers.googleblog.com/en/google-app-engine-at-campfire-one/), [Kubernetes](https://kubernetes.io/blog/2024/06/06/10-years-of-kubernetes/), [Lambda preview](https://aws.amazon.com/about-aws/whats-new/2014/11/13/introducing-aws-lambda/), [Lambda GA](https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html).

Mốc bổ sung: [Fargate — 29/11/2017](https://aws.amazon.com/about-aws/whats-new/2017/11/introducing-aws-fargate-a-technology-to-run-containers-without-managing-infrastructure/), [Lambda SnapStart cho Java — 28/11/2022](https://aws.amazon.com/about-aws/whats-new/2022/11/aws-lambda-snapstart-java-functions/). Mốc nghiên cứu 2026: [R26], §9 về state/resource allocation; [C26], §2–4 về billing, architecture và OS scheduling. Đã đối chiếu nguồn ngày 30/11/2026.
