# GLOBAL
available_seats = 50 
flight_revenue = 0.0 
BASE_PRICE = 2000.0 

""" 
    Người dùng vào menu 
    - nếu chọn 1 
    Đặt được vé máy bay
    - nếu chọn chức nawgn 2:
    hoàn lại tiền của chuyến bay cũng như hoàn vé
    - nếu 3
    xem được tình trạng của chuyến bay đó
    TỔNG DANH THU PHẢI LÀ BIẾN TOÀN CỤC TẠI VÌ ĐỂ CÓ THỂ TÍNH ĐƯỢC SỐ DOANH THU CỦA MỖI MÁY BAY VÀ CỘNG LẠI VÀO
    CHỨ KHÔNG DÀI DÒNG PHẢI ĐỂ TÊN BIẾN BẰNG LẠI HÀM TRẢ RETURN 
"""

# HÀM 
def show_menu():
    """ 
        Hàm hiện menu
            + Đầu vào: không có
            + Đầu ra: để người dùng nhập menu cho người dùng
    """
    return int(input(
        f"{"SỜ CAI BỐC KING SYSTEM".center(60,"=")} \n"
        f"{"chuyến bay: VN2026 | Khởi hành: Hà Nội".ljust(60," ")} \n"
        f"{"1. Đặt vé máy bay".ljust(60," ")} \n"
        f"{"2. Hủy vé & hoàn tiền".ljust(60," ")} \n"
        f"{"3. Xem tình trạng chuyến bay".ljust(60," ")} \n"
        f"{"4. Đóng hệ thống".ljust(60," ")} \n"
        f"{"="*60} \n"
        f">> Chọn chức năng (1-4): "
        ))
def insert_seat_plane(quantity, type):
    """ 
        HÀM ĐẶT CHỖ TRƯỚC CHO MÁY BAY
    """
    global BASE_PRICE
    global available_seats
    if(type == "1"):
        price_type = BASE_PRICE * quantity
    else:
        price_type = (BASE_PRICE * 1.5) * quantity
    extra_fee = price_type * 0.05
    
    result_price = price_type + extra_fee
    print(
        f"-> Xác nhận đặt chỗ: \n"
        f"Số lượng {quantity} | Hạng {"Business" if (type == "2") else "Economy"} \n"
        )
    
    print()
    available_seats -= quantity
    return (extra_fee, result_price)

def redo_ticket_from_plane(quanity):
    """ 
    HÀM HỦY VÀ SẼ HOÀN LẠI VÉ 
        ĐẦU VÀO SẼ NHẬP SỐ LƯỢNG MÀ VÉ MUỐN HỦY
        NẾU PHUG HỢP THÌ SẼ TRẢ LẠI SỐ TIỀN VỚI 80% GIÁ CƠ BẢN
    """
    refund_seat = 0.08
    global BASE_PRICE
    global available_seats
    global flight_revenue
    available_seats += quanity
    flight_revenue -= (quanity * BASE_PRICE)*refund_seat
    print("="*60)
    print(
        f"Hủy vé thành công. Hệ thông đã hoàn lại ${(quanity * BASE_PRICE)*refund_seat} (80% giá cơ bản) \n"
        f"Ghế trống hiện tại: {available_seats}"
    )
    print("="*60)
def show_status_plane():
    """ 
        HÀM ĐỂ XEM TÌNH TRẠNG CỦA CHUYẾN BAY
        BAO GỒM SỨC CHỨA TỐI ĐA
        GHẾ ĐÃ DẶT VÀ GHẾ TRỐNG CŨNG NHƯ TỔNG DANH THU HIỆN TẠI
    """
    global available_seats
    global flight_revenue
    print(
        "--- TÌNH TRẠNG CHUYẾN BAY VN2026 --- \n"
        f"Sức chưa tối đa: 50 \n"
        f"Ghế đã đặt: {50 - available_seats} \n"
        f"Ghế trống: {available_seats} \n"
        f"Tổng doanh thu hiện tại: ${flight_revenue}"
        )
def management_menu():
    """ 
    HÀM QUẢN LÝ MENU 
    ĐẦU VÀO: KHÔNG CÓ 
    ĐẦU RA: THÔNG BÁO TỪ CÁC CHỨC NĂNG
    """
    global available_seats
    global flight_revenue
    while True:
        try:
            choose = show_menu()
        except:
            print("Lỗi vì lựa chọn không khớp kiểu dữ liệu !")
            continue 
        match choose:
            case 1:
                print()
                while True:
                    try:
                        number_of_ticket = int(input("Vui lòng nhập số lượng vé: "))
                    except:
                        print("Số lượng không khớp với kiểu dữ liệu !")
                        continue 
                    if(number_of_ticket < 0):
                        print("Số lượng không được âm !")
                        continue 
                    if(number_of_ticket > available_seats):
                        print("Số lượng vé quá nhiều so với trong buồng !")
                        continue 
                    break 
                while True:
                    type_people = input("Vui lòng chọn hạng vé (1: Economy, 2: Business): ").strip()
                    if(not type_people):
                        print("Lựa chọn không được để trống !")
                        continue
                    if(type_people not in ["1", "2"]):
                        print("Lựa chọn chỉ được trong khoảng [1-2] !")
                        continue
                    break 
                fee_in,total_price = insert_seat_plane(number_of_ticket, type_people)
                flight_revenue += total_price
                print(
                    f"Phí dịch vụ (5%): ${fee_in} \n"
                    f"Tổng thanh toán: ${total_price} \n"
                    f"Đặt vé thành công ! Ghế trống còn lại là: {available_seats} \n"
                )
                print()
            case 2:
                print()
                print("--- HỦY VÉ & HOÀN TIỀN --- ")
                while True:
                    try:
                        number_to_refund =int(input("Vui lòng nhập số lượng ghế muốn được hủy: "))
                    except:
                        print("Số lượng hoàn trả không phù hợp !")
                        continue 
                    if(number_to_refund + available_seats > 50):
                        print(f"Tổng số lượng ghế hoàn lại không được lớn hơn 50 ! chỉ được hoàn được {50 - available_seats}")
                        continue 
                    break 
                
                redo_ticket_from_plane(number_to_refund)
                print()
            case 3:
                print()
                show_status_plane()
                print()
            case 4:
                print()
                print("Cảm on vì đã sử dụng chương trình")
                print()
                break
            case _:
                print("Lựa chọn menu không hợp lệ !")
                
""" 
HÀM MAIN
    + ĐẦU VÀO : KHÔNG CÓ
    + ĐẦU RA: CHỈ CHẠY THEO HÀM
"""
def main():
    management_menu()
    
if(__name__ == "__main__"):
    main()
                    
            
    
    