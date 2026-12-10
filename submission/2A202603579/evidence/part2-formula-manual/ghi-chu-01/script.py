import csv

# Mở file shipments.csv để đọc dữ liệu
with open('workspace/data/shipments.csv', 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    shipments = list(reader)

# Tạo danh sách để lưu kết quả
fees = []

# Duyệt qua từng hàng trong shipments
for shipment in shipments:
    ma_van_don = shipment['ma_van_don']
    khach_hang = shipment['khach_hang']
    tuyen = shipment['tuyen']
    can_nang_kg = float(shipment['can_nang_kg'])
    khoang_cach_km = float(shipment['khoang_cach_km'])
    
    # Tính phí theo công thức
    phi = 15000 + 2000 * can_nang_kg + 300 * khoang_cach_km
    
    # Thêm vào danh sách kết quả
    fees.append({
        'ma_van_don': ma_van_don,
        'phi': phi
    })

# Ghi kết quả vào file fees.csv
with open('workspace/out/fees.csv', 'w', encoding='utf-8', newline='') as csvfile:
    fieldnames = ['ma_van_don', 'phi']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(fees)