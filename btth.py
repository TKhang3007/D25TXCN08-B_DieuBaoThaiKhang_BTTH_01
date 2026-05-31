player_list = [
    {
        "player_id": "CT001",
        "player_name": "Nguyen Van A",
        "matches": 30,
        "goals": 25,
        "assists": 10,
        "achievement_score": 60,
        "title": "Vang"
    }
]
while True:
    choice = input("""
===== HE THONG QUAN LY CAU THU BONG DA =====
1. Hien thi danh sach cau thu
2. Them moi cau thu
3. Cap nhat thong tin cau thu
4. Xoa cau thu
5. Tim kiem cau thu
6. Sap xep danh sach cau thu
7. Thong ke cau thu theo danh hieu
8. Thong ke so luong cau thu theo danh hieu
9. Hien thi cau thu co thanh tich cao nhat va thap nhat
10. Thoat

Nhap lua chon cua ban: """)
    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            if player_list == []:
                print("Danh sach cau thu hien dang trong!")
                continue
            print("\nDANH SACH CAU THU")
            for index, player in enumerate(player_list, 1):
                print(
                    f"{index}. "
                    f"Ma CT: {player['player_id']} | "
                    f"Ten: {player['player_name']} | "
                    f"So tran: {player['matches']} | "
                    f"Ban thang: {player['goals']} | "
                    f"Kien tao: {player['assists']} | "
                    f"Diem: {player['achievement_score']} | "
                    f"Danh hieu: {player['title']}"
                )
        case 2:
            input_player_id = input("Nhap ma cau thu: ").strip().upper()
            for player in player_list:
                if player["player_id"] == input_player_id:
                    print("Ma cau thu da ton tai!")
                    break
            else:
                input_player_name = input("Nhap ten cau thu: ")
                input_matches = input("Nhap so tran dau: ")
                input_goals = input("Nhap so ban thang: ")
                input_assists = input("Nhap so kien tao: ")
                if (not input_matches.isdigit() or not input_goals.isdigit() or not input_assists.isdigit()):
                    print("Du lieu phai la so nguyen duong!")
                    continue
                input_matches = int(input_matches)
                input_goals = int(input_goals)
                input_assists = int(input_assists)
                achievement_score = (input_goals * 2) + input_assists
                if achievement_score > 40:
                    title = "Vang"
                elif achievement_score > 20:
                    title = "Bac"
                else:
                    title = "Dong"
                player_list.append({
                    "player_id": input_player_id,
                    "player_name": input_player_name,
                    "matches": input_matches,
                    "goals": input_goals,
                    "assists": input_assists,
                    "achievement_score": achievement_score,
                    "title": title
                })
                print("Them cau thu thanh cong!")
        case 3:
            input_player_id = input("Nhap ma cau thu can cap nhat: ").strip().upper()
            for player in player_list:
                if player["player_id"] == input_player_id:
                    new_goals = input(
                        "Nhap so ban thang moi: "
                    )
                    new_assists = input(
                        "Nhap so kien tao moi: "
                    )
                    if (not new_goals.isdigit() or not new_assists.isdigit()):
                        print("Du lieu khong hop le!")
                        break
                    new_goals = int(new_goals)
                    new_assists = int(new_assists)
                    achievement_score = (new_goals * 2) + new_assists
                    if achievement_score > 40:
                        title = "Vang"
                    elif achievement_score > 20:
                        title = "Bac"
                    else:
                        title = "Dong"
                    player["goals"] = new_goals
                    player["assists"] = new_assists
                    player["achievement_score"] = achievement_score
                    player["title"] = title
                    print("Cap nhat cau thu thanh cong!")
                    break
            else:
                print("Khong tim thay cau thu!")
        case 4:
            input_player_id = input(
                "Nhap ma cau thu can xoa: "
            ).strip().upper()
            for index, player in enumerate(player_list):
                if player["player_id"] == input_player_id:
                    confirm = input(
                        "Ban co chac muon xoa? (Y/N): "
                    ).upper()
                    if confirm == "Y":
                        del player_list[index]
                        print("Xoa cau thu thanh cong!")
                    else:
                        print("Da huy thao tac xoa!")
                    break
            else:
                print("Khong tim thay cau thu!")
        case 5:
            keyword = input(
                "Nhap ma hoac ten cau thu: "
            ).lower()
            found = False
            for player in player_list:
                if (
                    keyword in player["player_id"].lower()
                    or keyword in player["player_name"].lower()
                ):
                    print(player)
                    found = True
            if found == False:
                print("Khong tim thay cau thu!")
        case 6:
            sort_choice = input("""
1. Sap xep theo diem thanh tich giam dan
2. Sap xep theo ban thang giam dan

Nhap lua chon: """)
            if sort_choice == "1":
                player_list.sort(
                    key=lambda player:
                    player["achievement_score"],
                    reverse=True
                )
                print("Sap xep thanh cong!")
            elif sort_choice == "2":
                player_list.sort(
                    key=lambda player:
                    player["goals"],
                    reverse=True
                )
                print("Sap xep thanh cong!")
            else:
                print("Lua chon khong hop le!")
        case 7 | 8:
            gold_count = 0
            silver_count = 0
            bronze_count = 0
            for player in player_list:
                if player["title"] == "Vang":
                    gold_count += 1
                elif player["title"] == "Bac":
                    silver_count += 1
                else:
                    bronze_count += 1
            print("\nTHONG KE DANH HIEU")
            print("So cau thu danh hieu Vang:", gold_count)
            print("So cau thu danh hieu Bac:", silver_count)
            print("So cau thu danh hieu Dong:", bronze_count)
        case 9:
            if player_list == []:
                print("Danh sach cau thu rong!")
                continue
            top_player = max(
                player_list,
                key=lambda player:
                player["achievement_score"]
            )
            bottom_player = min(
                player_list,
                key=lambda player:
                player["achievement_score"]
            )
            print("\nCAU THU CO THANH TICH CAO NHAT")
            print(top_player)

            print("\nCAU THU CO THANH TICH THAP NHAT")
            print(bottom_player)
        case 10:

            print("Da thoat chuong trinh!")
            break

        case _:
            print("Lua chon khong hop le!")