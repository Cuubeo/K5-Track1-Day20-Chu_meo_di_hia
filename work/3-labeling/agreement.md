# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu 300 tin, nhãn do model (prompt v1). **Chưa kiểm với nhãn tay**, nên chưa dùng làm kết luận cuối.

| Nhãn A | Số tin | % (n = 300) |
|---|---|---|
| `coc_loc` | 32 | 10,7% |
| `ngoai_bai` | 26 | 8,7% |
| `bam_nut` | 90 | 30,0% |
| `dap_ngan` | 13 | 4,3% |
| `tu_hoi` | 92 | 30,7% |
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

**Thẻ "dùng trợ giảng AI":** đề xuất chỉ tính tin tự viết có nội dung học, tức bỏ `bam_nut` (30,0%), `coc_loc` (10,7%) và `ngoai_bai` (8,7%); còn 152/300 tin (50,7%).

