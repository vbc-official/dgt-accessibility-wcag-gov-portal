---
name: dgt-accessibility-wcag-gov-portal
description: >-
  Kích hoạt khi: Xây dựng hoặc nâng cấp Cổng thông tin điện tử cơ quan nhà nước, dịch vụ công trực tuyến, ngân hàng số hoặc nền tảng phục vụ đại chúng. Đánh giá và kiểm chuẩn khả năng tiếp cận (Accessibility) của website, cổng thông tin điện tử và ứng dụng công cộng theo tiêu chuẩn WCAG 2.1/2.2 (mức A và AA), đáp ứng yêu cầu hỗ trợ người khuyết tật và quy chuẩn cổng thông tin nhà nước. Đầu ra: Báo cáo kiểm toán khả năng tiếp cận WCAG 2.1/2.2 (Level A & AA) chi tiết theo từng trang/màn hình.
---

# Kiểm tra khả năng tiếp cận giao diện web/app theo chuẩn WCAG

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Repository:** `vbc-official/dgt-accessibility-wcag-gov-portal`

## 1. Khi nào kích hoạt
- Xây dựng hoặc nâng cấp Cổng thông tin điện tử cơ quan nhà nước, dịch vụ công trực tuyến, ngân hàng số hoặc nền tảng phục vụ đại chúng.
- Cần rà soát tuân thủ quy định hỗ trợ người khuyết tật tiếp cận công nghệ thông tin và chuẩn quốc tế WCAG 2.1/2.2 Level AA.
- Kiểm tra tự động và thủ công giao diện web/app trước khi nghiệm thu dự án chuyển đổi số.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Tiêu chuẩn quốc tế WCAG 2.1 / 2.2 (Web Content Accessibility Guidelines) do W3C ban hành - mức độ A và AA.
- Nghị định 42/2022/NĐ-CP và quy chuẩn kỹ thuật về cung cấp thông tin và dịch vụ công trực tuyến hỗ trợ người khuyết tật tiếp cận.
- Luật Người khuyết tật và Luật Bảo vệ quyền lợi người tiêu dùng 2023 (bảo vệ nhóm người tiêu dùng dễ bị tổn thương).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **URL hoặc bộ màn hình App** | Các trang trọng yếu: Trang chủ, Đăng nhập, Tìm kiếm, Biểu mẫu nộp hồ sơ/đặt hàng, Thanh toán. |
| **Mục tiêu tuân thủ WCAG** | Mức độ A (tối thiểu) hay AA (khuyến nghị chuẩn cho cổng dịch vụ công và doanh nghiệp lớn). |
| **Bộ công cụ kiểm thử** | Kết quả quét từ Lighthouse/Axe DevTools/WAVE và kiểm thử trình đọc màn hình (NVDA/VoiceOver). |
| **Design System / UI Kit** | Bảng màu thương hiệu, font chữ, kích thước nút bấm và cấu trúc thành phần (component) hiện hành. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra nguyên tắc Nhận biết được (Perceivable)
  - Đảm bảo mọi hình ảnh thông tin đều có thuộc tính alt mô tả chính xác; video có phụ đề hoặc mô tả âm thanh.
  - Kiểm tra độ tương phản màu (Color Contrast): Văn bản thường đạt tối thiểu 4.5:1, văn bản lớn (từ 18pt hoặc 14pt đậm) đạt tối thiểu 3:1.

### Bước 2: Kiểm tra nguyên tắc Vận hành được (Operable)
  - Kiểm thử điều hướng 100% bằng bàn phím (Tab, Shift+Tab, Enter, Esc) không bị kẹt bẫy bàn phím (Keyboard Trap) và luôn thấy vòng sáng Focus rõ ràng.
  - Đảm bảo người dùng có thể tạm dừng/tắt các banner trượt tự động và không có nội dung nhấp nháy quá 3 lần/giây.

### Bước 3: Kiểm tra nguyên tắc Dễ hiểu (Understandable)
  - Khai báo đúng ngôn ngữ trang (<html lang='vi'>), nhãn (label) gắn liền với từng ô nhập liệu (input) thay vì chỉ dùng chữ gợi ý bên trong ô.
  - Thông báo lỗi biểu mẫu rõ ràng bằng văn bản cụ thể (không chỉ tô viền đỏ) và gợi ý cách sửa lỗi.

### Bước 4: Kiểm tra nguyên tắc Vững chắc (Robust) với Screen Reader
  - Sử dụng thẻ HTML ngữ nghĩa chuẩn (header, nav, main, button, h1-h6 theo thứ tự) và thuộc tính ARIA hợp lệ.
  - Kiểm thử đọc thực tế bằng trình đọc màn hình (NVDA trên Windows hoặc VoiceOver trên macOS/iOS) cho luồng chính.

### Bước 5: Lập báo cáo lỗi WCAG và hướng dẫn khắc phục cho Dev/UI
  - Phân loại lỗi theo mức độ nghiêm trọng (Critical, Major, Minor) gắn mã tiêu chí WCAG tương ứng (ví dụ: 1.4.3 Contrast, 2.1.1 Keyboard).
  - Đề xuất mã code sửa lỗi cụ thể và công bố Tuyên bố khả năng tiếp cận (Accessibility Statement) trên website.

## 5. Công thức & Quy tắc kiểm soát
- Tỷ lệ tương phản chữ thường (WCAG AA - 1.4.3): Tỷ lệ tương phản >= 4.5 : 1 giữa màu chữ và màu nền.
- Tỷ lệ tương phản chữ lớn & thành phần UI (WCAG AA - 1.4.11): Tỷ lệ tương phản >= 3.0 : 1.
- Kích thước vùng chạm (WCAG 2.2 - 2.5.8): Vùng bấm tối thiểu 24x24 CSS px (khuyến nghị 44x44 px trên di động).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Dùng thẻ <div> hoặc <span> gắn sự kiện onClick làm nút bấm thay vì thẻ <button>, khiến người dùng bàn phím và trình đọc màn hình không tương tác được.
- [!] Chỉ dùng màu sắc (đỏ/xanh) để báo trạng thái lỗi mà không có biểu tượng hoặc chữ mô tả kèm theo.
- [!] Ẩn viền focus (outline: none) trong CSS làm người điều hướng bằng phím Tab không biết mình đang đứng ở đâu trên trang.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo kiểm toán khả năng tiếp cận WCAG 2.1/2.2 (Level A & AA) chi tiết theo từng trang/màn hình.
- [ ] Bảng đối chiếu độ tương phản màu (Color Contrast Matrix) cho Design System.
- [ ] Danh sách lỗi HTML/ARIA/Keyboard kèm đoạn mã mẫu đề xuất sửa cho đội Frontend.
- [ ] Mẫu Tuyên bố khả năng tiếp cận (Accessibility Statement) đăng tải ở chân trang.
