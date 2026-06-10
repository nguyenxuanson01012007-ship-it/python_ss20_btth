    import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def display_tickets(tickets):
    """Hiển thị danh sách vé."""

    logging.info("User viewed ticket list.")

    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print("Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)

    for ticket in tickets:
        try:
            seat_row, seat_number = ticket["seat"]

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']:<6} | "
                f"{ticket['buyer_name']:<16} | "
                f"{ticket['price']:<7} | "
                f"{seat_row}-{seat_number:<5} | "
                f"{status}"
            )

        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(
                f"Missing key while displaying ticket: {error}"
            )

    print("-" * 60)


def get_valid_price():
    """Nhập giá vé hợp lệ."""

    while True:
        try:
            price = float(input("Nhập giá vé: "))

            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue

            return price

        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Invalid price input while booking ticket"
            )


def get_valid_seat_number(message):
    """Nhập số ghế hợp lệ."""

    while True:
        try:
            seat_number = int(input(message))

            if seat_number <= 0:
                print("Số ghế phải lớn hơn 0.")
                continue

            return seat_number

        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")


def book_ticket(tickets):
    """Đặt vé mới."""

    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip()

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(
                f"Duplicate ticket ID entered: {ticket_id}"
            )
            return

    buyer_name = input("Nhập tên khách hàng: ").strip()

    price = get_valid_price()

    seat_row = input("Nhập khu vực ghế: ").strip().upper()

    seat_number = get_valid_seat_number(
        "Nhập số ghế: "
    )

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number)
    }

    tickets.append(new_ticket)

    print(
        f"Thành công: Đã đặt vé {ticket_id} "
        f"cho khách hàng {buyer_name}."
    )

    logging.info(
        f"Booked new ticket {ticket_id} for {buyer_name}"
    )


def change_seat(tickets):
    """Đổi chỗ ngồi."""

    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input(
        "Nhập mã vé cần đổi chỗ: "
    ).strip()

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            new_row = input(
                "Nhập khu vực ghế mới: "
            ).strip().upper()

            new_number = get_valid_seat_number(
                "Nhập số ghế mới: "
            )

            ticket["seat"] = (
                new_row,
                new_number
            )

            print(
                f"Thành công: Đã đổi chỗ vé "
                f"{ticket_id} sang "
                f"{new_row}-{new_number}."
            )

            logging.info(
                f"Seat changed for ticket "
                f"{ticket_id} to "
                f"{new_row}-{new_number}"
            )
            return

    print(
        f"Không tìm thấy vé mang mã {ticket_id}."
    )

    logging.warning(
        f"Change seat failed - Ticket "
        f"{ticket_id} not found"
    )


def cancel_ticket(tickets):
    """Hủy vé."""

    print("\n--- HỦY VÉ ---")

    ticket_id = input(
        "Nhập mã vé cần hủy: "
    ).strip()

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            if ticket["status"] == "Cancelled":
                print(
                    f"Vé {ticket_id} đã ở trạng thái "
                    f"Cancelled trước đó."
                )
                return

            ticket["status"] = "Cancelled"

            print(
                f"Thành công: Vé {ticket_id} "
                f"đã được hủy."
            )

            logging.warning(
                f"Ticket {ticket_id} has been cancelled."
            )
            return

    print(
        f"Không tìm thấy vé mang mã {ticket_id}."
    )

    logging.warning(
        f"Cancel ticket failed - Ticket "
        f"{ticket_id} not found"
    )


def calculate_total_revenue(ticket_list):
    """
    Tính doanh thu hợp lệ.
    Chỉ cộng vé Booked.
    """

    total_revenue = 0.0

    for ticket in ticket_list:

        try:
            if ticket["status"] == "Booked":
                total_revenue += ticket["price"]

        except KeyError:
            raise

    return total_revenue


def calculate_revenue(tickets):
    """Báo cáo doanh thu."""

    print("\n--- BÁO CÁO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0

    try:

        for ticket in tickets:

            if ticket["status"] == "Booked":
                booked_count += 1

            elif ticket["status"] == "Cancelled":
                cancelled_count += 1

        revenue = calculate_total_revenue(
            tickets
        )

        print(
            f"Tổng số vé đã đặt: "
            f"{booked_count}"
        )

        print(
            f"Tổng số vé đã hủy: "
            f"{cancelled_count}"
        )

        print(
            f"Tổng doanh thu hợp lệ: "
            f"{revenue}"
        )

        logging.info(
            f"Revenue report generated. "
            f"Total: {revenue}"
        )

    except KeyError as error:

        print(
            "Lỗi: Một vé đang bị thiếu "
            "dữ liệu doanh thu."
        )

        print(
            "Tổng doanh thu hợp lệ: 0.0"
        )

        logging.error(
            f"Missing key while calculating revenue: "
            f"{error}"
        )


def display_menu():
    """Hiển thị menu."""

    print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
    print("1. Xem danh sách vé đã bán")
    print("2. Đặt vé mới")
    print("3. Đổi chỗ ngồi (Cập nhật vé)")
    print("4. Hủy vé")
    print("5. Báo cáo doanh thu")
    print("6. Thoát chương trình")
    print("========================================")


if __name__ == "__main__":

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":

            print(
                "Cảm ơn bạn đã sử dụng hệ thống "
                "quản lý vé Rikkei Esports."
            )

            logging.info(
                "Ticket management system closed."
            )

            break

        else:

            print(
                "Lựa chọn không hợp lệ."
            )

            logging.warning(
                "Invalid menu choice selected"
            )