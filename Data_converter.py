what_condition = int(input("1-B to KB, 2-KB to MB, 3-MB to GB: "))

if what_condition == 1:
    b_to_kb = float(input("Baytı girin: "))
    kb_from_bayt = b_to_kb / 1000
    if b_to_kb < 1000:
        print(kb_from_bayt)
    elif b_to_kb > 1000:
        kb_from_bayt_2 = kb_from_bayt
        print("Sizin girdiyiniz Bayt KB'da: " + str(kb_from_bayt_2) + " qədərdir.")
elif what_condition == 2:
    kb_to_mb = float(input("KB'ni girin: "))
    mb_from_bayt = kb_to_mb / 1000
    if kb_to_mb < 1000:
        print(mb_from_bayt)
    elif kb_to_mb > 1000:
        kb_from_bayt_2 = mb_from_bayt
        print("Sizin girdiyiniz KB MB'da: " + str(kb_from_bayt_2) + " qədərdir.")
elif what_condition == 3:
    mb_to_gb = float(input("MB'ni girin: "))
    gb_from_mb = mb_to_gb / 1000
    if mb_to_gb < 1000:
        print(gb_from_mb)
    elif mb_to_gb > 1000:
        kb_from_bayt_2 = gb_from_mb
        print("Sizin girdiyiniz MB GB'da: " + str(kb_from_bayt_2) + " qədərdir.")
else:
    print("Üzrlü sayın girdiyiniz rəqəm doğru deyil.")
