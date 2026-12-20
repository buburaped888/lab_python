def count_words_and_lines(filename="activity_log.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()

        num_lines = len(lines)
        num_words = sum(len(line.split()) for line in lines)

        print(f"ไฟล์ {filename} มีทั้งหมด {num_lines} บรรทัด")
        print(f"มีจำนวนคำทั้งหมด {num_words} คำ")
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ {filename}")

count_words_and_lines('writing-and-appending/txt/activity_log.txt')