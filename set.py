# set:
# no index,no duplicate but mutable(add,remove,update)

# foods = {"rice","beef","chicken"}
# foods.add("pizza") # add one
# foods.update(["potato","bugar"]) # add multiple
# # foods.remove("a") # error if not found
# foods.discard("a") # not error even not found
# print(f"sorted(foods) = {sorted(foods)}")

# print(f'foods = {foods}')

# print("សូមស្វាគមន៍")
import os
import sys

foods = set()

while True:
    os.system("clear")
    print("***** CRUD *****")
    print(" 1. add food")
    print(" 2. read food")
    print(" 3. search food")
    print(" 4. update food")
    print(" 5. delete food")
    print(" 6. sort food")
    print(" 7. exit")
    print("****************")

    option = input("choose [1-7]: ").strip()

    match option:
        case "1":
            print("\n***** ADD *****")
            while True:
                new_food = input("Enter food: ").strip()
                if new_food in foods:
                    print("duplicate")
                    continue
                foods.add(new_food)
                print("food added!")
                break
        case "2":
            print("\n***** READ *****")
            print(foods)
        case "3":
            print("\n***** SEARCH *****")
            search = input("what food would you like?: ").strip()
            if search in foods:
                print("found ", search)
            else:
                print("not found!")
        case "4":
            print("\n***** UPDATE *****")
            search = input("what food would you like to update?: ").strip()
            if search in foods:
                foods.discard(search)
                foods.add(input("update foods: ").strip())
            else:
                print("not found!")
        case "5":
            print("\n***** DELETE *****")
            search = input("what food would you like to delete?: ").strip()
            if search in foods:
                foods.discard(search)
            else:
                print("not found!")
        case "6":
            print("\n***** SORT *****")
            print(" 1. sort by asc")
            print(" 2. sort by desc")

            sort_option = input("choose [1,2]: ").strip()

            match sort_option:
                case "1":
                    print("\n", sorted(foods))
                case "2":
                    print("\n", sorted(foods, reverse=True))
                case _:
                    print("\nInvalid choice!")
        case "7":
            sys.exit()
        case _:
            print("\nInvalide choice!")
    input("\nPress Enter to continue...").strip()
