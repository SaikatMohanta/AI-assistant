$projectPath = $PSScriptRoot
$env:PYTHONPATH = $projectPath
cd $projectPath
python -c "import sys; from pathlib import Path; sys.path.insert(0, str(Path.cwd())); from src.main import main; main()"
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error occurred while running the program"
    pause
    exit 1
}
pause