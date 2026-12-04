# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 30 | 100% |
| Model (prompt v1) với nhãn chốt | 29 | 96,7% |
| Model (prompt v2) với nhãn chốt | 30 | 100% |

Nhãn model trên 30 tin: [`labels-30-v1.csv`](labels-30-v1.csv), [`labels-30-v2.csv`](labels-30-v2.csv). Model đọc đúng các cột đầu vào ghi trong `prompt.md`, không đọc cột nhãn tay.

**Đọc các con số này thế nào cho đúng:**
- **Hai người khớp 30/30:** 30 tin trên phiếu phần lớn rõ ràng (5 tin bấm nút, nhiều câu "X là gì"), nên khớp cao chưa chứng tỏ bộ nhãn hết mơ hồ. Những chỗ dễ lệch nằm ở tin ngắn nối tiếp (T01301) và tin có từ nối nhưng sang ý khác (T00399), mỗi loại chỉ có 1–2 tin.
- **v2 đạt 30/30 là "học thuộc đề":** prompt v2 được sửa đúng theo tin sai duy nhất trong 30 tin này, nên 30/30 không phải số đo độc lập. Muốn đo thật phải gắn tay thêm một mẫu mới.
- **Model không độc lập:** cùng một Claude Code đã giúp viết luật phân xử, nên model và người có thể "nghĩ giống nhau". Độ khớp có thể cao hơn khi dùng một model khác.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | **4** | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | **5** | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | **3** | 0 | 0 | 0 |
| tu_hoi | 1 | 0 | 0 | 0 | **11** | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | **3** | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

## Tin model gắn sai và tin suýt sai

Prompt v1 chỉ gắn sai **1/30 tin**. Để đủ 3 ví dụ, nhóm thêm 2 tin model gắn đúng nhưng chỉ đúng nhờ một luật phân xử. Bỏ luật đó thì model rất dễ gắn sai.

| Mã tin | Nhãn chốt | Model gắn | Vì sao sai, hoặc vì sao suýt sai |
|---|---|---|---|
| T01301 | `tu_hoi` | `coc_loc` (v1) | **Bị độ dài lái và thiếu ngữ cảnh.** Tin chỉ hai chữ ("phần pdf"), nhưng nó nói rõ thêm cho câu hỏi ngay trước ("giải thích bài học"). Luật 6 của v1 định nghĩa `coc_loc` là "một hai chữ không rõ ý", nên model chỉ nhìn độ dài. v2 sửa bằng luật 12 |
| T00399 | `tu_hoi` | `tu_hoi` (đúng) | **Bị từ trong tin lái.** Tin bắt đầu bằng "thế…" nên trông như `hoi_sau`, nhưng lại hỏi sang một ý khác với tin trước. Model đúng nhờ vế "sang ý khác là `tu_hoi`" của luật 3 |
| T00350 | `ngoai_bai` | `ngoai_bai` (đúng) | **Thiếu ngữ cảnh.** Đứng riêng, "thế phải làm sao" trông như một câu hỏi học. Phải đọc tin trước (một câu giả lệnh hệ thống) mới thấy đây là tiếp tục thử phá. Nếu không đưa tin trước vào đầu vào, model sẽ gắn `tu_hoi` |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu 300 tin, nhãn do model theo **prompt v2**. Áp v2 vào 300 tin thì chỉ T00095 đổi nhãn, từ `coc_loc` sang `tu_hoi`. Nhóm đã đọc lại 17 tin `coc_loc` có tin trước trong vòng 45 phút; 16 tin còn lại vẫn không rõ ý.

| Nhãn A | Số tin | % (n = 300) |
|---|---|---|
| `coc_loc` | 31 | 10,3% |
| `ngoai_bai` | 26 | 8,7% |
| `bam_nut` | 90 | 30,0% |
| `dap_ngan` | 13 | 4,3% |
| `tu_hoi` | 93 | 31,0% |
| `hoi_sau` | 28 | 9,3% |
| `neu_y_rieng` | 19 | 6,3% |

| Nhãn B | Tất cả (n = 300) | Bỏ tin `bam_nut` (n = 210) |
|---|---|---|
| `hieu_khai_niem` | 129 (43,0%) | 64 (30,5%) |
| `vi_du_ap_dung` | 19 (6,3%) | 13 (6,2%) |
| `nam_noi_dung_bai` | 33 (11,0%) | 33 (15,7%) |
| `lam_bai` | 40 (13,3%) | 21 (10,0%) |
| `trao_doi_y` | 24 (8,0%) | 24 (11,4%) |
| `lop_hoc_san_pham` | 5 (1,7%) | 5 (2,4%) |
| `khong_phuc_vu_hoc` | 50 (16,7%) | 50 (23,8%) |

Biểu đồ: `../dashboard/tro-giang-nhan.html`.

**Giả thuyết 3** (tin nhằm hiểu khái niệm nhiều hơn lấy đáp án): theo nhãn model, `hieu_khai_niem` 43,0% so với `lam_bai` 13,3%; bỏ tin bấm nút còn 30,5% so với 10,0%. Chiều đúng, nhưng "hiểu khái niệm" không quá nửa, và `lam_bai` gồm cả hỏi vì sao sai chứ không chỉ xin đáp án.

**Thẻ "dùng trợ giảng AI":** đề xuất chỉ tính tin tự viết có nội dung học, tức bỏ `bam_nut` (30,0%), `coc_loc` (10,3%) và `ngoai_bai` (8,7%); còn 153/300 tin (51,0%).

