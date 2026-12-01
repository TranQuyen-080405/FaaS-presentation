# Kiểm tra thiết kế presentation

Kiểm tra bản cập nhật animation và slide giới thiệu nhóm ngày 30/11/2026. Giữ nền sáng, footer Source/Note và timeline tới 2026. Chromium 148 trên Windows, mở trực tiếp bằng `file://`, chặn toàn bộ request HTTP/HTTPS trong quá trình kiểm tra trình chiếu. Link paper giữ nguyên các nguồn đã đối chiếu.

## Ảnh đã kiểm tra

- [10 slide ở 1280 × 720](contact-1280x720.png).
- [10 slide ở 1920 × 1080](contact-1920x1080.png).
- [10 trang PDF](contact-pdf.png).
- [Mọi reveal — trang 1–3, 1280](reveals-1280x720-1.png), [trang 4–6](reveals-1280x720-2.png), [trang 7–9](reveals-1280x720-3.png), [trang 10](reveals-1280x720-4.png).
- [Mọi reveal — trang 1–3, 1920](reveals-1920x1080-1.png), [trang 4–6](reveals-1920x1080-2.png), [trang 7–9](reveals-1920x1080-3.png), [trang 10](reveals-1920x1080-4.png).

Ảnh nguyên kích thước nằm trong `screenshots/1280x720/` và `screenshots/1920x1080/`. Số trong tên ảnh là số trang sau khi thêm cover: `slide-01` là mở đầu; `slide-08` là phần chi phí (thư mục nguồn `07-cost-metrics`). `step-00` là trạng thái đầu; `step-01` là lần reveal đầu. Có **46 trạng thái mỗi độ phân giải, tổng cộng 92 ảnh**: 10 trạng thái đầu và 36 reveal. Chụp ở fullscreen để canvas dùng trọn viewport. Các file `pdf-slide-01.png` đến `pdf-slide-10.png` là raster của từng trang PDF mới để kiểm tra bản in.

## Kết quả

- Canvas 1280 × 720; safe area 64 px ngang, 40 px dọc; grid 12 cột. Hình chính dùng viewBox giữ nguyên aspect ratio.
- Không phát hiện overflow, clipping chữ, nhãn vượt node, text overlap hoặc connector đi qua nhãn trong các trạng thái đã kiểm tra.
- Đo vị trí giữa đầu/giữa/cuối reveal; các thành phần đã hiện giữ nguyên vị trí. Hình mới xuất hiện cũng giữ nguyên vị trí trong animation.
- Đã sửa lỗi Chromium giữ vị trí vẽ chữ SVG ở scale trước khi vào fullscreen. Kiểm tra thêm pixel chữ trong node sau đổi scale, bên cạnh phép đo DOM.
- Navigation tiến/lùi, Home/End, Notes, focus, Fullscreen, deep link và reduced motion hoạt động; không có lỗi JavaScript hay request Internet.
- Mỗi nhịp khớp cue và các đoạn tương ứng trong Speaker Script. Kiểm tra cả trạng thái không có fragment của slide mở đầu và các fragment lồng nhau ở phần CDF/mean.
- Kiểm tra lùi qua đủ 46 trạng thái: cue và đoạn được đánh dấu vẫn đúng; dải deployment unit ở timeline chỉ hiện ở nhịp kết luận. Panel Notes được chụp tại [notes-reading-cue.png](notes-reading-cue.png).
- Marker thực sự di chuyển dọc luồng đọc ảnh trong khi giữ nguyên slide; dọn marker khi đổi slide và khi bật reduced motion. Các đường được chọn để chạy đều đang hiện. Timeline có focus pulse; ma trận shuffle có hoạt động lần lượt theo hàng. Bar/CDF không thay đổi giá trị hoặc hình dạng.
- Mô phỏng sự kiện tab ẩn/hiện để kiểm tra dọn marker, tắt hiệu ứng CSS và khởi động lại đúng nhịp. Đây là kiểm tra sự kiện trong trình duyệt headless, chưa phải thao tác đổi tab trên máy trình chiếu.
- Nền sáng `#F7F9FC`, chữ chính `#111827`. Chữ chính 48 px, subtitle 26 px, nhãn sơ đồ 20–24 px, nhãn phụ 16–18 px, citation 13 px / 15 px. Chữ phụ trên các nền component có tương phản tối thiểu 4.84:1, kể cả khi opacity của node là 0.82.
- Chín phần Speaker Script giữ nguyên văn; chỉ sửa phần Điều khiển hình để khớp nhịp mới. Thêm script giới thiệu nhóm. Notes trong HTML khớp cả mười script nguồn. Timeline đến 2026 và các caveat nghiên cứu vẫn giữ nguyên.
- Cả 9 footer có nhãn **Source:** và **Note:**, dùng dấu `;` để phân tách ghi chú; không có dấu `·`. Mọi anchor trong footer trỏ tới HTTPS của bài báo hoặc tài liệu chính thức, không có đường dẫn file cục bộ. Slide 5 khớp mẫu người dùng cung cấp.
- Hai đường CDF giữ đủ 101 đỉnh gốc mỗi đường. Hash PDF nguồn đã đối chiếu; chỉ thay mapping tọa độ để bố trí lại chart. Các giá trị 100% / 47.8% / 41.1%, 4.35×, 558.74M và điều kiện đo giữ nguyên.
- PDF đủ 10 trang, mỗi trang 960 × 540 pt, đúng 16:9. Hiện đúng chủ đề và thông tin nhóm ở trang đầu, đủ fragment và caveat ở các trang nội dung, không có speaker notes, chỉ dẫn đọc, marker động hoặc toolbar.

Kết quả chi tiết và hash nội dung được lưu trong [checks.json](checks.json). Công cụ chụp/đo chạy ngoài thư mục runtime; deck không cần Playwright, Node.js hoặc dịch vụ ngoài để trình chiếu.

Độ đọc được đánh giá qua ảnh, kích thước chữ và tương phản. Chưa thử máy chiếu thực tế hoặc diễn tập để đo thời lượng nói.
