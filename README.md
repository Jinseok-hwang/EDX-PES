# EDX-PES (Enterprise Document eXperience - PowerPoint Enhancement System)

AI 기반 회사 맞춤형 PowerPoint 자동 생성 시스템

## 🎯 프로젝트 개요

회사별 특성과 개인별 스타일을 학습하여, 텍스트 입력만으로 맞춤형 PowerPoint를 자동 생성하는 AI 시스템입니다.

### 주요 기능

- ✅ **스타일 학습**: 기존 PPT를 분석하여 회사/팀의 스타일 자동 학습
- ✅ **자동 생성**: 간단한 텍스트 입력으로 완성도 높은 PPT 자동 생성
- ✅ **맞춤형 템플릿**: 학습된 스타일을 바탕으로 일관된 디자인 적용
- ✅ **로컬 데이터 보안**: 민감한 데이터는 로컬에서만 처리
- ✅ **지속적 개선**: 사용자 피드백을 통한 품질 향상

## 🚀 빠른 시작

### 1. 환경 설정

```bash
# 저장소 클론
git clone https://github.com/yourusername/EDX-PES.git
cd EDX-PES

# Python 가상환경 생성 (Python 3.10+ 필요)
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 환경 변수 설정

```bash
# .env.example을 .env로 복사
cp .env.example .env

# .env 파일을 열어 API 키 등을 설정
# 최소한 OPENAI_API_KEY 또는 ANTHROPIC_API_KEY 필요
```

### 3. 데이터 디렉토리 생성

```bash
# 필요한 디렉토리 구조 생성
mkdir -p data/{chroma_db,templates,uploads,generated,assets}
```

### 4. 실행

```bash
# 개발 서버 실행 (추후 구현)
# python -m src.api.main

# 또는 UI 실행
# streamlit run ui/streamlit_app.py
```

## 📚 문서

자세한 전략과 구현 방법은 다음 문서를 참조하세요:

- **[STRATEGY.md](./STRATEGY.md)**: 전체 개발 전략 및 기술 스택
- **API.md**: API 문서 (추후 작성)
- **USER_GUIDE.md**: 사용자 가이드 (추후 작성)

## 🏗️ 프로젝트 구조

```
EDX-PES/
├── src/                    # 소스 코드
│   ├── analyzers/          # PPT 분석 모듈
│   ├── generators/         # 컨텐츠 생성
│   ├── renderers/          # PPT 렌더링
│   ├── database/           # 데이터베이스
│   ├── utils/              # 유틸리티
│   └── api/                # API 서버
├── data/                   # 데이터 저장소
├── tests/                  # 테스트
├── ui/                     # 사용자 인터페이스
├── docs/                   # 문서
├── requirements.txt        # Python 의존성
├── .env.example            # 환경 변수 템플릿
└── README.md               # 이 파일
```

## 🛣️ 로드맵

### Phase 1: MVP (현재)
- [ ] 기본 PPT 파싱 기능
- [ ] LLM 기반 컨텐츠 생성
- [ ] python-pptx 렌더링
- [ ] 간단한 웹 UI

### Phase 2: 스타일 학습
- [ ] 벡터 DB 통합
- [ ] 스타일 특징 추출
- [ ] 유사도 기반 템플릿 매칭

### Phase 3: 고도화
- [ ] 로컬 LLM 지원
- [ ] API 서버 구축
- [ ] 사용자 관리

### Phase 4: 상용화
- [ ] 배포 자동화
- [ ] 라이선스 관리
- [ ] 프리미엄 기능

## 🤝 기여

이 프로젝트는 현재 개발 초기 단계입니다. 기여를 환영합니다!

## 📄 라이선스

상업적 사용을 고려하고 있으므로 라이선스는 추후 결정됩니다.

## 🔗 관련 링크

- 전략 문서: [STRATEGY.md](./STRATEGY.md)
- 이슈 트래커: GitHub Issues

## 📧 문의

프로젝트 관련 문의사항은 GitHub Issues를 통해 남겨주세요.

---

**Made with ❤️ for better presentations**
