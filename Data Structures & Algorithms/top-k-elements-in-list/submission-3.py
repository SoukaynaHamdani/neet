class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        #buckeet sort o(n) space and time   2hashmaps 
        #Each number can appear at most len(nums) times. So we count frequencies in a map, then create a reversed map where the key is the frequency and the value is a list of numbers with that count. Finally, we loop backward from len(nums) down to 1 and collect k numbers


        num_count_map=defaultdict(int)
        res=[]
        for num in nums: 
            num_count_map[num]+=1
        
        reversed_count_num_map=defaultdict(list)
        for num , freq in num_count_map.items(): 
            reversed_count_num_map[freq].append(num)

        for i in range(len(nums), 0, -1): 
            for num in reversed_count_num_map[i]:
                res.append(num)
                if len(res)==k:
                    return res 


            





"""
        #time o(N*k)  space o(n)
        mymap=defaultdict(int)
        res=[]
        for num in nums: 
            mymap[num]+=1 
        while k>0: 
            #the key that has the max value 
            maxx= max(mymap, key=mymap.get)    #witout ()  takes each key k in mymap and apply mymap.get(k)
            res.append(maxx) 
            del mymap[maxx]
            k-=1 
        return res 
"""