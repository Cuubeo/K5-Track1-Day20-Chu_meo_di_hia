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
Mọi số dưới đây tính bằng `dashboard/build.py` (chạy: `python work/dashboard/build.py`).

**Loại 26 tài khoản** theo cột `nhom_lop`:
- `dev` (5 tài khoản, 3 người có dấu vết): đội làm sản phẩm. Họ chiếm 134 / 2.213 tin chat (6,1%) và 1.278 dòng sự kiện video; hai tài khoản trong nhóm này nằm trong 5 người nhắn nhiều nhất.
- `labcoach-k3` (21 tài khoản, 0 dấu vết): người hỗ trợ.

**Giữ** nhóm `(không ghi)` (53 tài khoản, 30 tin): không đủ căn cứ để coi là tài khoản test. **Giữ** các lớp gần như không hoạt động (2A, 2B, AI20K Level 2): là lớp thật chưa dùng, không phải tài khoản thử.

**Giới hạn:** mới lọc theo tên nhóm và số lượng hoạt động, chưa đọc nội dung chat để tìm tài khoản thử nằm lẫn trong lớp học.

| Số chính | Có lọc | Không lọc |
|---|---|---|
| Tài khoản · người có dấu vết | 2.089 · 683 | 2.115 · 686 |
| Activation 7 ngày | 32,4% (166/512) | 32,4% (166/513) |
| Retention tuần 1 | 27,3% (47/172) | 27,6% (48/174) |
| Cặp người × video xem hết | 42,3% (2.096/4.951) | 41,8% (2.105/5.030) |
| Dùng trợ giảng (tự viết) | 29,9% (178/595) | 30,1% (180/598) |
| Tỷ lệ tin do nút điền | 25,3% (526/2.079) | 24,4% (539/2.213) |

Số theo người gần như không đổi; số đếm theo tin thì đổi rõ hơn vì nhóm `dev` nhắn nhiều.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3` | 683 người có dấu vết; 2.079 tin | Không lọc | 686 người; 2.213 tin | Đội sản phẩm không phải người học |
| N2 | Ai là người hoạt động, khoảng nào | Có dấu vết tự tạo ở 02, 04, 05, 07 hoặc 08, toàn kỳ. Riêng tỷ lệ nối nhiều file dùng khoảng từ 07/10 | 683 (toàn kỳ); 595 (từ 07/10) | Chỉ tính người có phiên ở 02 | 608 | 75 người có tin chat mà không có dòng nào ở 02, bỏ họ là sót người dùng thật |
| N3 | Xem hết; một lượt xem là gì | Cặp người × video; đoạn đã phát, gộp trùng, ≥ 80% | 42,3% (2.096/4.951) | (a) có `video_ended`; (b) mẫu số là mỗi lần mở; (c) cộng đoạn không gộp; (d) ngưỡng 70% | (a) 40,0%; (b) 21,7% (2.096/9.679); (c) 43,2%; (d) 43,3% | `video_ended` vẫn có thể xảy ra khi tua tới cuối: 90/1.981 cặp có `ended` (4,5%) phát chưa tới 80%. Không gộp thì 949 cặp vượt 100% |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Viết ≥ 1 ý; chia cho người hoạt động từ 17/11 | 8,5% (27/317) | Chỉ mở tab; chia cho mọi người hoạt động hoặc mọi tài khoản | Mở tab: 36,3% (115/317). Viết: 4,0% (27/683); 1,3% (27/2.089) | Mở tab chưa phải dùng; người nghỉ trước 17/11 chưa từng thấy sổ |
| N5 | Thế nào là quay lại | Đếm số ngày có hoạt động (≥ 2 ngày) | 61,2% (418/683) | Đếm số phiên `session_started` (≥ 2 phiên) | 48,5% (331/683) | Để tab cả tuần chỉ sinh một phiên; 02 cũng thiếu người chỉ có dấu vết ở file khác |

**Retention tuần 1 theo hai cách:** hành vi học (xem hết, tự nhắn, viết sổ) 27,3% (47/172); chỉ mở phiên 36,6% (63/172).

**Ngưỡng xem hết:** nhóm chốt 80% cho cả Core Action Card (`1-product.md`) và bộ metric. Ngưỡng 70% chỉ lệch 1,0 điểm.

## Số của 8 metric

| # | Metric | Số |
|---|---|---|
| 1 | Activation 7 ngày | 32,4% (166/512) |
| 2 | North Star, theo tuần | 09/11: 80 · 16/11: 50 · 23/11: 24 (cặp người × ngày học) |
| 3 | Retention | Tuần 1: 27,3% (47/172) · Tuần 2: 20,0% (17/85) |
| 4 | Độ sâu video | Trung vị 0 video xem hết mỗi người hoạt động mỗi tuần; 42,3% cặp đã mở đạt xem hết |
| 5 | Dùng trợ giảng chủ động | 29,9% (178/595) |
| 6 | Đáp lời bạn học AI | 1,1% (102/9.613) |
| 7 | Viết trong Sổ hiểu bài | 8,5% (27/317) |
| 8 | Canh chừng: xem hết mà tua qua câu hỏi | 0,1% (3/2.096) |

## Kiểm tay 10 cặp người × video (Bước 4)
Mẫu ngẫu nhiên (`random_state=7`) ở `kiem-tay-10.csv`. Người kiểm đọc các dòng của từng cặp trong `04_video_events.csv`, ghi kết luận vào cột `ket_luan_tay`, rồi mới so với luật.

**Lần kiểm đầu: khớp 8/10. Sau khi kiểm lại: khớp 10/10.**

Hai cặp lệch ở lần đầu là cặp 7 (`HV233925`) và cặp 8 (`HV36913E`), cùng video `d02-r2-v04`, kết luận bị đảo cho nhau. Đọc lại dòng gốc:
- Cặp 7: chỉ phát đoạn 0–16,7 / 185,5 giây (9%), nên chưa xem hết.
- Cặp 8: phát 0–140,8 và 140,8–185,5 (100%), nên xem hết.

Lỗi ở người kiểm, luật không đổi.

**Giới hạn:** 10 cặp đều rõ ràng (dưới 20% hoặc trên 96%), không có cặp gần mốc 80% và không có cặp `video_ended` mà phát chưa đủ, nên mẫu này chưa thử được chỗ khó của luật.

## Đối chiếu với AI (Bước 4)

**Cách hỏi:** một phiên mới của Claude Code (subagent), chỉ được đưa 8 file CSV, `docs/data-dictionary.md` và hai câu hỏi; không được đưa luật hay số của nhóm. **Giới hạn:** cùng công cụ đã giúp nhóm viết luật, nên không độc lập bằng một AI khác; việc không mở thư mục khác là theo lời dặn.

### Câu trả lời của AI (dán nguyên)

> **1. Bao nhiêu % người học xem hết video?**
>
> **Khoảng 33% người học đã mở video có xem hết ít nhất một video (197/591).** Số liệu từ 06/10 đến 30/11/2026.
>
> - "Xem hết" nghĩa là các đoạn đã phát, đoạn trùng chỉ tính một lần, phủ ít nhất 90% độ dài video.
> - Tính theo lượt (mỗi cặp người học và video đã mở), **41% được xem hết (2.033/4.951)**. Các video không có độ dài bị loại khỏi phép tính này.
> - Chỉ **3/591 người (0,5%)** xem hết mọi video có độ dài mà họ đã mở. 104/591 người (18%) xem hết từ một nửa số đó trở lên.
> - Nếu tính trên toàn bộ 2.089 tài khoản, tỷ lệ xem hết ít nhất một video là 9%.
>
> **2. Bao nhiêu % người học dùng trợ giảng AI?**
>
> **Khoảng 35% người học đã mở video có gửi ít nhất một tin cho AI (207/591)**, trong cùng giai đoạn 06/10 đến 30/11/2026.
>
> - "Dùng" nghĩa là chủ động gửi tin: hỏi, trả lời lời của bạn học AI hoặc gọi `@tên`, kể cả câu app tự điền khi bấm nút. Chỉ nhìn thấy lời bạn học AI tự hiện ra thì không tính.
> - Con số này gồm cả Snoop và các bạn học AI.
> - Nếu chỉ tính tin kiểu "hỏi", tỷ lệ là 35% (204/591). Nếu bỏ các câu app tự điền, tỷ lệ là 30% (177/591).
> - Nếu tính trên toàn bộ 2.089 tài khoản và toàn bộ dữ liệu chat (từ 16/09), tỷ lệ là 14% (297/2.089).
>
> **Lưu ý chung**
>
> - Đã loại 26 tài khoản thuộc nhóm `dev` và `labcoach-k3`, vì giả định đây không phải người học.
> - Mẫu số chính là người đã mở video, không phải số tài khoản, vì phần lớn tài khoản được tạo hàng loạt từ danh sách lớp.

Nhóm tính lại và khớp các số 197/591, 2.033/4.951, 207, 204, 177. Các số 3/591, 104/591 và 9% chưa kiểm.

### So sánh

| Câu hỏi | AI | Chúng tôi | Khác vì |
|---|---|---|---|
| Người xem hết ≥ 1 video | 33,3% (197/591) | 35,4% (209/591), cùng mẫu số; 30,6% (209/683) trên người hoạt động | Ngưỡng 90% so với 80%; mẫu số |
| Cặp người × video xem hết | 41,1% (2.033/4.951) | 42,3% (2.096/4.951) | Ngưỡng 90% so với 80% |
| Người dùng trợ giảng AI | 35,0% (207/591) | 29,9% (178/595) | AI tính cả tin do nút điền và chia cho người đã mở video |

**Bên nào đúng hơn, theo tiêu chí nào:**
- **Xem hết:** không bên nào sai về phép tính. Chúng tôi giữ 80% vì khớp định nghĩa metric đã chốt; AI chọn 90% mà không nêu lý do và không đưa số ở ngưỡng khác.
- **Dùng trợ giảng:** để đo người học *chủ động* hỏi, cách của chúng tôi hợp hơn, vì câu do nút điền không phải lời người học. AI có đưa số bỏ nút bấm (30%) nhưng không chọn làm số chính, dù gọi cả hai là "chủ động gửi tin".
- **Mẫu số:** AI chia cho người đã mở video, nên bỏ sót người chỉ nhắn tin mà không mở video. Chúng tôi chia cho người hoạt động.
- **Ngã rẽ:** AI có nêu vài phương án (mẫu số, nút bấm) nhưng không bàn ngưỡng xem hết, `video_ended` hay đoạn trùng làm số đổi ra sao.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html` (dựng bằng `dashboard/build.py`, chỉ chứa số tổng hợp)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Học có phản hồi (North Star), tuần 23/11 | 24 (tuần 16/11: 50) | Cặp người × ngày học vừa xem hết vừa có tin tự viết hoặc ý trong sổ | Số đếm; cả kỳ 173/568 cặp xem hết có kèm (30,5%) | Outcome (proxy) |
| Activation 7 ngày | 32,4% | Xem hết ≥ 1 video trong 7 ngày từ dấu vết đầu | 512 người mới (06/10–23/11) | Outcome |
| Retention tuần 1 | 27,3% | Ngày 7–13 sau activation có hành vi học | 172 người đã activation, đủ kỳ | Outcome |
| Cặp người × video xem hết | 42,3% | Phát ≥ 80% độ dài, gộp trùng | 4.951 cặp đã mở | Outcome |
| Dùng trợ giảng (tự viết) | 29,9% | ≥ 1 tin không do nút điền, từ 07/10 | 595 người hoạt động từ 07/10 | Output |
| Xem hết mà tua qua câu hỏi | 0,1% | Cặp xem hết có ≥ 1 lần tua vượt câu hỏi | 2.096 cặp xem hết | Canh chừng |

Thẻ trợ giảng chưa loại `coc_loc` và `ngoai_bai` như đề xuất ở Chặng 3, vì nhãn mới có trên mẫu 300 tin.

### B. Theo tính năng
- **Video:** trong 4.951 cặp đã mở, 56,3% có phát giây đầu, 50,7% tới mốc 10%, 43,8% tới mốc 80%, 40,0% tới giây cuối. Mất nhiều nhất ở đầu video; sau đó đường gần như phẳng.
- **Trợ giảng AI:** biểu đồ chấm dùng 1.340/2.079 tin có vị trí trong video. 25,3% tin do nút điền. Người học đáp 1,1% lời bạn học AI.
- **Sổ hiểu bài:** từ 17/11, 317 người hoạt động → 115 mở sổ → 27 viết → 25 được nhận xét → 15 nhờ nhận xét lại. Ngày 27/11 có 45 người mở, cao gấp khoảng 4 lần ngày khác.

### C. Phân nhóm người dùng (điền ở Chặng 4)
Chi tiết ở `4-segments.md`. Chia 683 người hoạt động thành ba nhóm:
- **Ghé qua:** ≤ 2 ngày có hoạt động, 56,5% (386 người).
- **Học đều:** ≥ 3 ngày, 39,1% (267 người).
- **Học chủ động:** ≥ 5 ngày và (≥ 10 tin tự viết hoặc ≥ 2 ý trong sổ), 4,4% (30 người).

Tỷ lệ cặp người × video xem hết là 10,5%, 48,6% và 65,3% theo thứ tự ba nhóm. Tỷ lệ đáp lời bạn học AI là 0,2%, 0,4% và 3,7%. Nhóm Học đều có 42,3% tin là câu do nút điền.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | 43,7% cặp đã mở video không phát giây đầu; trong khi từ mốc 10% đến 80% chỉ rơi thêm 6,9 điểm | Mở rồi bỏ ngay; hoặc xem tiếp từ giữa (`mo_tu_giay` > 0) nên không phát lại đầu; hoặc đoạn chưa được gửi về | Tách hai trường hợp theo `mo_tu_giay`; kiểm tỷ lệ mở mà không có `video_segments_flushed` |
| 2 | Sổ: 36,3% người hoạt động mở (115/317) nhưng chỉ 8,5% viết (27/317); trong người viết, 15 người nhờ nhận xét lại | Mở sổ vì tò mò; ô viết trống đòi nhiều công | Thử gợi ý câu mở đầu; đo tỷ lệ mở → viết |
| 3 | Người từng tự nhắn AI có 54,1% cặp video xem hết (1.369/2.529), người không tự nhắn 30,0% (727/2.422) | Người đang theo bài vừa xem nhiều vừa hỏi nhiều; xem lâu cũng có nhiều dịp hỏi hơn | Chưa kết luận AI làm người học xem hết; cần so cùng người trước và sau lần hỏi đầu, hoặc thử nghiệm |

**Giả thuyết ở Bước 1:**
1. Activation ngay ngày đầu thì retention tuần 1 cao hơn: **chưa đủ data để nói** (27,9%, 19/68 so với 26,9%, 28/104).
2. Người có tin tự viết xem hết nhiều hơn: **đúng về tương quan** (54,1% so với 30,0%), không chứng minh nhân quả.
3. Tin nhằm hiểu khái niệm nhiều hơn lấy đáp án: **đúng chiều theo nhãn model** (43,0% so với 13,3%, n = 300). Nhãn A của model đã kiểm với nhãn tay, khớp 29/30; nhãn B chưa kiểm tay.
