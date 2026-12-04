"""CLI tính tiền điện bậc thang EVN."""
from tien_dien import (
    TIERS, make_customers, money, usage, bill, breakdown,
    total_bill, top_user, update_reading,
)


def show_menu():
    print("\n===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def main():
    customers = make_customers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                print("1. Tất cả các hộ")
                print("2. Chi tiết bậc của một hộ")
                sub = input("Chọn cách xem: ").strip()
                if sub == "1":
                    for customer in customers:
                        kwh = usage(customer)
                        print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(bill(kwh, TIERS))}")
                elif sub == "2":
                    code = input("Mã khách hàng: ").strip().upper()
                    customer = next((c for c in customers if c[0] == code), None)
                    if customer is None:
                        raise ValueError(f"Không có khách hàng {code}")
                    details = breakdown(usage(customer), TIERS)
                    if not details:
                        print("Tháng này không dùng điện.")
                    for level, kwh, amount in details:
                        print(f"Bậc {level}: {kwh} kWh = {money(amount)}")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "2":
                code = input("Mã khách hàng: ")
                customer = update_reading(customers, code, input("Chỉ số mới: "))
                kwh = usage(customer)
                print(f"Đã ghi {customer[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")
            elif choice == "3":
                print(f"Tổng tiền điện cả tổ: {money(total_bill(customers, TIERS))}")
            elif choice == "4":
                customer = top_user(customers)
                if customer is not None:
                    print(f"Dùng nhiều nhất: {customer[0]} - {customer[1]} ({usage(customer)} kWh)")
            elif choice == "5":
                print("Đã chốt sổ ghi điện. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
