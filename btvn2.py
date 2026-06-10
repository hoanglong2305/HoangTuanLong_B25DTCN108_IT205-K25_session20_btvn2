


data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A"),
    ("Kiaya", 110, 2400)
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        player_name = record[0]
        
        try:
            matches_played = record[1]
            mmr_score = record[2]

            bonus_rp = calculate_bonus(matches_played, mmr_score)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            print(f"Tuyển thủ {player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
            
    print("--- HOÀN TẤT ---")

process_rewards(data)