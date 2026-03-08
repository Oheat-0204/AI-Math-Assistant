import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font

# input 엑셀 파일 불러오기
input_path = "학생_과제_정리.xlsx"
df = pd.read_excel(input_path)

# GPT 첨삭 pdf 파일 리스트
feedback_pdfs = ["첨삭_미적분_이화학_20251003.pdf","첨삭_선형대수_김국어_20250001.pdf","첨삭_선형대수_이물리_20251002.pdf"]

# 학번과 첨삭 pdf 매칭
df['첨삭_pdf'] = df['학번'].apply(lambda x : next((pdf for pdf in feedback_pdfs if str(x)in pdf), ""))

# 엑셀로 저장 
output_path = "학생_과제_첨삭추가.xlsx"
df.to_excel(output_path, index=False)

# 하이퍼링크 추가
wb = load_workbook(output_path)
ws = wb.active

# '제출파일'과 '첨삭_pdf' 열 인덱스 찾기
file_col_idx = df.columns.get_loc("제출파일") +1 
feedback_col_idx = df.columns.get_loc("첨삭_pdf") + 1 # openpyxl은 1부터 인덱싱

# 하이퍼링크 적용
for row in range(2, len(df)+2): # 데이터 행 반복
    # 제출 파일 하이퍼링크 유지
    file_path = ws.cell(row=row, column=file_col_idx).value
    if file_path:
        ws.cell(row=row, column=file_col_idx).hyperlink = file_path
        ws.cell(row=row, column=file_col_idx).value = file_path
        ws.cell(row=row, column=file_col_idx).font = Font(color="0000FF", underline="single")
        # 첨삭 pdf 하이퍼링크 삽입
    feedback_pdf = ws.cell(row=row, column=feedback_col_idx).value
    if feedback_pdf:
        ws.cell(row= row, column=feedback_col_idx).hyperlink = feedback_pdf
        ws.cell(row= row, column=feedback_col_idx).value = feedback_pdf
        ws.cell(row= row, column=feedback_col_idx).font = Font(color="0000FF", underline="single")

wb.save(output_path)

print(f"첨삭 PDF 하이퍼링크가 성공적으로 추가되었습니다: {output_path}")








