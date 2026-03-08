import zipfile
import pandas as pd
import re
from openpyxl import load_workbook
from openpyxl.styles import Font

#ZIP 파일 경로
zip_path = "과제_파일.zip"

#ZIP 파일 열기
with zipfile.ZipFile(zip_path,'r') as zip_ref :
    # 모든 하위 폴더와 하위 폴더의 pdf 파일 목록 추출(한글 인코리 처리)
    file_list = [f.encode('cp437').decode('euc-kr') for f in zip_ref.namelist() if f.endswith('.pdf')]

#디버깅: pdf 파일 목록 확인
print("ZIP 파일 내 pdf 목록:")
for file in file_list:
    print(file)

#과제 파일 명에서 이름과 학번 추출
student_data = [] 
pattern = r".*/(.+?)_(.+?)_(\d{8})\.pdf" # 파일명 패턴 추출 : 과제이름_이름_학번.pdf

for file in file_list:
    match = re.match(pattern, file) # 폴더 경로 제거 후 파일명만 추출 
    if match :
        name = match.group(2)
        student_id = match.group(3)
        clean_filename = file.split('/')[-1]
        student_data.append({"이름" : name, "학번" : student_id, "제출파일" : clean_filename}) 
    else:
        print(f"패턴 불일치: {file}")

#데이터 프레임으로 변환
df = pd.DataFrame(student_data)

output_csv = "학생_과제_정리.csv"
df.to_csv(output_csv, index=False, encoding= 'utf-8-sig')

output_excel = "학생_과제_정리.xlsx"
df.to_excel(output_excel, index= False)

# 하이퍼링크 추가
wb = load_workbook(output_excel)
ws = wb.active

# '파일명' 열 인덱스 찾기
file_col_idx = df.columns.get_loc("제출파일") +1 # openpyxl은 1부터 인덱싱 

#하이퍼링크 적일
for row in range(2, len(df)+2):
    file_path = ws.cell(row=row, column=file_col_idx).value
    if file_path:
        ws.cell(row=row, column=file_col_idx).hyperlink = file_path
        ws.cell(row=row, column=file_col_idx).font = Font(color="0000FF", underline="single")

wb.save(output_excel)


print(f"CSV 파일이 성공적으로 저장되었습니다: {output_csv}")
print(f"엑셀 파일이 성공적으로 저장되었습니다: {output_excel}")

