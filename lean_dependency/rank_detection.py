with open('deps_list.txt','r',encoding='utf8') as f:
    d = f.readlines()

graph = dict()

for line in d:
    if line.strip() == '':
        continue
    a,b = line.strip().replace(';','').split(' --> ')
    if a not in graph:
        graph[a] = {'parent':list(), 'children':list(), 'rank':0}
    if b not in graph:
        graph[b] = {'parent':list(), 'children':list(), 'rank':0}
    graph[a]['children'].append(b)
    graph[b]['parent'].append(a)


#print([x for x in graph])
for i in range(len(graph)):
    for x in graph:
        for c in graph[x]['children']:
            rx = graph[x]['rank']
            rc = graph[c]['rank']
            if rx <= rc:
                graph[x]['rank'] = rc + 1
#print(graph)
tmp = [(graph[x]['rank'], x) for x in graph]
tmp.sort()
tmp = tmp[::-1]
for x in tmp:
    print(x[1],x[0])

print()
print()
print('Numbers of elements by rank:')

tmp2 = {}
for x in tmp:
    if x[0] not in tmp2:
        tmp2[x[0]] = 0
    tmp2[x[0]] = tmp2[x[0]] + 1

for x in tmp2:
    print(f'rank{x}: {tmp2[x]}')
