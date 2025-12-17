@echo off

REM === 仮想環境のフォルダと同じ階層にこのバッチファイルを入れてください ===
set VENV_PATH=%~dp0venv
set PROJECT_PATH=%~dp0debateapp\frontend

REM 仮想環境が存在するか確認
if not exist "%VENV_PATH%\Scripts\activate.bat" (
    echo 仮想環境が見つかりません: %VENV_PATH%
    echo 先に python -m venv venv を実行してください
    pause
    exit /b
)

REM 仮想環境を有効化
call "%VENV_PATH%\Scripts\activate.bat"

cd /d "%PROJECT_PATH%"
python manage.py runserver
