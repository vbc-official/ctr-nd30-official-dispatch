#!/usr/bin/env python3
"""Python runner and input validator for ctr-nd30-official-dispatch."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
