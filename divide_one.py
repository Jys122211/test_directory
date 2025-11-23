def solution(number_array):
    #문제상황 -> 알파벳이 배열로 들어온다. 이떄, 홀수, 짝수를 판단하여, 홀수면 배열에 넣고, 짝수면 배열에서 제거한다.
    #그러면 딕셔너리를 선언해서, 배열에 맞는 값을 할당해줘야지 -> 즉,

    #문제상황 -> 숫자 배열을 주고 일정 쥑로 반복되는 수열의 길이를 찾아라.
    # 일단 어떤 숫자가 반복되는지 확인해야되고, 그 배열사이의 길이를 찾는다.

    number_dictionary = {}
    repetition_number_distance = {}
    #어떤 숫자가 반복되는지 확인
    for i in number_array:
        String_number = str(i)
        if String_number not in number_dictionary:
            repetition_number_distance[i] = []
            number_dictionary[String_number] = 1
        else:
            number_dictionary[String_number] += 1 # 여러개있는거도 확인, 그럼 3개면 2개의 배열로 들어가야지
            repetition_number_distance[i].append(1) #수만큼 배열을 증가시켜야함

    print(number_dictionary)
    print(repetition_number_distance)
    # 딕셔너리의 value만큼 배열을 만듬 왜? -> 각각 마다 떨어진 개수를 세야하니까,그리고 여러개이면 배열로 저장해야 되니까, 그러면 딕셔너리를 돌면서, key에 맞는배열을 append하는데, 위에서하먄되겠네
    # 얼마나 떨어져있는지 확인 -> 어떻게? 
    # -> 반복되는 것들의 value값의 -1만큼 반복, 
    # .repetition_number_distance의 len은? -> 반복되는 것들의 value -1, 수열의 길이를 찾자 즉, 찾으면 distance를 0으로, 못찾으면 +1씩 증가



solution([1,4,2,3,1,1])

