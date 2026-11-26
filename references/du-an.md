# Video về dự án bất động sản: dùng kho du-an/

Khi reel nói về một dự án bất động sản có thư mục trong `du-an/<slug>/`, các bước sau là bắt buộc trước khi lên kế hoạch beat.

## 1. Lấy khung "được nói / không được nói"

```bash
python3 $S/scripts/du_an.py video <slug>
```

- Mọi con số, ngày, tên văn bản đưa lên màn hình (caption, card, kinetic text, data story) phải trùng **đúng** với `du-an.json`. Không làm tròn khác đi, không tự suy ra số mới.
- Mục có `trang_thai: "can_kiem_chung"` thì không đưa lên màn hình, kể cả khi người nói có nhắc đến. Nếu người nói đọc một con số khác với hồ sơ, dừng lại và hỏi Hào trước khi dựng.
- Câu trong `cho_video.khong_noi` không được xuất hiện dưới bất kỳ dạng chữ nào trên màn hình.
- Mục `tham_khao` (giá rumor, số phút do CĐT công bố, hạ tầng quy hoạch) phải kèm chữ nhỏ "theo CĐT", "dự kiến" hoặc "tham khảo".

## 2. Chọn B-roll từ tài nguyên dự án

```bash
python3 $S/scripts/du_an.py tim <slug> <từ khóa>    # vd: ho boi, ban do, mat bang 2pn, ban giao so
```

- Chỉ dùng tài nguyên có `dung_cho_video` là `duoc`. Với `che-thong-tin`, phải che thông tin cá nhân trước khi chiếu. Với `khong`, không chiếu.
- File gốc nằm trên Google Drive (trường `url`). Tải về `du-an/<slug>/tep-goc/<nhom>/` (thư mục này không commit), rồi chạy `insert_prep.py` như mọi B-roll khác.
- Ảnh phối cảnh phải có chữ "Hình ảnh minh họa" ở góc, cỡ nhỏ, không che mặt.
- Thứ tự ưu tiên vẫn theo `references/broll.md`: footage của chính Hào trước, sau đó đến tài liệu của chủ đầu tư, cuối cùng mới đến stock.

## 3. Kịch bản

`du-an/<slug>/kich-ban/` chứa sẵn tin trả lời nhanh Zalo và các luận điểm tư vấn. Khi Hào cần hook hoặc kịch bản cho reel, bản nháp phải dựa trên các luận điểm này. Văn phong: mộc mạc, có con số cụ thể, có nói cả rủi ro, không dùng từ cường điệu.
