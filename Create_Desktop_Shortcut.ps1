$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Pythonw = Join-Path $Root ".venv\Scripts\pythonw.exe"
$Launcher = Join-Path $Root "windows_launcher.pyw"

if (-not (Test-Path $Pythonw)) {
    throw "The Indoor Trainer environment is missing. Run setup_windows.ps1 first."
}
if (-not (Test-Path $Launcher)) {
    throw "windows_launcher.pyw is missing. Pull or download the current repository version."
}

$Desktop = [Environment]::GetFolderPath("Desktop")
$ShortcutPath = Join-Path $Desktop "Indoor Trainer.lnk"
$Shell = New-Object -ComObject WScript.Shell
$Shortcut = $Shell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $Pythonw
$Shortcut.Arguments = '"' + $Launcher + '"'
$Shortcut.WorkingDirectory = $Root
$Shortcut.IconLocation = $Pythonw + ",0"
$Shortcut.Description = "Start the Indoor Trainer browser app"
$Shortcut.Save()

Write-Host "Desktop shortcut created: $ShortcutPath"
