# Phạm vi cập nhật

Theo yêu cầu chuyển toàn bộ nội dung: 1 slide giới thiệu, 3 slide mở đầu part và 28 slide nội dung theo ba phần. Slide mở đầu part đặt tiêu đề bên trái và sơ đồ nhỏ bên phải, trên nền trắng. Thay giới hạn 9 slide/15 phút của bản cũ. Kế thừa theme, lề, canvas 1280 × 720, nguồn và controls. Lời nói đầy đủ ở script.md. Các số slide/thời lượng cũ trong hướng dẫn bên dưới được thay bằng phạm vi này.

# Yêu cầu thiết kế presentation Serverless Computing và FaaS

## 1. Mục tiêu và nguồn nội dung

Thiết kế presentation kỹ thuật cho người học khoa học máy tính: 1 slide giới thiệu nhóm, sau đó 9 slide nội dung trong 15 phút. Chủ đề: **Serverless Functions: From Concept to Reality**. Các số slide 01–09 trong tài liệu chỉ slide nội dung; trang hiển thị tăng thêm một sau slide mở đầu. Slide giải thích cơ chế bằng hình; người trình bày kể câu chuyện theo [script.md](script.md).

Nguồn sử dụng:

- `slides/<folder>/script.md`: lời nói và thông điệp của từng slide; nguồn ưu tiên cho narrative và speaker notes. `script.md` ở gốc là bản tổng hợp tự sinh.
- `storyboard.md`: ánh xạ từng slide sang hình, bố cục, reveal và nguồn; dùng bản đã đồng bộ với script.
- `design.md`: quy tắc thiết kế và hành vi trình chiếu.
- `../docs/`: kiểm chứng cơ chế, dữ liệu và điều kiện benchmark. Hai paper 2026 là nguồn chính; hai paper 2019 là nền tảng lịch sử.
- `../videos/`: chỉ tham khảo cách giải thích; không lấy số liệu chưa kiểm chứng hoặc nhúng video vào lịch trình chính.

Slide giới thiệu theo yêu cầu có tên môn Cloud Computing; Bùi Trần Quyền — 2353033, Hà Hoàng Ân — 2452106, Trịnh Nguyễn Phương Danh — 2452183. Không tự thêm chủ đề hoặc benchmark. Theo yêu cầu triển khai, sử dụng **Reveal.js** làm thư viện trình chiếu duy nhất, lưu toàn bộ dependency trong dự án để chạy offline. Các sơ đồ vẫn dùng HTML, CSS và inline SVG.

## 2. Khung hình và bố cục

- Tỷ lệ cố định **16:9**, canvas **1280 × 720**.
- Lề an toàn **64 px** trái/phải và **40 px** trên/dưới. Grid 12 cột, gutter 24 px; khoảng cách dùng bội số 8 px.
- Khung nội dung rộng 1152 px: header y = 40–136; hình y = 160–616; footer y = 640–680. Ba hàng cao 96 / 456 / 40 px, cách nhau 24 px.
- Slide mở đầu giữ lề và grid, dùng bốn hàng 64 / 320 / 120 / 64 px cho môn học, chủ đề, ba thành viên và footer. Tiêu đề 52 px / 64 px, hai dòng; không dùng ảnh trang trí.
- Vùng hình chiếm khoảng 70% chiều cao sử dụng. Các sơ đồ chính dùng `viewBox="0 0 1152 456"` và `preserveAspectRatio="xMidYMid meet"`.
- Scale toàn bộ slide theo viewport; không để chữ và nhãn tự đổi hàng làm hỏng quan hệ trong sơ đồ.
- Một slide có một ý trung tâm, một hình chính hoặc một so sánh phục vụ cùng kết luận.
- Dùng khoảng trắng để tách nhóm. Viền chỉ thể hiện component, boundary hoặc vùng dữ liệu; không bọc mọi ý vào card.
- Duy trì vị trí tiêu đề/footer và mức chữ nhất quán. Bố cục thân thay đổi theo nội dung: so sánh, flow, timeline, architecture hoặc chart.
- Nội dung chiếu vẫn nằm trong khung 16:9 khi mở Notes; panel là UI riêng bên cạnh hoặc phía dưới, không đè lên slide.

## 3. Màu sắc và typography

### Bảng màu có ý nghĩa

- Nền sáng: `#F7F9FC`; chữ chính: `#111827`.
- Chữ phụ: `#3E4C5F`; infrastructure: `#475569`; outline cấu trúc: `#64748B`; divider/grid: `#CBD5E1`.
- Compute: `#1D4ED8`, nền `#EEF3FF`, dùng cho function, runtime và worker.
- Storage: `#0F766E`, nền `#EDF6F3`, dùng cho object store, durable state và working state; phân biệt semantics bằng nhãn.
- Networking: `#6D28D9`, nền `#F3EFFB`, dùng cho event/message/data và thành phần giao tiếp.
- Infrastructure: nền `#EEF2F7`, dùng cho VM, host, base-cloud primitives và thành phần phụ.
- Bottleneck/overhead: `#92400E`, nền `#FFF4DF`, dùng cho thời gian chờ và caveat về chi phí.

Không dùng một màu mới cho từng provider. Trên chart giá, ba dịch vụ đều là compute; phân biệt bằng tên và nhãn trực tiếp. Mỗi màu giữ một vai trò xuyên suốt bài.

### Chữ

- Font sans-serif offline: Segoe UI, Arial, sans-serif; font code: Consolas, ui-monospace, monospace.
- Tiêu đề: 48 px / line-height 56 px, weight 600, một dòng.
- Thông điệp: 26 px / line-height 32 px; cách tiêu đề 8 px.
- Nhãn sơ đồ: 20–24 px; nhãn nhóm 24 px, weight 600.
- Nhãn phụ, code, điều kiện đo và caveat: 16–18 px. Code dùng monospace; không kéo giãn text.
- Citation: 13 px / line-height 15 px, tối đa hai dòng trong footer; controls dùng cỡ chữ UI riêng.
- Dùng sentence case, viết hoa đúng tên công nghệ và acronym. Không dùng all caps cho đoạn dài.
- Hướng tới tối đa **30 từ kể chuyện hiển thị mỗi slide**, không tính nhãn kỹ thuật và citation cần thiết. Ngoại lệ nhãn không được dùng để nhét speaker script vào hình.

Không gradient, ảnh stock, texture, bóng đổ, chữ phát sáng, emoji hoặc icon trang trí. Không tải font/CDN.

### Format ghi nguồn

Footer dùng **Source:** để dẫn nguồn và **Note:** để ghi phạm vi diễn giải. Dùng dấu chấm phẩy `;` giữa các ghi chú, không dùng dấu chấm giữa `·` trong phần reference. Giữ rõ tên tác giả, năm, Figure/section; từ `Adapted from`, `Synthesis` hoặc `Schematic` phải đúng với cách xây dựng hình.

Ví dụ slide 5:

> **Source:** Adapted from [Lin et al. (2026), Fig. 7](https://cirrus.ece.ubc.ca/papers/eurosys26_lin.pdf#page=7). **Note:** Dashed = sandbox; \*queue placement varies; study-era models.

Mọi liên kết trong footer trỏ tới bài báo trực tuyến hoặc bài viết/tài liệu chính thức tương ứng. Không dùng link `../docs/` hay `diagram-sources.md` làm đích của citation trên slide. `docs/` vẫn dùng để đối chiếu offline trong quá trình biên soạn; trình chiếu không tải nguồn qua mạng.

## 4. Quy tắc vẽ sơ đồ

- Dùng inline SVG, HTML và CSS; component có nhãn rõ. Ưu tiên hình trong `docs/`, ghi Figure và trang PDF. Hình không có trong paper tham khảo tài liệu chính thức trên mạng. Xem [diagram-sources.md](diagram-sources.md). Không thay sơ đồ bằng screenshot paper.
- Mũi tên kết thúc tại component hoặc port liên quan; nhãn đặt gần đường, tránh đè node/đường khác.
- Node có góc bo 8 px, outline 2 px; thành phần đang giải thích có outline 3 px. Arrow 2.5 px, đầu mũi tên thống nhất. Node cùng vai trò dùng kích thước thống nhất trong từng sơ đồ.
- Nét liền có mũi tên: luồng dữ liệu hoặc thao tác read/write. Nét đứt có mũi tên: event/notification. Boundary nét đứt trong serving architecture chỉ sandbox, theo Fig. 7; không có mũi tên. Tên luồng và chú giải làm rõ khác biệt.
- Boundary hạ tầng/quyền quản lý dùng nét trung tính và nhãn; không dùng màu làm tín hiệu duy nhất.
- Tách control/event flow khỏi data flow khi dễ hiểu nhầm. Với S3, notification mang metadata; handler đọc object qua luồng riêng.
- Read và write phải có hướng đúng. Nếu hai chiều đều cần thiết, dùng hai đường có nhãn hoặc biểu diễn request/response rõ ràng.
- Phân biệt function logic với execution instance, service endpoint với identity của agent, cache với durable storage.
- Stateless không được minh họa thành không có state hoặc luôn cold start. Reuse là khả năng tối ưu, không là bảo đảm durability.
- Tách logical architecture khỏi physical placement. Không ngụ ý tách compute/storage ở mức logic bắt buộc ở xa nhau vật lý.
- Sơ đồ khái niệm ghi “Schematic”; không dùng chiều rộng đường/hộp như metric nếu không có dữ liệu.

SVG có `title`/`desc` hoặc accessible name tương đương. Nội dung quan trọng phải đọc được không cần hover.

## 5. Hình chính của từng slide

1. **What Is Serverless Computing?** Vẽ lại [R26], Fig. 6: application gắn với host so với function được provider bố trí; FaaS + BaaS phía dưới.
2. **How FaaS Works.** Luồng S3/Lambda, Init/Reuse, data read/write và pseudocode bốn dòng cạnh handler.
3. **Evolution of Cloud Computing.** Timeline đến 2026, nhãn luân phiên trên/dưới: EC2 2006; App Engine 2008; Kubernetes/Lambda 2014; Fargate 2017; Lambda SnapStart cho Java 2022; research snapshot 2026 về state/cost/scheduling. Phân biệt rõ mốc nghiên cứu với ngày ra mắt sản phẩm. Dải đơn vị triển khai/trách nhiệm ở dưới; các mô hình vẫn cùng tồn tại.
4. **Stateless Compute, External State.** Process/local memory so với invocation A/B và external state; cache tùy chọn, durable store và managed state phân biệt rõ.
5. **What Happens Beyond the Handler?** Ba serving architectures theo [C26], Fig. 7 ở giữa. Billing/compute/wait phía trên và CPU quota phía dưới là schematic.
6. **Workload Fit Depends on the System.** So sánh task độc lập với broadcast/aggregation/shuffle theo [B19], Fig. 2(b). Shuffle dùng ma trận sender × receiver để giữ quan hệ all-to-all và tránh đường giao nhau; transport được lược bỏ. Dải Traffic / Utilization / Billing dùng chung.
7. **Read the Cost Metric First.** Data storytelling 8:4 cột, tương đương khoảng 65:35. Trái: giá trị §1 vẽ lại bằng bars. Phải: số 4.35× và CDF bộ nhớ từ hai đường vector gốc của [C26], Fig. 2; mean lấy riêng từ §2.3, có đầy đủ caveat.
8. **Design for State and Efficient Execution.** Application graph, runtime, working state/durable storage, logical identity và feedback telemetry/accounting.
9. **Towards General-Purpose Serverless.** Bốn lớp theo [B19], Fig. 1: Applications / Serverless / Base cloud platform / Hardware. Goals, scheduling và feedback là phần synthesis đánh dấu *; CPU/GPU/TPU là ví dụ hardware.

Slide 1/4/6 dùng comparison; slide 2/8 dùng hero diagram; slide 3 dùng timeline có nhánh; slide 5 dùng breakdown ba serving models; slide 7 dùng data storytelling; slide 9 dùng layered architecture. Header/footer thống nhất, bố cục hình thay đổi theo thông điệp.

## 6. Quy tắc riêng cho benchmark

### Hình A: đơn giá tài nguyên mỗi giây

- Vẽ horizontal bars với Lambda **100%**, Fargate **47.8%**, EC2 c6g.medium **41.1%** theo [C26], §1.
- Trục từ 0; metric ghi “Relative resource price per second (%; Lambda = 100)”. Hiện giá trị trực tiếp trên bar.
- Điều kiện phải đọc được: **ARM · us-east-2 · 1 vCPU**; Lambda **1,769 MB RAM / 512 MB ephemeral storage**; EC2/Fargate **2 GB RAM / 1 GB storage**.
- Hiện “Lambda invocation fee excluded” và “Paper pricing comparison”. Không gọi các cấu hình giống hệt mọi tài nguyên.
- Không đổi đơn giá thành chi phí hoàn thành request, speedup hoặc tổng hóa đơn ứng dụng.

### Hình B: CDF lượng memory-time bị tính phí

- Dùng đúng hai đường vector Actual Usage và GCP (Time Rnd) của [C26], Fig. 2, phần Billable Memory; giữ đủ 101 đỉnh mỗi đường. Chỉ thay kích thước, màu và typography.
- Giữ trục ngang logarithmic với tick 10⁻³, 10⁰, 10³ và đơn vị **GB-seconds**; trục dọc CDF tuyến tính. Các curve khác của hình gốc được lược bỏ, caption ghi rõ chỉ giữ hai đường.
- **4.35×** là mean inflation tác giả báo cáo riêng ở §2.3. Đặt lớn phía trên CDF, kèm nhãn “Reported mean inflation × actual usage”; không đọc nó như khoảng cách giữa hai đường hoặc tỷ lệ của từng request.
- Hiện “558.74M Huawei-trace requests” và “Not a measured invoice or total-bill ratio”. Không đổi mô hình billing áp lên trace thành hóa đơn GCP đo trực tiếp.
- Lưu hash PDF, các đỉnh gốc và mapping trong `slides/07-cost-metrics/data/cost-fig2-memory.json` để đối chiếu; không tải dữ liệu này ở runtime.

Hai hình dùng trục, đơn vị và baseline riêng. Không nhân hai kết quả hoặc dựng CDF từ số liệu tổng hợp. Không cắt trục để phóng đại khác biệt; không dùng 3D/pie hoặc animation thay đổi bar.

Ghi “Lin et al., EuroSys 2026, §1, §2.3” và study-era configurations. Publication year không được thay cho measurement date; các snapshot 15/05/2025 phải được giải thích trong notes/nguồn. Không trình bày giá paper như bảng giá hiện hành.

Nếu slide chật, chuyển số USD/s và chi tiết lọc trace sang notes; giữ metric, baseline, cấu hình thiết yếu và caveat trên slide. Không giảm caveat xuống cỡ chữ không đọc được.

## 7. Reveal và chuyển cảnh

- Reveal theo thứ tự giải thích trong script. Mỗi lần bấm thêm một quan hệ hoặc một lớp cần hiểu.
- Thông tin đang được nói tới có độ tương phản cao nhất; phần trước có thể giảm nhấn nhưng vẫn đọc được.
- Chuyển slide 400 ms, reveal 350 ms, vẽ luồng 450 ms; cấu hình tập trung bằng ba biến thời gian ở đầu `styles.css`. Thành phần được chỉ định rõ trong `animation.json` được nhấn bằng outline; các node khác giảm opacity còn 0.82 khi có nhóm focus. Bước chỉ hiện chữ không tự làm mờ cả sơ đồ. Không dịch vị trí node hoặc text.
- `animation.json` ánh xạ mỗi trạng thái sang câu dẫn và các đoạn của Speaker Script. Đọc đúng cụm mới bấm hiện nhóm liên quan; không chia tùy ý theo thứ tự phần tử SVG. Chín phần Speaker Script giữ nguyên văn.
- Chuyển động khi giữ slide: marker đi theo đường có hướng trên luồng đang giải thích, chu kỳ tối thiểu 5 giây; timeline nhấn mốc hiện tại 2,8 giây; billing/scheduling và ma trận shuffle hoạt động theo nhịp 4,8 giây. Chuyển động chỉ minh họa cơ chế; không biểu diễn thời gian hay throughput đo được. Không animate thay đổi giá trị benchmark hoặc đường CDF.
- Chỉ nhịp hiện tại có chuyển động; dừng và dọn marker khi đổi nhịp/slide, dừng khi tab ẩn, reduced motion hoặc PDF. Nhãn, component và layout giữ cố định.
- Không autoplay hoặc tự chuyển slide. Với `prefers-reduced-motion`, bỏ chuyển động, vẫn giữ thứ tự reveal.
- Right/Space/PageDown tiến một bước rồi sang slide; Left/PageUp lùi một bước; Home/End về đầu/cuối.
- Trạng thái cuối phải chứa đủ nội dung để tự đọc. Print phải xuất mọi reveal cần thiết, không chỉ trạng thái hiện tại.

## 8. Điều khiển trình chiếu và speaker notes

- UI tối giản: Previous, Next, Notes, Fullscreen, Print/PDF; số slide `n / 10`, progress mảnh và bước reveal nhỏ khi cần.
- Các nút có accessible name và trạng thái focus rõ. Không chỉ dùng hover để hiện thông tin cần thiết.
- Phím N bật/tắt Notes, F bật/tắt fullscreen; Esc thoát fullscreen theo browser. Không bắt phím khi nhập liệu, khi focus ở control dùng phím đó hoặc có modifier.
- Fullscreen dùng API trình duyệt, ẩn toolbar để canvas chiếm toàn viewport. Phím N/F và điều hướng vẫn hoạt động; F hoặc Esc để thoát. Nếu không khả dụng, giữ chế độ bình thường và báo ngắn.
- Notes được `build.py` tạo tự động từ **chỉ phần `Speaker Script`** trong `slides/<folder>/script.md`. Điều khiển hình và nguồn đặt riêng; không đưa metadata tài liệu vào lời nói. Không sửa notes trong HTML tổng hợp bằng tay.
- Notes cuộn được; mở/đóng không đổi slide, không reset reveal hoặc làm nội dung tràn khung.
- Notes có nhắc nhịp hiện tại và “Bấm tiếp khi”; đánh dấu các đoạn đang đọc. Đây là chỉ dẫn cho người nói tự điều khiển; không thay lời nói hoặc tự chuyển slide.
- Có thể lưu slide/bước trong URL hash để mở đúng vị trí offline.

## 9. Offline và PDF

- Mỗi slide có `slide.html`, `styles.css`, `script.md`, `animation.json` trong thư mục riêng; CSS riêng dùng ID của slide để tránh ảnh hưởng slide khác. `slides/manifest.json` xác định thứ tự. Khung trang và SVG defs ở `shared/`; theme và controls dùng chung ở `styles.css`, `presentation.js`.
- Chạy `python build.py` sau khi sửa HTML/kịch bản để tạo lại `index.html` và `script.md` tổng hợp; chỉ dùng Python standard library. Kiểm tra bằng `python build.py --check`.
- Khi trình chiếu, mở `index.html` cùng CSS chung, CSS trong các thư mục slide, `presentation.js` và Reveal.js tại `vendor/reveal/`. Không cần chạy build trên máy trình chiếu, backend, CDN hoặc framework khác.
- Mở `index.html` trực tiếp vẫn dùng được nội dung, notes và navigation. Không fetch Markdown/JSON bằng mạng hoặc file URL; nhúng dữ liệu trong HTML hoặc `presentation.js`. Dùng script thường với `defer`, tránh module/import cần HTTP server khi chạy qua `file://`.
- Print stylesheet xuất một slide mỗi trang, tỷ lệ ngang 16:9. Có thể dùng kích thước trang 320 × 180 mm; việc chọn paper size/scaling cần kiểm tra theo browser.
- Hiện đủ các bước reveal; slide 07 có cả hai chart và caveat. Ẩn controls, Notes, scrollbar và thành phần tương tác khỏi bản in.
- PDF giữ nền sáng và các màu phân loại bằng `print-color-adjust: exact`; bật background graphics trong hộp thoại in để giữ màu nền component. Dùng bản PDF xuất sẵn nếu trình duyệt thay đổi màu nền.
- README hướng dẫn điều khiển, mở offline, fullscreen và Save as PDF, gồm tắt header/footer của browser.

## 10. Tiêu chí nghiệm thu sau triển khai

- Đủ 1 slide giới thiệu và 9 slide nội dung theo script/storyboard, không có đoạn speaker script biến thành bullet trên màn hình.
- Chụp đủ 10 slide và mọi reveal tại 1280 × 720 và 1920 × 1080: kiểm tra tràn, cắt chữ, đè nhãn/citation, aspect ratio và vị trí giữa các bước animation. Kiểm tra thêm marker đang chạy, đồng bộ cue/đoạn, reduced motion và dọn chuyển động cũ. Lưu ảnh và kết quả ở `qa/`.
- Kiểm tra mọi reveal theo hai chiều, Home/End, hash, Notes và Fullscreen; Notes khớp nguyên văn script.
- Đối chiếu chart với PDF gốc: số, đơn vị, baseline, cấu hình và phương pháp đúng; không tái dùng benchmark 2019 dưới nhãn 2026.
- Văn bản thiết yếu có contrast tối thiểu 4.5:1; biểu diễn vẫn hiểu qua nhãn/hình dạng khi không phân biệt được màu.
- Tắt mạng và mở file trực tiếp: đủ nội dung, không request bên ngoài bắt buộc, console không lỗi.
- Xuất PDF: đúng 10 trang 16:9, đủ reveal/caveat, không Notes/toolbar/marker động, không bị cắt. Báo rõ hạng mục chưa kiểm tra nếu công cụ không hỗ trợ.
- Diễn tập các mốc 2:00, 4:00, 11:00, 15:00; sửa lời dẫn hoặc nhịp reveal khi cần.

Nguồn chi tiết và dữ liệu chuẩn: [storyboard.md, mục 5–6](storyboard.md#5-traceability-và-giới-hạn-diễn-giải). Các mục trên là yêu cầu triển khai, chưa phải kết quả kiểm thử HTML.

Part 3 hiện tại dùng chung nền trắng, khung, màu compute/state/provider và typography với Part 1–2. Thay toàn bộ Part 3 cũ bằng 16 slide được gom từ file nguồn; các trạng thái so sánh là animation trong cùng slide.
