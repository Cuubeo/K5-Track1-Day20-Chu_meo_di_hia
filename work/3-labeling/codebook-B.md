# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào): lọc tài khoản nhóm `dev` (134 tin) và `labcoach-k3`; loại thêm 30 tin trên phiếu gắn tay; còn 2.049 tin. Lấy ngẫu nhiên 50 tin bằng `pandas.sample(random_state=20)` trên danh sách xếp theo `ma_tin`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn hiểu một khái niệm, cơ chế, lý do hay sự khác nhau | T01076 | T01545 | `vi_du_ap_dung`: hỏi "là gì, vì sao, khác gì" ở đây; hỏi "làm thế nào, cho ví dụ" ở kia |
| `vi_du_ap_dung` | Muốn ví dụ hoặc cách áp dụng vào việc thật (viết prompt, code, triển khai) | T01045 | T01984 | `lam_bai`: nếu gắn với câu hỏi hay lab đang chấm thì là `lam_bai` |
| `nam_noi_dung_bai` | Muốn tổng quan, tóm tắt, tìm đoạn giảng, biết bài học gì hoặc liên hệ giữa các bài | T00104 | T02072 | `hieu_khai_niem`: nhắm vào cả bài hoặc vị trí trong bài, không phải một khái niệm |
| `lam_bai` | Cần giúp với câu hỏi, bài tập, lab: vì sao sai, đáp án, cách làm | T00934 | T02097 | `hieu_khai_niem`: `dang_lam_bai` có giá trị nhưng hỏi khái niệm chung (T01707) vẫn là `hieu_khai_niem` |
| `trao_doi_y` | Đưa ra câu trả lời hay ý của mình trong một lượt thảo luận, chờ xác nhận hoặc phản hồi | T00788 | T01108 | `hieu_khai_niem`: nếu là câu hỏi xin giải thích (T01521) thì xếp theo điều được hỏi |
| `lop_hoc_san_pham` | Cần điều chỉnh hoặc hỏi về lớp học, tính năng, cách app hoạt động cho việc học | T00153 | T01992 | `khong_phuc_vu_hoc`: hỏi để học được trên app ở đây; dò hệ thống, nói chuyện về bot ở kia |
| `khong_phuc_vu_hoc` | Không có nhu cầu học nhận ra được: chào, chuyện phiếm, gõ rác, ngoài khoá, thử phá | T00347 | T02029 | `trao_doi_y`: trả lời ngắn đúng mạch bài ("đúng", "không biết" đáp lời AI) là `trao_doi_y` |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: 0% (không có nhãn "khác"). Tin không có nhu cầu học nằm ở `khong_phuc_vu_hoc`.

## Luật phân xử
1. Mỗi tin một nhãn, gắn theo **điều người học cần**, không theo mức chủ động (đó là bộ A).
2. Câu do nút sinh ra vẫn gắn theo nội dung: "giải thích đoạn này" xếp theo đoạn được trích; "Vì sao mình chọn sai câu này?" là `lam_bai`.
3. Tin nối tiếp mơ hồ ("tiếp đi", "chi tiết hơn") kế thừa nhu cầu của tin trước; không có tin trước thì là `nam_noi_dung_bai`.
4. Xin ví dụ hoặc cách làm thì ưu tiên `vi_du_ap_dung` hơn `hieu_khai_niem`.
