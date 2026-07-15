#TO DO LIST  
tasks = []
while True:
    print("\n====TO DO LIST===")
    print("1. Tapşırıq əlavə et: ")
    print("2. Tapşırığı  göstər: ")
    print("3. Tapşırıq tamamla: ")
    print("4. tapşırığı sil: ")
    print("5. Çıxış")
    choice = input("Seçiminizi daxil edin: ")
    if choice == "1":
        task = input("Yeni tapşırıq: ")
        tasks.append(task)
        print("Tapşırıq əlavə olundu")
    elif choice == "2":
        if len(tasks) == 0:
            print("Tapşırıq yoxdur!")
        else:
            print("\nTapşırıqlar: ")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
    elif choice == "3":
        try:
            number = int(input("Tamamlanacaq tapşırığın nömrəsin deyin: "))
            if 1<= number <= len(tasks):
                if "✅" not in tasks[number - 1]:
                     tasks[number - 1] += " ✅"
                     print("Tapşırıq tamamlandı")
                else:
                    print("Bu tapşırıq artıq tamamlanıb")
            else:
                print("Belə nömrə yoxdur!")
        except ValueError:
            print("Zəhmət olmasa rəqəm daxil edin. ")
    elif choice == "4":
        try:
            number = int(input("Silinəcək tapşırığın nömrəsin deyin: "))
            if 1<= number <= len(tasks):
                    tasks.pop(number - 1)
                    print("Tapşırıq silindi")
            else:
                print("Belə nömrə yoxdur")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
        except ValueError:
            print("Zəhmət olmasa rəqəm daxil edin. ")
    elif choice == "5":
        print("Çıxış")
        break
    else:
        print("Seçim yanlışıdır! Xahiş olunur yenidən seçin. ")