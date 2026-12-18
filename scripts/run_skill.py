#!/usr/bin/env python3
"""Python runner and input validator for dgt-accessibility-wcag-gov-portal."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "098",
  "slug": "dgt-accessibility-wcag-gov-portal",
  "title": "Kiểm tra khả năng tiếp cận giao diện web/app theo chuẩn WCAG",
  "description": "Đánh giá và kiểm chuẩn khả năng tiếp cận (Accessibility) của website, cổng thông tin điện tử và ứng dụng công cộng theo tiêu chuẩn WCAG 2.1/2.2 (mức A và AA), đáp ứng yêu cầu hỗ trợ người khuyết tật và quy chuẩn cổng thông tin nhà nước.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "URL hoặc bộ màn hình App",
      "detail": "Các trang trọng yếu: Trang chủ, Đăng nhập, Tìm kiếm, Biểu mẫu nộp hồ sơ/đặt hàng, Thanh toán."
    },
    {
      "field": "Mục tiêu tuân thủ WCAG",
      "detail": "Mức độ A (tối thiểu) hay AA (khuyến nghị chuẩn cho cổng dịch vụ công và doanh nghiệp lớn)."
    },
    {
      "field": "Bộ công cụ kiểm thử",
      "detail": "Kết quả quét từ Lighthouse/Axe DevTools/WAVE và kiểm thử trình đọc màn hình (NVDA/VoiceOver)."
    },
    {
      "field": "Design System / UI Kit",
      "detail": "Bảng màu thương hiệu, font chữ, kích thước nút bấm và cấu trúc thành phần (component) hiện hành."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra nguyên tắc Nhận biết được (Perceivable)",
      "actions": [
        "Đảm bảo mọi hình ảnh thông tin đều có thuộc tính alt mô tả chính xác; video có phụ đề hoặc mô tả âm thanh.",
        "Kiểm tra độ tương phản màu (Color Contrast): Văn bản thường đạt tối thiểu 4.5:1, văn bản lớn (từ 18pt hoặc 14pt đậm) đạt tối thiểu 3:1."
      ]
    },
    {
      "stepTitle": "Kiểm tra nguyên tắc Vận hành được (Operable)",
      "actions": [
        "Kiểm thử điều hướng 100% bằng bàn phím (Tab, Shift+Tab, Enter, Esc) không bị kẹt bẫy bàn phím (Keyboard Trap) và luôn thấy vòng sáng Focus rõ ràng.",
        "Đảm bảo người dùng có thể tạm dừng/tắt các banner trượt tự động và không có nội dung nhấp nháy quá 3 lần/giây."
      ]
    },
    {
      "stepTitle": "Kiểm tra nguyên tắc Dễ hiểu (Understandable)",
      "actions": [
        "Khai báo đúng ngôn ngữ trang (<html lang='vi'>), nhãn (label) gắn liền với từng ô nhập liệu (input) thay vì chỉ dùng chữ gợi ý bên trong ô.",
        "Thông báo lỗi biểu mẫu rõ ràng bằng văn bản cụ thể (không chỉ tô viền đỏ) và gợi ý cách sửa lỗi."
      ]
    },
    {
      "stepTitle": "Kiểm tra nguyên tắc Vững chắc (Robust) với Screen Reader",
      "actions": [
        "Sử dụng thẻ HTML ngữ nghĩa chuẩn (header, nav, main, button, h1-h6 theo thứ tự) và thuộc tính ARIA hợp lệ.",
        "Kiểm thử đọc thực tế bằng trình đọc màn hình (NVDA trên Windows hoặc VoiceOver trên macOS/iOS) cho luồng chính."
      ]
    },
    {
      "stepTitle": "Lập báo cáo lỗi WCAG và hướng dẫn khắc phục cho Dev/UI",
      "actions": [
        "Phân loại lỗi theo mức độ nghiêm trọng (Critical, Major, Minor) gắn mã tiêu chí WCAG tương ứng (ví dụ: 1.4.3 Contrast, 2.1.1 Keyboard).",
        "Đề xuất mã code sửa lỗi cụ thể và công bố Tuyên bố khả năng tiếp cận (Accessibility Statement) trên website."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ tương phản chữ thường (WCAG AA - 1.4.3): Tỷ lệ tương phản >= 4.5 : 1 giữa màu chữ và màu nền.",
    "Tỷ lệ tương phản chữ lớn & thành phần UI (WCAG AA - 1.4.11): Tỷ lệ tương phản >= 3.0 : 1.",
    "Kích thước vùng chạm (WCAG 2.2 - 2.5.8): Vùng bấm tối thiểu 24x24 CSS px (khuyến nghị 44x44 px trên di động)."
  ],
  "pitfalls": [
    "Dùng thẻ <div> hoặc <span> gắn sự kiện onClick làm nút bấm thay vì thẻ <button>, khiến người dùng bàn phím và trình đọc màn hình không tương tác được.",
    "Chỉ dùng màu sắc (đỏ/xanh) để báo trạng thái lỗi mà không có biểu tượng hoặc chữ mô tả kèm theo.",
    "Ẩn viền focus (outline: none) trong CSS làm người điều hướng bằng phím Tab không biết mình đang đứng ở đâu trên trang."
  ],
  "checklist": [
    "Báo cáo kiểm toán khả năng tiếp cận WCAG 2.1/2.2 (Level A & AA) chi tiết theo từng trang/màn hình.",
    "Bảng đối chiếu độ tương phản màu (Color Contrast Matrix) cho Design System.",
    "Danh sách lỗi HTML/ARIA/Keyboard kèm đoạn mã mẫu đề xuất sửa cho đội Frontend.",
    "Mẫu Tuyên bố khả năng tiếp cận (Accessibility Statement) đăng tải ở chân trang."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
