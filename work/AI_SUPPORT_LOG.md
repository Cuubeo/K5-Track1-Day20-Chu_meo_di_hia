# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| Chuẩn bị | Claude Code (Claude Sonnet 5.5): đọc và tóm tắt đề, gợi ý chia việc, điền bảng phân công, commit và push | Chưa ghi nhận lỗi | Tự điền họ tên và GitHub |
| 1 | Claude Code (Claude Sonnet 5.5): rà `1-product.md`, tính lại số từ file 02, 03, 04, sửa mục nhịp và Core Action Card | Khi sửa lần đầu, AI chỉ ghi "chưa biết xem trước hay trong buổi học", bỏ sót mốc 9h là giờ vào lớp | Nhóm bổ sung giả thiết 9h là giờ vào lớp nên nhiều người xem ngay tại buổi học; AI tính thêm số để kiểm. Nhóm viết sai ở bản nháp, rà lại thì phát hiện: giờ đông thứ hai ghi là 14h (đúng là 23h theo số sự kiện); số 54,4% (n = 1.593) không tái lập được, đổi thành 68,6% (n = 915) kèm luật tính |
| 2 · Bộ metric | Claude Code (Claude Sonnet 5.5) soạn nháp 8 metric, retention, 3 giả thuyết | Soạn giả thuyết 3 sau khi đã xem mẫu tin, nên không phải giả thuyết độc lập với data | (nhóm điền) |
| 3 · Bộ nhãn B, prompt, chạy model | Claude Code (Claude Sonnet 5.5): lọc tạm, lấy mẫu, đọc 50 tin để đề xuất bộ B, viết prompt v1, gắn 300 tin | Lượt đầu bỏ sót 1 tin trong 300 (T00298), phát hiện khi kiểm số lượng rồi bổ sung | (nhóm điền) |
| 2 · Tính số, dashboard | Claude Code (Claude Sonnet 5.5): viết `dashboard/build.py`, đề xuất luật lọc và 5 ngã rẽ, dựng dashboard, soạn nháp 3 insight; vẽ sơ đồ giao diện → dữ liệu ở `1-product.md` | Biểu đồ chấm bản đầu đặt trục tới 25 phút nên dữ liệu dồn về một góc, phải dựng lại | (nhóm điền) |
| 2 · Đối chiếu | Subagent Claude Code, chỉ được đưa data và hai câu hỏi | Gọi cả tin do nút điền là "chủ động gửi tin"; chọn ngưỡng 90% không nêu lý do | Giữ ngưỡng 80% và bỏ tin do nút điền. Kiểm tay 10 cặp: lần đầu đảo kết luận 2 cặp, kiểm lại khớp 10/10 |
