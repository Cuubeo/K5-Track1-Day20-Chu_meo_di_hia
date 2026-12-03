# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Quy ước chung: đã lọc tài khoản không phải người học. **Người hoạt động** = có ít nhất 1 dấu vết do chính họ tạo (02, 04, 05, 07, 08); không tính 06 vì đó là AI tự lên tiếng. **Xem hết** = hợp các đoạn trong `cac_doan_da_xem` ≥ 80% `do_dai_giay` (đoạn trùng tính một lần; bỏ video không có độ dài). **Tin tự viết** = tin ở 05 không phải câu do nút tự điền. Tuần tính từ thứ Hai.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | % người mới xem hết ≥ 1 video trong 7 ngày kể từ dấu vết đầu tiên | 02, 04, 05, 07, 08: `ma_hv`, thời điểm; 04 `cac_doan_da_xem`; 03 `do_dai_giay` | Outcome (hành vi) | Lần đầu đi trọn một đơn vị bài học |
| 2 | **North Star:** lượt "học có phản hồi" mỗi tuần | Số cặp người × ngày học, trong tuần, vừa xem hết ≥ 1 video, vừa có ≥ 1 tin tự viết hoặc 1 ý viết trong sổ cùng `ngay_hoc` | 04, 03, 05 `ngay_hoc`, 07 `ngay_hoc` | Outcome (proxy của hiểu bài) | Cần cả tiếp nhận lẫn tự diễn đạt; mở video hay nhắn AI đơn lẻ không đủ |
| 3 | Retention tuần 1 và tuần 2 | Xem 6 thành phần bên dưới | 04, 05, 07 | Outcome (hành vi) | Quay lại để học thật, không phải chỉ mở app |
| 4 | Engagement: độ sâu video | Trung vị số video xem hết trên mỗi người hoạt động mỗi tuần; kèm % cặp người × video đã mở đạt xem hết | 04, 03 | Outcome (hành vi) | Tính năng Video; đo phần bài đã đi qua, không đo phút phát |
| 5 | Dùng trợ giảng chủ động | % người hoạt động có ≥ 1 tin tự viết, từ 07/10 | 05 `cau_hoc_vien_viet`, `kieu` | Output | Tính năng Trợ giảng AI; bỏ tin bấm nút để không thổi phồng |
| 6 | Tỷ lệ đáp lời bạn học AI | Số cặp (người, `loi_ai_ma`) có tin trả lời / số cặp (người, `loi_ai_ma`) đã hiện, từ 07/10 | 05 `dang_tra_loi_loi_ai_ma`, 06 `loi_ai_ma` | Output | Bạn học AI chủ động nói; cần biết người học có đáp không |
| 7 | Viết trong Sổ hiểu bài | % người hoạt động từ 17/11 viết ≥ 1 ý | 07 `ma_hv`, `tao_luc_vn`; mẫu số từ 02, 04, 05, 08 từ 17/11 | Outcome (hành vi) | Tính năng Sổ; mở tab chưa phải dùng |
| 8 | **Canh chừng:** xem hết nhưng lướt qua câu hỏi | % cặp người × video đạt xem hết mà có ≥ 1 lần tua vượt câu hỏi bật lên | 04 `tua_qua_cau_hoi`, `cac_doan_da_xem` | Chỉ số canh chừng | Nếu đội đẩy "xem hết", người học có thể phát cho đủ và bỏ qua phần kiểm tra |

**Activation:** sự kiện bắt đầu = dấu vết đầu tiên do người học tạo · sự kiện activation = xem hết video đầu tiên · khung thời gian = 7 ngày. Chỉ tính người có dấu vết đầu tiên từ 06/10 (ngày 04 bắt đầu ghi) đến 23/11 (đủ 7 ngày quan sát). Không dùng `ngay_tao_tai_khoan` vì tài khoản được nhập hàng loạt.

**Retention (6 thành phần):**
1. Ai: người học đã activation, đã lọc tài khoản không phải người học.
2. Mốc bắt đầu: ngày activation (ngày 0).
3. Hành vi tính là quay lại: xem hết ≥ 1 video, hoặc gửi ≥ 1 tin tự viết, hoặc viết ≥ 1 ý trong sổ.
4. Nhịp: tuần (tạm, chờ kết luận nhịp ở Chặng 1).
5. Kỳ đo: tuần 1 = ngày 7–13; tuần 2 = ngày 14–20.
6. Mẫu số: người activation có đủ cả kỳ trong data (kỳ kết thúc ≤ 30/11).

**North Star:** metric 2 · **Chỉ báo sớm:** metric 1 · **Chỉ số canh chừng:** metric 8

**Giới hạn:** data không có điểm kiểm tra hay lịch buổi lớp, nên không metric nào đo trực tiếp "hiểu bài" hoặc "trước buổi lớp". Metric 2 chỉ là proxy.

## Ba giả thuyết
1. Người học đạt activation trong ngày đầu tiên thì retention tuần 1 cao hơn người activation muộn hơn, vì sớm thấy một bài đi được tới cuối.
2. Người có tin tự viết thì tỷ lệ cặp người × video xem hết cao hơn người chỉ bấm nút hoặc không nhắn, vì họ đang theo nội dung. (Chỉ là tương quan, không chứng minh AI gây ra.)
3. Phần lớn tin gửi AI nhằm hiểu khái niệm hơn là lấy đáp án bài tập (kiểm bằng nhãn B ở Chặng 3).

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
