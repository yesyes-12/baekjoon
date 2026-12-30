from collections import Counter
def solution(participant, completion):
    p = Counter(participant) # 참가자 dict
    c = Counter(completion) # 완주자 dict
    uncompletion = p - c # 차집합
    answer = list(uncompletion.keys())[0]
    return answer