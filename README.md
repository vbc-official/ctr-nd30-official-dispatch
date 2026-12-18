# Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-nd30-official-dispatch` | **Giấy phép:** MIT

Hướng dẫn soạn thảo Công văn hành chính giao dịch với cơ quan nhà nước, đối tác hoặc nội bộ doanh nghiệp tuân thủ chặt chẽ thể thức, kỹ thuật trình bày và thẩm quyền ký theo Nghị định 30/2020/NĐ-CP.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 6 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp cần gửi công văn giải trình, đề nghị, kiến nghị hoặc phúc đáp tới cơ quan thuế, sở ban ngành, UBND.
- Ban giám đốc cần phát hành công văn thông báo chính thức tới đối tác, khách hàng hoặc nhà cung cấp.
- Bộ phận hành chính cần chuẩn hóa mẫu công văn nội bộ đúng quy chuẩn văn thư lưu trữ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-nd30-official-dispatch` để thực hiện: Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 30/2020/NĐ-CP ngày 05/03/2020 của Chính phủ về công tác văn thư (Phụ lục I, II, III).
- Quy chuẩn kỹ thuật trình bày văn bản hành chính trên khổ giấy A4, phông chữ Times New Roman.
- Quy chế văn thư, lưu trữ và phân quyền ký ban hành văn bản nội bộ của doanh nghiệp.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ quan/Doanh nghiệp ban hành** | Tên đầy đủ, cơ quan chủ quản (nếu có), địa chỉ, mã số thuế. |
| **Số và ký hiệu văn bản** | Số thứ tự công văn, năm ban hành, viết tắt tên doanh nghiệp/bộ phận (ví dụ: 15/CV-ABC). |
| **Cơ quan/Đơn vị nhận** | Tên chính xác cơ quan nhà nước, phòng ban hoặc doanh nghiệp nhận công văn. |
| **Trích yếu nội dung** | Tóm tắt ngắn gọn mục đích công văn dưới dòng 'V/v:' (tối đa 1-2 dòng). |
| **Nội dung chi tiết & Đề xuất** | Bối cảnh, căn cứ pháp lý/thực tế, nội dung trình bày và kiến nghị cụ thể. |
| **Người ký & Chức danh** | Họ tên, chức vụ người có thẩm quyền (Đại diện theo pháp luật hoặc người được ủy quyền KT./TL.). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Cơ quan/Doanh nghiệp ban hành": "<Tên đầy đủ, cơ quan chủ quản (nếu có), địa chỉ, >",
  "Số và ký hiệu văn bản": "<Số thứ tự công văn, năm ban hành, viết tắt tên d>",
  "Cơ quan/Đơn vị nhận": "<Tên chính xác cơ quan nhà nước, phòng ban hoặc d>",
  "Trích yếu nội dung": "<Tóm tắt ngắn gọn mục đích công văn dưới dòng 'V/>",
  "Nội dung chi tiết & Đề xuất": "<Bối cảnh, căn cứ pháp lý/thực tế, nội dung trình>",
  "Người ký & Chức danh": "<Họ tên, chức vụ người có thẩm quyền (Đại diện th>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định loại công văn và thẩm quyền ký
  - Phân loại công văn (giải trình, đề nghị, phúc đáp, thông báo, đôn đốc) để chọn văn phong hành chính phù hợp.
  - Xác định người ký: Người đại diện theo pháp luật ký trực tiếp, hoặc cấp phó/trưởng phòng ký thay (KT.) / thừa lệnh (TL.) theo quy chế.

### Bước 2: Thiết lập phần đầu trang chuẩn Phụ lục I NĐ 30/2020
  - Trình bày Quốc hiệu 'CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM' (in hoa, đậm, cỡ 12-13) và Tiêu ngữ 'Độc lập - Tự do - Hạnh phúc' (đậm, cỡ 13-14, có gạch ngang liền bên dưới).
  - Trình bày tên cơ quan/doanh nghiệp ban hành bên trái, số và ký hiệu công văn bên dưới, địa danh và ngày tháng năm bên phải (số ngày < 10 và tháng 1-2 thêm số 0).

### Bước 3: Soạn thảo Trích yếu và Phần Kính gửi
  - Ghi dòng trích yếu 'V/v ...' ngay dưới số ký hiệu văn bản, cỡ chữ 12-13, đứng thường.
  - Trình bày mục 'Kính gửi:' căn giữa hoặc lùi đầu dòng tùy số lượng nơi nhận (1 nơi nhận căn giữa, từ 2 nơi nhận trở lên xuống dòng gạch đầu dòng).

### Bước 4: Viết nội dung chính theo cấu trúc 3 phần mạch lạc
  - Mở đầu: Nêu căn cứ văn bản liên quan, hợp đồng hoặc bối cảnh phát sinh sự việc.
  - Nội dung chính: Trình bày sự kiện, số liệu khách quan, lý do hợp pháp và lập luận rõ ràng.
  - Kết thúc: Đưa ra đề nghị, kiến nghị cụ thể kèm thời hạn phản hồi mong muốn và lời cảm ơn trang trọng.

### Bước 5: Hoàn thiện phần Nơi nhận, Chữ ký và Kiểm tra kỹ thuật
  - Liệt kê 'Nơi nhận:' bên trái (cỡ 11), gồm: Như trên, Ban Giám đốc (để b/c), Lưu: VT, [Mã bộ phận].
  - Rà soát lề trang (trên 20-25mm, dưới 20-25mm, trái 30-35mm, phải 15-20mm), cỡ chữ nội dung 13-14 Times New Roman, căn đều hai bên.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Ký hiệu công văn doanh nghiệp: [Số]/[Viết tắt loại VB]-[Tên viết tắt DN] hoặc [Số]/[Tên DN]-[Bộ phận] (ví dụ: 08/2026/CV-VBC).
- Quy tắc ghi ngày tháng: Ngày từ 01 đến 09 và tháng 01, 02 phải có số 0 đứng trước theo Phụ lục I NĐ 30/2020/NĐ-CP.
- Khoảng cách đoạn (Spacing): Trước/sau đoạn tối thiểu 6pt, giãn dòng (Line spacing) từ single đến 1.5 lines.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Quên dấu gạch ngang dưới Tiêu ngữ hoặc dùng dấu gạch nối ngắn không hết chiều dài dòng Tiêu ngữ.
- [!] Ghi chức danh người ký sai thẩm quyền (dùng KT. khi không phải cấp phó hoặc thiếu văn bản ủy quyền).
- [!] Đặt cụm từ 'CÔNG VĂN' làm tên loại văn bản (theo NĐ 30/2020, công văn không ghi tên loại văn bản ở giữa trang, chỉ có V/v).

### Checklist đầu ra bắt buộc
- [ ] Bản thảo Công văn hoàn chỉnh đúng bố cục 2 cột phần đầu và cấu trúc 3 phần nội dung.
- [ ] Thông số định dạng chuẩn A4, Times New Roman 13-14pt, lề chuẩn NĐ 30/2020/NĐ-CP.
- [ ] Danh mục Nơi nhận đầy đủ, đúng thứ tự lưu trữ (VT, bộ phận chuyên môn).
- [ ] Xác nhận không có lỗi chính tả, sai tên cơ quan nhận hoặc thiếu căn cứ trích dẫn.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-nd30-official-dispatch.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-nd30-official-dispatch` (Windows) hoặc `~/.gemini/config/plugins/ctr-nd30-official-dispatch` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-nd30-official-dispatch/` vào `.agents/skills/ctr-nd30-official-dispatch` hoặc `.claude/skills/ctr-nd30-official-dispatch`.

### Cấu trúc tệp trong Repository
```text
ctr-nd30-official-dispatch/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-nd30-official-dispatch/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
