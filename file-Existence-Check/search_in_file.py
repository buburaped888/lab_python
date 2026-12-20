def search_in_file(filename, keyword):
    found_lines = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                if keyword in line:
                    found_lines.append(line_num)

        if found_lines:
            print(f"พบคำว่า '{keyword}' ในบรรทัดที่: {found_lines}")
        else:
            print(f"ไม่พบคำว่า '{keyword}' ในไฟล์ {filename}")
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ {filename}")

search_in_file('student-grade-processor/txt/grade_report.txt', 'Somsak')