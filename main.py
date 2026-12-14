from inventory import add, total, remove


def main():
    items = {}
    while True:
        print("Облік", items, "Разом", total(items), "грн")
        action = input("1 — додати, 2 — списати, 0 — вийти > ")
        if action == "0":
            break
        try:
            if action == "1":
                add(items, input("Номер > "), int(input("Ціна у грн > ")))
            elif action == "2":
                remove(items, input("Номер > "))
        except ValueError:
            print("Потрібні унікальний номер і ціла невід’ємна ціна.")
        except KeyError:
            print("Номер відсутній.")


if __name__ == "__main__":
    main()
