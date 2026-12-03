# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

Cột "File và sự kiện" được suy ra từ data dictionary, không phải từ log thật. Mọi file nối người học qua ma_hv.

| Bước đã làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Vào Lớp học AI | `02_app_sessions.csv`: `view_opened` | `su_kien`, `man_hinh` = `classroom` | Nói được: đã mở màn hình lớp học. Không nói được: có học hay không. Phiên này được khôi phục sẵn nên có thể không sinh `logged_in` mới. |
| Mở bài và bấm phát | `04_video_events.csv`: `video_opened` | `su_kien`, `mo_tu_giay`, mã video | Nói được: đã mở bài, bắt đầu từ giây nào. Không nói được: có xem tiếp không. |
| Xem khoảng 3 phút 40 giây (đến 3:50 / 6:10) | `04_video_events.csv`: `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi` (`pause`), `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` | Nói được: đoạn nào đã phát. Không nói được: có nhìn, nghe, hiểu không. |
| Trả lời câu hỏi bật giữa video (chọn A, đúng) | Không thấy file hay sự kiện nào ghi đáp án | Gần nhất chỉ có `tua_qua_cau_hoi` (khi tua qua câu hỏi) | Không biết được người học chọn gì, đúng hay sai. Đây là lỗ hổng trong bộ data được mô tả. |
| AI bạn học lên tiếng (Ducky, Naveen) | `06_ai_classmate_messages.csv`: mỗi lần hiện là một dòng | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Nói được: câu đã hiện ở giây nào. Không nói được: có đọc không. Xem lại sẽ tạo dòng lặp. |
| Trả lời Ducky | `05_tutor_chat.csv`: một tin nhắn, `kieu` = `reply` | `dang_tra_loi_loi_ai_ma` (nối file 06), `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `kenh` (có lẽ `video_discussion_reply`) | Nói được: có tương tác và viết gì. Không nói được: ai thực sự viết, hay người học có đồng ý với ý mình viết không. |
| Hỏi Snoop về temperature = 0 | `05_tutor_chat.csv`: một tin nhắn, `kieu` = `mention` | `agent_duoc_goi`, `agent_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | Nói được: hỏi gì, ở đâu, AI đáp gì, chậm bao lâu. Không nói được: câu trả lời đúng hay giúp hiểu không. |
| Bôi đen câu trên slide, bấm "Hỏi tutor", rồi không gửi | Không có dòng nào được mô tả cho thao tác chưa gửi | Nếu gửi: `05_tutor_chat.csv`, `cau_hoc_vien_viet` chứa câu tự điền | Câu tự điền: `@Snoop giải thích giúp mình đoạn này trong bài giảng: "Nam nhặt một hòn đá"`. Log không thấy ý định hỏi bị bỏ dở. Nếu gửi, khó coi đó là lời của người học. |
| Mở tab Sổ hiểu bài | `08_notebook_events.csv`: `so_hieu_bai_opened` | `module`, `so_y_cua_phan` (4), `so_y_da_viet` (0) | Nói được: đã mở sổ. Không nói được: có định viết không. |
| Viết ý "Temperature", nhờ Snoop nhận xét (kết quả "Hiểu tốt") | `07_notebook_entries.csv` và `08_notebook_events.csv`: `so_hieu_bai_reviewed` | `y_chinh`, `che_do` (`viet`), `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `lan_nho_nhan_xet` | Nói được: bản cuối và nhận xét. Không nói được: bản nháp, có chép lời giảng hay nhờ người khác viết không. |
| Quay lại tab Trao đổi | `08_notebook_events.csv`: `so_hieu_bai_closed` | `so_giay` | Nói được: tab sổ mở bao lâu. Không nói được: bao nhiêu thời gian trong đó là suy nghĩ. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:  Có một phần: Snoop nói rõ temperature = 0 chưa chắc cho kết quả y hệt vì hai token sát điểm có thể đổi ngôi, nhưng chưa giải thích vì sao điểm số lại xê dịch (ví dụ sai số tính toán phía máy chủ), và lời khuyên "dùng greedy" gây rối vì temperature = 0 thường chính là greedy.

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv`:**
