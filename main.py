import random
import time
health = 100
weight = 80.0
madness = 0.0
is_alive = True
avatar_type = "Zigma Chad"
inventory = ["Бургер", "Таблетка"]
post_history = []
items_db = {
    "Бургер": {"weight_plus": 10, "health_plus": 5, "madness_mius": 5},
    "Таблетка": {"weight_minus": 5, "madness_plus": 10, "health_minus": 5},
    "Molecule_Plus": {"weight_minus": 2.5, "madness_plus": 15, "health_minus": 10}}
critical_hours = (4, 5)
subscriberis = {"user_1", "user_2"}
def chek_vital_signs(health, weight, madness):
    if weight < 40.0:
        return "death"
    elif madness >= 100.0:
        return "madhouse"
    elif health <= 0:
        return "heart_atttack"
    else:
        return "alive"
    def use_item(item_name):
        global health, weight, madness
        if item_name not in inventory:
            print("У тебя не такого предмета!")
            return False
        effects = items_db[inem_name]
        if "weight_plus" in effects:
            weight += effects["weight_plus"]
        if "weight_minus" in effects:
            weight -= effects["health_plus"]
        if "healht_plus" in effects:
            healf += efects["health_plus"]
        if "helth_minus" in effects:
            health -= effects["health_minus"]
        if "madness_plus" in effects:
            madness += effects["madness_plus"]
        if "madness_minus" in effects:
            madnes =- effects["madness_minus"]
        inventory.remove(item_name)
        print(f"Использован:{item_name}. Вес:{weight}, Здоровье: {health}, Безумие: {madness}")
        return True
    def generate_post():
        global madness
        post = f"Вес {weight:.1f} кг. Это чудо!"
        post = post.upper().replance("Вес", "ВЕСИЩЕ")
        post_history.append(post)
        print(f"Пост:{post}")
        if random.random() < 0.2:
            subscriberis.add(f"user_{random.randint(1, 1000)}")
            print("Новый подписчик")
    def get_chad_coefficient(madness, weight):
        try:
            return madness / weight
        except ZeroDivisionError:
            print("Нельзя делить на ноль!")
            return 0.0
        current_hour = 0
        while is_alive and current_hour < 5:
            print(f"/nЧас: {current_hour}:00")
            print(f"Здоровье: {health} Вес: {weight:.1f} Безумие: {madness:.1f}")
            time.sleep(0.5)
            try:
                action = input("Действие: [1] Пост, [2] Использовать предмет, [3] Ничего: ").strip()
                if action == "1":
                    generate_post()
                    madness += 5
                elif action == "2":
                    if len(inventory) == 0:
                        print("Инвентарь пуст!")
                    else:
                        print(f"Инвентарь: {inventory}")
                        item = input("Что используешь? ")
                        use_item(item)
                elif action == "3":
                    print("Ты просто лежишь")
                    madness += 3
                else:
                    print("Неверная команда!")
            except ValueError:
                print("Ошибка ввода!")
                status = check_vital_signs(health, weight, madness)
                if status == "death":
                    print("Ты умер от истощения!")
                    is_alive = False
                    break
                elif status == "madhouse":
                    print("Ты сошел с ума и попал в дурку!")
                    is_alive = False
                    break
                if is_alive:
                    print("/nТы дожил до 5:00! Поздравляю alexvoste не будет ругаться!")
                    print("Тее пишет Rin в 04:58")
                    time.sleep(1)
                    print(f"Rin: {random.choice(["Ты лучший!", "Иди спать!"])}")
                    chad_coef = get_chad_coefficent(madness,weight)
                    print(f"Коэффицент Чада: {chad_coef:.2f}")
                else:
                    print("/nИгра овер. Ты не дожил до 5 утра(лашара).")
