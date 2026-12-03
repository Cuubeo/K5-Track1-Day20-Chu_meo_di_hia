# Data dictionary · dữ liệu, giao diện và cách đọc

Bổ sung cho `docs/data-dictionary.md`. Số dòng, tỷ lệ có giá trị và giá trị ví dụ tính từ `data/` (bản xuất 30/11, chưa lọc tài khoản). Cột nghĩa tóm từ tài liệu gốc. Không chép chữ của người học.

| File | Một dòng là | Trên giao diện | Số dòng |
|---|---|---|---|
| `01_learners.csv` | một tài khoản | Không có màn riêng (hồ sơ, danh sách lớp) | 2115 |
| `02_app_sessions.csv` | một lần đăng nhập, mở phiên hoặc mở màn | Đăng nhập, menu: Trang chủ, Khóa học của tôi, Lớp học AI, Review track, Phản hồi | 5560 |
| `03_videos.csv` | một video trong danh mục | Mục lục bài học | 130 |
| `04_video_events.csv` | một dấu vết của trình phát | Trình phát bài giảng | 47673 |
| `05_tutor_chat.csv` | một tin người học gửi, kèm câu AI trả lời | Tab Trao đổi | 2213 |
| `06_ai_classmate_messages.csv` | một lần lời AI hiện ra với một người | Tab Trao đổi | 16577 |
| `07_notebook_entries.csv` | một ý chính đã viết | Tab Sổ hiểu bài | 104 |
| `08_notebook_events.csv` | một thao tác trong sổ | Tab Sổ hiểu bài: Danh sách và Bảng thẻ | 764 |

## Khoá nối

| Từ | Sang | Ghi chú |
|---|---|---|
| mọi file `ma_hv` | 01 `ma_hv` | |
| 04 `video` | 03 `video` | Khớp 100% |
| 05 `ngay_hoc` | 03 `ngay_hoc` | Cột `video` của 05 khớp 0% với 03 |
| 05 `dang_tra_loi_loi_ai_ma` | 06 `loi_ai_ma` | Chỉ tin trả lời có mã |
| 07 `ma_hv`, `y_chinh` | 08 `ma_hv`, `y_chinh` | |

## 01_learners.csv

Một dòng là một tài khoản. Giao diện: Không có màn riêng (hồ sơ, danh sách lớp).

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 2115 | (không in) |
| `nhom_lop` | Nhóm lớp hoặc nhóm tài khoản | 100% | 9 | `AI20K Level 3-4` (721), `AI20K Level 2` (362), `3A` (329), `3B` (328), `2B` (148), `2A` (148), `(không ghi)` (53), `labcoach-k3` (21), `dev` (5) |
| `khoa` | Khoá | 46% | 2 | `K4` (662), `L2-L3` (317) |
| `ngay_tao_tai_khoan` | Ngày tạo tài khoản (nhiều tài khoản tạo hàng loạt) | 100% | 9 | `2026-11-05` (1083), `2026-09-10` (977), `2026-09-15` (47), `2026-09-14` (2), `2026-10-13` (2), `2026-09-12` (1), `2026-11-17` (1), `2026-11-26` (1), `2026-11-29` (1) |

## 02_app_sessions.csv

Một dòng là một lần đăng nhập, mở phiên hoặc mở màn. Giao diện: Đăng nhập, menu: Trang chủ, Khóa học của tôi, Lớp học AI, Review track, Phản hồi.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 611 | (không in) |
| `thoi_diem_vn` | Thời điểm ghi, giờ Việt Nam | 100% | 5042 | `2026-09-25 05:31:31` |
| `su_kien` | Loại sự kiện | 100% | 4 | `session_started` (1939), `logged_in` (1850), `view_opened` (1696), `logged_out` (75) |
| `thiet_bi` | Thiết bị khi mở phiên | 35% | 3 | `computer` (1743), `phone` (188), `tablet` (8) |
| `man_hinh` | Màn được mở | 31% | 8 | `classroom` (484), `courses` (430), `home` (358), `review-track` (180), `feedback` (120), `sandbox` (59), `assessment` (34), `progress` (31) |

Khoảng ghi: 2026-09-25 đến 2026-11-30.

## 03_videos.csv

Một dòng là một video trong danh mục. Giao diện: Mục lục bài học.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `video` | Mã video (ở file 05 là tên bản lời giảng, không trùng mã ở 03, 04) | 100% | 130 | `d01-r1-v01` |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 100% | 17 | `1` |
| `bai` | Bài học | 100% | 20 | `program-day01:ai-llm-foundation` |
| `do_dai_giay` | Độ dài video (giây) | 95% | 119 | `343.8` |

## 04_video_events.csv

Một dòng là một dấu vết của trình phát. Giao diện: Trình phát bài giảng.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 594 | (không in) |
| `thoi_diem_vn` | Thời điểm ghi, giờ Việt Nam | 100% | 42018 | `2026-10-06 02:06:13` |
| `su_kien` | Loại sự kiện | 100% | 4 | `video_segments_flushed` (29373), `video_opened` (10082), `video_seeked` (5954), `video_ended` (2264) |
| `video` | Mã video (ở file 05 là tên bản lời giảng, không trùng mã ở 03, 04) | 100% | 130 | `d04-v01-four-part-prompt` |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 100% | 17 | `4` |
| `mo_tu_giay` | Bắt đầu phát từ giây nào | 21% | 272 | `0.0` |
| `cac_doan_da_xem` | Các đoạn đã phát từ lần gửi trước, "bắt_đầu-kết_thúc;…" | 26% | 5468 | `0-13.7` |
| `ly_do_ghi` | Lý do trình phát gửi đoạn | 62% | 4 | `hidden` (18197), `pause` (8296), `ended` (2264), `unmount` (616) |
| `so_lan_dung` | Số lần dừng | 62% | 13 | `0.0` |
| `so_lan_chuyen_tab` | Số lần chuyển tab | 62% | 2 | `1.0` (18034), `0.0` (11339) |
| `toc_do_phat` | Tốc độ phát | 62% | 4 | `1.0` (29355), `1.5` (10), `2.0` (6), `1.75` (2) |
| `tua_tu_giay` | Tua từ giây | 12% | 1240 | `0.0` |
| `tua_den_giay` | Tua đến giây | 12% | 1259 | `169.3` |
| `tua_qua_cau_hoi` | 1 nếu tua vượt câu hỏi giữa video | 12% | 2 | `0.0` (5927), `1.0` (27) |

Khoảng ghi: 2026-10-06 đến 2026-11-30.

| Sự kiện | Số dòng | Cột có giá trị |
|---|---|---|
| `video_segments_flushed` | 29373 | `video`, `ngay_hoc`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` |
| `video_opened` | 10082 | `video`, `ngay_hoc`, `mo_tu_giay` |
| `video_seeked` | 5954 | `video`, `ngay_hoc`, `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` |
| `video_ended` | 2264 | `video`, `ngay_hoc` |

## 05_tutor_chat.csv

Một dòng là một tin người học gửi, kèm câu AI trả lời. Giao diện: Tab Trao đổi.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_tin` | Mã tin | 100% | 2213 | `T00001` |
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 299 | (không in) |
| `thoi_diem_vn` | Thời điểm ghi, giờ Việt Nam | 100% | 2176 | `2026-09-16 00:35:57` |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 100% | 17 | `4` |
| `video` | Mã video (ở file 05 là tên bản lời giảng, không trùng mã ở 03, 04) | 99% | 92 | `Day04/d04-r2-v01.txt` |
| `vi_tri_trong_video_giay` | Giây trong video lúc gửi hoặc lúc lời hiện | 63% | 361 | `149.191121` |
| `kenh` | Kênh gửi tin | 100% | 3 | `video_question` (1977), `video_discussion_reply` (223), `session_question` (13) |
| `kieu` | Hỏi, trả lời hay gọi @tên | 100% | 3 | `question` (1902), `reply` (223), `mention` (88) |
| `agent_duoc_goi` | Agent người học nhắn tới | 100% | 5 | `Trợ giảng Snoop` (1910), `Ducky Hay Hỏi` (145), `Naveen Thinking` (100), `Cụt Tinh Nghịch` (41), `Dino Thích Viết` (15) |
| `agent_tra_loi` | Agent trả lời | 100% | 5 | `Trợ giảng Snoop` (2009), `Ducky Hay Hỏi` (85), `Naveen Thinking` (69), `Cụt Tinh Nghịch` (37), `Dino Thích Viết` (13) |
| `dang_tra_loi_loi_ai_ma` | Mã lời AI đang được trả lời, nối loi_ai_ma ở 06 | 7% | 68 | `program-day10:data-pipeline-and-data-observability:module-1:chunk-10:director` |
| `loi_ai_dang_duoc_tra_loi` | Nguyên văn lời AI đó | 10% | 173 | (không in) |
| `cau_hoc_vien_viet` | Nguyên văn câu người học gửi | 100% | 1613 | (không in) |
| `cau_ai_tra_loi` | Nguyên văn câu AI trả lời | 100% | 2148 | (không in) |
| `dang_lam_bai` | Trạng thái bài đang làm lúc hỏi | 10% | 5 | `da_lam` (145), `chua_lam` (27), `danh_sach` (27), `lab_chua_nop` (18), `lab_tong_quan` (2) |
| `lan_hoi_thu_ve_cung_cau` | Lần hỏi thứ mấy về cùng câu | 10% | 5 | `0.0` (160), `1.0` (33), `2.0` (15), `3.0` (9), `4.0` (2) |
| `do_tre_ms` | Thời gian AI trả lời (mili giây) | 78% | 1333 | `1704.0` |

Khoảng ghi: 2026-09-16 đến 2026-11-30.

## 06_ai_classmate_messages.csv

Một dòng là một lần lời AI hiện ra với một người. Giao diện: Tab Trao đổi.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 401 | (không in) |
| `thoi_diem_vn` | Thời điểm ghi, giờ Việt Nam | 100% | 16327 | `2026-10-07 16:03:54` |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 100% | 17 | `10` |
| `agent` | Agent lên tiếng | 100% | 5 | `Trợ giảng Snoop` (7095), `Dino Thích Viết` (3157), `Naveen Thinking` (2959), `Ducky Hay Hỏi` (2871), `Cụt Tinh Nghịch` (495) |
| `loi_ai_ma` | Mã lời nói | 57% | 455 | `program-day10:data-pipeline-and-data-observability:module-1:chunk-10:director` |
| `vi_tri_trong_video_giay` | Giây trong video lúc gửi hoặc lúc lời hiện | 1% | 128 | `228.1` |

Khoảng ghi: 2026-10-07 đến 2026-11-30.

## 07_notebook_entries.csv

Một dòng là một ý chính đã viết. Giao diện: Tab Sổ hiểu bài.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 28 | (không in) |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 100% | 11 | `8` |
| `module` | Phần bài | 100% | 23 | `program-day08:from-workflows-to-agents:module-1` |
| `y_chinh` | Mã ý chính | 100% | 51 | `d08-p1-workflow-hay-agent` |
| `che_do` | viet: viết lại; on_tap: trả lời câu ôn | 96% | 2 | `viet` (93), `on_tap` (7) |
| `hoc_vien_viet` | Nguyên văn bản người học viết (bản cuối) | 99% | 103 | (không in) |
| `snoop_nhan_xet` | Nhận xét của Snoop | 96% | 100 | (không in) |
| `so_lan_nho_nhan_xet` | Số lần bấm nhờ nhận xét | 100% | 8 | `1` (62), `2` (27), `3` (7), `0` (4), `5` (1), `4` (1), `20` (1), `9` (1) |
| `tra_loi_khi_on_tap` | Câu trả lời khi ôn | 8% | 8 | (không in) |
| `snoop_nhan_xet_on_tap` | Nhận xét khi ôn | 8% | 8 | (không in) |
| `tao_luc_vn` | Tạo lúc | 100% | 104 | `2026-11-17 08:28:18` |
| `cap_nhat_luc_vn` | Cập nhật lúc | 100% | 104 | `2026-11-17 08:28:18` |

## 08_notebook_events.csv

Một dòng là một thao tác trong sổ. Giao diện: Tab Sổ hiểu bài: Danh sách và Bảng thẻ.

| Cột | Nghĩa | Có giá trị | Số giá trị khác nhau | Ví dụ |
|---|---|---|---|---|
| `ma_hv` | Mã giả của người học, nối mọi file | 100% | 116 | (không in) |
| `thoi_diem_vn` | Thời điểm ghi, giờ Việt Nam | 100% | 748 | `2026-11-17 11:35:42` |
| `su_kien` | Loại sự kiện | 100% | 8 | `so_hieu_bai_opened` (499), `so_hieu_bai_reviewed` (168), `so_hieu_bai_nghe_lai` (59), `so_hieu_bai_closed` (19), `so_hieu_bai_on_tap_shown` (10), `so_hieu_bai_on_tap_clicked` (3), `so_hieu_bai_bang_the_opened` (3), `so_hieu_bai_bang_the_closed` (3) |
| `ngay_hoc` | Ngày học thứ mấy của khoá | 91% | 15 | `1.0` |
| `module` | Phần bài | 68% | 64 | `program-day01:ai-llm-foundation:module-2` |
| `y_chinh` | Mã ý chính | 30% | 52 | `d08-p4-giao-viec-mo-ho` |
| `so_y_cua_phan` | Số ý của phần | 65% | 3 | `3.0` (317), `4.0` (126), `2.0` (56) |
| `so_y_da_viet` | Số ý đã viết | 65% | 5 | `0.0` (426), `1.0` (46), `2.0` (17), `3.0` (6), `4.0` (4) |
| `che_do` | viet: viết lại; on_tap: trả lời câu ôn | 22% | 2 | `viet` (160), `on_tap` (8) |
| `lan_nho_nhan_xet` | Lần nhờ nhận xét thứ mấy | 22% | 20 | `1.0` |
| `so_giay` | Số giây (nghe lại, hoặc thời gian mở) | 11% | 44 | `20.0` |
| `so_the` | Số thẻ trên Bảng thẻ | 0% | 1 | `16.0` (3) |

Khoảng ghi: 2026-11-17 đến 2026-11-30.

| Sự kiện | Số dòng | Cột có giá trị |
|---|---|---|
| `so_hieu_bai_opened` | 499 | `ngay_hoc`, `module`, `so_y_cua_phan`, `so_y_da_viet` |
| `so_hieu_bai_reviewed` | 168 | `ngay_hoc`, `y_chinh`, `che_do`, `lan_nho_nhan_xet` |
| `so_hieu_bai_nghe_lai` | 59 | `y_chinh`, `so_giay` |
| `so_hieu_bai_closed` | 19 | `ngay_hoc`, `module`, `so_giay` |
| `so_hieu_bai_on_tap_shown` | 10 | — |
| `so_hieu_bai_bang_the_closed` | 3 | `ngay_hoc`, `so_giay` |
| `so_hieu_bai_bang_the_opened` | 3 | `ngay_hoc`, `so_the` |
| `so_hieu_bai_on_tap_clicked` | 3 | `ngay_hoc`, `y_chinh` |

## Có trên giao diện, không thấy trong data

Quan sát trên app ngày 03/12/2026.

- Đáp án câu hỏi bật giữa video.
- Nhập bằng giọng nói (không có cột phân biệt).
- Ghi chú tự do, thẻ chữ, ghi chú của Dino.
- Chuỗi ngày học, thông báo.
- Bật phụ đề (CC), toàn màn hình, tắt tiếng.

## Dễ đọc sai

- `video_ended` chỉ nói trình phát tới giây cuối, không nói đã xem hết.
- Thứ tự thời gian giữa các file không luôn là thứ tự thao tác.
- File 06 có cả `Trợ giảng Snoop`, không chỉ bốn bạn học AI.
- Mỗi file bắt đầu ghi một ngày khác nhau; tử số và mẫu số phải cùng khoảng.
