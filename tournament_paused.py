tournament = [
    ["Player_A1", "Player_A2", "Player_A3"],
    ["Player_B1", "Player_B2", "Player_B3"],
    ["Player_I1", "Player_I2", "Player_I3"]
]

tournament_paused = False

for group in tournament:   
    for i in range(len(group) - 1):  
        player1 = group[i]
        player2 = group[i + 1]
        
        print(f"Match: {player1} vs {player2}")
        
        if "I2" in player1 or "I2" in player2:
            print("Tournament paused - Special player found")
            tournament_paused = True
            break
    
    if tournament_paused:
        break