#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="101"
SKILL_SLUG="ctr-nd30-official-dispatch"
REPO_URL="https://github.com/vbc-official/ctr-nd30-official-dispatch.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Cơ quan/Doanh nghiệp ban hành" "Tên đầy đủ, cơ quan chủ quản (nếu có), địa chỉ, mã số thuế."
  printf '  - %s: %s\n' "Số và ký hiệu văn bản" "Số thứ tự công văn, năm ban hành, viết tắt tên doanh nghiệp/bộ phận (ví dụ: 15/CV-ABC)."
  printf '  - %s: %s\n' "Cơ quan/Đơn vị nhận" "Tên chính xác cơ quan nhà nước, phòng ban hoặc doanh nghiệp nhận công văn."
  printf '  - %s: %s\n' "Trích yếu nội dung" "Tóm tắt ngắn gọn mục đích công văn dưới dòng 'V/v:' (tối đa 1-2 dòng)."
  printf '  - %s: %s\n' "Nội dung chi tiết & Đề xuất" "Bối cảnh, căn cứ pháp lý/thực tế, nội dung trình bày và kiến nghị cụ thể."
  printf '  - %s: %s\n' "Người ký & Chức danh" "Họ tên, chức vụ người có thẩm quyền (Đại diện theo pháp luật hoặc người được ủy quyền KT./TL.)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản thảo Công văn hoàn chỉnh đúng bố cục 2 cột phần đầu và cấu trúc 3 phần nội dung."
  printf '%s\n' "2. [ ] Thông số định dạng chuẩn A4, Times New Roman 13-14pt, lề chuẩn NĐ 30/2020/NĐ-CP."
  printf '%s\n' "3. [ ] Danh mục Nơi nhận đầy đủ, đúng thứ tự lưu trữ (VT, bộ phận chuyên môn)."
  printf '%s\n' "4. [ ] Xác nhận không có lỗi chính tả, sai tên cơ quan nhận hoặc thiếu căn cứ trích dẫn."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
