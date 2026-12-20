from pathlib import Path
base = Path(__file__).resolve().parent.parent
log_path = base / 'writing-and-appending' /  'txt' / 'activity_log.txt'



def log_activity():
    category = input('ชื่อหมวดหมู่กิจกรรม: ').strip()
    time = int(input('จำนวนเวลาที่ใช้(นาที): '))

    with open(log_path, 'a', encoding='utf-8') as file:
        file.write(f'{category}, {time}\n')

    print(f"บันทึกข้อมูล '{category}, {time}' เรียบร้อยแล้ว")

log_activity()