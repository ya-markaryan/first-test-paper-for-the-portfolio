hello_name = input("Привет! Я твой бот-помощник. Как тебя зовут?  ")
print(f"Привет {hello_name}. Добро пожаловать")

password = input(f"{hello_name}, Введите пароль от учётной записи ")
if password == "yasha":
    print("Вход выполнен. Перевожу вас в библиотеку игр")
game = input("Во что сегодня будем играть? ")
print (f"Проверяем эту игру... {hello_name} ")

if game == "fifa":
    print(f"Отличный выбор {hello_name}. Запускаю видеосреду EA FC 26")
elif game == "minecraft":
    print(f"Отличный выбор {hello_name}. Запускаю видеосреду Minecraft Mojang")
else:
    print(f"{hello_name} К сожалению такой игры нету в вашей библиотеке, давайте перейдём в Steam чтобы выбрать новую игру! ")
    for i in range(1,4):
        print(" загрузка... подождите... ")



    select_game = input("Давайте выберем игру которую вы хотите установить. Введите название игры правее от этого текста БЕЗ ОШИБОК БУКВА В БУКВУ! ")
    print ("Отличный выбор. Начинаю установку игры.")
    gamefound = False

    if select_game == "GTA":
        print("Загрузка GTA")
        gamefound = True
    elif select_game == "Sims":
        print("Загрузка Sims 4")
        gamefound = True
    elif select_game == "Roblox":
        print("Загрузка Roblox")
        gamefound = True
        for i in range(1,4):
                    print("Ожидайте, идёт загрузка...")
    else:
        print(f"{hello_name}. Извините такой игры у нас нет")
        for i in range(1,4):
            print("...")
        
if gamefound == True:
    install = input("Игра почти установлена вы уверены что хотите установить эту игру на свой ПК?")
    if install == "Да" or install == "да" or install == "yes" or install == "Yes":
        print("Понял начинаю установку игры!")
        for i in range(1,4):
                    print("Загрузка игры на ваш ПК...")
        for i in range(1,3):
                print("Загрузка заверешна игру можно запускать.")
    else:
        print("Хорошо, установка отменена")




