resources = [
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "storage-prod", "type": "Storage", "environment": "prod"},
    {"name": "app-test", "type": "WebApp", "environment": "test"},
    {"name": "aks-prod", "type": "AKS", "environment": "prod"},
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "sql-prod", "type": "SQL", "environment": "prod"}
]


Total_resources = 0
Unique_resources = set()
Production_resources = list()
Resource_type_count = dict()
AKS_resources= list()

for resource in resources:
    Total_resources += 1
    #print(resource,type(resource))
    for k, v in resource.items():
        if k == 'name' and v not in Unique_resources:
            Unique_resources.add(v)
        if v == 'prod' :
            Production_resources.append(resource['name'])
        if v == 'AKS':
            val = resource["name"]
            AKS_resources.append(val)
        if k == 'type':
            Resource_type_count[v] = Resource_type_count.get(v, 0) +1

print()
print(f'Total resources: {Total_resources}')
print()
print("Unique resources:")
for i in Unique_resources:
    print(i)
print()
print('Production resources: ')
for i in Production_resources:
    print(i)
print()
print('Resource type count:')
for k, v in Resource_type_count.items():
    print(k,':' ,v)

print()
print("AKS resources:")
for i in AKS_resources:
    print(i)


resources = [
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "storage-prod", "type": "Storage", "environment": "prod"},
    {"name": "app-test", "type": "WebApp", "environment": "test"},
    {"name": "aks-prod", "type": "AKS", "environment": "prod"},
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "sql-prod", "type": "SQL", "environment": "prod"}
]

total_resources = len(resources)
unique_resources = set()
production_resources = []
resource_type_count = {}
aks_resources = []

for resource in resources:

    name = resource["name"]
    resource_type = resource["type"]
    environment = resource["environment"]

    unique_resources.add(name)

    if environment == "prod":
        production_resources.append(name)

    if resource_type == "AKS":
        aks_resources.append(name)

    resource_type_count[resource_type] = (
        resource_type_count.get(resource_type, 0) + 1
    )

print("Total resources:", total_resources)
print("Unique resources:", unique_resources)
print("Production resources:", production_resources)
print("Resource type count:", resource_type_count)
print("AKS resources:", aks_resources)


