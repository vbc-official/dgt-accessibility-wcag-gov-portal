import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
