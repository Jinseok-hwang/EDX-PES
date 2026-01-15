# AI 기반 회사 맞춤형 PPT 자동 생성 시스템 개발 전략

## 📋 프로젝트 개요

### 목표
회사별 특성과 개인별 스타일을 학습하여, 텍스트 입력만으로 맞춤형 PowerPoint를 자동 생성하는 AI 시스템 개발

### 핵심 가치 제안
- **맞춤형 스타일 재현**: 기존 PPT 학습을 통한 회사/개인 스타일 자동 적용
- **생산성 향상**: 수 시간 소요되는 PPT 작업을 수 분으로 단축
- **일관성 유지**: 브랜드 가이드라인 자동 준수
- **로컬 데이터 보안**: 민감 정보의 외부 유출 방지

---

## 🏗️ 시스템 아키텍처

### 1. 전체 구조 (3-Tier Architecture)

```
┌─────────────────────────────────────────────┐
│         Frontend Layer (UI)                 │
│  - Web UI / Desktop App / API Interface    │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         AI Processing Layer                 │
│  ┌─────────────────────────────────────┐   │
│  │ LLM Engine (GPT-4/Claude/Llama)     │   │
│  └─────────────────────────────────────┘   │
│  ┌─────────────────────────────────────┐   │
│  │ Style Learning Module               │   │
│  │  - Layout Analyzer                  │   │
│  │  - Design Pattern Extractor         │   │
│  │  - Color/Font Profiler              │   │
│  └─────────────────────────────────────┘   │
│  ┌─────────────────────────────────────┐   │
│  │ Content Generation Engine           │   │
│  │  - Outline Generator                │   │
│  │  - Content Composer                 │   │
│  │  - Visual Element Selector          │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         Data Layer (Local)                  │
│  - Vector DB (ChromaDB/FAISS)              │
│  - Template Repository (SQLite)            │
│  - Asset Storage (File System)             │
└─────────────────────────────────────────────┘
```

---

## 🔬 핵심 기술 스택

### A. LLM (Large Language Model) 선택 전략

#### 옵션 1: Cloud-based LLM (추천 - 초기 단계)
```python
# 장점: 높은 품질, 빠른 개발
- OpenAI GPT-4 Turbo / GPT-4o
  장점: 최고 품질, 한국어 우수, API 안정성
  단점: 비용 ($0.01/1K tokens), 데이터 외부 전송

- Anthropic Claude 3.5 Sonnet
  장점: 긴 컨텍스트(200K), 구조화된 출력 우수
  단점: 비용, 한국어 GPT-4 대비 약간 부족

- 하이브리드 접근 (최적안)
  - 민감하지 않은 작업: Cloud LLM
  - 민감한 데이터: Local LLM
```

#### 옵션 2: Local LLM (중장기 전략)
```python
# 장점: 비용 절감, 데이터 보안
- Llama 3.1 70B / 405B (Meta)
  - 상업적 사용 가능
  - 한국어 성능 준수
  - 필요 GPU: A100 80GB x2 이상

- Qwen 2.5 72B (Alibaba)
  - 한국어/중국어 강점
  - 코드 생성 우수

- 배포 방법:
  - vLLM: 고속 추론 서버
  - llama.cpp: CPU 최적화 (성능 제한적)
  - Ollama: 간편한 로컬 배포
```

### B. Python 핵심 라이브러리

```python
# PPT 생성 및 조작
python-pptx==0.6.23          # PPT 생성/수정 핵심 라이브러리
pptx-template==0.3.0         # 템플릿 기반 생성
lxml==5.1.0                  # XML 파싱 (PPTX 내부 구조)

# AI/ML
openai==1.12.0               # GPT API
anthropic==0.18.0            # Claude API
langchain==0.1.6             # LLM 체이닝 프레임워크
llama-index==0.9.45          # RAG (검색 증강 생성)

# 벡터 DB (스타일 학습)
chromadb==0.4.22             # 로컬 벡터 DB (추천)
faiss-cpu==1.7.4             # Facebook AI 벡터 검색
sentence-transformers==2.3.1 # 텍스트 임베딩

# 이미지 처리 (PPT 분석)
Pillow==10.2.0               # 이미지 조작
opencv-python==4.9.0         # 컴퓨터 비전
pdf2image==1.17.0            # PPT→PDF→이미지 변환

# 데이터베이스
sqlalchemy==2.0.25           # ORM
pydantic==2.6.0              # 데이터 검증

# 시각화 분석
matplotlib==3.8.2            # 차트 생성
seaborn==0.13.2              # 통계 시각화
```

---

## 📚 데이터베이스 설계

### 1. Vector DB (스타일 학습용)

```python
# ChromaDB 스키마 예시
{
    "collection": "ppt_styles",
    "documents": [
        {
            "id": "style_001",
            "embedding": [0.123, 0.456, ...],  # 768차원 벡터
            "metadata": {
                "company": "회사명",
                "department": "부서명",
                "template_type": "보고서/제안서/교육",
                "layout_pattern": "타이틀-컨텐츠-2열",
                "color_scheme": ["#1F4788", "#FFFFFF", "#E8F4F8"],
                "font_primary": "맑은 고딕",
                "font_sizes": {"title": 44, "body": 18},
                "created_date": "2026-01-15"
            },
            "content": "슬라이드 텍스트 및 구조 설명"
        }
    ]
}
```

### 2. Relational DB (템플릿 관리)

```sql
-- SQLite 스키마

-- 회사/조직 테이블
CREATE TABLE organizations (
    id INTEGER PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    brand_guidelines JSON,  -- 브랜드 가이드라인
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 템플릿 테이블
CREATE TABLE templates (
    id INTEGER PRIMARY KEY,
    org_id INTEGER REFERENCES organizations(id),
    name VARCHAR(255),
    category VARCHAR(50),  -- report, proposal, training
    file_path TEXT,
    thumbnail_path TEXT,
    usage_count INTEGER DEFAULT 0,
    style_vector_id VARCHAR(100),  -- ChromaDB 연결
    created_at TIMESTAMP
);

-- 슬라이드 레이아웃 패턴
CREATE TABLE layout_patterns (
    id INTEGER PRIMARY KEY,
    template_id INTEGER REFERENCES templates(id),
    slide_number INTEGER,
    layout_type VARCHAR(50),  -- title, content, two-column, etc.
    elements JSON,  -- 요소 위치 및 속성
    usage_frequency FLOAT
);

-- 에셋 관리 (로고, 이미지, 아이콘)
CREATE TABLE assets (
    id INTEGER PRIMARY KEY,
    org_id INTEGER REFERENCES organizations(id),
    type VARCHAR(50),  -- logo, icon, image, chart
    file_path TEXT,
    tags TEXT,  -- 검색용
    embedding_id VARCHAR(100)
);

-- 생성 이력
CREATE TABLE generation_history (
    id INTEGER PRIMARY KEY,
    user_input TEXT,
    template_used INTEGER REFERENCES templates(id),
    output_path TEXT,
    user_rating INTEGER,  -- 피드백
    created_at TIMESTAMP
);
```

---

## 🧠 스타일 학습 알고리즘

### Phase 1: PPT 분석 및 특징 추출

```python
class PPTAnalyzer:
    """기존 PPT 파일에서 스타일 특징 추출"""

    def extract_features(self, pptx_path):
        """
        다층 특징 추출:
        1. 레이아웃 패턴 (슬라이드 구조)
        2. 색상 팔레트
        3. 폰트 스타일
        4. 객체 배치 규칙
        5. 시각적 요소 패턴
        """
        features = {
            'layout_patterns': self._analyze_layouts(),
            'color_palette': self._extract_colors(),
            'typography': self._analyze_fonts(),
            'spacing_rules': self._analyze_spacing(),
            'visual_hierarchy': self._analyze_hierarchy()
        }
        return features

    def _analyze_layouts(self, prs):
        """레이아웃 패턴 분석"""
        layout_freq = defaultdict(int)

        for slide in prs.slides:
            # 슬라이드 내 요소 타입 추출
            elements = []
            for shape in slide.shapes:
                if shape.has_text_frame:
                    elements.append({
                        'type': 'text',
                        'position': (shape.left, shape.top),
                        'size': (shape.width, shape.height),
                        'level': self._detect_text_level(shape)
                    })
                elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    elements.append({
                        'type': 'image',
                        'position': (shape.left, shape.top),
                        'size': (shape.width, shape.height)
                    })

            # 패턴 해싱 (유사 레이아웃 그룹화)
            pattern_hash = self._hash_layout(elements)
            layout_freq[pattern_hash] += 1

        return layout_freq

    def _extract_colors(self, prs):
        """색상 팔레트 추출 (빈도 기반)"""
        color_counter = Counter()

        for slide in prs.slides:
            for shape in slide.shapes:
                # 배경색
                if shape.fill.type == MSO_FILL.SOLID:
                    color = self._rgb_to_hex(shape.fill.fore_color.rgb)
                    color_counter[color] += 1

                # 텍스트 색상
                if shape.has_text_frame:
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            color = self._rgb_to_hex(run.font.color.rgb)
                            color_counter[color] += 1

        # 상위 5개 색상 반환
        return [color for color, _ in color_counter.most_common(5)]
```

### Phase 2: 벡터 임베딩 및 저장

```python
from sentence_transformers import SentenceTransformer
import chromadb

class StyleEmbedder:
    """스타일 특징을 벡터로 변환하여 저장"""

    def __init__(self):
        # 다국어 지원 임베딩 모델
        self.model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')
        self.chroma_client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.chroma_client.get_or_create_collection("ppt_styles")

    def embed_and_store(self, features, metadata):
        """특징을 텍스트로 변환 후 임베딩"""

        # 특징을 자연어로 변환
        style_description = f"""
        레이아웃: {features['layout_patterns']}
        색상: {', '.join(features['color_palette'])}
        주요 폰트: {features['typography']['primary_font']}
        제목 크기: {features['typography']['title_size']}pt
        본문 크기: {features['typography']['body_size']}pt
        여백 스타일: {features['spacing_rules']}
        """

        # 임베딩 생성
        embedding = self.model.encode(style_description).tolist()

        # ChromaDB에 저장
        self.collection.add(
            embeddings=[embedding],
            documents=[style_description],
            metadatas=[metadata],
            ids=[metadata['id']]
        )
```

### Phase 3: 유사 스타일 검색

```python
class StyleMatcher:
    """요청에 맞는 스타일 찾기"""

    def find_similar_styles(self, user_request, top_k=3):
        """
        사용자 요청과 가장 유사한 스타일 검색
        """
        # 요청을 임베딩
        query_embedding = self.embedder.model.encode(user_request)

        # 유사도 검색
        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        return results['metadatas'][0]
```

---

## 🎨 PPT 생성 엔진 설계

### 1. LLM 기반 컨텐츠 구조화

```python
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

class SlideContent(BaseModel):
    title: str = Field(description="슬라이드 제목")
    main_points: list[str] = Field(description="주요 포인트 (3-5개)")
    layout_type: str = Field(description="레이아웃 타입")
    visual_suggestion: str = Field(description="시각 요소 제안")

class PresentationOutline(BaseModel):
    title: str
    slides: list[SlideContent]

class ContentGenerator:
    """LLM을 사용한 PPT 컨텐츠 생성"""

    def __init__(self, llm_provider="openai"):
        if llm_provider == "openai":
            from langchain_openai import ChatOpenAI
            self.llm = ChatOpenAI(model="gpt-4-turbo", temperature=0.7)
        elif llm_provider == "anthropic":
            from langchain_anthropic import ChatAnthropic
            self.llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")

    def generate_outline(self, user_input, style_context):
        """사용자 입력을 PPT 구조로 변환"""

        parser = PydanticOutputParser(pydantic_object=PresentationOutline)

        prompt = ChatPromptTemplate.from_messages([
            ("system", """당신은 전문 프레젠테이션 디자이너입니다.

            스타일 가이드라인:
            - 회사: {company}
            - 선호 색상: {colors}
            - 일반적인 슬라이드 수: {typical_slide_count}
            - 레이아웃 스타일: {layout_style}

            다음 규칙을 따르세요:
            1. 한 슬라이드당 3-5개의 핵심 포인트
            2. 제목은 간결하고 명확하게
            3. 논리적 흐름 유지 (도입-전개-결론)
            4. 시각 자료 적극 활용 제안

            {format_instructions}
            """),
            ("user", "{user_input}")
        ])

        chain = prompt | self.llm | parser

        result = chain.invoke({
            "user_input": user_input,
            "company": style_context['company'],
            "colors": style_context['color_palette'],
            "typical_slide_count": style_context.get('avg_slides', 10),
            "layout_style": style_context['layout_preference'],
            "format_instructions": parser.get_format_instructions()
        })

        return result
```

### 2. python-pptx 기반 렌더링

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

class PPTRenderer:
    """구조화된 컨텐츠를 실제 PPT로 렌더링"""

    def __init__(self, template_path=None):
        if template_path:
            self.prs = Presentation(template_path)
        else:
            self.prs = Presentation()

        # 16:9 비율 설정
        self.prs.slide_width = Inches(10)
        self.prs.slide_height = Inches(5.625)

    def create_title_slide(self, title, subtitle, style):
        """타이틀 슬라이드 생성"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[0])

        # 제목 설정
        title_shape = slide.shapes.title
        title_shape.text = title
        title_shape.text_frame.paragraphs[0].font.size = Pt(style['title_size'])
        title_shape.text_frame.paragraphs[0].font.name = style['font_primary']
        title_shape.text_frame.paragraphs[0].font.color.rgb = self._hex_to_rgb(style['title_color'])

        # 부제목
        subtitle_shape = slide.placeholders[1]
        subtitle_shape.text = subtitle
        subtitle_shape.text_frame.paragraphs[0].font.size = Pt(style['subtitle_size'])

        return slide

    def create_content_slide(self, slide_content, style):
        """컨텐츠 슬라이드 생성"""

        # 레이아웃 선택
        layout_map = {
            "title_content": 1,
            "two_column": 3,
            "title_only": 5,
            "blank": 6
        }
        layout_idx = layout_map.get(slide_content.layout_type, 1)
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[layout_idx])

        # 제목 추가
        if slide.shapes.title:
            slide.shapes.title.text = slide_content.title
            self._apply_text_style(slide.shapes.title, style, 'title')

        # 본문 컨텐츠 추가
        if len(slide.placeholders) > 1:
            content_placeholder = slide.placeholders[1]
            tf = content_placeholder.text_frame
            tf.clear()

            for point in slide_content.main_points:
                p = tf.add_paragraph()
                p.text = point
                p.level = 0
                p.font.size = Pt(style['body_size'])
                p.font.name = style['font_primary']

        return slide

    def add_chart(self, slide, chart_data, position, size):
        """차트 추가 (matplotlib 연동)"""
        import matplotlib.pyplot as plt
        from io import BytesIO

        # Matplotlib으로 차트 생성
        fig, ax = plt.subplots()
        # ... 차트 그리기 ...

        # 이미지로 저장
        img_stream = BytesIO()
        plt.savefig(img_stream, format='png', bbox_inches='tight')
        img_stream.seek(0)

        # PPT에 삽입
        left, top = position
        width, height = size
        slide.shapes.add_picture(img_stream,
                                 Inches(left), Inches(top),
                                 Inches(width), Inches(height))

        plt.close()

    def save(self, output_path):
        """PPT 파일 저장"""
        self.prs.save(output_path)
```

---

## 🔄 학습 및 개선 루프

### 1. 사용자 피드백 수집

```python
class FeedbackCollector:
    """생성된 PPT에 대한 피드백 수집 및 학습"""

    def collect_feedback(self, generation_id, user_rating, modifications):
        """
        user_rating: 1-5점
        modifications: 사용자가 수정한 내용 목록
        """

        feedback = {
            'generation_id': generation_id,
            'rating': user_rating,
            'modifications': modifications,
            'timestamp': datetime.now()
        }

        # DB에 저장
        self.db.save_feedback(feedback)

        # 자동 재학습 트리거
        if user_rating >= 4:
            # 좋은 결과는 스타일 DB에 추가
            self.update_style_database(generation_id, positive=True)
        elif user_rating <= 2:
            # 나쁜 결과는 패턴에서 제외
            self.update_style_database(generation_id, positive=False)
```

### 2. 강화 학습 (선택적)

```python
# 고급 기능: PPO 기반 스타일 최적화
from stable_baselines3 import PPO

class StyleOptimizer:
    """생성 품질 향상을 위한 강화학습"""

    def __init__(self):
        # 보상 함수: 사용자 평점 + 사용 빈도
        self.reward_function = lambda rating, usage: rating * 0.7 + usage * 0.3

    def optimize_style_selection(self, historical_data):
        """
        과거 데이터 기반 스타일 선택 최적화
        - State: 사용자 요청 임베딩
        - Action: 템플릿 선택
        - Reward: 사용자 평점
        """
        # 구현 세부사항...
        pass
```

---

## 🚀 개발 로드맵

### Phase 1: MVP (2-3개월)
**목표**: 기본 PPT 생성 기능 구현

```
Week 1-2: 환경 구축 및 기초 연구
- Python 환경 설정
- python-pptx 학습 및 프로토타입
- LLM API 테스트 (GPT-4)

Week 3-4: PPT 분석 모듈
- 기존 PPT 파싱 기능
- 레이아웃/색상/폰트 추출
- 특징 벡터화

Week 5-6: 컨텐츠 생성 엔진
- LangChain 기반 구조화
- 프롬프트 엔지니어링
- 출력 형식 표준화

Week 7-8: 렌더링 엔진
- python-pptx 자동 생성
- 템플릿 적용 로직
- 기본 레이아웃 5종 구현

Week 9-10: 통합 및 테스트
- End-to-end 파이프라인
- 샘플 데이터 테스트
- 버그 수정

Week 11-12: UI 개발
- Streamlit/Gradio 기반 웹 UI
- 입력 폼 및 미리보기
- 다운로드 기능
```

### Phase 2: 스타일 학습 (2개월)
**목표**: 회사별 맞춤화 기능

```
- ChromaDB 통합
- 유사도 검색 구현
- 자동 템플릿 매칭
- A/B 테스트
```

### Phase 3: 고도화 (2-3개월)
**목표**: 상용화 준비

```
- 로컬 LLM 통합 (Llama 3.1)
- 배치 생성 기능
- API 서버 구축 (FastAPI)
- 사용자 관리 시스템
- 라이선스 관리
```

### Phase 4: 배포 및 마케팅 (진행 중)
**목표**: 상업화

```
- Docker 컨테이너화
- 클라우드 배포 (AWS/GCP)
- SaaS 모델 구축
- 프리미엄 기능 개발
```

---

## 💰 비즈니스 모델

### 수익 모델 옵션

#### 1. SaaS 구독 모델 (추천)
```
- 무료 티어: 월 10개 생성, 기본 템플릿
- 프로 ($29/월): 무제한 생성, 커스텀 템플릿 3개
- 팀 ($99/월): 5 사용자, 협업 기능, API 접근
- 엔터프라이즈 (협의): 온프레미스, 무제한 사용자
```

#### 2. 크레딧 기반
```
- 1 PPT 생성 = 10 크레딧
- $10 = 100 크레딧
- 대량 구매 할인
```

#### 3. 화이트 라벨 / 라이선스
```
- 대기업에 소프트웨어 라이선스 판매
- 연간 라이선스 비용: $50,000+
- 커스터마이징 서비스 별도
```

### 예상 비용 구조

```
초기 개발 비용:
- 개발자 인건비: $30,000 (3개월, 1인 기준)
- 서버 인프라: $200/월
- LLM API 비용: $500-2,000/월 (사용량 기준)
- 총 초기 투자: ~$35,000

운영 비용 (월):
- 서버: $500 (사용자 증가 시)
- LLM API: $2,000-10,000 (사용량 비례)
- 마케팅: $3,000+
```

---

## ⚖️ 법적/윤리적 고려사항

### 1. 라이선스
```
오픈소스 라이브러리 라이선스 확인:
- python-pptx: MIT License (상업적 사용 가능)
- LangChain: MIT License
- ChromaDB: Apache 2.0

주의사항:
- GPL 라이선스 라이브러리 사용 시 소스 공개 의무
- 상업적 사용 시 각 라이브러리 라이선스 검토 필수
```

### 2. 데이터 보안
```
- GDPR/개인정보보호법 준수
- 회사 기밀 정보 처리 방침
- 로컬 처리 vs 클라우드 처리 명확한 구분
- 데이터 암호화 (AES-256)
```

### 3. 지적재산권
```
- 생성된 PPT의 저작권은 사용자에게 귀속
- 템플릿 디자인 저작권 명확화
- 제3자 이미지/폰트 사용 시 라이선스 확인
```

---

## 🎯 차별화 전략

### 경쟁사 대비 우위

1. **Gamma.app, Beautiful.ai 대비**
   - ✅ 회사별 맞춤 스타일 학습 (핵심 차별점)
   - ✅ 로컬 데이터 처리 옵션 (보안)
   - ✅ 한국어 특화 (국내 시장)
   - ✅ 기존 템플릿 학습 가능

2. **ChatGPT + VBA 솔루션 대비**
   - ✅ 통합 솔루션 (별도 스크립트 불필요)
   - ✅ 일관된 품질
   - ✅ 사용자 친화적 UI

3. **전통적 템플릿 서비스 대비**
   - ✅ AI 기반 자동 컨텐츠 생성
   - ✅ 동적 맞춤화
   - ✅ 지속적 학습 및 개선

---

## 🧪 테스트 전략

### 1. 품질 평가 지표

```python
class QualityMetrics:
    """생성 품질 평가"""

    def evaluate(self, generated_ppt, reference_style):
        metrics = {
            # 스타일 일치도
            'style_similarity': self.calculate_style_match(
                generated_ppt, reference_style
            ),

            # 레이아웃 일관성
            'layout_consistency': self.check_layout_consistency(generated_ppt),

            # 컨텐츠 품질 (LLM 평가)
            'content_quality': self.llm_evaluate_content(generated_ppt),

            # 디자인 원칙 준수 (여백, 대비, 정렬)
            'design_principles': self.check_design_rules(generated_ppt),

            # 사용자 만족도 (실제 사용 시)
            'user_satisfaction': None  # 피드백으로 채움
        }
        return metrics
```

### 2. A/B 테스트

```python
# 다양한 프롬프트 전략 비교
strategies = [
    "one_shot_generation",  # 한 번에 전체 생성
    "iterative_refinement",  # 단계별 개선
    "template_first"  # 템플릿 먼저 선택
]

# 사용자 그룹별 배포 후 만족도 측정
```

---

## 📖 권장 학습 자료

### 기술 문서
1. **python-pptx**: https://python-pptx.readthedocs.io/
2. **LangChain**: https://python.langchain.com/docs/
3. **ChromaDB**: https://docs.trychroma.com/

### 참고 논문
1. "Attention Is All You Need" (Transformer 기초)
2. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
3. "Learning to Generate Presentations from Text"

### 유사 프로젝트
1. **Gamma.app**: AI PPT 생성 (참고용)
2. **Tome.app**: 스토리텔링 중심 프레젠테이션
3. **Decktorium**: 템플릿 기반 생성

---

## 🔐 보안 고려사항

### 1. 데이터 격리

```python
# 회사별 데이터 완전 분리
class SecureDataManager:
    def __init__(self, org_id):
        self.org_id = org_id
        # 조직별 별도 DB 인스턴스
        self.db_path = f"./data/{org_id}/chroma_db"
        self.client = chromadb.PersistentClient(path=self.db_path)

    def ensure_isolation(self):
        """다른 조직 데이터 접근 불가"""
        # 권한 검증 로직
        pass
```

### 2. 민감 정보 처리

```python
# 로컬 LLM 사용 시에만 민감 데이터 처리
class SensitivityDetector:
    def __init__(self):
        self.sensitive_patterns = [
            r'\d{3}-\d{2}-\d{4}',  # 주민번호
            r'비밀|기밀|내부용',
            # ... 더 많은 패턴
        ]

    def is_sensitive(self, text):
        for pattern in self.sensitive_patterns:
            if re.search(pattern, text):
                return True
        return False

    def route_to_secure_llm(self, text):
        """민감 데이터는 로컬 LLM으로"""
        if self.is_sensitive(text):
            return "local_llm"
        else:
            return "cloud_llm"
```

---

## 📊 성공 지표 (KPI)

### Phase 1 (MVP)
- [ ] 기본 PPT 생성 성공률 > 90%
- [ ] 평균 생성 시간 < 30초
- [ ] 초기 사용자 10명 확보
- [ ] 평균 만족도 > 3.5/5

### Phase 2 (스타일 학습)
- [ ] 스타일 일치도 > 75%
- [ ] 템플릿 재사용률 > 60%
- [ ] 사용자 50명 확보
- [ ] 평균 만족도 > 4.0/5

### Phase 3 (상용화)
- [ ] 월간 활성 사용자 500명
- [ ] 유료 전환율 > 15%
- [ ] MRR (월 반복 수익) $5,000+
- [ ] NPS (추천 지수) > 50

---

## 🛠️ 개발 환경 설정 가이드

### 1. 기본 설정

```bash
# Python 3.10+ 설치 확인
python --version

# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 환경 변수 설정

```bash
# .env 파일 생성
cat > .env << EOF
# LLM API Keys
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Database
CHROMA_DB_PATH=./data/chroma_db
SQLITE_DB_PATH=./data/app.db

# Security
SECRET_KEY=your-secret-key-here
ENCRYPTION_KEY=your-encryption-key

# Environment
ENVIRONMENT=development  # or production
EOF
```

### 3. 디렉토리 구조

```
EDX-PES/
├── src/
│   ├── analyzers/          # PPT 분석 모듈
│   │   ├── layout_analyzer.py
│   │   ├── color_extractor.py
│   │   └── font_analyzer.py
│   ├── generators/         # 컨텐츠 생성
│   │   ├── llm_generator.py
│   │   ├── outline_creator.py
│   │   └── content_composer.py
│   ├── renderers/          # PPT 렌더링
│   │   ├── pptx_renderer.py
│   │   ├── chart_renderer.py
│   │   └── image_handler.py
│   ├── database/           # 데이터베이스
│   │   ├── vector_db.py
│   │   ├── relational_db.py
│   │   └── models.py
│   ├── utils/              # 유틸리티
│   │   ├── style_matcher.py
│   │   ├── security.py
│   │   └── validators.py
│   └── api/                # API 서버
│       ├── main.py
│       ├── routes.py
│       └── schemas.py
├── data/                   # 데이터 저장소
│   ├── chroma_db/
│   ├── templates/
│   ├── assets/
│   └── generated/
├── tests/                  # 테스트
│   ├── test_analyzers.py
│   ├── test_generators.py
│   └── test_renderers.py
├── ui/                     # 사용자 인터페이스
│   ├── streamlit_app.py
│   └── components/
├── docs/                   # 문서
│   ├── API.md
│   ├── USER_GUIDE.md
│   └── ARCHITECTURE.md
├── requirements.txt
├── README.md
└── STRATEGY.md            # 이 파일
```

---

## 🎓 다음 단계

### 즉시 시작 가능한 작업

1. **환경 구축** (1일)
   ```bash
   # 기본 프로젝트 구조 생성
   # Python 환경 설정
   # 필수 라이브러리 설치
   ```

2. **프로토타입 개발** (1주)
   ```python
   # 간단한 PPT 생성 스크립트
   # python-pptx 기본 사용법 익히기
   # GPT-4 API 테스트
   ```

3. **샘플 데이터 수집** (3일)
   ```
   # 회사 기존 PPT 5-10개 수집
   # 수동으로 패턴 분석
   # 공통 요소 문서화
   ```

4. **기술 검증** (1주)
   ```
   # LLM 품질 테스트
   # 스타일 추출 정확도 검증
   # 렌더링 품질 확인
   ```

---

## ⚠️ 리스크 및 대응 방안

### 기술적 리스크

1. **LLM 품질 불안정**
   - 대응: 여러 프롬프트 전략 준비, fallback 로직
   - 대응: 사용자 수정 기능 제공

2. **스타일 학습 정확도 부족**
   - 대응: 수동 템플릿 선택 옵션
   - 대응: 하이브리드 접근 (AI + 규칙 기반)

3. **성능 문제**
   - 대응: 캐싱 전략
   - 대응: 비동기 처리
   - 대응: GPU 활용 (로컬 LLM)

### 비즈니스 리스크

1. **시장 수용성**
   - 대응: MVP로 빠른 검증
   - 대응: 초기 사용자 인터뷰

2. **경쟁사 진입**
   - 대응: 빠른 개발 및 출시
   - 대응: 한국 시장 특화

3. **비용 초과**
   - 대응: 로컬 LLM 옵션
   - 대응: 프리미엄 기능으로 수익화

---

## 💡 혁신 아이디어

### 추가 기능 (Phase 4+)

1. **실시간 협업**
   - Google Slides처럼 여러 사용자 동시 편집
   - AI 제안을 팀원과 공유

2. **음성 입력**
   - Whisper API로 음성→텍스트→PPT
   - 회의록 자동 PPT 변환

3. **비디오 생성**
   - PPT → 자동 나레이션 비디오
   - 각 슬라이드 설명 음성 합성

4. **다국어 자동 번역**
   - PPT 작성 후 원클릭 번역
   - 레이아웃 자동 조정

5. **데이터 연동**
   - Excel/Google Sheets 자동 차트화
   - 실시간 데이터 업데이트 PPT

---

## 📞 지원 및 커뮤니티

### 개발 중 질문
- Stack Overflow: `[python-pptx]` `[langchain]` 태그
- GitHub Discussions: 각 라이브러리 저장소
- Discord: LangChain, ChromaDB 공식 서버

### 상업화 관련
- Indie Hackers: 창업 커뮤니티
- Product Hunt: 제품 런칭 플랫폼
- Y Combinator Startup School: 무료 강의

---

## 결론

이 전략 문서는 **회사 맞춤형 AI PPT 생성 시스템**의 개발부터 상업화까지 전체 로드맵을 제시합니다.

### 핵심 성공 요소
1. ✅ **차별화된 스타일 학습**: 기존 솔루션과의 명확한 차별점
2. ✅ **빠른 MVP 검증**: 3개월 내 시장 반응 확인
3. ✅ **확장 가능한 아키텍처**: 사용자 증가에 대응
4. ✅ **명확한 수익 모델**: 지속 가능한 비즈니스

### 예상 타임라인
- **3개월**: MVP 완성 및 초기 사용자 확보
- **6개월**: 스타일 학습 고도화 및 베타 런칭
- **12개월**: 정식 서비스 및 수익화 시작
- **18개월+**: 시장 확대 및 기능 확장

이제 `requirements.txt`와 기본 코드 스켈레톤을 생성하여 개발을 시작할 준비를 하시겠습니까?
