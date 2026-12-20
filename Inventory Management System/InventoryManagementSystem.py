from pathlib import Path


FILE_PATH = Path(__file__).resolve().parent / "inventory.txt"


def update_stock(item_name, quantity_change, default_price=0.0):
    items = []
    found = False


    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                raw = line.strip()
                if not raw:
                    continue

                parts = raw.split(",")
                if len(parts) != 3:
                    print(f"[ข้ามบรรทัดที่ {line_num}] รูปแบบไม่ถูกต้อง: {raw}")
                    continue

                try:
                    name = parts[0].strip()
                    qty = int(parts[1].strip())
                    price = float(parts[2].strip())
                except ValueError:
                    print(f"[ข้ามบรรทัดที่ {line_num}] จำนวนหรือราคาไม่ใช่ตัวเลข: {raw}")
                    continue


                if name == item_name:
                    qty = max(0, qty + quantity_change)
                    found = True

                items.append((name, qty, price))
    except FileNotFoundError:
        print("ยังไม่พบไฟล์ inventory.txt -> จะสร้างไฟล์ใหม่ให้อัตโนมัติ")


    if not found:
        new_qty = max(0, quantity_change)
        items.append((item_name, new_qty, default_price))
        print(f"เพิ่มสินค้าใหม่: {item_name} (จำนวน {new_qty}, ราคา {default_price:.2f} บาท)")
    else:
        print(f"อัปเดตสต็อก '{item_name}' เรียบร้อยแล้ว ({quantity_change:+d})")


    with open(FILE_PATH, "w", encoding="utf-8") as file:
        for name, qty, price in items:
            file.write(f"{name},{qty},{price}\n")


def calculate_total_value():
    total_value = 0.0

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                raw = line.strip()
                if not raw:
                    continue

                parts = raw.split(",")
                if len(parts) != 3:
                    print(f"[ข้ามบรรทัดที่ {line_num}] รูปแบบไม่ถูกต้อง: {raw}")
                    continue

                try:
                    qty = int(parts[1].strip())
                    price = float(parts[2].strip())
                except ValueError:
                    print(f"[ข้ามบรรทัดที่ {line_num}] จำนวนหรือราคาไม่ใช่ตัวเลข: {raw}")
                    continue

                total_value += qty * price

        print(f"มูลค่ารวมของสินค้าทั้งหมดในสต็อก: {total_value:,.2f} บาท")
        return total_value

    except FileNotFoundError:
        print("ไม่พบไฟล์ inventory.txt กรุณาเพิ่มข้อมูลสินค้าก่อน")
        return 0.0



if __name__ == "__main__":
    update_stock("สมุด", 10, 25.0)
    update_stock("ปากกา", 50, 12.5)
    update_stock("สมุด", -3)
    update_stock("ปากกา", 20)
    calculate_total_value()