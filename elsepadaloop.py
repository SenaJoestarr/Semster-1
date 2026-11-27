#10 KLAUSUL ELSE PADA LOOP

for n in range(3, 6):
    for x in range(3, n):
        if n % x == 0:
            break
    else:  # Selesai tanpa break
        print(n, 'adalah bilangan prima')