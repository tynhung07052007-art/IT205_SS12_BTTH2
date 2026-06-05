# Phân tích vaf Thiết kế Giải pháp
# Input / Output
# Input: lựa chọn menu (số nguyên 1–7), dữ liệu nhập từ người dùng (mã sổ, tên khách hàng, số tiền, kỳ hạn, lãi suất, số tháng thực gửi).

# Output: thông báo kết quả (thành công hoặc lỗi), danh sách sổ tiết kiệm, tiền lãi dự kiến, tổng tiền nhận, trạng thái cập nhật.

# Giải pháp
# Dữ liệu lưu trong list các dictionary.
# Viết các hàm riêng cho từng chức năng:
# view_accounts()
# open_account()
# update_account()
# close_account()
# calculate_interest()
# check_early_withdrawal()
# Kiểm tra dữ liệu hợp lệ (validate input).
# Sử dụng vòng lặp while True để hiển thị menu và xử lý lựa chọn.
# while True:
#     in ra menu
#     nhập lựa chọn
#     if lựa chọn == 1: view_accounts()
#     elif lựa chọn == 2: open_account()
#     elif lựa chọn == 3: update_account()
#     elif lựa chọn == 4: close_account()
#     elif lựa chọn == 5: calculate_interest()
#     elif lựa chọn == 6: check_early_withdrawal()
#     elif lựa chọn == 7: break
#     else: báo lỗi "Lựa chọn không hợp lệ"
# Dữ liệu mẫu ban đầu
# Dữ liệu mẫu ban đầu
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

# ===== Các hàm xử lý =====

def view_accounts():
    if not saving_accounts:
        print("Danh sách sổ tiết kiệm hiện đang trống")
    else:
        print("Danh sách sổ tiết kiệm:")
        for i, acc in enumerate(saving_accounts, 1):
            print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                  f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                  f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

def open_account():
    account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
    customer_name = input("Nhập tên khách hàng: ").strip()
    try:
        balance = int(input("Nhập số tiền gửi: "))
        term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
        interest_rate = float(input("Nhập lãi suất năm: "))
    except ValueError:
        print("Dữ liệu nhập không hợp lệ!")
        return

    if not customer_name:
        print("Tên khách hàng không được để trống")
        return
    if any(acc["account_id"] == account_id for acc in saving_accounts):
        print("Mã sổ tiết kiệm đã tồn tại!")
        return
    if balance <= 0 or term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    if interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    saving_accounts.append({
        "account_id": account_id,
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "status": "active"
    })
    print("Mở sổ tiết kiệm mới thành công!")

def update_account():
    account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
    account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)
    if not account:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return
    if account["status"] == "closed":
        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
        return

    customer_name = input("Nhập tên khách hàng mới: ").strip()
    try:
        balance = int(input("Nhập số tiền gửi mới: "))
        term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
        interest_rate = float(input("Nhập lãi suất năm mới: "))
    except ValueError:
        print("Dữ liệu nhập không hợp lệ!")
        return

    if not customer_name:
        print("Tên khách hàng không được để trống")
        return
    if balance <= 0 or term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    if interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    account.update({
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate
    })
    print("Cập nhật thông tin thành công!")

def close_account():
    account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
    account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)
    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return
    account["status"] = "closed"
    print("Sổ tiết kiệm đã được tất toán!")

def calculate_interest():
    account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
    account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)
    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return
    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
    total = account["balance"] + interest
    print(f"Tiền lãi dự kiến: {interest:.2f}")
    print(f"Tổng tiền nhận khi đến hạn: {total:.2f}")

def check_early_withdrawal():
    account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
    account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)
    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return
    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return
    try:
        actual_months = int(input("Nhập số tháng thực gửi: "))
    except ValueError:
        print("Số tháng thực gửi không hợp lệ!")
        return
    if actual_months <= 0:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months < account["term_months"]:
        rate = 0.5
        print("Khách hàng rút trước hạn, áp dụng lãi suất 0.5%/năm")
    else:
        rate = account["interest_rate"]
        print("Khách hàng đủ kỳ hạn, áp dụng lãi suất đúng hạn")

    interest = account["balance"] * rate / 100 * actual_months / 12
    total = account["balance"] + interest
    print(f"Tiền lãi thực nhận: {interest:.2f}")
    print(f"Tổng tiền thực nhận: {total:.2f}")

# ===== Vòng lặp menu chính =====
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
        print("1. Xem danh sách sổ tiết kiệm")
        print("2. Mở sổ tiết kiệm mới")
        print("3. Cập nhật thông tin sổ tiết kiệm")
        print("4. Tất toán hoặc xóa sổ tiết kiệm")
        print("5. Tính lãi dự kiến khi đến hạn")
        print("6. Kiểm tra điều kiện rút trước hạn")
        print("7. Thoát chương trình")

        choice = input("Nhập lựa chọn: ")
        if choice == "1":
            view_accounts()
        elif choice == "2":
            open_account()
        elif choice == "3":
            update_account()
        elif choice == "4":
            close_account()
        elif choice == "5":
            calculate_interest()
        elif choice == "6":
            check_early_withdrawal()
        elif choice == "7":
            print("Thoát chương trình. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

# Chạy chương trình
if __name__ == "__main__":
    main()
