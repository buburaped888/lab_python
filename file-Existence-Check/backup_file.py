def backup_file(original, target):
    try:
        with open(original, "r", encoding="utf-8") as src:
            content = src.read()

        with open(target, "w", encoding="utf-8") as dst:
            dst.write(content)

        print(f"คัดลอกไฟล์จาก {original} ไปยัง {target} เรียบร้อยแล้ว")
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ต้นทาง {original}")

backup_file('writing-and-appending/txt/activity_log.txt', 'file-Existence-Check/txt/activity_log_backup.txt')