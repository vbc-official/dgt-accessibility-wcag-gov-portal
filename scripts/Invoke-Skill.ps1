<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-accessibility-wcag-gov-portal.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-accessibility-wcag-gov-portal'
)

$ErrorActionPreference = 'Stop'
$SkillId = '098'
$SkillSlug = 'dgt-accessibility-wcag-gov-portal'
$RepoUrl = 'https://github.com/vbc-official/dgt-accessibility-wcag-gov-portal.git'

$RequiredInputs = @(
    @{ Field = 'URL hoặc bộ màn hình App'; Detail = 'Các trang trọng yếu: Trang chủ, Đăng nhập, Tìm kiếm, Biểu mẫu nộp hồ sơ/đặt hàng, Thanh toán.' },
    @{ Field = 'Mục tiêu tuân thủ WCAG'; Detail = 'Mức độ A (tối thiểu) hay AA (khuyến nghị chuẩn cho cổng dịch vụ công và doanh nghiệp lớn).' },
    @{ Field = 'Bộ công cụ kiểm thử'; Detail = 'Kết quả quét từ Lighthouse/Axe DevTools/WAVE và kiểm thử trình đọc màn hình (NVDA/VoiceOver).' },
    @{ Field = 'Design System / UI Kit'; Detail = 'Bảng màu thương hiệu, font chữ, kích thước nút bấm và cấu trúc thành phần (component) hiện hành.' }
)
$Checklist = @(
    'Báo cáo kiểm toán khả năng tiếp cận WCAG 2.1/2.2 (Level A & AA) chi tiết theo từng trang/màn hình.',
    'Bảng đối chiếu độ tương phản màu (Color Contrast Matrix) cho Design System.',
    'Danh sách lỗi HTML/ARIA/Keyboard kèm đoạn mã mẫu đề xuất sửa cho đội Frontend.',
    'Mẫu Tuyên bố khả năng tiếp cận (Accessibility Statement) đăng tải ở chân trang.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm tra khả năng tiếp cận giao diện web/app theo chuẩn WCAG'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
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
