# Tara Maison – Mỹ Đình · Hà Biên Thùy

Trang giới thiệu dự án căn hộ **Tara Maison** (Mỹ Đình, Nam Từ Liêm, Hà Nội) để gửi khách: bảng giá theo loại căn, phiếu tính giá các phương án thanh toán / vay, ảnh layout và vị trí căn trên tòa tháp, tiện ích, hạ tầng và bản đồ khu vực.

Trang đang chạy: https://claude.ai/artifact/E7tKDBkYuJ9MoA5acGsGMp

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `site/` | Trang web: `index.html`, ảnh đại diện `avatar.webp` (nền kem ngà) và 84 ảnh trong `site/img/` |
| `qr/` | Thẻ QR cá nhân hóa dẫn tới trang, mẫu phiếu và script tạo QR `qrp.py` |
| `assets/` | Ảnh đại diện gốc (nền đen) để chỉnh sửa lại khi cần |

## Xem trên máy

Mở `site/index.html` bằng trình duyệt. Tính năng ghi nhớ lần xem gần nhất vào tài khoản chỉ chạy khi trang mở trên Claude; mở trên máy thì trang vẫn nhớ bằng bộ nhớ trình duyệt.

## Tạo lại thẻ QR

```bash
pip install segno pillow
python3 qr/qrp.py
```

## Lưu ý

Giá, chính sách và tiến độ trên trang mang tính tham khảo theo thời điểm cập nhật. Vị trí căn trên ảnh phối cảnh tòa tháp là vị trí tương đối.
