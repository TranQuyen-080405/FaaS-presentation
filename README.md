# Serverless Functions: From Concept to Reality

Bản offline Reveal.js gồm **1 slide giới thiệu nhóm + 1 roadmap + 3 slide mở đầu part + 27 slide nội dung + 1 slide Thank you for your listening** theo ba phần: 7 slide Understanding Serverless Computing, 6 slide Cost Analysis & Architectural Trade-offs, 14 slide Future Directions & Open Research Problems.

Mở [index.html](index.html) bằng Edge/Chrome. Right/Space/PageDown hiện ý tiếp theo, Left/PageUp lùi. N mở speaker notes, F bật fullscreen. Print / PDF mở bản in đủ 33 trang.

[slides/manifest.json](slides/manifest.json) xác định thứ tự. [slides/content-map.json](slides/content-map.json) ánh xạ slide đang dùng sang các mục nội dung gốc.

Mỗi thư mục mới có slide.html, script.md, content.md, animation.json, styles.css và assets/. Theme dùng [slides/content-theme.css](slides/content-theme.css), kế thừa nền sáng, canvas 1280 × 720 và controls của project. Hình gốc đầy đủ vẫn nằm trong assets.

Sau chỉnh sửa, chạy python build.py rồi python build.py --check. index.html và script.md ở gốc là bản tổng hợp tự sinh. Chỉnh file nguồn trong slides/.

## Deploy HTML trực tiếp lên Render Static Site

Render phục vụ trực tiếp `index.html` và các tài nguyên trong repository. Trong màn hình tạo Static Site, nhập:

- **Name:** `faas-presentation` hoặc tên còn trống khác.
- **Project / Environment:** để trống.
- **Branch:** `main`.
- **Root Directory:** để trống vì `index.html` nằm ở gốc repository.
- **Build Command:** `echo "Static HTML ready"`.
- **Publish Directory:** `./`.
- **Environment Variables:** để trống.

Commit và push các file lên GitHub, sau đó bấm **Deploy Static Site**. Lệnh `echo` chỉ in thông báo; Render phục vụ HTML có sẵn, không cần chạy Python, Node.js hay server.

Khi chỉnh các file nguồn trong `slides/` hoặc `shared/`, chạy `python build.py` trên máy rồi commit và push `index.html`, `script.md` cùng các file nguồn đã sửa để cập nhật site.

Xem thử trên máy bằng cách mở `index.html`, hoặc chạy `python -m http.server 8000` tại thư mục gốc rồi mở `http://localhost:8000`.

Các duration là gợi ý diễn tập. Bản đầy đủ không mặc định bằng 15 phút. [Bản gộp 15 phút](../docs/presentation-content/BAN_GOP_15_PHUT.md).

Nguồn và phạm vi ở từng slide/notes. Benchmark 2019 là dữ liệu lịch sử. 4,35× đo modeled billable memory-time, không phải total invoice ratio. Kỹ thuật quan sát được phân biệt với đề xuất nghiên cứu.

Xem [storyboard.md](storyboard.md), [danh mục hình](slides/source-figure-catalog.md), [PDF đồng bộ](serverless-computing.pdf).

Các thư mục slide cũ vẫn được giữ, nhưng không thuộc manifest mới. [Bản sao trước khi chuyển nội dung](qa/backups/before-content-transfer.zip).

## Animation và kịch bản

[script.md](script.md) có ý nghĩa và nội dung nói của từng slide. Nguồn để chỉnh nằm ở slides/<folder>/script.md; chạy python build.py sau khi sửa để đồng bộ bản tổng hợp.

Hai slide mở đầu Part 1–2 ở trang 3 và 11 hiện trọn sơ đồ ngay khi vào. Trang 18 giữ slide mở đầu Part 3. Nội dung gốc bắt đầu ở trang 19 với hai trạng thái dẫn nhập của file nguồn. Diagram trong các slide nội dung hiện theo từng nhịp giải thích. Trang 8 dùng hai lần bấm: tạo thêm rồi thu hồi. Khi giữ slide, dấu chạy theo luồng hoặc viền nhấn tiếp tục hoạt động. Biểu đồ chỉ được dẫn đọc, không thay số liệu. Chuyển động dừng khi đổi nhịp/slide, ẩn tab, bật reduced motion hoặc in PDF. Các nhịp nằm trong animation.json; style bổ sung ở slides/motion.css.

Slide 15 gộp mô hình chi phí, đơn giá và billable resource-time. Bấm lần 1 hiện công thức lớn kèm chú thích; lần 2 thu nhỏ công thức và thêm đơn giá; lần 3 gom lại để thêm billable resource-time. Cả ba cùng nằm trên một slide; PDF giữ bố cục cuối.

Nguồn dưới slide ghi đầy đủ tên bài và năm, liên kết đến trang công bố trên web. Vị trí section/figure và phạm vi nghiên cứu nằm trong script; chân slide không còn mã A/B/C/D hay phần Note.

Toàn bộ chữ hiển thị trên slide dùng tiếng Anh. Part 1–2 giữ lời nói tiếng Việt; Part 3 giữ English Notes của các trạng thái còn lại; các đoạn giới thiệu bài báo được lược bỏ theo yêu cầu trong script.md và speaker notes. Tên thành viên giữ nguyên. Số thập phân trên slide dùng dấu chấm.

Slide 17 gộp fee/rounding và cold-start billing: hiện fee/rounding trước, bấm một lần thu nhỏ sang trái và thêm cold-start billing bên phải.


Roadmap ở trang 2 tóm tắt ba phần, hiện đủ trong một khung hình. Trang 33 là Thank you for your listening. Số trang tiếp tục tính theo slide, không theo animation.

Part 3 giữ trang mở đầu ở trang 18, sau đó là 14 slide nội dung từ trang 19–32 với 47 trạng thái animation. Trang 21 cũ (From Stateless Functions to Data Locality) được bỏ. Các trang 27, 28, 30, 31 chỉ giữ diagram và ý tưởng nghiên cứu; bỏ phần giới thiệu/kết quả của CIDRE, DataFlower, FUSIONIZE++ và AdaFuse. Nguồn tham khảo vẫn đặt ở chân slide.

Notes hiện theo đúng trạng thái đang xem. Hai đoạn dẫn nhắc bài báo đã được chỉnh trong tiếng Anh để khớp nội dung còn lại; các notes được giữ khác không đổi. Bấm N xem notes; C so sánh; R phát lại; A bật/tắt chuyển động. Quyết định biên tập nằm ở qa/part3-exact/editorial.json.

Đã bỏ toàn bộ trang Torpor (trang 25 trước chỉnh sửa), gồm các trạng thái và notes của trang đó.

## Presenter View: slide và notes ở hai cửa sổ

1. Mở index.html, bấm **Presenter View** hoặc phím **P**. Cửa sổ hiện tại giữ slide cùng notes; cửa sổ mới có tiêu đề **Audience** chỉ hiện slide.
2. Trong ứng dụng họp, chọn chia sẻ riêng cửa sổ **Audience**. Có thể đưa cửa sổ đó sang màn hình thứ hai; nhấn **F** trong Audience để toàn màn hình.
3. Điều khiển bằng Previous/Next, phím mũi tên hoặc Space ở Presenter. Slide và từng bước animation đồng bộ sang Audience. Notes tiếng Anh của Part 3 đi theo trạng thái hiện tại; Compare, Replay và bật/tắt chuyển động cũng đồng bộ.

Có thể dùng phím chuyển slide trong Audience; cửa sổ Presenter và notes sẽ cập nhật theo. Notes luôn được ẩn trong Audience. Nếu Audience bị đóng, bấm **Open audience** để mở lại đúng vị trí. **Exit Presenter** đóng Audience và trở về chế độ xem thường. Nếu trình duyệt chặn pop-up, cho phép mở cửa sổ rồi bấm **Open audience**.

Cơ chế chạy trực tiếp với file HTML offline và khi phục vụ trên web. Hai cửa sổ liên lạc qua postMessage với mã phiên riêng, không cần dịch vụ đồng bộ bên ngoài.

## Presenter View — hai cửa sổ đồng bộ

1. Mở index.html và bấm **Presenter View** hoặc phím **P**. Cửa sổ hiện tại giữ slide và notes; cửa sổ mới có tên **Audience** chỉ hiện slide.
2. Trong ứng dụng họp, chọn chia sẻ riêng cửa sổ **Audience**. Nhấn **F** trong cửa sổ Audience để toàn màn hình. Giữ cửa sổ này mở trong lúc thuyết trình.
3. Điều khiển từ cửa sổ Presenter bằng Previous/Next, phím mũi tên hoặc Space. Slide, bước animation, Compare, Replay và tùy chọn motion của Part 3 đồng bộ sang Audience. Notes luôn ở cửa sổ Presenter.

**Audience window** đưa cửa sổ trình chiếu ra phía trước; nếu đã đóng, bấm **Open audience** để mở lại ở đúng bước hiện tại. **Exit Presenter** kết thúc chế độ hai cửa sổ. Nếu trình duyệt chặn pop-up, cho phép pop-up rồi bấm Open audience. Cơ chế dùng postMessage giữa hai cửa sổ, chạy được trực tiếp bằng file:// và khi phục vụ qua HTTP/HTTPS.

QR mới nằm ở assets/presentation-qr.png, hiện trên trang đầu và trang cuối. Trang cuối có diagram Event → Function → Cloud và chuyển động dẫn luồng. Các dòng takeaway xám nhỏ ở dưới nội dung Part 3 được ẩn; giữ citations và notes.

## Presenter View: slide riêng cho người xem

1. Mở index.html rồi bấm **Presenter View** hoặc phím **P**. Cho phép pop-up nếu trình duyệt hỏi.
2. Cửa sổ hiện tại trở thành **Presenter**, có slide và notes. Cửa sổ mới tên **Audience** chỉ hiện slide.
3. Trong ứng dụng họp, chọn chia sẻ riêng cửa sổ **Audience**. Nhấn **F** trong cửa sổ đó để toàn màn hình; quay lại Presenter để điều khiển và đọc notes.

Chuyển trang, các bước animation, Compare, Replay và bật/tắt chuyển động của Part 3 được đồng bộ. Phím chuyển slide trong cửa sổ Audience cũng cập nhật Presenter. Nếu đóng cửa sổ Audience, bấm Open audience để mở lại đúng vị trí. Exit Presenter kết thúc chế độ hai cửa sổ. Cơ chế hoạt động khi mở file HTML trực tiếp và khi chạy trên web.

QR do người dùng cung cấp được sao chép nguyên trạng vào assets/presentation-qr.png, hiển thị ở trang đầu và trang cảm ơn. Trang cuối có diagram trang trí Event → Function → Cloud; mã QR không chuyển động.

Điều khiển bằng chuột trên vùng slide: chuột trái tiến một bước, chuột phải sang thẳng trang kế tiếp và bỏ qua các bước còn lại của trang hiện tại. Áp dụng cả Presenter và Audience, đồng bộ từng bước animation. Các nút, liên kết, vùng notes và thao tác chọn chữ vẫn giữ chức năng thông thường.
