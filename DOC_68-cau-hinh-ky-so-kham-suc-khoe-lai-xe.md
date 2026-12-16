# Cấu hình ký số khám sức khỏe lái xe

- ID: 68
- Tệp nguồn: [cấu hình kí số ksk_LaiXe_AIO.pdf](PDF_68-cau-hinh-ki-so-ksk-laixe-aio.pdf)
- Dòng nguồn: 70 ([Google Sheets](https://docs.google.com/spreadsheets/d/1Yo_o1Emsu1zVe8Bj-wAmdPN20_8O_BpRkK2jBnC3_-I/edit?gid=0#gid=0))
- Nhóm: kham-benh
- Từ khóa không dấu: cau hinh ky so kham suc khoe lai xe; cau hinh ki so ksk_laixe_aio
- Bản PDF tổng hợp: trang 381–391

Văn bản trích xuất tự động; ảnh nguyên trang và PDF nguồn là tài liệu đối chiếu.

## Trang gốc 1



1. Thêm file cấu hình chữ kí số của đơn vị

B1: copy file chữ kí số vào thư mục D:\his\front\assets\cert\21_bv_yhct_bca theo định dạng cccd.pfx (
cho nhân viên) và

(certname.pfx

00000000-0000-4000-0000-000000000000.pfx) cho chữ kí của bệnh viện

B2:D:\his\api\web.config chỉnh đường dẫn đúng theo file chữ kí  <add
key="XML_CERT_SIGNATURE_PATH" value="assets\cert\21_bv_yhct_bca\certname.pfx" />

CERT_SIGNATURE_PASSWORD theo pass đơn vị gửi file chữ kí số bthg 12345678

BE: D:\his\api\web.config chỉnh thành true

ALLOW_ESIGN_SELF

AUTO_DSIGN_FLAG_00000000-0000-4000-0000-000000000000

ESIGN_FLAG_00000000-0000-4000-0000-000000000000

B3: vào D:\his\front\asset\config.prog chỉnh thành true

FE:

EMR_ALLOW_SIGN_REPORT_00000000-0000-4000-0000-000000000000

EMR_ALLOW_AUTO_SIGNATURE_INFO_00000000-0000-4000-0000-000000000000

EMR_ALLOW_AUTO_PATIENT_SIGNATURE_00000000-0000-4000-0000-000000000000

B4: chỉnh hết các template docx vào thư mục D:\his\api\DocxTemplates\DigitalSign\yhctbca, các chữ kí
thêm hậu tố emr và bỏ khoảng trắng

B5: print_name_l bảng employeee, cccd.pfx lấy cccd trong bảng person, pass: theo dạng file lz thường
12345678 thành IwJgzALArAbA7ADiA

gán vào bảng employee_facility_mapping

select esign_cert_pfx_display, esign_cert_pfx_name, esign_cert_pfx_pass, * from
employee_facility_mapping;

Nếu là chữ kí cơ sở thì sẽ để tên file là id_cơ sở

![Trang 1 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p001.jpg)

## Trang gốc 2



B6: thành công tải pdf foxit đọc chữ kí số có xanh xanh ở chữ kí là thành công

    2. Cấu hình gói khám

        2.1. TẠO DANH MỤC GÓI KHÁM

Menu:Quản lý gói khám/ Danh mục gói khám

(Tạo 1 lần dùng được cho nhiều khách hàng)

![Trang 2 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p002.jpg)

## Trang gốc 3

> Trang ít hoặc không có lớp chữ; xem hình gốc.

(Không trích xuất được chữ từ trang này.)

![Trang 3 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p003.jpg)

## Trang gốc 4



Chú ý: Trong gói khám cần có dịch vụ được cấu hình tích vào ô “Khám sức khỏe tổng quát” thì tên
khách hàng mới hiển thị ở màn hình “Quản lý giấy khám sức khỏe”

![Trang 4 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p004.jpg)

## Trang gốc 5



2.2.TIẾP NHẬN KHÁCH HÀNG, CHỈ ĐỊNH DỊCH VỤ LẺ, THU TIỀN

Menu: Tiếp nhận/ Tiếp nhận

![Trang 5 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p005.jpg)

## Trang gốc 6



Sau khi BN khám bệnh và thực hiện các dịch vụ cận lâm sàng xong thì chuyển sang mục 3

                2.3. QUẢN LÝ GIẤY KHÁM SỨC KHỎE

Menu: Tiếp nhận/ Quản lý giấy KSK





Chú ý: Nếu Loại giấy KSK không phải là “Lái xe” thì dừng ở bước 3 là xong.

![Trang 6 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p006.jpg)

## Trang gốc 7



Chú ý: Đối với Loại KSK lái xe thì trước khi đẩy cổng đơn vị cần thêm CKS lên cổng Bảo hiểm

Link hướng dẫn

https://docs.google.com/document/d/1g8frRZEATkgp6zbIgp58-
VbfEgQKnb2T/edit?usp=sharing&ouid=114821326537322476793&rtpof=true&sd=true





Chứng thư số thì paste vào đây

![Trang 7 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p007.jpg)

## Trang gốc 8



3. Cấu hình ký số
    1. Mật khẩu (mã hóa) chữ ký số: facility.cert_password
    2. Chữ ký số tại thư mục XML_CERT_SIGNATURE_PATH (Core:
    assets\cert\thu_muc_don_vi\certname.pfx)
    3. Phân quyền màn hình -> tên quyền ký số (quyền cơ bản)
   Tác vụ Ký số & đẩy cổng BH (Giấy KSK lái xe chưa ký số)

![Trang 8 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p008.jpg)

## Trang gốc 9

> Trang ít hoặc không có lớp chữ; xem hình gốc.

(Không trích xuất được chữ từ trang này.)

![Trang 9 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p009.jpg)

## Trang gốc 10



4.  Checklog bảng table
 -   Select * from bhvn_ct70
 -   D:\his\core\_logs\

![Trang 10 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p010.jpg)

## Trang gốc 11

> Trang ít hoặc không có lớp chữ; xem hình gốc.

(Không trích xuất được chữ từ trang này.)

![Trang 11 – Cấu hình ký số khám sức khỏe lái xe](IMG_68-cau-hinh-ky-so-kham-suc-khoe-lai-xe_p011.jpg)
