# Serverless Functions: From Concept to Reality

Bản offline Reveal.js gồm **1 slide giới thiệu nhóm + 1 roadmap + 3 slide mở đầu part + 28 slide nội dung + 1 slide Thank you for your listening** theo ba phần: 7 slide Understanding Serverless Computing, 6 slide Cost Analysis & Architectural Trade-offs, 15 slide Future Directions & Open Research Problems.

Mở [index.html](index.html) bằng Edge/Chrome. Right/Space/PageDown hiện ý tiếp theo, Left/PageUp lùi. N mở speaker notes, F bật fullscreen. Print / PDF mở bản in đủ 35 trang.

[slides/manifest.json](slides/manifest.json) xác định thứ tự. [slides/content-map.json](slides/content-map.json) ánh xạ slide đang dùng sang các mục nội dung gốc.

Mỗi thư mục mới có slide.html, script.md, content.md, animation.json, styles.css và assets/. Theme dùng [slides/content-theme.css](slides/content-theme.css), kế thừa nền sáng, canvas 1280 × 720 và controls của project. Hình gốc đầy đủ vẫn nằm trong assets.

Sau chỉnh sửa, chạy python build.py rồi python build.py --check. index.html và script.md ở gốc là bản tổng hợp tự sinh. Chỉnh file nguồn trong slides/.

Các duration là gợi ý diễn tập. Bản đầy đủ không mặc định bằng 15 phút. [Bản gộp 15 phút](../docs/presentation-content/BAN_GOP_15_PHUT.md).

Nguồn và phạm vi ở từng slide/notes. Benchmark 2019 là dữ liệu lịch sử. 4,35× đo modeled billable memory-time, không phải total invoice ratio. Kỹ thuật quan sát được phân biệt với đề xuất nghiên cứu.

Xem [storyboard.md](storyboard.md), [danh mục hình](slides/source-figure-catalog.md), [PDF đồng bộ](serverless-computing.pdf).

Các thư mục slide cũ vẫn được giữ, nhưng không thuộc manifest mới. [Bản sao trước khi chuyển nội dung](qa/backups/before-content-transfer.zip).

## Animation và kịch bản

[script.md](script.md) có ý nghĩa và nội dung nói của từng slide. Nguồn để chỉnh nằm ở slides/<folder>/script.md; chạy python build.py sau khi sửa để đồng bộ bản tổng hợp.

Hai slide mở đầu Part 1–2 ở trang 3 và 11 hiện trọn sơ đồ ngay khi vào. Trang 18 giữ slide mở đầu Part 3. Nội dung gốc bắt đầu ở trang 19 với hai trạng thái dẫn nhập của file nguồn. Diagram trong các slide nội dung hiện theo từng nhịp giải thích. Trang 8 dùng hai lần bấm: tạo thêm rồi thu hồi. Khi giữ slide, dấu chạy theo luồng hoặc viền nhấn tiếp tục hoạt động. Biểu đồ chỉ được dẫn đọc, không thay số liệu. Chuyển động dừng khi đổi nhịp/slide, ẩn tab, bật reduced motion hoặc in PDF. Các nhịp nằm trong animation.json; style bổ sung ở slides/motion.css.

Slide 15 gộp mô hình chi phí, đơn giá và billable resource-time. Bấm lần 1 hiện công thức lớn kèm chú thích; lần 2 thu nhỏ công thức và thêm đơn giá; lần 3 gom lại để thêm billable resource-time. Cả ba cùng nằm trên một slide; PDF giữ bố cục cuối.

Nguồn dưới slide ghi đầy đủ tên bài và năm, liên kết đến trang công bố trên web. Vị trí section/figure và phạm vi nghiên cứu nằm trong script; chân slide không còn mã A/B/C/D hay phần Note.

Toàn bộ chữ hiển thị trên slide dùng tiếng Anh. Part 1–2 giữ lời nói tiếng Việt; Part 3 giữ English Notes nguyên văn trong script.md và speaker notes. Tên thành viên giữ nguyên. Số thập phân trên slide dùng dấu chấm.

Slide 17 gộp fee/rounding và cold-start billing: hiện fee/rounding trước, bấm một lần thu nhỏ sang trái và thêm cold-start billing bên phải.

Part 3 được thay bằng nội dung của Serverless_Presentation_part3.html: 64 trạng thái được gom thành 16 slide (trang 19–34), gồm một trang mở đầu. Footer và thanh điều khiển đánh số theo slide; Step chỉ biểu diễn bước animation. Hình nguồn nằm trong assets/part3-papers, ánh xạ trạng thái trong slides/content-map.json.

Roadmap ở trang 2 tóm tắt ba phần, hiện đủ trong một khung hình. Trang 35 là Thank you for your listening. Số trang tiếp tục tính theo slide, không theo animation.

Part 3 hiện giữ đủ 64 trạng thái và English Notes nguyên văn từ Serverless_Presentation_part3.html. Keyed scenes được phát bằng part3-scenes.js trong template trắng hiện tại; dữ liệu từng trạng thái nằm ở assets/original-scenes.json của từng slide. C: đổi khung so sánh; R: phát lại; A: bật/tắt chuyển động. Part 1–2, roadmap và slide kết thúc giữ nguyên.

Khi mở Notes trong Part 3, panel hiện đúng English Note của trạng thái đang xem. Toàn bộ notes của 64 trạng thái vẫn được giữ trong script.md và HTML. Nhãn PART 6/7 trong bố cục nguồn được thay bằng nhãn PART 03 của bộ hiện tại.

Slide mở đầu Part 3 được khôi phục ở trang 18 với tiêu đề bên trái và diagram bên phải. 64 trạng thái nguồn cùng English Notes vẫn giữ đủ trong 16 slide tiếp theo, trang 19–34. Slide cảm ơn ở trang 35.

Part 3 dùng part3-scenes.js và English Notes của các trạng thái đang được giữ lại. Chỉnh sửa nội dung theo yêu cầu được ghi ở qa/part3-exact/editorial.json. C: so sánh; R: phát lại; A: bật/tắt chuyển động.
