import heapq

# 1. ข้อมูลกราฟชุดเดิม
TH_ROADS = {
  "Bangkok": {
    "Ayutthaya": 80, "NakhonPathom": 60, "Chonburi": 85,
    "Kanchanaburi": 130, "HuaHin": 200, "Saraburi": 110
  },
  "Ayutthaya": {"Bangkok": 80, "Saraburi": 75, "Phitsanulok": 330},
  "NakhonPathom": {"Bangkok": 60, "Kanchanaburi": 95},
  "Kanchanaburi": {"NakhonPathom": 95, "Bangkok": 130},
  "Chonburi": {"Bangkok": 85, "Pattaya": 50, "Rayong": 80},
  "Pattaya": {"Chonburi": 50, "Rayong": 65},
  "Rayong": {"Pattaya": 65, "Chonburi": 80},
  "HuaHin": {"Bangkok": 200},
  "Saraburi": {"Bangkok": 110, "Ayutthaya": 75, "NakhonRatchasima": 170},
  "NakhonRatchasima": {"Saraburi": 170, "KhonKaen": 200},
  "KhonKaen": {"NakhonRatchasima": 200, "UdonThani": 110},
  "UdonThani": {"KhonKaen": 110},
  "Phitsanulok": {"Ayutthaya": 330, "ChiangMai": 370},
  "ChiangMai": {"Phitsanulok": 370},
}

# 2. ฟังก์ชัน UNIFORM-COST-SEARCH
def uniform_cost_search(graph, start, goal):
    # Priority Queue เก็บค่าในรูปแบบ Tuple: (PATH-COST_ปัจจุบัน, เส้นทางที่ผ่านมา, โหนดปัจจุบัน)
    # เริ่มต้นที่ระยะทาง 0
    frontier = [(0, [start], start)]
    
    # ดิกชันนารีสำหรับเก็บเมืองที่เคยไปถึงแล้ว พร้อมกับระยะทางที่ "สั้นที่สุด" ที่เคยทำได้
    explored = {}
    
    while frontier:
        # ดึงโหนดที่มี PATH-COST รวม "น้อยที่สุด" ออกมาพิจารณาก่อน (BEST-FIRST-SEARCH)
        current_cost, path, current_node = heapq.heappop(frontier)
        
        # ตรวจสอบ Goal Test ตอนดึงออกจากคิว (ไม่ใช่ตอนขยายโหนดเหมือน BFS)
        # เพื่อการันตีว่านี่คือเส้นทางที่ cost ต่ำที่สุดจริงๆ
        if current_node == goal:
            return path, current_cost
            
        # ถ้าเคยมาเมืองนี้แล้ว และระยะทางรอบก่อนหน้าสั้นกว่าหรือเท่ากับรอบนี้ ให้ข้ามไปเลย
        if current_node in explored and explored[current_node] <= current_cost:
            continue
            
        # บันทึกค่า cost ที่ต่ำที่สุดที่มาถึงเมืองนี้
        explored[current_node] = current_cost
        
        # ขยายโหนดลูก (EXPAND)
        for neighbor, distance in graph.get(current_node, {}).items():
            # คำนวณ PATH-COST ใหม่ (ระยะทางสะสม)
            total_cost = current_cost + distance
            
            # ถ้ายังไม่เคยไปเมืองนั้น หรือ เจอเส้นทางที่ระยะทางรวม "สั้นกว่า" ทางเดิม
            if neighbor not in explored or total_cost < explored.get(neighbor, float('inf')):
                new_path = path + [neighbor]
                # ดันเข้า Priority Queue เพื่อให้มันจัดเรียงลำดับใหม่ตาม total_cost
                heapq.heappush(frontier, (total_cost, new_path, neighbor))
                
    return None, 0

# --- ทดสอบการทำงาน ---
start_city = "NakhonPathom"
goal_city = "Ayutthaya"
path_result, cost_result = uniform_cost_search(TH_ROADS, start_city, goal_city)

if path_result:
    print(f"🎯 เส้นทางที่ระยะทางสั้นที่สุด (อิงตามระยะทางจริง) จาก {start_city} ไป {goal_city}:")
    print(" -> ".join(path_result))
    print(f"🛣️ ระยะทางรวมทั้งหมด: {cost_result} กม.")
else:
    print("❌ ไม่พบเส้นทางเชื่อมต่อ")
