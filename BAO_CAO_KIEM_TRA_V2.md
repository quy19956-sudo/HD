# Báo cáo kiểm tra và phục hồi V2

Ngày kiểm tra: 16/12/2026.

## Nguồn và phương pháp
- HIS_AIO_GITHUB.zip: 182.406.968 byte, 723 tệp; giải nén kiểm tra CRC thành công.
- HIS_AIO_GITHUB_V2.zip.oplusdownload: 7.568.514 byte, chưa có thư mục trung tâm ZIP, chỉ có 7 tệp hoàn chỉnh và tệp thứ 8 bị cắt giữa chừng. Cả 7 tệp hoàn chỉnh giống nội dung bản gốc từng byte.
- Phục hồi toàn bộ 723 tệp từ bản gốc, giữ nguyên cấu trúc HIS-AIO và nội dung. Chỉ bổ sung báo cáo kiểm tra này. Không suy đoán nội dung V2 chưa tải được.

## Kết quả đối chiếu
| Thành phần | Số lượng | Kết quả |
|---|---:|---|
| PDF gốc | 91 | Mở được và đếm trang |
| Trang PDF gốc | 534 | Khớp manifest |
| Markdown | 91 | Đủ mục trang gốc cho từng tài liệu |
| Ảnh nguyên trang JPG | 534 | Khớp ID và số trang |
| Bản ghi tìm kiếm JSONL | 534 | Không trùng khóa tài liệu/trang |
| Manifest | 91 mục | Khớp số trang PDF và JSONL |
| Tệp dữ liệu gốc được bảo toàn | 723 | Không bỏ hoặc thay đổi nội dung |

Tất cả đường dẫn PDF, Markdown và ảnh trong chỉ mục đều tồn tại.

## Giới hạn
- 15 trang có ít hoặc không có văn bản trích xuất; ảnh và PDF gốc vẫn đầy đủ. Chưa thực hiện OCR bổ sung; cần mở ảnh để đối chiếu khi tìm kiếm văn bản không có kết quả.
- Không thể xác minh các thay đổi riêng của V2 nằm ngoài phần tải được. Không khẳng định đã phục hồi dữ liệu ngoài bản gốc.
- Chưa đối chiếu nguồn Google Sheets trực tuyến hoặc video; chỉ kiểm tra bộ nguồn được cung cấp.
- Rà soát thông tin nội bộ và quyền sử dụng trước khi đưa lên GitHub; ưu tiên repository Private.

## Bản một thư mục
- Giữ toàn bộ 724 tệp, đổi tên PDF/DOC/IMG để tránh trùng tên; cập nhật liên kết Markdown, manifest, JSONL, README, AGENTS và script tìm kiếm.
- Mọi tệp nằm trực tiếp trong HIS-AIO. Báo cáo phía trên mô tả lần phục hồi V2 trước khi gom thư mục.
