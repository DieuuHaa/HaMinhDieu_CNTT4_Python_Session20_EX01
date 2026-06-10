# 1
# ctrinh in ra dòng ZeroDivisionError: division by zero vì khi xử lý dữ liệu của tuyển thủ ShowMaker, giá trị Deaths bằng 0. Theo công thức tính KDA là (Kills + Assists) / Deaths
# ctrinh phải thực hiện phép tính (15 + 10) / 0,trong Python, phép chia cho 0 là không hợp lệ nên hệ thống sẽ tự động phát sinh ngoại lệ ZeroDivisionError với thông báo division by zero (chia cho số 0)
# tạm xóa ShowMaker khỏi danh sách thì khi xử lý đến Chovy, màn hình Console sẽ in ra thông báo valueError
# các biến ds, x, n, k, d, a quá ngắn và không thể hiện rõ ý nghĩa, làm code khó đọc và khó bảo trì. Theo chuẩn Clean Code nên đổi thành:
# ds → player_stats
# x → player
# n → name
# k → kills
# d → deaths
# a → assists
# việc tách công thức tính KDA thành hàm riêng giúp tránh lặp lại mã nguồn (DRY), làm code dễ đọc, dễ bảo trì và dễ tái sử dụng. Nếu cthuc KDA thay đổi, chỉ cần sửa ở một nơi duy nhất thay vì sửa ở nhiều vị trí trong ctrinh

# 2
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths
def display_kda_ranking(players):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in players:
        name, kills, deaths, assists = player
        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

display_kda_ranking(player_stats)