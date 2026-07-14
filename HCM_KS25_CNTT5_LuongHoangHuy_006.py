class MovieTicket:
    def __init__(self,id,customer_name,movie_name,ticket_price,quantity,discount):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount

        self.calculate_revenue()
        self.classify_revenue()
    
    def calculate_revenue(self):
        self.total_revenue = (self.ticket_price * self.quantity) - self.discount
        
    def classify_revenue(self):
        if self.total_revenue < 200_000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 500_000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 1_000_000:
            self.revenue_type = "Cao"
        else:
            self.revenue_type = "Rất cao"

def check_str(message):
    while True:
        value = input(message).strip()
        if value == "":
            print("Không được để trống!!!")
        else:
            return value
        
def check_float(message):
    while True:
        try:
            value = float(input(message))
            if value < 0:
                print("Giá trị phải lớn hơn hoặc bằng 0")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập số")

def check_quantity(message):
    while True:
        try:
            value = int(input(message))
            if 1 <= value <= 100:
                return value
            print("Số lượng vé phải thuộc khoảng từ 1 -> 100")
        except ValueError:
            print("Vui lòng nhập số nguyên")

class MovieTicketManager:
    def __init__(self):
        self.tickets = [

        ]
    
    def find_ticket(self,ticket_id):
        for ticket in self.tickets:
            if ticket.id == ticket_id:
                return ticket
        return None
    
    def show_all(self):
        if not self.tickets:
            print("Danh sách rỗng!!!")
            return
        
        print("="*50)
        print(f"{'Mã vé':<5} | {'Tên khách hàng':<7} | {'Tên phim':<10} | {'Giá một vé':<5} | {'Số lượng vé':<5} | {'Giảm giá':<5} | | {'Tổng doanh thu':<5} | {'Phân loại doanh thu':<5}")
        print("="*5)

        for tic in self.tickets:
            print(f"{tic.id:<5} | {tic.customer_name:<7} | {tic.movie_name:<10} | {tic.ticket_price:<5,.0f} | {tic.quantity:<5,} | {tic.discount:<5,.0f} | {tic.total_revenue:<5,.0f} | {tic.revenue_type:<5}")
        
    def add_ticket(self):
        tic_id = check_str("Nhập mã vé mới: ")
        if self.find_ticket(tic_id):
            print("Mã vé đã tồn tại")
            return
        
        name = check_str("Nhập tên khách hàng mới: ")
        movie = check_str("Nhập tên phim mới: ")
        price = check_float("Nhập giá vé mới: ")
        quantity = check_quantity("Nhập số lượng vé mới: ")
        discount = check_float("Nhập vào giá khuyến mãi: ")

        ticket = MovieTicket(id=tic_id,customer_name=name,movie_name=movie,ticket_price=price,quantity=quantity,discount=discount)
        self.tickets.append(ticket)
        print("Thêm vé mới thành công!!!")

    def update_ticket(self):
        tic_id = input("Nhập vào mã vé cần cập nhật: ")
        ticket = self.find_ticket(tic_id)
        if ticket is None:
            print("Vé phim không tồn tại")
            return
        # giá vé , số lượng , giảm giá
        ticket.ticket_price = check_float("Nhập giá vé mới: ")
        ticket.quantity = check_quantity("Nhập vào số lượng mới: ")
        ticket.discount = check_float("Nhập vào giá giảm mới: ")
        ticket.calculate_revenue()
        ticket.classify_revenue()

        print("Cập nhật vé xem phim thành công")
    
    def delete_ticket(self):
        tic_id = check_str("Nhập mã vé cần xóa: ")
        ticket = self.find_ticket(tic_id)
        if ticket is None:
            print("Mã vé không tồn tại")
            return
        answer = input(" Bạn có chắc muốn xóa không? (Y/N): ").strip()
        if answer == "y":
            self.tickets.remove(ticket)
            print("Xóa thành công!")
        elif answer == "n":
            print("Hủy lệnh xóa")
    
    def search_ticket(self):
        key = input("Nhập từ khóa cần tìm: ").lower()

        found = False
        answer = input("Bạn muốn tìm vé phim theo tên khách hàng hay tên phim(1.Tên khách hàng / 2.Tên phim): ")
        
        if answer == "1":
            for tic in self.tickets:
                if key in tic.customer_name.lower():
                    print(f"{tic.customer_name} - {tic.movie_name}")
                    found = True
            if not found:
                print("Không tìm thấy vé xem phim phù hợp")
        elif answer == "2":
            for tic in self.tickets:
                if key in tic.movie_name.lower():
                    print(f"{tic.customer_name} - {tic.movie_name}")
                    found = True
            if not found:
                print("Không tìm thấy vé xem phim phù hợp")

def main():
    manager = MovieTicketManager()
    while True:
        print("==========Menu===============")
        print("1.Hiển thị danh sách vé xem phim")
        print("2.Thêm vé xem phim")
        print("3.Cập nhật vé xem phim")
        print("4.Xóa vé xem phim")
        print("5.Tìm kiếm vé xem phim")
        print("6.Thoát chương trình")

        choice = input("Nhập chức năng muốn xem(1->6): ")

        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_ticket()
        elif choice == "3":
            manager.update_ticket()
        elif choice == "4":
            manager.delete_ticket()
        elif choice == "5":
            manager.search_ticket()
        elif choice == "6":
            print("Thoát chương trình")
            break
        else:
            print("Vui lòng nhập số hợp lệ!!!")
if __name__ == "__main__":
    main()