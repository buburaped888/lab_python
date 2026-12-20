import os

def safe_open(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            print(f"--- เนื้อหาในไฟล์ {filename} ---")
            print(content)
    else:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("New File Created")
        print(f"ไม่พบไฟล์ {filename} -> สร้างไฟล์ใหม่เรียบร้อยแล้ว")

safe_open('student-grade-processor/txt/grade_report.txt')