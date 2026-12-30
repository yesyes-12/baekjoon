def solution(nums):
    ill_take = len(nums)//2 # 몇 마리 가져갈건지
    combs = len(set(nums)) # 가능조합
    
    answer = 0
    if combs >= ill_take:
        answer = ill_take
    else:
        answer = combs
    
    return answer