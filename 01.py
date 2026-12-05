import os

# run with `PART2=1 python3 01.py` for part2
part2 = os.environ["PART2"] == "1"

nums = [int(x) for x in open("01.txt", "r").read().split("\n")]

cnt = {}
for num in nums:
    cnt[num] = 0 if num not in cnt else cnt[num]+1

rev_cnt = {}
for num, occ in cnt.items():    
    rev_cnt[occ] = [num] if occ not in rev_cnt else rev_cnt[occ]+[num]

prd = 1
cnt = 0
for occ in sorted(rev_cnt.keys(), reverse=not part2):
    for num in rev_cnt[occ]:
        prd *= num
        print(num)
        cnt+=1
        if cnt >= 3:
            print(prd)
            exit(0)
