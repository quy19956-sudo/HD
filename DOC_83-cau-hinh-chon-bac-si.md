# Cấu hình chọn bác sĩ

- ID: 83
- Tệp nguồn: [cauhinhchonbacsi_AIO.pdf](PDF_83-cauhinhchonbacsi-aio.pdf)
- Dòng nguồn: 84 ([Google Sheets](https://docs.google.com/spreadsheets/d/1Yo_o1Emsu1zVe8Bj-wAmdPN20_8O_BpRkK2jBnC3_-I/edit?gid=0#gid=0))
- Nhóm: kham-benh
- Từ khóa không dấu: cau hinh chon bac si; cauhinhchonbacsi_aio
- Bản PDF tổng hợp: trang 494–498

Văn bản trích xuất tự động; ảnh nguyên trang và PDF nguồn là tài liệu đối chiếu.

## Trang gốc 1



TÀI LIỆU HƯỚNG DẪN SỬ DỤNG NHANH
 CẤU HÌNH CHỌN BÁC SỸ ĐỨNG TÊN





     Mã hiệu dự án:           HIS-AIO-CLOUD

     Mã hiệu tài liệu:          CLOUD-CLINIC-DOC

       Phiên bản:                  V1.0





                    Hà Nội, 06/2026

![Trang 1 – Cấu hình chọn bác sĩ](IMG_83-cau-hinh-chon-bac-si_p001.jpg)

## Trang gốc 2



Mã hiệu: HIS-AIO          Ngày hiệu lực:…/…/….           Lần ban hành/sửa đổi: ../..

   1. MỤC ĐÍCH
        -  Cho phép admin cấu hình danh sách bác sĩ mà mỗi tài khoản được phép chọn trong
        dropdown, có giới hạn theo khung giờ và ngày áp dụng.
   2. NGHIỆP VỤ CHÍNH
        -  Mỗi tài khoản có thể được chọn nhiều bác sĩ.
        -  Mỗi bác sĩ có thể được cấu hình cho nhiều tài khoản với khung giờ khác nhau.
        -  Dropdown chọn bác sĩ chỉ hiển thị bác sĩ hợp lệ theo thời điểm đăng nhập.
        -  Nếu không có cấu hình hợp lệ, dropdown trả về chính người đang đăng nhập.

   3. HƯỚNG DẪN CẤU HÌNH

        -  Bước 1: Truy cập màn hình danh sách

         o  Trên thanh menu điều hướng bên trái, mở rộng nhóm Cấu hình chung và chọn
             Cấu hình chọn bác sĩ.

         o Màn hình sẽ hiển thị danh sách các cấu hình hiện có với các cột thông tin:
             Người chọn, Cơ sở, Số bác sĩ được phép, Trạng thái, và Tác vụ.

         o Có thể sử dụng bộ lọc tìm kiếm theo Người chọn hoặc Trạng thái (Tất cả/Hoạt
              động) ở phía trên để tra cứu nhanh dữ liệu.





                                                        (Ảnh mô tả)





                                                                      Trang số: 2/5

![Trang 2 – Cấu hình chọn bác sĩ](IMG_83-cau-hinh-chon-bac-si_p002.jpg)

## Trang gốc 3



Mã hiệu: HIS-AIO          Ngày hiệu lực:…/…/….           Lần ban hành/sửa đổi: ../..

        -  Bước 2: Khởi tạo thông tin chung của cấu hình
         o  Nhấn nút + Thêm màu xanh ở góc trên bên phải màn hình.
         o  Trong hộp thoại "Thêm mới cấu hình quyền chọn bác sĩ", điền các thông tin
                 bắt buộc tại phần Thông tin chung:

                     Người chọn: Lựa chọn tài khoản nhân viên từ danh sách.
                     Cơ sở: Chọn cơ sở y tế nơi tài khoản này làm việc (Ví dụ: Bệnh Viện
                  Ung Bướu Hưng Việt).
                     Trạng thái: Bật công tắc sang "Hoạt động".





        -  Bước 3: Phân quyền danh sách bác sĩ chi tiết
         o  Tại phần Danh sách bác sĩ được phép chọn, nhấn nút + Thêm bác sĩ. Hệ
               thống sẽ mở thêm một cửa sổ thiết lập lịch:
         o  Bác sĩ: Chọn tên bác sĩ muốn gán quyền từ dropdown.

                        Kiểu lịch: Tùy chọn "Lặp theo tuần" (định kỳ) hoặc "Khoảng ngày cố
                         định".
                        Thứ trong tuần: Nếu chọn lặp theo tuần, tích chọn các ngày áp dụng
                     cụ thể (từ T2 đến CN).
                        Từ giờ / Đến giờ: Đặt giới hạn thời gian trong ngày mà người dùng
                    được phép chọn bác sĩ này.
           o  Trạng thái: Bật "Hoạt động" và nhấn Xác nhận.

         o  Hệ thống cho phép lặp lại thao tác này để gán nhiều bác sĩ khác nhau vào các
              khung giờ hoặc ngày khác nhau cho cùng một người chọn (Ví dụ: BS Hoàng
             Văn Bình làm T2, BS Lê Học Đăng-VĐ làm T3).





                                                                      Trang số: 3/5

![Trang 3 – Cấu hình chọn bác sĩ](IMG_83-cau-hinh-chon-bac-si_p003.jpg)

## Trang gốc 4



Mã hiệu: HIS-AIO          Ngày hiệu lực:…/…/….           Lần ban hành/sửa đổi: ../..





        -  Bước 4: Lưu và Quản lý

        o  Sau khi thiết lập xong danh sách bác sĩ, kiểm tra lại toàn bộ thông tin trên màn
            hình cập nhật.
        o  Nhấn nút Đồng ý ở dưới cùng để lưu cấu hình vào hệ thống.
        o  Tại màn hình danh sách bên ngoài, quản trị viên có thể dùng các biểu tượng ở cột
          Tác vụ (icon cây bút để Sửa/Cập nhật, icon thùng rác để Xóa) để duy trì dữ liệu
            cấu hình về sau.





                                                                      Trang số: 4/5

![Trang 4 – Cấu hình chọn bác sĩ](IMG_83-cau-hinh-chon-bac-si_p004.jpg)

## Trang gốc 5



Mã hiệu: HIS-AIO          Ngày hiệu lực:…/…/….           Lần ban hành/sửa đổi: ../..

   4. THAO TÁC CHỌN BÁC SĨ

            a. Màn hình khám bệnh

         o  Tại màn hình khám bệnh chọn bác sĩ đứng tên trước khi chọn bệnh nhân khám,

               danh sách chọn sẽ chỉ hiển thị các bác sĩ được chọn, hoặc cá nhân tài khoản





           b. Màn hình chỉ định dịch vụ lẻ

         o  Tại màn hình dịch vụ lẻ, sẽ cho phép điều trình bác sĩ tại màn hình phiếu chỉ

                 định. Trường hợp không điều chỉnh sẽ lấy tài khoản đăng nhập, danh sách này

               cũng sẽ được lọc theo bác sĩ được cấu hình.





                                                                      Trang số: 5/5

![Trang 5 – Cấu hình chọn bác sĩ](IMG_83-cau-hinh-chon-bac-si_p005.jpg)
