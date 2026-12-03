# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

Cột "File và sự kiện" được suy ra từ data dictionary, chưa đối chiếu được với log thật: bản xuất data (30/11) có trước lượt dùng thử này. Mọi file nối người học qua `ma_hv`.

### Toàn luồng, đối chiếu với dữ liệu trong `data/`

Số trong ngoặc là số dòng và số người trong bản xuất data (toàn bộ tài khoản, chưa lọc).

```mermaid
flowchart TD
    subgraph A["A · Vào app"]
        A1["logged_in 1.850 · session_started 1.939"] --> A2["view_opened 1.696<br/>trong đó classroom 484"]
    end
    subgraph V["B · Xem video (04: 594 người)"]
        V1["video_opened 10.082"] --> V2["video_segments_flushed 29.373"]
        V2 --> V3["video_seeked 5.954"]
        V3 --> V4["video_ended 2.264"]
    end
    subgraph AI["C · Trao đổi với AI"]
        C1["06: lời AI hiện ra<br/>16.577 dòng · 401 người"] --> C2["05 reply 223"]
        C3["05 question 1.902"]
        C4["05 mention 88"]
    end
    subgraph SO["D · Sổ hiểu bài (từ 17/11)"]
        S1["so_hieu_bai_opened 499"] --> S2["07: ý đã viết 104 · 28 người"]
        S2 --> S3["so_hieu_bai_reviewed 168"]
        S3 --> S4["nghe_lai 59 · on_tap_clicked 3 · closed 19"]
    end
    A --> V
    V --> AI
    AI --> SO
```

| Chặng | Trên giao diện | File · sự kiện | Cột có giá trị | Nối bằng |
|---|---|---|---|---|
| A | Đăng nhập, mở Lớp học AI | 02 · `logged_in`, `session_started`, `view_opened` | `thiet_bi`, `man_hinh` | `ma_hv` |
| B | Mở bài | 04 · `video_opened` | `video`, `ngay_hoc`, `mo_tu_giay` | `video` → 03 (khớp 100%) |
| B | Dừng, chuyển tab, rời trang, hết video | 04 · `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi` (`hidden` 18.197 · `pause` 8.296 · `ended` 2.264 · `unmount` 616), `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` | `video` → 03 |
| B | Tua | 04 · `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | `video` |
| B | Trả lời câu hỏi giữa video | Không có sự kiện | — | — |
| C | Lời AI tự hiện | 06 | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | `ma_hv`, `loi_ai_ma` |
| C | Hỏi, trả lời, gọi `@tên` | 05 · `kieu` = `question`, `reply`, `mention` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `kenh`, `agent_duoc_goi` | `dang_tra_loi_loi_ai_ma` → `loi_ai_ma` (161/161 tin có mã đều khớp) |
| D | Mở, đóng tab sổ | 08 · `so_hieu_bai_opened`, `…_closed` | `module`, `so_y_da_viet`, `so_giay` | `ma_hv`, `module` |
| D | Viết ý, nhờ nhận xét | 07 và 08 · `so_hieu_bai_reviewed` | `y_chinh`, `che_do`, `lan_nho_nhan_xet` | `ma_hv`, `y_chinh` |

**Một chuỗi thật** (một người học trong data, đủ 6 file hành vi trong cùng một ngày, 56 dòng):

| Giờ | Dòng ghi được | Đọc là |
|---|---|---|
| 18:17:33 | 02 `session_started` | Mở phiên |
| 18:17:34 | 04 `video_opened` | Mở bài |
| 18:17:35 | 02 `logged_in` | Dòng đăng nhập ghi **sau** dòng mở bài |
| 18:18:33 | 04 `video_segments_flushed` | Gửi đoạn đã phát |
| 18:19:49 | 06 lời AI hiện | AI lên tiếng |
| 18:19:50 – 18:20:24 | 04 `video_seeked`, `…_flushed` | Tua qua lại |
| 18:21:53 | 05 `question` | Hỏi AI |
| 18:30:42 | 04 `video_ended` | Tới giây cuối, trước đó có nhiều lần tua |
| 18:32:53 | 08 `so_hieu_bai_opened` | Mở sổ |
| 18:48:08 – 18:49:37 | 07 và 08 `…_reviewed` | Viết ý, được nhận xét |

**Chỗ data khác với dự đoán hoặc dễ đọc sai:**
- Thứ tự giờ không luôn là thứ tự thao tác (`logged_in` đứng sau `video_opened`).
- `video_ended` có thể xuất hiện sau nhiều lần tua, nên không đủ để nói là xem hết.
- File 06 có cả `Trợ giảng Snoop` (7.095 dòng), không chỉ bốn bạn học AI như mô tả file này.
- Cột `video` ở 05 không khớp mã video ở 03 (0%), phải nối theo `ngay_hoc`.

### Đối chiếu giao diện hiện tại với dữ liệu

Xem trực tiếp trên app ngày 03/12/2026, sau ngày xuất data (30/11). Chỉ mở và xem các màn, không gửi tin hay viết thêm.

| Thấy trên giao diện | Dữ liệu tương ứng trong `data/` |
|---|---|
| Menu: Trang chủ, Khóa học của tôi, Lớp học AI, Review track, Phản hồi | 02 `man_hinh`: `home`, `courses`, `classroom`, `review-track`, `feedback` |
| Trình phát: Phát, Đoạn trước/sau, tốc độ, CC, Toàn màn hình, Tắt tiếng | 04 có tốc độ (`toc_do_phat`) và tua; không thấy cột cho CC, toàn màn hình, tắt tiếng |
| Tab Trao đổi: ô hỏi, gõ `@`, Gửi | 05 |
| Nhập bằng giọng nói | Không thấy cột phân biệt tin nói hay tin gõ |
| Sổ hiểu bài, dạng Danh sách: các ý chính, "Giảng ở mm:ss" | 07, 08 |
| Dạng Bảng thẻ: Viết cách hiểu, Nghe lại | 08 `bang_the_opened`, `nghe_lai` |
| Thêm ghi chú, Thêm thẻ chữ, Ghi chú của Dino | Không thấy trong data |
| Mini lab, Ôn tập cuối ngày (trong mục lục) | Không thấy file riêng; 05 chỉ có `dang_lam_bai` |
| Chuỗi ngày học (biểu tượng lửa), Thông báo | Không thấy trong data |
| Bài học ghi "Bài giảng slide" có thuyết minh | 04 gọi chung là video |

![Màn Lớp học AI](./img/ui-1-lop-hoc.png)

![Sổ hiểu bài, dạng danh sách](./img/ui-2-so-hieu-bai.png)

![Sổ hiểu bài, dạng Bảng thẻ](./img/ui-3-bang-the.png)

![Menu và mục lục](./img/ui-4-menu.png)

### Chi tiết từng bước

| # | Bước đã làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|---|
| 1 | Vào Lớp học AI | `02_app_sessions.csv`: `view_opened` | `su_kien`, `man_hinh` = `classroom` | Nói được: đã mở màn hình lớp học. Không nói được: có học hay không. Phiên này được khôi phục sẵn nên có thể không sinh `logged_in` mới. |
| 2 | Mở bài và bấm phát | `04_video_events.csv`: `video_opened` | `su_kien`, `mo_tu_giay`, mã video | Nói được: đã mở bài, bắt đầu từ giây nào. Không nói được: có xem tiếp không. |
| 3 | Xem khoảng 3 phút 40 giây (đến 3:50 / 6:10) | `04_video_events.csv`: `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi` (`pause`), `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` | Nói được: đoạn nào đã phát. Không nói được: có nhìn, nghe, hiểu không. |
| 4 | Trả lời câu hỏi bật giữa video (chọn A, đúng) | Không thấy file hay sự kiện nào ghi đáp án | Gần nhất chỉ có `tua_qua_cau_hoi` (khi tua qua câu hỏi) | Không biết được người học chọn gì, đúng hay sai. Đây là lỗ hổng trong bộ data được mô tả. |
| 5 | AI bạn học lên tiếng (Ducky, Naveen) | `06_ai_classmate_messages.csv`: mỗi lần hiện là một dòng | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Nói được: câu đã hiện ở giây nào. Không nói được: có đọc không. Xem lại sẽ tạo dòng lặp. |
| 6 | Trả lời Ducky | `05_tutor_chat.csv`: một tin nhắn, `kieu` = `reply` | `dang_tra_loi_loi_ai_ma` (nối file 06), `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `kenh` (có lẽ `video_discussion_reply`) | Nói được: có tương tác và viết gì. Không nói được: ai thực sự viết, hay người học có đồng ý với ý mình viết không. |
| 7 | Hỏi Snoop về temperature = 0 | `05_tutor_chat.csv`: một tin nhắn, `kieu` = `mention` | `agent_duoc_goi`, `agent_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | Nói được: hỏi gì, ở đâu, AI đáp gì, chậm bao lâu. Không nói được: câu trả lời đúng hay giúp hiểu không. |
| 8 | Bôi đen câu trên slide, bấm "Hỏi tutor", rồi không gửi | Không có dòng nào được mô tả cho thao tác chưa gửi | Nếu gửi: `05_tutor_chat.csv`, `cau_hoc_vien_viet` chứa câu tự điền | Câu tự điền: `@Snoop giải thích giúp mình đoạn này trong bài giảng: "Nam nhặt một hòn đá"`. Log không thấy ý định hỏi bị bỏ dở. Nếu gửi, khó coi đó là lời của người học. |
| 9 | Mở tab Sổ hiểu bài | `08_notebook_events.csv`: `so_hieu_bai_opened` | `module`, `so_y_cua_phan` (4), `so_y_da_viet` (0) | Nói được: đã mở sổ. Không nói được: có định viết không. |
| 10 | Viết ý "Temperature", nhờ Snoop nhận xét (kết quả "Hiểu tốt") | `07_notebook_entries.csv` và `08_notebook_events.csv`: `so_hieu_bai_reviewed` | `y_chinh`, `che_do` (`viet`), `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `lan_nho_nhan_xet` | Nói được: bản cuối và nhận xét. Không nói được: bản nháp, có chép lời giảng hay nhờ người khác viết không. |
| 11 | Quay lại tab Trao đổi | `08_notebook_events.csv`: `so_hieu_bai_closed` | `so_giay` | Nói được: tab sổ mở bao lâu. Không nói được: bao nhiêu thời gian trong đó là suy nghĩ. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:  Có một phần: Snoop nói rõ temperature = 0 chưa chắc cho kết quả y hệt vì hai token sát điểm có thể đổi ngôi, nhưng chưa giải thích vì sao điểm số lại xê dịch (ví dụ sai số tính toán phía máy chủ), và lời khuyên "dùng greedy" gây rối vì temperature = 0 thường chính là greedy.

## Core Action Card (Bước 2)

**Core job của người học:** Hiểu được các ý chính của bài trước buổi lớp, để vào lớp theo kịp, hỏi được và làm được bài.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · học và tự diễn đạt · một bài của ngày học · xong khi đã xem ≥ 80% một video của bài và có ít nhất 1 lần dùng lời của mình có nội dung về bài (viết ý trong sổ, trả lời bạn học AI, hoặc tự gõ câu hỏi; "ok", "hi" không tính) | Một người học trong một `ngay_hoc` đạt cả hai điều kiện | Vào Lớp học AI hay mở video chưa cho thấy đã tiếp thu. Cần cả xem lẫn tự xử lý nội dung |
| Xem video | Người học · xem · một video bài giảng · xong khi các đoạn đã phát (gộp, không tính trùng) ≥ 80% độ dài | `cac_doan_da_xem` trong `video_segments_flushed`, gộp rồi chia `do_dai_giay`, đạt ≥ 80% | `video_opened` xảy ra cả khi mở rồi bỏ. Thử thực tế: xem đến 3:50 / 6:10 (khoảng 62% nếu không tua) vẫn chưa đạt |
| Trợ giảng AI | Người học · tự hỏi hoặc trả lời · về một chỗ trong bài · xong khi nhận câu trả lời rồi gửi tiếp một tin tự viết cho thấy đang xử lý nội dung (diễn đạt lại, áp dụng, hỏi sâu hơn) | `05_tutor_chat`: cùng `ma_hv`, cùng `ngay_hoc`, có tin tự viết tiếp theo trong 30 phút **và** tin đó được gắn nhãn `hoi_sau` hoặc `neu_y_rieng` (bộ nhãn A, Chặng 3) | "AI đã trả lời" chỉ là output. Thử thực tế: câu trả lời về temperature = 0 chỉ giúp một phần. Câu tự điền khi bôi đen slide chưa phải lời người học |
| Sổ hiểu bài | Người học · viết lại bằng lời mình · một ý chính · xong khi đã viết và nhận được nhận xét của Snoop | `so_hieu_bai_reviewed` (`che_do` = `viet`); mạnh hơn nếu sau đó sửa và nhờ nhận xét lại, hoặc ôn lại ý đó | `so_hieu_bai_opened` chỉ là mở tab (lúc mở, `so_y_da_viet` = 0). Được nhận xét chưa chắc là hiểu đúng, cần đọc `snoop_nhan_xet` |

**Lựa chọn và giới hạn:**
- Ngưỡng 80% và cửa sổ 30 phút do nhóm chọn. Chặng 2 so với ngưỡng 70%: 42,3% so với 43,3% cặp người × video đã mở.
- Câu do app tự điền không tính là tin tự viết.
- Data dictionary không mô tả sự kiện ghi đáp án câu hỏi giữa video, nên chưa dùng được làm bằng chứng hiểu bài.
- Sổ hiểu bài chỉ có từ 17/11, nên không bắt buộc trong core action của cả Preclass.
- Cột `video` ở file 05 khác mã video ở file 03/04, nên nối theo `ma_hv` + `ngay_hoc` (`ngay_hoc` của video lấy từ file 03).
- Các event trên chỉ là proxy, log không chứng minh được "đã hiểu".
- Người hiểu ngay từ câu trả lời đầu và không hỏi tiếp sẽ không được tính ở core action trợ giảng AI, nên số này có thể thấp hơn thực tế.
- Nội dung tin (có nghĩa hay "ok", nông hay sâu) không đọc được từ cột có sẵn; cần gắn nhãn ở Chặng 3, và mới chỉ gắn trên mẫu.

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (học một bài) thường xảy ra theo đợt của từng bài, và phần lớn có vẻ diễn ra từ giờ vào lớp trở đi hơn là trước đó, vì Preclass đi theo lịch bài của khoá. Vì vậy nhịp đo hợp là theo bài/buổi học (tỷ lệ người học xong bài `ngay_hoc` N trước và trong đợt của bài N, tách riêng hai phần), không phải DAU theo ngày lịch.

**Khớp với dự đoán không:** khớp một phần.
- Dự đoán ban đầu: người học xem ở nhà, từ tối hôm trước đến trước giờ học.
- Khớp: việc xem đi theo đợt của từng bài. Với bài ngày 5–15, 68,6% lượt người-bài mở lần đầu trong ±1 ngày quanh ngày đỉnh.
- Chưa khớp: giờ xem không dồn vào buổi tối. Khung 8–11h và 14–17h chiếm khoảng 53% sự kiện video, đỉnh là 9h; khung 18h–1h vẫn chiếm khoảng 36%, trong đó 23h đông thứ hai. Data không có lịch lớp hay địa điểm, nên không thấy trực tiếp được người học xem trong lớp hay ở nhà.
- Giả thiết của nhóm: 9h là giờ vào lớp buổi sáng (hiểu biết của nhóm về lịch học, data không có). Nếu đúng, nhiều người xem ngay tại buổi học chứ không xem trước: trong 915 lượt người-bài, chỉ khoảng 36% mở lần đầu trước 9h của ngày đỉnh (23% từ những ngày trước, phần còn lại sáng sớm cùng ngày); khoảng 64% mở từ 9h ngày đỉnh trở đi, gồm cả học bù. Riêng trong ngày đỉnh (n = 392), 24% mở đúng khung 9h.
- Điểm ngược lại: những người mở trước ngày đỉnh chủ yếu xem buổi tối (60,6% từ 18h, n = 208), đúng kiểu chuẩn bị ở nhà. Đây là nhóm thiểu số.
- Không phải thói quen hằng ngày: trong 15 ngày thứ Hai–Sáu (09/11–27/11), người có xem video chỉ hoạt động trung vị 2 ngày; 12/460 người (2,6%) xem từ 10 ngày trở lên.

**Cách xấp xỉ "trước buổi học":** data không có lịch lớp, nên tạm lấy ngày đỉnh của bài (ngày có nhiều người mở bài đó lần đầu nhất) làm mốc buổi học. Cách này có thể sai: nếu phần lớn người xem vào tối hôm trước thì ngày đỉnh là ngày trước buổi học.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`** (dữ liệu thô, chưa lọc tài khoản test/UAT):

| Quan sát | Số |
|---|---|
| Số ngày hoạt động trong một tuần có vào app (02, n = 1.149 người-tuần) | 1 ngày: 59,5%; tối đa 2 ngày: 81,9% |
| Người chỉ hoạt động đúng 1 ngày trong cả kỳ (02, n = 611) | 35,0%; trung vị 2 ngày |
| Người-ngày có sự kiện video rơi vào thứ Hai–Sáu (04, n = 2.020) | 82,2% (nếu rải đều là khoảng 71%) |
| Giờ có sự kiện video (04, mọi sự kiện) | đỉnh 9h (6.859), rồi 23h (3.576), 14h (3.245), 22h (2.881); 8–11h và 14–17h: khoảng 53%; 18h–1h: khoảng 36% |
| Lần đầu mở bài ngày 5–15 so với ngày đỉnh của bài (04, `video_opened` đầu tiên của mỗi người × `ngay_hoc`, n = 915) | trong ±1 ngày: 68,6%; sớm hơn: 7,3%; muộn 2–7 ngày: 15,2%; muộn hơn 7 ngày: 8,9% |
| Lần đầu xem đạt ≥ 80% một video, bài ngày 5–15 (n = 294) | trong ±1 ngày quanh đỉnh: 76,2%; muộn 2–7 ngày: 14,6% |
| Tuần có đạt ≥ 80% video (n = 314 người-tuần) | chỉ 1 ngày: 61,5%; tối đa 2 ngày: 85,4% |

Ngày đỉnh của bài 8 đến 11 lần lượt là 16, 17, 18, 19/11, tức nội dung được xem theo đợt nối tiếp nhau.

**Ý nghĩa cho cách đo:** vẫn có người học bù (khoảng 24% mở lần đầu muộn từ 2 ngày trở lên), nên cửa sổ đo cần dài hơn 1–2 ngày. Người chỉ vào 2 lần mỗi tuần, đúng đợt bài mới và học xong bài, vẫn là người dùng tốt.

**Giới hạn:**
- Data không có lịch lớp; "ngày đỉnh" (ngày nhiều người xem bài lần đầu nhất) chỉ là suy ra từ hành vi, chưa chứng minh được là xem trước buổi lớp.
- "Đạt ≥ 80% video" mới là phần xem của core action, chưa gồm điều kiện tự diễn đạt.
- Đợt người dùng lớn bắt đầu quanh 09/11; `04` chỉ ghi từ 06/10, nên các bài đầu bị lệch và không đưa vào số bài 5–15.
- Tuần đầu và tuần cuối có thể không trọn.
