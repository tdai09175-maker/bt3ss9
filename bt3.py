order_list = ['GE001','GE002','GE003'];

while True:
    print('=============Menu===============');
    print('1.Hiển thị danh sách đơn hàng.');
    print('2.Thêm đơn hàng mới.');
    print('3.Xóa đơn hàng thêm mã.');
    print('4.Thoát chương trình.');
    choice = input('Nhập lựa chọn của bạn:');

    match choice:
        case '1':
            print('Danh sách đơn hàng:');
            for i in range (0, len(order_list)):
                print(order_list[i]);

        case '2':
            order_list.append('ge004'.upper().strip());
            print(order_list);
        
        case '3':
            flag=0;
            delete_name = input('Nhập mã đơn hàng cần xóa:');
            for i in range (0,len(order_list)):
                if(delete_name == order_list[i]):
                    flag=i;
                    order_list.pop(i);
                    print('Danh sách sau khi xóa',order_list)
                    break;
                
            else:
                print('Không tìm thấy.')