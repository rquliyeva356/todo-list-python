tasks = []
def menu():
    print("\n=== TO DO LIST ===")
    print("1. Tapşırıq əlavə et")
    print("2. Tapşırıqları göstər")
    print("3. Tapşırığı tamamla")
    print("4. Tapşırığı sil")
    print("5. Çıxış")
def add_task():
    task = input("Yeni tapşırıq:")
    tasks.append(task)
    print("Tapşırıq əlavə olundu")
def show_tasks():
    if not tasks:
            print("Tapşırıq yoxdur!")
    else:
        print("\nTapşırıqlar:")
        for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
def complete_task():
    if not tasks:
        print("Tapşırıq yoxdur!")
        return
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
def delete_task():
    if not tasks:
        print("Tapşırıq yoxdur!")
        return
    try:
        number = int(input("Silinəcək tapşırığın nömrəsini deyin: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Tapşırıq silindi")
        else:
            print("Belə nömrə yoxdur!")
        for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
    except ValueError:
            print("Zəhmət olmasa rəqəm daxil edin. ")    
def main():
    while True:
        menu()
        choice = input("Seçiminizi daxil edin: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Çıxış")
            break
        else:
             print("Seçim yanlışdır!")
main()
                         

     