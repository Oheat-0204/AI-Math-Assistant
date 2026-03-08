import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Protection

# 학생 정보 불러오기
student_info_path = "학생_정보.xlsx"
student_info_df = pd.read_excel(student_info_path,engine='openpyxl')

# 과제 및 첨삭 정보 불러오기
assignment_path = "학생_과제_첨삭추가.xlsx"
try:
    assignment_df = pd.read_excel(assignment_path,  engine='openpyxl')
except FileNotFoundError:
    print(f"파일을 찾을 수 없습니다: {assignment_path}")
    exit()
except Exception as e:
    print(f"엑셀 파일을 읽는 도중 오류 발생: {e}")
    exit()


# 학생 정보와 과제 정보 병합
merged_df = pd.merge(assignment_df, student_info_df, on="학번", how="left")

# 병합된 데이터 컬럼 확인
print("병합된 데이터 컬럼:", merged_df.columns.tolist())

# 보호 시트 엑셀 파일 생성
wb = Workbook()
ws = wb.active

# 학번 및 식별자 입력란 설정
ws.append(["학번 기입",""]) # 학번 입력란
ws.append(["식별자 기입", ""]) # 식별자 입력란


# 입력란 강조
ws['B1'].fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
ws['B2'].fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
ws['A1'].font = Font(bold=True)
ws['A2'].font = Font(bold=True)

# 데이터 영역 설정
columns = ["이름", "학번", "식별자", "제출파일", "첨삭_pdf"]
ws.append(columns)

# 데이터 추가
for index, row in merged_df.iterrows():
    name = row['이름_y'] if '이름_y' in merged_df.columns else ""
    student_id = row['학번'] if '학번' in merged_df.columns else ""
    identifier = row['식별자'] if '식별자' in merged_df.columns else ""
    submission_file = row['제출파일'] if '제출파일' in merged_df.columns else ""
    feedback_pdf = row['첨삭_pdf'] if '첨삭_pdf' in merged_df.columns else ""

    current_row = index + 4  # 데이터 시작 행
    student_id_cell = 'B1'  # 학번 입력 셀
    identifier_cell = 'B2'  # 식별자 입력 셀

     # 모든 데이터에 조건부 표시 적용
    ws.cell(row=current_row, column=1).value = f'=IF(AND({student_id_cell}={student_id}, {identifier_cell}="{identifier}"), "{name}", "")'
    ws.cell(row=current_row, column=2).value = f'=IF(AND({student_id_cell}={student_id}, {identifier_cell}="{identifier}"), "{student_id}", "")'
    ws.cell(row=current_row, column=3).value = f'=IF(AND({student_id_cell}={student_id}, {identifier_cell}="{identifier}"), "{identifier}", "")'

    # 제출 파일 및 첨삭 PDF에 조건부 하이퍼링크 추가 및 폰트 스타일 적용
    submission_cell = ws.cell(row=current_row, column=4)
    feedback_cell = ws.cell(row=current_row, column=5)
    submission_cell.value = f'=IF(AND({student_id_cell}={student_id}, {identifier_cell}="{identifier}"), HYPERLINK("{submission_file}", "{submission_file}"), "")'
    feedback_cell.value = f'=IF(AND({student_id_cell}={student_id}, {identifier_cell}="{identifier}"), HYPERLINK("{feedback_pdf}", "{feedback_pdf}"), "")'


    # 파란색 폰트와 밑줄 적용
    submission_cell.font = Font(color="0000FF", underline="single")
    feedback_cell.font = Font(color="0000FF", underline="single")

# 엑셀 파일 저장
protected_output_path = "학생_결과_확인_보안시트.xlsx"
wb.save(protected_output_path)

print(f"학생 보호 시트가 성공적으로 생성되었습니다: {protected_output_path}")



