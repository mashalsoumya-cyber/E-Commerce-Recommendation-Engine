param(
    [int]$Port = 8010
)

Set-Location $PSScriptRoot
& "C:\Python314\python.exe" "app.py" "--port" "$Port" *> "server.log"
