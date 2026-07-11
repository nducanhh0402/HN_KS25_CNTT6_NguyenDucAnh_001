class Player:
    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = float(speed_score)
        self.technique_score = float(technique_score)
        self.goal_score = float(goal_score)
        self.average_score = 0.0
        self.performance_type = ""
        
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        self.average_score = round(
            self.speed_score * 0.3 + 
            self.technique_score * 0.4 + 
            self.goal_score * 0.3, 2
        )

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif 5.0 <= self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif 6.5 <= self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def show_all(self):
        if not self.players:
            print("\nDanh sách cầu thủ đang rỗng!")
            return
        
        print(f"\n{'Mã CT':<10} | {'Họ Tên':<20} | {'Tốc độ':<8} | {'Kỹ thuật':<10} | {'Ghi bàn':<8} | {'Điểm PĐ':<8} | {'Phân loại':<15}")
        print("-" * 95)
        for p in self.players:
            print(f"{p.id:<10} | {p.name:<20} | {p.speed_score:<8.1f} | {p.technique_score:<10.1f} | {p.goal_score:<8.1f} | {p.average_score:<8.2f} | {p.performance_type:<15}")

    def add_player(self):
        print("\n--- THÊM CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ: ")
        name = input("Nhập họ tên cầu thủ: ")
        speed = input("Nhập điểm tốc độ (0-10): ")
        technique = input("Nhập điểm kỹ thuật (0-10): ")
        goal = input("Nhập điểm ghi bàn (0-10): ")

        new_player = Player(player_id, name, speed, technique, goal)
        self.players.append(new_player)
        print("Thông báo: Thêm cầu thủ thành công!")

    def update_player(self):
        print("\n--- CẬP NHẬT CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ cần cập nhật: ")
        
        for p in self.players:
            if p.id == player_id:
                p.speed_score = float(input("Nhập điểm tốc độ mới: "))
                p.technique_score = float(input("Nhập điểm kỹ thuật mới: "))
                p.goal_score = float(input("Nhập điểm ghi bàn mới: "))
                
                p.calculate_average()
                p.classify_performance()
                print("Thông báo: Cập nhật cầu thủ thành công!")
                return
        
        print("Không tìm thấy cầu thủ cần cập nhật!")

    def delete_player(self):
        print("\n--- XÓA CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ cần xóa: ")
        
        for p in self.players:
            if p.id == player_id:
                confirm = input(f"Bạn có chắc muốn xóa cầu thủ này không? (Y/N): ")
                if confirm.lower() == 'y':
                    self.players.remove(p)
                    print("Thông báo: Xóa thành công!")
                else:
                    print("Thông báo: Đã hủy thao tác!")
                return
                
        print("Không tìm thấy cầu thủ cần xóa!")

    def search_player(self):
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        keyword = input("Nhập tên cầu thủ cần tìm: ").lower()
        found = False
        
        for p in self.players:
            if keyword in p.name.lower():
                print(f"Mã: {p.id} | Tên: {p.name} | Điểm: {p.average_score} | Phân loại: {p.performance_type}")
                found = True
                
        if not found:
            print("Không tìm thấy cầu thủ phù hợp!")


def main():
    manager = PlayerManager()
    
    while True:
        print("\n================ MENU ================")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm cầu thủ mới")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thoát")
        print("======================================")
        
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_player()
            case '3':
                manager.update_player()
            case '4':
                manager.delete_player()
            case '5':
                manager.search_player()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()