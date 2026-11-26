# Kho tài liệu dự án bất động sản

Đây là nơi skill edit video tra cứu **số liệu đúng** và **tài liệu gốc đúng** khi làm video về một dự án. Mỗi dự án là một thư mục riêng.

## Nguyên tắc

1. **Git chỉ giữ chữ và dữ liệu**: hồ sơ, số liệu, danh mục tài nguyên kèm link. Repo đang public, nên file gốc (ảnh, PDF, video) để trên Google Drive và **không commit**.
2. **Một nguồn sự thật**: mọi con số đưa lên màn hình (caption, card, kinetic text) phải lấy từ `du-an.json` của dự án. Mục có `trang_thai: "can_kiem_chung"` thì **không được dùng**.
3. **Ghi nguồn và ngày** cho từng số liệu. Khi chủ đầu tư ra tài liệu mới, sửa `du-an.json` trước, sau đó mới sửa `ho-so.md`.
4. Không đưa lên git: số định danh, CCCD, số điện thoại hay thông tin cá nhân; chính sách nội bộ dành cho chuyên viên; bảng hoa hồng.

## Cấu trúc

```
du-an/
├── README.md                 ← file này
├── _mau-du-an/               ← khung để copy khi thêm dự án mới
└── <slug-du-an>/             ← vd. happy-one-elite, vinhomes-hoc-mon
    ├── README.md             ← tổng quan 1 trang + chỉ mục
    ├── ho-so.md              ← hồ sơ chi tiết cho người đọc
    ├── du-an.json            ← số liệu cho máy đọc (nguồn, trạng thái, được nói / không được nói)
    ├── tai-nguyen.json       ← danh mục file gốc trên Drive: nhóm, tag, link, có được chiếu lên video không
    ├── nguon.md              ← link báo chí và văn bản tham khảo
    ├── kich-ban/             ← kịch bản nội dung, trả lời nhanh Zalo, hook video
    └── tep-goc/              ← (KHÔNG commit) nơi tải file từ Drive về khi edit
```

**Các nhóm tài nguyên** (trường `nhom` trong `tai-nguyen.json`):

| Nhóm | Nội dung |
|---|---|
| `00-tong` | Thư mục gốc của chủ đầu tư hoặc đại lý |
| `01-phap-ly` | Quyết định, giấy chứng nhận, quy hoạch, giấy phép |
| `02-chinh-sach` | Chính sách bán hàng, phiếu tính giá |
| `03-mat-bang` | Mặt bằng tầng, mặt bằng căn, leaflet |
| `04-phoi-canh` | Phối cảnh tổng thể, phối cảnh tiện ích |
| `05-tien-ich-ky-thuat` | Q&A, thông số kỹ thuật, tiêu chuẩn bàn giao |
| `06-vi-tri-ban-do` | Bản đồ vị trí, liên kết vùng, VR 360, Google Maps |
| `07-thuong-hieu` | Logo, ấn phẩm, bài đăng mẫu |
| `08-video-media` | TVC, flycam, ảnh và video thực tế |
| `09-dao-tao` | Slide và ghi âm đào tạo |
| `10-ho-so-noi-bo` | Bản tổng hợp của Hào |

Giá trị của `dung_cho_video`:
- `duoc`: đưa lên video được.
- `che-thong-tin`: chỉ chiếu sau khi che thông tin cá nhân.
- `khong`: tài liệu nội bộ hoặc chỉ dùng để lấy số liệu, không chiếu.

## Kho file gốc trên Google Drive

Mỗi dự án có một thư mục trong `KHO-EDIT/20_DU-AN/<slug>` (Drive của Hào), dùng chung bộ thư mục đánh số 00–99 như `hoc-mon`. Mục lục là file `<MÃ>_MUC-LUC` trong `00_HO-SO-DU-AN`, gồm 5 tab: HUONG-DAN, TAI-LIEU (mã TL), DU-KIEN (mã DK), CANH-QUAY (mã HA), TU-KHOA. Số liệu trong `du-an.json` và tab DU-KIEN phải khớp nhau.

## Tra cứu nhanh

```bash
python3 scripts/du_an.py ds                                  # danh sách dự án
python3 scripts/du_an.py tim happy-one-elite ho-boi          # tìm tài nguyên và số liệu theo từ khóa
python3 scripts/du_an.py so-lieu happy-one-elite tien_ich    # in một mục số liệu kèm nguồn và trạng thái
python3 scripts/du_an.py video happy-one-elite               # những câu được nói / không được nói trên video
python3 scripts/du_an.py kiem-tra                            # kiểm tra cấu trúc mọi dự án
```

## Thêm dự án mới

1. `cp -r du-an/_mau-du-an du-an/<slug>`. Slug viết thường, không dấu, nối bằng gạch ngang.
2. Điền `du-an.json` và `tai-nguyen.json` từ tài liệu chủ đầu tư. Mỗi số liệu phải có nguồn và trạng thái.
3. Viết `ho-so.md`, rồi chạy `python3 scripts/du_an.py kiem-tra`.
4. Commit và push lên `main`.
