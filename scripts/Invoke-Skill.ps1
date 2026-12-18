<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-nd30-official-dispatch.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-nd30-official-dispatch'
)

$ErrorActionPreference = 'Stop'
$SkillId = '101'
$SkillSlug = 'ctr-nd30-official-dispatch'
$RepoUrl = 'https://github.com/vbc-official/ctr-nd30-official-dispatch.git'

$RequiredInputs = @(
    @{ Field = 'Cơ quan/Doanh nghiệp ban hành'; Detail = 'Tên đầy đủ, cơ quan chủ quản (nếu có), địa chỉ, mã số thuế.' },
    @{ Field = 'Số và ký hiệu văn bản'; Detail = 'Số thứ tự công văn, năm ban hành, viết tắt tên doanh nghiệp/bộ phận (ví dụ: 15/CV-ABC).' },
    @{ Field = 'Cơ quan/Đơn vị nhận'; Detail = 'Tên chính xác cơ quan nhà nước, phòng ban hoặc doanh nghiệp nhận công văn.' },
    @{ Field = 'Trích yếu nội dung'; Detail = 'Tóm tắt ngắn gọn mục đích công văn dưới dòng ''V/v:'' (tối đa 1-2 dòng).' },
    @{ Field = 'Nội dung chi tiết & Đề xuất'; Detail = 'Bối cảnh, căn cứ pháp lý/thực tế, nội dung trình bày và kiến nghị cụ thể.' },
    @{ Field = 'Người ký & Chức danh'; Detail = 'Họ tên, chức vụ người có thẩm quyền (Đại diện theo pháp luật hoặc người được ủy quyền KT./TL.).' }
)
$Checklist = @(
    'Bản thảo Công văn hoàn chỉnh đúng bố cục 2 cột phần đầu và cấu trúc 3 phần nội dung.',
    'Thông số định dạng chuẩn A4, Times New Roman 13-14pt, lề chuẩn NĐ 30/2020/NĐ-CP.',
    'Danh mục Nơi nhận đầy đủ, đúng thứ tự lưu trữ (VT, bộ phận chuyên môn).',
    'Xác nhận không có lỗi chính tả, sai tên cơ quan nhận hoặc thiếu căn cứ trích dẫn.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Công văn hành chính chuẩn thể thức Nghị định 30/2020/NĐ-CP'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
