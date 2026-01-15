# 🚀 빠른 시작 가이드

이 문서는 AI PPT 생성 시스템을 빠르게 시작하는 방법을 설명합니다.

## 1단계: 환경 설정 (5분)

### Python 환경 확인

```bash
# Python 3.10 이상 필요
python --version

# 가상환경 생성
python -m venv venv

# 활성화
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 의존성 설치

```bash
pip install -r requirements.txt
```

## 2단계: API 키 설정 (2분)

### .env 파일 생성

```bash
cp .env.example .env
```

### API 키 입력

`.env` 파일을 열어 다음 중 하나 이상의 API 키를 입력:

```bash
# OpenAI 사용 시
OPENAI_API_KEY=sk-your-key-here

# 또는 Anthropic 사용 시
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**API 키 발급 방법:**
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/

## 3단계: 데모 실행 (1분)

```bash
python demo_prototype.py
```

이 명령은 시스템의 주요 기능을 시연합니다.

## 4단계: 첫 PPT 분석 (실습)

### 샘플 코드

```python
from src.analyzers import LayoutAnalyzer, ColorExtractor, FontAnalyzer

# 1. 레이아웃 분석
layout_analyzer = LayoutAnalyzer()
layout_results = layout_analyzer.analyze("your_presentation.pptx")
print(f"총 슬라이드 수: {layout_results['total_slides']}")
print(f"공통 패턴: {layout_results['common_patterns']}")

# 2. 색상 추출
color_extractor = ColorExtractor()
color_results = color_extractor.extract("your_presentation.pptx")
print(f"주요 색상: {color_results['primary_colors']}")

# 3. 폰트 분석
font_analyzer = FontAnalyzer()
font_results = font_analyzer.analyze("your_presentation.pptx")
print(f"주 폰트: {font_results['primary_font']}")
```

### 실행

```bash
# 위 코드를 test_analysis.py로 저장 후
python test_analysis.py
```

## 5단계: 첫 컨텐츠 생성 (실습)

### 샘플 코드

```python
from src.generators import LLMGenerator

# LLM 생성기 초기화
generator = LLMGenerator(provider="openai")  # 또는 "anthropic"

# 프레젠테이션 개요 생성
outline = generator.generate_outline(
    topic="인공지능의 비즈니스 활용 사례",
    num_slides=10
)

# 결과 출력
print(f"제목: {outline['title']}")
print(f"슬라이드 수: {len(outline['slides'])}")

for i, slide in enumerate(outline['slides'], 1):
    print(f"\n슬라이드 {i}: {slide['title']}")
    for point in slide['main_points']:
        print(f"  • {point}")
```

### 실행

```bash
# 위 코드를 test_generation.py로 저장 후
python test_generation.py
```

## 6단계: 스타일 데이터베이스 (실습)

### 샘플 코드

```python
from src.database import VectorDatabase

# 벡터 DB 초기화
db = VectorDatabase()

# 스타일 추가
features = {
    'primary_colors': [{'hex': '#1F4788', 'rgb': (31, 71, 136)}],
    'primary_font': {'name': '맑은 고딕'},
    'common_sizes': {'title': 44, 'body': 18}
}

metadata = {
    'company': '우리회사',
    'type': 'report',
    'department': '기획팀',
    'created_date': '2026-01-15'
}

db.add_style('style_001', features, metadata)

# 유사 스타일 검색
results = db.search_similar("기업 보고서 스타일", top_k=3)
for result in results:
    print(f"발견: {result['metadata']['company']} - {result['metadata']['type']}")

# 통계 확인
stats = db.get_stats()
print(f"\n총 저장된 스타일: {stats['total_styles']}")
```

### 실행

```bash
# 위 코드를 test_database.py로 저장 후
python test_database.py
```

## 다음 단계

### 학습 자료

1. **[STRATEGY.md](./STRATEGY.md)** - 전체 개발 전략 및 기술 스택
2. **[README.md](./README.md)** - 프로젝트 개요

### 개발 경로

#### 초급 (1-2주)
- [ ] 기존 PPT 파일 분석 실습
- [ ] LLM으로 간단한 outline 생성
- [ ] ChromaDB에 스타일 저장/검색

#### 중급 (3-4주)
- [ ] python-pptx로 간단한 PPT 생성
- [ ] 스타일 매칭 구현
- [ ] 웹 UI 프로토타입 (Streamlit)

#### 고급 (2-3개월)
- [ ] 완전한 end-to-end 파이프라인
- [ ] 피드백 루프 구현
- [ ] 프로덕션 배포 준비

## 문제 해결

### 일반적인 오류

**1. ImportError: No module named 'pptx'**
```bash
pip install python-pptx
```

**2. OpenAI API 에러**
```bash
# .env 파일에서 API 키 확인
# 키가 'sk-'로 시작하는지 확인
```

**3. ChromaDB 초기화 오류**
```bash
# data 디렉토리 권한 확인
chmod -R 755 data/
```

### 도움말

- **GitHub Issues**: 버그 리포트 및 기능 제안
- **STRATEGY.md**: 상세 기술 문서
- **코드 주석**: 각 모듈의 docstring 참조

## 체크리스트

개발 시작 전 확인사항:

- [ ] Python 3.10+ 설치됨
- [ ] 가상환경 생성 및 활성화
- [ ] requirements.txt 설치 완료
- [ ] .env 파일 생성 및 API 키 입력
- [ ] demo_prototype.py 실행 성공
- [ ] 샘플 PPT 파일 준비 (테스트용)
- [ ] STRATEGY.md 읽음

## 추가 리소스

### 공식 문서
- python-pptx: https://python-pptx.readthedocs.io/
- LangChain: https://python.langchain.com/docs/
- ChromaDB: https://docs.trychroma.com/

### 커뮤니티
- LangChain Discord
- ChromaDB Discord
- Stack Overflow (태그: python-pptx, langchain)

---

**준비 완료! 이제 첫 AI PPT를 만들어보세요! 🎉**
