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
  "id": "101",
  "slug": "ctr-nd30-official-dispatch",
  "title": "Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP",
  "description": "Hướng dẫn soạn thảo Công văn hành chính giao dịch với cơ quan nhà nước, đối tác hoặc nội bộ doanh nghiệp tuân thủ chặt chẽ thể thức, kỹ thuật trình bày và thẩm quyền ký theo Nghị định 30/2020/NĐ-CP.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Cơ quan/Doanh nghiệp ban hành",
      "detail": "Tên đầy đủ, cơ quan chủ quản (nếu có), địa chỉ, mã số thuế."
    },
    {
      "field": "Số và ký hiệu văn bản",
      "detail": "Số thứ tự công văn, năm ban hành, viết tắt tên doanh nghiệp/bộ phận (ví dụ: 15/CV-ABC)."
    },
    {
      "field": "Cơ quan/Đơn vị nhận",
      "detail": "Tên chính xác cơ quan nhà nước, phòng ban hoặc doanh nghiệp nhận công văn."
    },
    {
      "field": "Trích yếu nội dung",
      "detail": "Tóm tắt ngắn gọn mục đích công văn dưới dòng 'V/v:' (tối đa 1-2 dòng)."
    },
    {
      "field": "Nội dung chi tiết & Đề xuất",
      "detail": "Bối cảnh, căn cứ pháp lý/thực tế, nội dung trình bày và kiến nghị cụ thể."
    },
    {
      "field": "Người ký & Chức danh",
      "detail": "Họ tên, chức vụ người có thẩm quyền (Đại diện theo pháp luật hoặc người được ủy quyền KT./TL.)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định loại công văn và thẩm quyền ký",
      "actions": [
        "Phân loại công văn (giải trình, đề nghị, phúc đáp, thông báo, đôn đốc) để chọn văn phong hành chính phù hợp.",
        "Xác định người ký: Người đại diện theo pháp luật ký trực tiếp, hoặc cấp phó/trưởng phòng ký thay (KT.) / thừa lệnh (TL.) theo quy chế."
      ]
    },
    {
      "stepTitle": "Thiết lập phần đầu trang chuẩn Phụ lục I NĐ 30/2020",
      "actions": [
        "Trình bày Quốc hiệu 'CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM' (in hoa, đậm, cỡ 12-13) và Tiêu ngữ 'Độc lập - Tự do - Hạnh phúc' (đậm, cỡ 13-14, có gạch ngang liền bên dưới).",
        "Trình bày tên cơ quan/doanh nghiệp ban hành bên trái, số và ký hiệu công văn bên dưới, địa danh và ngày tháng năm bên phải (số ngày < 10 và tháng 1-2 thêm số 0)."
      ]
    },
    {
      "stepTitle": "Soạn thảo Trích yếu và Phần Kính gửi",
      "actions": [
        "Ghi dòng trích yếu 'V/v ...' ngay dưới số ký hiệu văn bản, cỡ chữ 12-13, đứng thường.",
        "Trình bày mục 'Kính gửi:' căn giữa hoặc lùi đầu dòng tùy số lượng nơi nhận (1 nơi nhận căn giữa, từ 2 nơi nhận trở lên xuống dòng gạch đầu dòng)."
      ]
    },
    {
      "stepTitle": "Viết nội dung chính theo cấu trúc 3 phần mạch lạc",
      "actions": [
        "Mở đầu: Nêu căn cứ văn bản liên quan, hợp đồng hoặc bối cảnh phát sinh sự việc.",
        "Nội dung chính: Trình bày sự kiện, số liệu khách quan, lý do hợp pháp và lập luận rõ ràng.",
        "Kết thúc: Đưa ra đề nghị, kiến nghị cụ thể kèm thời hạn phản hồi mong muốn và lời cảm ơn trang trọng."
      ]
    },
    {
      "stepTitle": "Hoàn thiện phần Nơi nhận, Chữ ký và Kiểm tra kỹ thuật",
      "actions": [
        "Liệt kê 'Nơi nhận:' bên trái (cỡ 11), gồm: Như trên, Ban Giám đốc (để b/c), Lưu: VT, [Mã bộ phận].",
        "Rà soát lề trang (trên 20-25mm, dưới 20-25mm, trái 30-35mm, phải 15-20mm), cỡ chữ nội dung 13-14 Times New Roman, căn đều hai bên."
      ]
    }
  ],
  "rules": [
    "Ký hiệu công văn doanh nghiệp: [Số]/[Viết tắt loại VB]-[Tên viết tắt DN] hoặc [Số]/[Tên DN]-[Bộ phận] (ví dụ: 08/2026/CV-VBC).",
    "Quy tắc ghi ngày tháng: Ngày từ 01 đến 09 và tháng 01, 02 phải có số 0 đứng trước theo Phụ lục I NĐ 30/2020/NĐ-CP.",
    "Khoảng cách đoạn (Spacing): Trước/sau đoạn tối thiểu 6pt, giãn dòng (Line spacing) từ single đến 1.5 lines."
  ],
  "pitfalls": [
    "Quên dấu gạch ngang dưới Tiêu ngữ hoặc dùng dấu gạch nối ngắn không hết chiều dài dòng Tiêu ngữ.",
    "Ghi chức danh người ký sai thẩm quyền (dùng KT. khi không phải cấp phó hoặc thiếu văn bản ủy quyền).",
    "Đặt cụm từ 'CÔNG VĂN' làm tên loại văn bản (theo NĐ 30/2020, công văn không ghi tên loại văn bản ở giữa trang, chỉ có V/v)."
  ],
  "checklist": [
    "Bản thảo Công văn hoàn chỉnh đúng bố cục 2 cột phần đầu và cấu trúc 3 phần nội dung.",
    "Thông số định dạng chuẩn A4, Times New Roman 13-14pt, lề chuẩn NĐ 30/2020/NĐ-CP.",
    "Danh mục Nơi nhận đầy đủ, đúng thứ tự lưu trữ (VT, bộ phận chuyên môn).",
    "Xác nhận không có lỗi chính tả, sai tên cơ quan nhận hoặc thiếu căn cứ trích dẫn."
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
