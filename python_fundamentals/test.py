from collections import defaultdict

envlist = defaultdict(list)
resources = [
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "storage-prod", "type": "Storage", "environment": "prod"},
    {"name": "app-test", "type": "WebApp", "environment": "test"},
    {"name": "aks-prod", "type": "AKS", "environment": "prod"},
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "sql-prod", "type": "SQL", "environment": "prod"}
]

freq = {}
envekeys = set()
max_val = 0

for resource in resources:
    for k, v in  resource.items():
        if k == 'name' :
            freq[v] = freq.get(v, 0) + 1

    for k,v in resource.items():
        if k == 'environment':
            envekeys.add(v)

    for k, v in resource.items():
        for i in envekeys:
            if i == v:
                envlist[i].append(resource['name'])
        
    for en,ls in envlist.items():
        max_val= max(len(ls), max_val)
for k,v in freq.items():
    if v > 1:
        print(k)
print('*'*40)

print(envekeys)
print('*'*40)

for en, ls in envlist.items():
    print(en,':',ls)
print('*'*40)
print(max_val)
