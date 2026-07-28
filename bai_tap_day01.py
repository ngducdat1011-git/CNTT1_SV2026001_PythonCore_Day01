raw_cart = [
    {"id": "SP1", "ten": " Áo sơ mi nam ", "gia": 150000, "sl": 2, "danh_muc": "Thời trang"},
    {"id": "SP2", "ten": "Quần tây ", "gia": 250000, "sl": 1, "danh_muc": "Thời trang"},
    {"id": "SP3", "ten": " Giày thể thao ", "gia": 450000, "sl": 1, "danh_muc": "Giày dép"},
    {"id": "SP4", "ten": "Tất cổ ngắn ", "gia": 30000, "sl": 5, "danh_muc": "Phụ kiện"}
]

#Bài 1
for product in raw_cart:
    product['ten'] = product['ten'].strip()
    product['tong_tien'] = product['gia']*product['sl']

new_product = {
    "id": "SP5",
    "ten": "Áo Spain World Cup",
    "gia": 500000,
    "sl": 1,
    "danh_muc": "Thời trang"
}

new_product['tong_tien'] = new_product['gia'] * new_product['sl']
raw_cart.append(new_product)

for product in raw_cart:
    if product['id'] == 'SP4':
        raw_cart.remove(product)
        break
print('bài 1:')
for product in raw_cart:
    print(product)
   
#Bài 2 
categories = {product['danh_muc'] for product in raw_cart}

products = [
    product['ten']
    for product in raw_cart
    if product['tong_tien'] > 200000
]

print('Danh mục duy nhất (Set):')
print(categories)

print('Sản phẩm > 200k (List Comprehension):')
print(products)