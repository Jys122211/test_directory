NOT_NUMBER = 10000

def count_money():
    money_attribute,money_total = map(int,input().split())
    money_attribute_array = [0] * money_attribute
    money_total_array = [NOT_NUMBER] * 10001
    for i in range (money_attribute):
        money_attribute_array[i] = int(input())
        money_total_array[money_attribute_array[i]] = 1
    #나머지가 있으면 -1 리턴
    for i in range (1,money_total):
        for j in range (money_attribute):
            if(i<money_attribute_array[j]):
                continue
            if(money_total_array[i - money_attribute_array[j]] != NOT_NUMBER): 
                money_total_array[i] = min(((money_total_array[i - money_attribute_array[j]])+1),money_total_array[i])

    if(money_total_array[money_total]==NOT_NUMBER):
        return -1
    
    return money_total_array[money_total]

if __name__ == '__main__':
    print(count_money())
    
