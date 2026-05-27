correct_pass = 79;
found = False;
print('Bạn có 5 lần chọn');
for i in range(1, 6):
    password = int(input('Nhập vào con số mà bạn chọn: '))
    if password == correct_pass:
        print('=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!');
        found = True;
        break;
    elif password > correct_pass:
        print('Bạn vừa nhập số lớn hơn số may mắn của hệ thống!');
    else:
        print('Bạn vừa nhập số nhỏ hơn số may mắn của hệ thống!');

if not found:
    print('Bạn đã hết lượt. Chúc may mắn lần sau');