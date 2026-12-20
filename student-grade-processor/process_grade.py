from pathlib import Path

base = Path(__file__).resolve().parent.parent
scores_path = base / 'student-grade-processor' / 'txt' / 'students_scores.txt'
report_path = base / 'student-grade-processor' / 'txt' / 'grade_report.txt'

def process_grades():
    with (
        open(scores_path, 'r', encoding='utf-8') as file1,
        open(report_path, 'w', encoding='utf-8') as file2,
    ):
        for line in file1:
            line = line.strip()
            if not line:
                continue
            name, score_str = line.split(',')
            name = name.strip()
            score = int(score_str.strip())

            if score >= 80:
                grade = 'A'
            elif score >= 50:
                grade = 'P'
            else:
                grade = 'F'

            file2.write(f'ชื่อ: {name} - เกรด: {grade}\n')

process_grades()