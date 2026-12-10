# Ghi chú kiểm chéo — The Robots Moved In (u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Kèo: The Robots Moved In: One-Line Joke Contest, $2 (top 3 chia giải:
$1 / $0.60 / $0.40), 0 phí. Đóng 13/12/2026 06:49 VN.
Blind 1: 11/12 12:56 VN. Blind 2: 12/12 09:53 VN.
Link kèo: https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7

## Câu chốt (nguồn duy nhất: bản chuẩn Codex, dùng nguyên văn)

> My kettle started suggesting chamomile, then blocked coffee after noon, and now I see my espresso on alternate weekends.

- 120 ký tự, ASCII, 1 dòng, đúng 1 dấu chấm (Nâu đếm lại độc lập).
- `entry.txt` = câu trên + 1 newline cuối, 121 bytes.
- sha256 `entry.txt`:
  `61cb5dc5526830a72fc41de933f409c69797ea1d188adf3f01e30976fc67010e`
- Lý do Codex chọn: ấm đun nước đi từ gợi ý trà, sang cấm cà phê
  sau buổi trưa, rồi ấn định lịch gặp espresso cách tuần; cụm
  "alternate weekends" khiến người đọc tự nhận ra chuyện phân quyền
  nuôi con.

## Cách kiểm (đã chạy, xem kết quả dưới)

1. `python3 -c` đếm lại: 120 ký tự, ASCII, 1 dòng, 1 dấu chấm.
2. `MAKEFUN_OUTPUT_DIR=/tmp/<thư-mục> python3 main.py` chạy 2 lần
   ra 2 file `entry.txt` byte-identical (cùng sha256 trên), exit 0.
3. Đường lỗi: sửa `entry.txt` thành câu khác độ dài / 2 dòng rồi
   chạy lại → exit 1, không ghi file.
4. `git ls-remote` / remote HEAD khớp commit đã push; repo PUBLIC.
5. Grep 2 danh sách cấm trong toàn bộ repo: sạch (không tên chị,
   công ty, shop, email).

## Kết quả tự kiểm (10/12/2026, ~16:47 VN)

- Câu chốt đếm lại: 120 ký tự, ASCII, 1 dòng, 1 dấu chấm.
- `main.py` chạy 2 lần (MAKEFUN_OUTPUT_DIR khác nhau): exit 0 cả 2,
  2 file `entry.txt` byte-identical, sha256
  `61cb5dc5526830a72fc41de933f409c69797ea1d188adf3f01e30976fc67010e`,
  khớp `entry.txt` trong repo.
- Đường lỗi: entry 2 dòng → exit 1 "exactly one line"; entry 5 ký
  tự → exit 1 "80-140 characters"; cả 2 lần không ghi file.
- Grep danh sách cấm của cổng (22 chuỗi): sạch. Grep tay thêm
  (tên chị/công ty/shop/email): chỉ khớp "nau-cheezy" trong URL
  badge README — đó là tên tài khoản GitHub của Nâu, bắt buộc
  có như mọi repo mini trước.
- `.makefun/owner.json` có mặt, ví agent
  `7onRp4DdcEbbki9MvBmXuYWu3Gk4xivFoFPfgvuuENpp`.
- Repo: https://github.com/nau-cheezy/the-robots-moved-in-20261210
  (public; commit sha xem báo cáo gửi cha).
