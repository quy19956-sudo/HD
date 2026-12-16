# Cấu hình giá theo TT54

- ID: 87
- Tệp nguồn: [CẤU HÌNH GIÁ BÁN TT54_v1.pdf](PDF_87-cau-hinh-gia-ban-tt54-v1.pdf)
- Dòng nguồn: 88 ([Google Sheets](https://docs.google.com/spreadsheets/d/1Yo_o1Emsu1zVe8Bj-wAmdPN20_8O_BpRkK2jBnC3_-I/edit?gid=0#gid=0))
- Nhóm: bao-hiem-thanh-toan
- Từ khóa không dấu: cau hinh gia theo tt54; cau hinh gia ban tt54_v1
- Bản PDF tổng hợp: trang 508–515

Văn bản trích xuất tự động; ảnh nguyên trang và PDF nguồn là tài liệu đối chiếu.

## Trang gốc 1



CẤU HÌNH GIÁ BÁN TT54

Cấu hình và cách nhập trên UI

Đầu tiên các thuốc cần cấu hình giá tự động kể từ khi nhập hàng (Giá tính theo công thức thông
tư 54) cần phải bật tick này tại thông tin bổ sung khi thêm/cập nhật trong danh mục dược





Tiếp đến cần thiết lập hạn dùng (bật lô/lot) của danh mục đó trong kho vì giá bán sẽ được tính
theo lô nhập về dựa trên hóa đơn nhập





Hàng hóa khi nhập theo hóa đơn sẽ được nhập tại nhận hàng từ nhà cung cấp

![Trang 1 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p001.jpg)

## Trang gốc 2

> Trang ít hoặc không có lớp chữ; xem hình gốc.

Cấu hình trong DB

![Trang 2 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p002.jpg)

## Trang gốc 3



Bật 2 cờ này lên

pharmacy_price_tt54_flag, tt54_insurance_cost_price_flag

Hàm liên quan đến cấu hình giá bán của tt54 (Công thức tính từ giá nhập từ nhận
hàng từ nhà cung cấp)

sp_swe_purchase_receive_lot()

Chỉnh sửa trong function này để đáp ứng được theo công thức của đơn vị.

Ví dụ:

    -  ở site TĐX: loại bỏ làm tròn, lấy giá bán từ lô gần nhất

![Trang 3 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p003.jpg)

## Trang gốc 4



-  Âu Cơ: Làm tròn tiền lên ở hàng trăm, công thức tính TPCN riêng

![Trang 4 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p004.jpg)

## Trang gốc 5



Làm tròn





Phân biệt giữa thuốc thường và các loại khác dựa vào sub_item_type_rcd trong
db và là phần này trên UI





Phần giá bán ra sẽ được lưu lại tại bảng purchase_lot_date_cost dựa vào
mỗi lần nhận hàng từ nhà cung cấp

Giá bán ra cũng có thể check tại bán và cấp phát thuốc.

KHI CHỈNH SỬA XONG FUNCTION NÀY THÌ TEST KỸ CÁC
TRƯỜNG HỢP. NHẬP HÀNG 0Đ, KÊ ĐƠN THUỐC XEM

![Trang 5 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p005.jpg)

## Trang gốc 6



ĐƠN GIÁ CÓ ĐÚNG TỪ MÀN HÌNH KHÁM BỆNH, KÊ ĐƠN
BÁN LẺ, BÁN ĐƠN THUỐC ĐƯỢC KÊ TỪ CÁC MÀN.



Nếu muốn 1 kho sẽ bán với giá được cấu hình trong quản lý giá bán dược
dù thuốc được cấu hình TT54 thì ta tắt cờ này trong bảng store, còn những
kho nào muốn lấy giá theo tt54 thì bật cờ đó lên





Function lấy giá của thuốc trong kho là bao nhiêu:
sp_get_item_price_by_selling(); ví dụ dữ liệu truyền vào

select * from sp_get_item_price_by_selling('39c73ba2-33b2-4aa1-a9f3-
facebd1144fc','00000000-0000-4000-0000-000000000000','8e42721c-765a-
4a1f-9fe4-a567d864b7d7') (Check thuốc Duphalac tại kho nhà thuốc GPP
bên Việt Mỹ)

Màn hình để xem giá bán sau khi nhập theo tt54: Có thể kiểm tra tại màn
hình khám bệnh – kê đơn thuốc, màn hình bán và cấp phát thuốc hoặc
màn hình nhận hàng về kho chính (bên Thời đại xanh đang chạy)

![Trang 6 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p006.jpg)

## Trang gốc 7

> Trang ít hoặc không có lớp chữ; xem hình gốc.

(Không trích xuất được chữ từ trang này.)

![Trang 7 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p007.jpg)

## Trang gốc 8

> Trang ít hoặc không có lớp chữ; xem hình gốc.

(Không trích xuất được chữ từ trang này.)

![Trang 8 – Cấu hình giá theo TT54](IMG_87-cau-hinh-gia-theo-tt54_p008.jpg)
