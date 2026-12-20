from pathlib import Path
base = Path(__file__).resolve().parent.parent
log_path = base / 'writing-and-appending' /  'txt' / 'activity_log.txt'
log_path2 = base / 'writing-and-appending' /  'txt' / 'summary.txt'



def generate_summary():
    try:
        with open(log_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print('ไม่พบไฟล์ activity_log')
        return

    totalminute = 0
    frequency = {}

    for line in lines:
        line = line.strip()
        if not line:
            continue

        part = line.split(',')
        category = part[0].strip()
        minute = int(part[1].strip())

        totalminute += minute
        frequency[category] = frequency.get(category, 0) + 1

    if not frequency:
        print('ไม่มีข้อมูลสำหรับสรุปผล')
        return

    most_frequent = max(frequency, key=frequency.get)
    max_count = frequency[most_frequent]

    with open(log_path2, 'w', encoding='utf-8') as sum_file:
        sum_file.write(f'เวลาที่ใช้ทำกิจกรรมหมด: {totalminute} นาที\n')
        sum_file.write(f'กิจกรรมที่ใช้เวลาทำบ่อยที่สุด: {most_frequent} ทำไป {max_count} ครั้ง')


generate_summary()