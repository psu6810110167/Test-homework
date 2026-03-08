def funnyString(s):
    # สร้าง string แบบกลับหลัง
    r = s[::-1]
    
    # วนลูปเทียบระยะห่างของตัวอักษร
    for i in range(1, len(s)):
        # หาค่า ASCII ด้วยคำสั่ง ord() แล้วหาความต่างด้วย abs()
        diff1 = abs(ord(s[i]) - ord(s[i-1]))
        diff2 = abs(ord(r[i]) - ord(r[i-1]))
        
        # ถ้าความต่างไม่เท่ากันแปลว่าไม่ Funny
        if diff1 != diff2:
            return "Not Funny"
            
    return "Funny"