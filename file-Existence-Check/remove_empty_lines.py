def remove_empty_lines(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()

        non_empty_lines = [line for line in lines if line.strip() != ""]

        with open(filename, "w", encoding="utf-8") as file:
            file.writelines(non_empty_lines)

        print(f"ลบบรรทัดว่างออกจากไฟล์ {filename} เรียบร้อยแล้ว")
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ {filename}")

remove_empty_lines('file-Existence-Check/txt/activity_log_backup.txt')