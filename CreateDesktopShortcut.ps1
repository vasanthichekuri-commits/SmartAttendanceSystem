$DesktopPath = [System.IO.Path]::Combine([Environment]::GetFolderPath('Desktop'), 'Smart Attendance.lnk')
$TargetPath = 'c:\Users\vasan\OneDrive\Documents\SmartAttendanceSystem\LaunchApp.bat'
$WorkingDirectory = 'c:\Users\vasan\OneDrive\Documents\SmartAttendanceSystem'

$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($DesktopPath)
$Shortcut.TargetPath = $TargetPath
$Shortcut.WorkingDirectory = $WorkingDirectory
$Shortcut.Description = 'Smart Attendance System - Click to launch'
$Shortcut.IconLocation = 'C:\Windows\System32\mspaint.exe'
$Shortcut.Save()

Write-Host "Desktop shortcut created successfully at: $DesktopPath"
