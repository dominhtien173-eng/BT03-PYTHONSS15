MAX_CAPACITY = 50
BASE_PRICE = 2000.0

available_seats = 50
flight_revenue = 0.0


def calculate_ticket_cost(ticket_quantity, seat_class):
    """
    Calculate total booking cost.

    Parameters:
        ticket_quantity (int):
            Number of tickets to purchase.

        seat_class (int):
            1 = Economy
            2 = Business

    Returns:
        float:
            Final payment amount including
            airport service fee (5%).
    """

    if seat_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_price * ticket_quantity
    service_fee = subtotal * 0.05

    total_payment = subtotal + service_fee

    return total_payment


def book_tickets(ticket_quantity, total_payment):
    """
    Process ticket booking.

    Parameters:
        ticket_quantity (int)
        total_payment (float)

    Returns:
        bool
    """

    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_payment

    return True


def cancel_tickets(ticket_quantity):
    """
    Process ticket cancellation and refund.

    Parameters:
        ticket_quantity (int)

    Returns:
        float:
            Refund amount.
            Return -1 if invalid.
    """

    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_CAPACITY:
        return -1

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
    """
    Display flight status report.

    Report Format:
        - Maximum capacity
        - Reserved seats
        - Available seats
        - Total revenue

    Parameters:
        None

    Returns:
        None
    """

    booked_seats = MAX_CAPACITY - available_seats

    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def get_class_name(seat_class):
    """
    Convert class code to class name.

    Parameters:
        seat_class (int)

    Returns:
        str
    """

    if seat_class == 1:
        return "Economy"

    return "Business"


def main():
    """
    Main system loop.

    Parameters:
        None

    Returns:
        None
    """

    while True:

        print("============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":

            print("--- ĐẶT VÉ MÁY BAY ---")

            quantity = int(input("Nhập số lượng vé: "))

            if quantity <= 0:
                print("Số lượng vé không hợp lệ.")
                continue

            while True:

                seat_class = int(
                    input(
                        "Chọn hạng vé (1: Economy, 2: Business): "
                    )
                )

                if seat_class in (1, 2):
                    break

                print("Hạng vé không hợp lệ. Vui lòng nhập lại.")

            total_payment = calculate_ticket_cost(
                quantity,
                seat_class
            )

            if seat_class == 1:
                ticket_price = BASE_PRICE
            else:
                ticket_price = BASE_PRICE * 1.5

            subtotal = ticket_price * quantity
            service_fee = subtotal * 0.05

            print("\n-> Xác nhận đặt chỗ:")
            print(
                f"Số lượng: {quantity} | "
                f"Hạng: {get_class_name(seat_class)}"
            )
            print(f"Tạm tính: ${subtotal}")
            print(f"Phí dịch vụ (5%): ${service_fee}")
            print(f"Tổng thanh toán: ${total_payment}")

            success = book_tickets(
                quantity,
                total_payment
            )

            if success:
                print(
                    "Đặt vé thành công! "
                    f"Ghế trống còn lại: "
                    f"{available_seats}"
                )

        elif choice == "2":

            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            quantity = int(
                input("Nhập số lượng vé muốn hủy: ")
            )

            if quantity <= 0:
                print("Số lượng vé không hợp lệ.")
                continue

            refund = cancel_tickets(quantity)

            if refund == -1:

                print(
                    "Lỗi: Số lượng vé hủy "
                    "vượt quá số vé đã bán ra."
                )

            else:

                print(
                    f"Hủy vé thành công. "
                    f"Hệ thống đã hoàn lại: "
                    f"${refund} "
                    "(80% giá cơ bản)."
                )

                print(
                    f"Ghế trống hiện tại: "
                    f"{available_seats}"
                )

        elif choice == "3":

            display_flight_status()

        elif choice == "4":

            print(
                "Đóng hệ thống. "
                "Cảm ơn đã sử dụng SKYBOOKING."
            )

            break

        else:

            print("Lựa chọn không hợp lệ.")

main()