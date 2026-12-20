from pathlib import Path
base = Path(__file__).resolve().parent.parent
log_path = base / 'writing-and-appending' /  'txt' / 'activity_log.txt'



def read_log():
    try:
        with open(log_path, 'r', encoding='utf-8') as file:
            print('ข้อมูลในไฟล์ activity_log')
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print('ไม่พบไฟล์ activity_log.txt กรุณาบันทึกข้อมูลก่อน')

read_log()