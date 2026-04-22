#!/bin/bash

# Global Papers MCP - Fly.io 자동 배포 스크립트
# 사용법: ./deploy.sh

set -e  # 오류 발생 시 중단

echo "🚀 Global Papers MCP - Fly.io 자동 배포 스크립트"
echo "================================================"
echo ""

# 1. Fly.io CLI 설치 확인
echo "📦 1. Fly.io CLI 확인 중..."
if ! command -v flyctl &> /dev/null; then
    echo "❌ Fly.io CLI가 설치되어 있지 않습니다."
    echo "📥 설치 중..."
    curl -L https://fly.io/install.sh | sh
    export FLYCTL_INSTALL="/home/$USER/.fly"
    export PATH="$FLYCTL_INSTALL/bin:$PATH"
fi
echo "✅ Fly.io CLI 설치 완료"
echo ""

# 2. Fly.io 로그인 확인
echo "🔐 2. Fly.io 로그인 확인 중..."
if ! flyctl auth whoami &> /dev/null; then
    echo "❌ Fly.io에 로그인되어 있지 않습니다."
    echo "🌐 브라우저가 열립니다. 로그인해주세요..."
    flyctl auth login
fi
echo "✅ Fly.io 로그인 완료"
echo ""

# 3. 앱 이름 설정
echo "📝 3. 앱 이름 설정..."
read -p "앱 이름을 입력하세요 (기본값: global-papers-mcp): " APP_NAME
APP_NAME=${APP_NAME:-global-papers-mcp}
echo "앱 이름: $APP_NAME"
echo ""

# 4. fly.toml 파일 수정
echo "⚙️  4. 설정 파일 업데이트 중..."
sed -i.bak "s/app = .*/app = \"$APP_NAME\"/" fly.toml
rm -f fly.toml.bak
echo "✅ 설정 파일 업데이트 완료"
echo ""

# 5. 앱 생성
echo "🏗️  5. Fly.io 앱 생성 중..."
if flyctl apps list | grep -q "$APP_NAME"; then
    echo "ℹ️  앱이 이미 존재합니다: $APP_NAME"
else
    flyctl apps create "$APP_NAME" --org personal
    echo "✅ 앱 생성 완료"
fi
echo ""

# 6. 리전 설정 (Tokyo)
echo "🌏 6. 리전을 Tokyo(nrt)로 설정 중..."
flyctl regions set nrt -a "$APP_NAME"
echo "✅ 리전 설정 완료"
echo ""

# 7. Semantic Scholar API 키 설정 (선택사항)
echo "🔑 7. Semantic Scholar API 키 설정 (선택사항)..."
read -p "Semantic Scholar API 키가 있습니까? (y/n): " HAS_API_KEY
if [ "$HAS_API_KEY" = "y" ] || [ "$HAS_API_KEY" = "Y" ]; then
    read -p "API 키를 입력하세요: " API_KEY
    flyctl secrets set SEMANTIC_SCHOLAR_API_KEY="$API_KEY" -a "$APP_NAME"
    echo "✅ API 키 설정 완료"
else
    echo "⏭️  API 키 설정 건너뜀 (나중에 설정 가능)"
fi
echo ""

# 8. 배포
echo "🚀 8. 배포 시작..."
flyctl deploy -a "$APP_NAME"
echo "✅ 배포 완료!"
echo ""

# 9. 배포 정보 확인
echo "📊 9. 배포 정보"
echo "================================================"
flyctl info -a "$APP_NAME"
echo ""

# 10. MCP URL 출력
echo "🎉 배포 완료!"
echo "================================================"
echo ""
echo "📍 MCP URL:"
echo "   https://$APP_NAME.fly.dev/mcp"
echo ""
echo "🔗 Claude.ai에서 이 URL을 커넥터로 추가하세요!"
echo ""
echo "📝 다음 단계:"
echo "   1. Claude.ai → Settings → Connectors"
echo "   2. Add Connector"
echo "   3. URL: https://$APP_NAME.fly.dev/mcp"
echo ""
echo "🧪 테스트:"
echo "   curl https://$APP_NAME.fly.dev/mcp"
echo ""
echo "📊 상태 확인:"
echo "   flyctl status -a $APP_NAME"
echo ""
echo "📜 로그 확인:"
echo "   flyctl logs -a $APP_NAME"
echo ""
