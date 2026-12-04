# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Mọi số tính bằng `dashboard/build.py` (hàm `segments`), cùng luật lọc và định nghĩa với Chặng 2: đã bỏ `dev`, `labcoach-k3`; **người hoạt động** = có dấu vết tự tạo ở 02, 04, 05, 07 hoặc 08 (683 người); **xem hết** = đoạn đã phát, gộp trùng, ≥ 80%; **tin tự viết** = tin ở 05 không do nút điền.

## Định nghĩa nhóm

Chia theo hai trục: **độ đều đặn** (số ngày khác nhau có hoạt động, toàn kỳ) và **mức chủ động** (số tin tự viết ở 05, số ý đã viết trong sổ ở 07).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày có hoạt động | 386 | 56,5% (386/683) |
| Học đều | ≥ 3 ngày, không thuộc nhóm Học chủ động | 267 | 39,1% (267/683) |
| Học chủ động (pro user) | ≥ 5 ngày **và** (≥ 10 tin tự viết **hoặc** ≥ 2 ý trong sổ) | 30 | 4,4% (30/683) |

**Ngã rẽ: ngưỡng nhóm Học chủ động** (số ngày / số tin tự viết / số ý sổ, rồi số người):

| Ngưỡng | 5/10/2 (chọn) | 4/10/2 | 3/10/2 | 5/8/2 | 5/15/2 | 5/10/không tính sổ |
|---|---|---|---|---|---|---|
| Số người | 30 | 34 | 42 | 36 | 21 | 27 |

Lý do chọn:
- **5 ngày:** trung vị số ngày của người hoạt động là 2, phân vị 90% là 7. Chọn 5 để chắc người đó quay lại qua nhiều buổi, không chỉ dồn vào một hai ngày.
- **10 tin tự viết:** cao hơn phân vị 90% (7 tin).
- **Tính cả sổ:** có người không nhắn mà viết sổ nhiều, ví dụ HV29842F chỉ có 1 tin nhưng 14 ý. Không tính sổ thì mất 3 người như vậy.
- **Bỏ tin do nút điền:** người bấm nút nhiều không được tính là chủ động.

**Kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
- **Nhóm lớp:** 28 người thuộc `AI20K Level 3-4`, 1 người lớp `3A`, 1 người lớp `3B`. Không có ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`.
- **Chạy lại không lọc:** nhóm lên 32 người, trong đó có **2 tài khoản `dev`**, và HV11B9E8 (`dev`) **đứng đầu** về số tin tự viết. Nếu không lọc, pro user số 1 sẽ là người của đội sản phẩm.
- **Nhiều vì bấm nút:** 3/30 người có tin do nút điền nhiều hơn tin tự viết, nhưng vẫn đủ ≥ 10 tin tự viết nên giữ lại.
- **Để video chạy ở tab khác:** HV2F457E có 422 lần chuyển tab trong 448 dòng sự kiện video, nhưng chỉ 4/17 video được xem hết. Nghi để tab chạy nền.
- **Còn ngờ:** HV2F457E nhiều lần dò hệ thống và gửi thông tin cá nhân (xem chân dung bên dưới). Có thể là người thử app, nhưng học đủ 15 ngày, ở 10 ngày học khác nhau, trong một lớp thật. Nhóm **giữ lại** và ghi rõ chỗ ngờ.

## So sánh ba tính năng giữa các nhóm

Cột có dấu (\*) là cột **dùng để chia nhóm**. Nhóm Học chủ động cao hơn ở các cột đó là do định nghĩa, nên không dùng các cột ấy để kết luận.

| Nhóm | Video: cặp đã mở xem hết | Video: trung vị số video xem hết | Trợ giảng: có ≥ 1 tin tự viết (\*) | Trợ giảng: tin do nút / mọi tin | Trợ giảng: đáp lời bạn học AI (từ 07/10) | Sổ: mở (người hoạt động từ 17/11) | Sổ: viết ≥ 1 ý (\*) |
|---|---|---|---|---|---|---|---|
| Ghé qua | 10,5% (120/1.142) | 0 | 35,8% (138/386) | 4,4% (25/564) | 0,2% (2/862) | 37,6% (32/85) | 9,4% (8/85) |
| Học đều | 48,6% (1.487/3.060) | 1 | 37,5% (100/267) | 42,3% (361/854) | 0,4% (24/6.691) | 33,3% (68/204) | 6,4% (13/204) |
| Học chủ động | 65,3% (489/749) | 12 | 96,7% (29/30) | 21,2% (140/661) | 3,7% (76/2.060) | 53,6% (15/28) | 21,4% (6/28) |

Những gì đọc được từ bảng, chỉ dùng các cột **không** dùng để chia nhóm:
- **Video:** tỷ lệ xem hết tăng rõ theo nhóm: 10,5%, 48,6%, 65,3%. Nhóm Ghé qua mở video rồi bỏ.
- **Bạn học AI:** nhóm Học chủ động đáp lời bạn học AI 3,7%, gấp khoảng 9 lần nhóm Học đều (0,4%). Dù vậy, 96% lời bạn học AI vẫn không được ai đáp, kể cả ở nhóm này.
- **Nút bấm:** nhóm Học đều phụ thuộc vào nút nhiều nhất. 42,3% tin của họ là câu do nút điền, và chỉ 37,5% người trong nhóm từng tự viết một tin. Nhóm này **học bằng video**, không học bằng hỏi AI.

## Chân dung 4 pro user (mỗi người đọc 2)

**Cách chọn:** 2 người có nhiều tin tự viết nhất (HV2F457E, HV2CCF09) và 2 người viết nhiều ý trong sổ nhất (HVFE6ABE, HV29842F), để có cả kiểu chủ động qua chat lẫn qua sổ.

**Nhãn A:** gắn cho **toàn bộ 139 tin** của 4 người, bằng Claude Code theo prompt v1 ở Chặng 3, file [`4-pro-user-nhan-A.csv`](4-pro-user-nhan-A.csv). File chỉ có mã tin và nhãn, không chép chữ. Bảng dưới gộp `hoi_sau` và `neu_y_rieng` thành "đào sâu".

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 15 ngày (10/11–28/11), rải đều; nhiều lượt tối muộn 22h–0h. 17 video đã mở, chỉ 4 video xem hết; 422 lần chuyển tab | Chủ yếu hỏi "X là gì" ở **giây 0** của video (ngày 1, 6, 7). Hỏi đi hỏi lại cùng một câu (T01382–T01384, T01385/T01389/T01391). Nhiều tin dò hệ thống hoặc đòi file, email, gọi điện (T01326, T01334, T02133) | 49 tin: `tu_hoi` 24 · `ngoai_bai` 13 · `coc_loc` 7 · `hoi_sau` 2 · `neu_y_rieng` 2 · `bam_nut` 1. **Đào sâu 4/49 (8%)** | **Chỉ nhắn nhiều.** 20/49 tin không về bài. 2 tin `neu_y_rieng` duy nhất là lúc đáp lời Naveen (T00995, T00997) | Để hiểu, nhưng ở mức định nghĩa; không có tin xin đáp án. Có một lần chỉ ra AI trả lời lệch (T00992) | 2/5 tốt. **T00991** hỏi MCP là gì, Snoop lại trả lời như đang chữa câu trắc nghiệm, "Bạn chọn B là đúng" (lệch). **T00918** cũng bị trả lời theo câu trắc nghiệm khác (lệch). **T01378** bị bảo "ngoài bài giảng" dù đó là tên của chính ngày học (từ chối nhầm). **T01336** khéo: từ chối gửi email nhưng tóm tắt bài ngay (tốt). **T00987** giải thích API bằng ví dụ đời sống, rõ (tốt) | Bùi Phước Anh |
| HV2CCF09 | 5 ngày, dồn thành 2 lượt dài: sáng 11/11 (9h30–10h30) và đêm 15/11 (22h50–23h25). 24 video đã mở, 21 video xem hết | Gần như chỉ **đáp lời Ducky và Naveen** (30/38 tin là `reply`), quanh ngày 3, 5, 8: agent hay workflow, test case, idempotency | 38 tin: `dap_ngan` 22 · `neu_y_rieng` 12 · `hoi_sau` 2 · `tu_hoi` 2. **Đào sâu 14/38 (37%)** | **Sâu thật**, nhưng do bạn học AI kéo ra: tự lập luận có lý do (T00994, T01004, T01441). Khi bị hỏi dồn thì đuối dần, đáp ngắn rồi chịu (T01419 → T01420 "không biết") | Để hiểu; không xin đáp án. Có tự nêu ý và có lúc phản biện (T01019) | 4/5 tốt. **T00994** Snoop chỉ đúng chỗ còn thiếu (tốt). **T01022, T01428** sửa ý gọn, đúng bài (tốt). **T01420** người học nói không biết, Snoop giải thích lại cho cả lớp (tốt). **T01417–T01419** Ducky hỏi dồn 3 lượt mà không gợi ý gì, người học bỏ cuộc (chưa tốt) | Bùi Phước Anh |
| HVFE6ABE | 15 ngày (09/11–25/11). 57 video đã mở, 53 video xem hết; 19 ý trong sổ, 29 lần nhờ nhận xét | Hỏi theo câu gợi ý trên slide qua nút (30/51 tin). Tự hỏi về ví dụ áp dụng, so sánh (T00904, T01491, T01681) | 51 tin: `bam_nut` 30 · `tu_hoi` 9 · `neu_y_rieng` 6 · `hoi_sau` 5 · `dap_ngan` 1. **Đào sâu 11/51 (22%)** | **Sâu vừa phải, sâu ở sổ hơn ở chat.** Chat: 30/51 tin do nút điền, đào sâu 22%. Nhưng có tin tự nghĩ: tự thử rồi hỏi (T00904), tự đặt tình huống so sánh (T01491), tự ví von (T01681), và tự nêu ý khi đáp lời bạn học AI (T00903, T00972). Sổ: 19 ý trong 2 phiên (tối 24/11 đến sáng 25/11); 18/19 ý có nhận xét kèm phần cần sửa, 9/18 ý nhờ nhận xét từ 2 lần (viết lại). Bản viết có chỗ hiểu nhầm (knowledge cutoff, memory) và được Snoop chỉ ra. Xem hết 53/57 video | **Để hiểu.** Không có tin xin đáp án trước khi làm. 13/51 tin gửi khi đã làm câu hỏi, 11 tin trong đó là nút "Vì sao mình chọn sai" (ví dụ T00929, T00966, T01745): hỏi lý do sau khi chọn sai, không đi tìm đáp án. Ngoài chat còn tự viết lại ý trong sổ | 2/5 tốt. **T00904** tốt: trả lời phần temperature, top-p; thừa nhận phần "3–4 phương án lệch bài báo" không có căn cứ, bảo hỏi thầy. **T01491** tốt: trả lời đúng ý so sánh người với AI. **T00833** lệch: từ chối "chưa có căn cứ" và nói bài chỉ giới thiệu lớp học, trong khi cùng ngày học 2 Snoop vừa giải thích hai khái niệm này (T00832) và nói chuyện bài toán gốc (T00830, T00831). **T01707** lệch: người học hỏi cách tính confusion matrix, Snoop trả lời như đang chữa câu trắc nghiệm ("đáp án đúng là A, không phải B"), giống T00991. **T01877** lệch: người học viết dở một câu về "AI, Machine Learning và LLM", Snoop trả lời về câu sampling ("bạn chọn A là đúng rồi") | Bùi Anh Dũng |
| HV29842F | 6 ngày; 28 video đã mở, 17 video xem hết; 14 ý trong sổ, 18 lần nhờ nhận xét | 1 tin duy nhất (T01905) | `tu_hoi` 1 | **Chưa đủ để gọi là sâu; thiên về liệt kê, nhưng chịu viết lại.** Sổ (file 07, 08): 14 ý trong 2 ngày (25–26/11, ngày học 2 và 5), mở sổ 20 lần, nghe lại 3 lần. 12/12 nhận xét đều kèm phần cần bổ sung. Snoop nhiều lần ghi "mới kể tên, chưa nói nội dung" (d02-p2-quick-problem-card, d05-p4-bon-cau-trai-nghiem). Điểm cộng: 2 ý được nhờ nhận xét 3 và 4 lần (d05-p3-bon-duong-di, d05-p3-thu-vien-kieu-loi), tức viết lại nhiều lượt. Chat chỉ có 1 tin, nên không thể đánh giá độ sâu trong chat | **Để hiểu.** Không dùng nút, không xin đáp án. Tin chat duy nhất là hỏi định nghĩa trong bài (T01905); phần còn lại là tự diễn đạt lại ý trong sổ rồi nhờ Snoop nhận xét | Chỉ có 1 tin chat, nên chấm thêm 4 nhận xét trong sổ (dẫn bằng mã ý chính, không có mã tin). 4/5 tốt. **T01905** tốt: nêu đúng ba loại lỗi và nối với ba lớp bất định của bài. **d02-p2-quick-problem-card** tốt: chỉ đúng thiếu sót (mới liệt kê tên ô, chưa nói nội dung từng ô). **d05-p4-bon-cau-trai-nghiem** tốt: kèm ví dụ cụ thể cho từng tình huống. **d02-p3-ai-hay-quy-tac** tốt: phân biệt ý ngoài bài với ý trong bài, nói rõ "không sai nhưng bài không nói tới". **d05-p3-thu-vien-kieu-loi** chưa tốt: sau 4 lần nhờ nhận xét vẫn chỉ gợi ý chung chung ("nêu rõ hơn ở bước nào"), không chỉ ra thiếu gì | Bùi Anh Dũng |

## So với số đông

So với nhãn model trên mẫu 300 tin ở Chặng 3, sau khi bỏ tin của 4 pro user (còn 280 tin; model khớp nhãn tay 29/30 trên phiếu 30 tin):

| | Tin đáp lời bạn học AI (`reply`) | Tin tự hỏi (`question`) |
|---|---|---|
| 4 pro user: tỷ lệ tin đào sâu | 47% (17/36) | 12% (12/103) |
| Số đông (mẫu): tỷ lệ tin đào sâu | 53% (8/15) | 13% (34/255) |
| Tin `reply` trên mọi tin | 4 pro user: 26% (36/139) | Số đông: 5% (15/280) |

- **Điều pro user làm mà số đông ít làm:** đáp lời bạn học AI. Khi người học ở bất kỳ nhóm nào đáp lời bạn học AI, khoảng một nửa số tin là đào sâu. Khi họ tự gõ câu hỏi, chỉ khoảng 1/8. Pro user không đào sâu hơn ở từng tin; họ chỉ **đáp lời nhiều hơn**.
- **Có dạy được qua thiết kế không:** có thể. Chỗ cần sửa là làm cho người học đáp lời bạn học AI dễ hơn, không phải dạy họ hỏi hay hơn. Hiện 96–99% lời bạn học AI không ai đáp (bảng so ba tính năng).
- **Giới hạn:** mẫu số đông chỉ có 15 tin `reply`; nhãn là của model, mới kiểm tay trên 30 tin.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu đến từ lúc đáp lời bạn học AI, không đến từ số tin.** Ở cả 3 pro user nhắn nhiều, tin `neu_y_rieng` gần như đều là tin đáp lời Ducky, Naveen hoặc Cụt: HV2CCF09 (T00994, T01004, T01441), HVFE6ABE (T00902, T00972), HV2F457E (T00995, T00997). Trong 4 pro user, 17/20 tin `neu_y_rieng` là `reply`. Ngược lại, người nhắn nhiều nhất (HV2F457E, 49 tin) chỉ có 4 tin đào sâu, vì phần lớn là hỏi lại câu cũ, chào hỏi hoặc dò hệ thống.
2. **Khi đang có câu trắc nghiệm mở, Snoop hay trả lời theo câu trắc nghiệm thay vì câu người học hỏi.**
   - T00991 (HV2F457E): hỏi "MCP là gì", được trả lời "Bạn chọn B là đúng rồi".
   - T01707 (HVFE6ABE): hỏi cách tính confusion matrix, được giải lại câu trắc nghiệm.
   - T01877 (HVFE6ABE): hỏi về AI, ML, LLM, được giải câu về sampling.
   - T00918 (HV2F457E): câu hỏi cũng bị trả lời theo một câu trắc nghiệm khác.

   Người học phải hỏi lại (T00992). Nhóm chưa đếm được trên toàn bộ data: thử lọc thô thì có 42/126 tin tự viết lúc `dang_lam_bai` có giá trị mà câu trả lời nhắc tới đáp án, nhưng lẫn cả trường hợp người học hỏi đúng về câu trắc nghiệm. Cần đọc tay.

**Đề xuất cho sản phẩm:** khi bạn học AI hỏi người học, tạm dừng video và mở sẵn ô trả lời ngay dưới câu hỏi, kèm nút "Mình chưa biết" để bạn học AI gợi ý thay vì hỏi dồn (như T01417–T01420). Đo bằng tỷ lệ đáp lời bạn học AI (hiện 1,1%) và tỷ lệ tin đào sâu.

**Sự kiện còn thiếu:**
- **Lời bạn học AI có thật sự được nhìn thấy không:** người học có đang ở tab đó, video có đang phát lúc lời hiện ra không. Không có sự kiện này thì mẫu số "lời đã hiện" (9.613) bị thổi phồng; ví dụ HV2F457E chuyển tab 422 lần.
- **Ngữ cảnh mà Snoop nhận được:** Snoop có đang gắn câu hỏi với câu trắc nghiệm đang mở không. Cần sự kiện này để đếm lỗi ở insight 2.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ** rằng sản phẩm giúp người học *hiểu* bài, vì data không có kết quả kiểm tra hay lịch buổi lớp. Tính năng AI **đáng đầu tư tiếp nhưng có trọng tâm**: phần tạo ra suy nghĩ thật là bạn học AI hỏi ngược, chứ không phải số tin nhắn gửi Snoop.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| 42,3% cặp người × video được xem hết; nhưng 56,5% người hoạt động chỉ ghé ≤ 2 ngày, và nhóm này xem hết 10,5% | Đoạn đã phát, gộp trùng, ≥ 80% độ dài | 4.951 cặp người × video đã mở; 683 người hoạt động; 1.142 cặp của nhóm Ghé qua |
| 29,9% người hoạt động từng tự viết tin cho AI; trong mẫu tin, chỉ khoảng 15,6% là đào sâu (`hoi_sau` 9,3% + `neu_y_rieng` 6,3%) | ≥ 1 tin không do nút điền, từ 07/10; nhãn A do model gắn, khớp nhãn tay 29/30 | 595 người hoạt động từ 07/10; 300 tin mẫu |
| Người học chỉ đáp 1,1% lời bạn học AI, dù khoảng một nửa số tin đáp lời là đào sâu (53%, 8/15 ở số đông; 47%, 17/36 ở pro user) | Cặp (người, lời AI) có tin trả lời / cặp đã hiện; tin đào sâu = `hoi_sau` hoặc `neu_y_rieng` | 9.613 cặp lời đã hiện, từ 07/10 |

**Một đề xuất cho đội sản phẩm:** đầu tư vào việc làm cho người học **đáp lời bạn học AI**: dừng video khi bạn học AI hỏi, mở sẵn ô trả lời, có nút "chưa biết" để được gợi ý. Song song, sửa lỗi Snoop trả lời theo câu trắc nghiệm thay vì câu người học hỏi.

**Một điều tracking còn thiếu:** kết quả trả lời câu hỏi bật lên giữa video (đúng hay sai ở lần đầu, lần thử thứ mấy), gắn với giờ buổi lớp. Có hai thứ này mới đo được "hiểu bài trước buổi lớp", thay vì chỉ đo "đã xem, đã nhắn".
