# Creators Mark

이미지를 AI 영상으로 변환하는 플랫폼입니다. 사용자가 이미지를 업로드하고 템플릿 프롬프트를 선택하면 AI가 이미지를 기반으로 영상을 생성합니다.

## 🎯 프로젝트 개요

Creators Mark는 이미지와 템플릿 프롬프트를 활용하여 AI 기반 영상을 생성하는 웹 플랫폼입니다. 사용자는 간단한 이미지 업로드와 템플릿 선택만으로 고품질의 영상을 제작할 수 있습니다.

## 🛠 기술 스택

### Backend
- **Django**: Python 기반 웹 프레임워크
- **Django REST Framework**: RESTful API 구축
- **Python 3.9+**

### Frontend
- **React**: 사용자 인터페이스 구축
- **TypeScript**: 타입 안정성
- **Vite**: 빠른 개발 환경 및 빌드 도구

### AI/ML
- 이미지 처리 및 영상 생성 AI 모델 (추후 통합 예정)

## 📁 프로젝트 구조

```
creators-mark/
├── backend/              # Django 백엔드
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/          # Django 설정
│   ├── apps/            # Django 앱들
│   └── media/           # 업로드된 파일 저장
├── frontend/            # React 프론트엔드
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## 🚀 시작하기

### 사전 요구사항

- Python 3.9 이상
- Node.js 18 이상
- npm 또는 yarn

### Backend 설정

1. 백엔드 디렉토리로 이동:
```bash
cd backend
```

2. 가상 환경 생성 및 활성화:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. 의존성 설치:
```bash
pip install -r requirements.txt
```

4. 데이터베이스 마이그레이션:
```bash
python manage.py migrate
```

5. 개발 서버 실행:
```bash
python manage.py runserver
```

백엔드 서버는 `http://localhost:8000`에서 실행됩니다.

### Frontend 설정

1. 프론트엔드 디렉토리로 이동:
```bash
cd frontend
```

2. 의존성 설치:
```bash
npm install
# 또는
yarn install
```

3. 개발 서버 실행:
```bash
npm run dev
# 또는
yarn dev
```

프론트엔드 서버는 `http://localhost:5173`에서 실행됩니다.

## 📝 주요 기능

- [ ] 이미지 업로드
- [ ] 템플릿 프롬프트 선택
- [ ] AI 영상 생성
- [ ] 생성된 영상 다운로드
- [ ] 생성 이력 관리

## 🔧 환경 변수 설정

### Backend
`.env` 파일을 `backend/` 디렉토리에 생성하고 다음 변수들을 설정하세요:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Frontend
`.env` 파일을 `frontend/` 디렉토리에 생성하고 다음 변수들을 설정하세요:

```env
VITE_API_BASE_URL=http://localhost:8000/api
```

## 📄 라이선스

이 프로젝트는 개인 프로젝트입니다.

## 🤝 기여

이슈 및 풀 리퀘스트를 환영합니다!
