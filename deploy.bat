@echo off
REM Global Papers MCP - Fly.io 자동 배포 스크립트 (Windows)
REM 사용법: deploy.bat

echo.
echo ========================================
echo Global Papers MCP - Fly.io 자동 배포
echo ========================================
echo.

REM 1. Fly.io CLI 설치 확인
echo [1/9] Fly.io CLI 확인 중...
where flyctl >nul 2>&1
if %errorlevel% neq 0 (
    echo Fly.io CLI가 설치되어 있지 않습니다.
    echo 다음 링크에서 설치해주세요: https://fly.io/docs/hands-on/install-flyctl/
    echo.
    echo 설치 후 다시 실행해주세요.
    pause
    exit /b 1
)
echo Fly.io CLI 확인 완료
echo.

REM 2. Fly.io 로그인 확인
echo [2/9] Fly.io 로그인 확인 중...
flyctl auth whoami >nul 2>&1
if %errorlevel% neq 0 (
    echo Fly.io에 로그인되어 있지 않습니다.
    echo 브라우저가 열립니다. 로그인해주세요...
    flyctl auth login
)
echo 로그인 완료
echo.

REM 3. 앱 이름 설정
echo [3/9] 앱 이름 설정...
set /p APP_NAME="앱 이름을 입력하세요 (기본값: global-papers-mcp): "
if "%APP_NAME%"=="" set APP_NAME=global-papers-mcp
echo 앱 이름: %APP_NAME%
echo.

REM 4. fly.toml 파일 수정
echo [4/9] 설정 파일 업데이트 중...
powershell -Command "(gc fly.toml) -replace 'app = .*', 'app = \"%APP_NAME%\"' | Out-File -encoding ASCII fly.toml"
echo 설정 파일 업데이트 완료
echo.

REM 5. 앱 생성
echo [5/9] Fly.io 앱 생성 중...
flyctl apps list | findstr /C:"%APP_NAME%" >nul
if %errorlevel% equ 0 (
    echo 앱이 이미 존재합니다: %APP_NAME%
) else (
    flyctl apps create %APP_NAME% --org personal
    echo 앱 생성 완료
)
echo.

REM 6. 리전 설정 (Tokyo)
echo [6/9] 리전을 Tokyo(nrt)로 설정 중...
flyctl regions set nrt -a %APP_NAME%
echo 리전 설정 완료
echo.

REM 7. Semantic Scholar API 키 설정 (선택사항)
echo [7/9] Semantic Scholar API 키 설정 (선택사항)...
set /p HAS_API_KEY="Semantic Scholar API 키가 있습니까? (y/n): "
if /i "%HAS_API_KEY%"=="y" (
    set /p API_KEY="API 키를 입력하세요: "
    flyctl secrets set SEMANTIC_SCHOLAR_API_KEY="%API_KEY%" -a %APP_NAME%
    echo API 키 설정 완료
) else (
    echo API 키 설정 건너뜀 (나중에 설정 가능)
)
echo.

REM 8. 배포
echo [8/9] 배포 시작...
flyctl deploy -a %APP_NAME%
echo 배포 완료!
echo.

REM 9. 배포 정보 확인
echo [9/9] 배포 정보
echo ========================================
flyctl info -a %APP_NAME%
echo.

REM 10. MCP URL 출력
echo.
echo ========================================
echo 배포 완료!
echo ========================================
echo.
echo MCP URL:
echo    https://%APP_NAME%.fly.dev/mcp
echo.
echo Claude.ai에서 이 URL을 커넥터로 추가하세요!
echo.
echo 다음 단계:
echo    1. Claude.ai -^> Settings -^> Connectors
echo    2. Add Connector
echo    3. URL: https://%APP_NAME%.fly.dev/mcp
echo.
echo 테스트:
echo    curl https://%APP_NAME%.fly.dev/mcp
echo.
echo 상태 확인:
echo    flyctl status -a %APP_NAME%
echo.
echo 로그 확인:
echo    flyctl logs -a %APP_NAME%
echo.
pause
