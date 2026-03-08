# AI 수학 조교 프로그램 (AI Math Tutor Program)

본 프로젝트는 **OCR(광학 문자 인식)** 기술과 **AI(GPT)**를 활용하여 학생들의 수학 과제를 자동으로 분석하고 피드백을 제공하는 'AI 수학 조교 프로그램'의 개발 및 관리 도구 모음입니다. 

숭실대학교 글로벌미디어학부 **박진호 교수님 연구실(Global Media Lab)**에서 수행되었습니다.

## 📌 프로젝트 개요
- **목표**: 자율전공 신입생을 대상으로 하는 수학 교과목의 과제 피드백 과정을 자동화하여 교육 효율성 증대
- **핵심 기능**:
  - OCR 기술을 이용한 학생들의 수기 과제 인식 및 분석
  - AI를 활용한 맞춤형 첨삭 PDF 생성
  - 교수자용 통합 데이터 관리 및 학생용 개인별 결과 확인 시스템(보호 시트) 구축

## 📂 주요 폴더 및 파일 구성

### 1. Excelization (과제 관리 자동화 도구)
파이썬을 활용하여 대량의 과제 데이터를 엑셀로 정규화하고 관리하는 프로세스입니다.
- `input_excelization.py`: ZIP 파일 내의 PDF 과제 파일에서 학번/이름을 추출하여 데이터베이스화(Excel/CSV)합니다.
- `output_excelization.py`: 생성된 AI 첨삭 피드백 PDF를 해당 학생의 데이터와 매칭하고 하이퍼링크를 생성합니다.
- `result_protection_viewer.py`: 학생 개개인이 자신의 학번과 식별자를 입력했을 때만 본인의 점수와 피드백을 확인할 수 있도록 보안이 적용된 엑셀 시트를 생성합니다.

### 2. Math & Simulation Codes (R Scripts)
프로그램 내에서 활용되거나 관련 연구에서 수행된 다양한 수학적 시뮬레이션 코드들입니다.
- `2078OT_xx_Codes`: R 언어를 이용한 통계 및 금융 수학 시뮬레이션 (Cointegration, GARCH, Neural Network, Price Simulation 등)

### 3. Documentation
- `AI 수학 조교 프로그램 개발 보고서.pdf`: 프로젝트의 설계 의도, 데이터 처리 방식 및 구현 방법이 상세히 기술된 보고서입니다.
- `AI 수학 조교 프로그램_발표자료.pptx`: 프로젝트의 주요 성과와 시연 내용을 담은 발표 자료입니다.

## 🛠 기술 스택
- **Languages**: Python (Pandas, Openpyxl), R
- **AI/OCR**: OCR (Handwritten Math Recognition), GPT-based Feedback Generation
- **Tools**: Microsoft Excel (Automation & Security)

## 🎓 연구실 정보
- **소속**: 숭실대학교 글로벌미디어학부
- **지도교수**: 박진호 교수님
- **연구원**: 김태호, 이금주

---
본 프로그램은 교육 현장에서의 실질적인 AI 활용 사례를 구축하기 위해 개발되었습니다. 관련 문의는 숭실대학교 글로벌미디어학부 박진호 교수님 연구실로 연락 바랍니다.
