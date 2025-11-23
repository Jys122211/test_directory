def theft_max_food(food_warehouse,food_count):
    max_food_count = [0] * food_count
    max_food_count[0] = food_warehouse[0]
    max_food_count[1] = max(food_warehouse[0],food_warehouse[1])

    for i in range(2,food_count):
        max_food_count[i] = max(max_food_count[i-2]+ food_warehouse[i],max_food_count[i-1])

    return max_food_count[food_count-1]


if __name__ == '__main__':
    food_count = int(input())
    food_warehouse = list(map(int,input().split()))
    food_count
    print(theft_max_food(food_warehouse,food_count))
