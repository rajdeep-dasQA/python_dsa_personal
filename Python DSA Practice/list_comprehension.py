lis = [1,2,3,4,5]
lis2 = ["Hello", "WORLD", "PyThOn"]
nest = [[1,2],[3,4]]
res = [x*x for x in lis]

filter1 = [x for x in res if x <10 ]

convert = [x.lower() for x in lis2]

odd = [x for x in lis if x%2 !=0]

tuplendro = [(x , x*x) for x in lis]

reversendro = [x[::-1] for x in lis2]

countendro = [{x: len(x)} for x in lis2]
