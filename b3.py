import sys

available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_ticket_price(num_seats, ticket_class):
    """Calculates the total ticket price based on seats and class.

    Args:
        num_seats (int): Number of tickets.
        ticket_class (int): 1 for Economy, 2 for Business.

    Returns:
        float: Total cost including 5% service fee.
    """
    match ticket_class:
        case 1:
            price_per_seat = BASE_PRICE
            class_name = "Economy"
        case 2:
            price_per_seat = BASE_PRICE * 1.5
            class_name = "Business"

    subtotal = price_per_seat * num_seats
    service_fee = subtotal * 0.05
    total_cost = subtotal + service_fee

    print("\n-> Xác nhận đặt chỗ:")
    print(f"   Số lượng: {num_seats} | Hạng: {class_name}")
    print(f"   Tạm tính: ${subtotal:.1f}")
    print(f"   Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"   Tổng thanh toán: ${total_cost:.1f}")

    return total_cost


def process_booking(num_seats, total_cost):
    global available_seats, flight_revenue

    if num_seats > available_seats:
        print(
            f"\n[LỖI] Đặt vé thất bại! Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống."
        )
        return

    available_seats = available_seats - num_seats
    flight_revenue = flight_revenue + total_cost
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def process_refund(num_seats):
    global available_seats, flight_revenue

    if available_seats + num_seats > 50:
        print(
            "\n[LỖI] Hủy vé thất bại: Số lượng vé hủy vượt quá số vé đã bán ra."
        )
        return 0.0

    refund_amount = num_seats * (BASE_PRICE * 0.8)
    available_seats = available_seats + num_seats
    flight_revenue = flight_revenue - refund_amount

    return refund_amount


def display_flight_status():
    booked_seats = 50 - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


while True:
    print("\n============= SKYBOOKING SYSTEM =============")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=============================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            num_seats_str = input("Nhập số lượng vé: ")
            if not num_seats_str.isdigit():
                print("[LỖI] Vui lòng nhập số nguyên dương hợp lệ.")
                continue
            num_seats = int(num_seats_str)
            if num_seats <= 0:
                print("[LỖI] Số lượng vé phải lớn hơn 0.")
                continue

            ticket_class_str = input("Chọn hạng vé (1: Economy, 2: Business): ")
            if ticket_class_str != "1" and ticket_class_str != "2":
                print("[LỖI] Hạng vé không hợp lệ! Vui lòng chọn 1 hoặc 2.")
                continue
            ticket_class = int(ticket_class_str)

            total_cost = calculate_ticket_price(num_seats, ticket_class)
            process_booking(num_seats, total_cost)

        case "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            num_seats_str = input("Nhập số lượng vé muốn hủy: ")
            if not num_seats_str.isdigit():
                print("[LỖI] Vui lòng nhập số nguyên dương hợp lệ.")
                continue
            num_seats = int(num_seats_str)
            if num_seats <= 0:
                print("[LỖI] Số lượng hủy phải lớn hơn 0.")
                continue

            refunded_money = process_refund(num_seats)
            if refunded_money > 0:
                print(
                    f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refunded_money:.1f} (80% giá cơ bản)."
                )
                print(f"Ghế trống hiện tại: {available_seats}")

        case "3":
            display_flight_status()

        case "4":
            print("\nCảm ơn bạn đã sử dụng SkyBooking System. Hẹn gặp lại!")
            sys.exit()

        case _:
            print("[LỖI] Chức năng không hợp lệ, vui lòng chọn từ 1 đến 4.")