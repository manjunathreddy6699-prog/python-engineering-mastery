

resources = [
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "storage-prod", "type": "Storage", "environment": "prod"},
    {"name": "app-test", "type": "WebApp", "environment": "test"},
    {"name": "aks-prod", "type": "AKS", "environment": "prod"},
    {"name": "aks-dev", "type": "AKS", "environment": "dev"},
    {"name": "sql-prod", "type": "SQL", "environment": "prod"}
]

name_count = {}
type_count = {}
environment_groups = {}

# One main pass through resources
for resource in resources:
    name = resource["name"]
    resource_type = resource["type"]
    environment = resource["environment"]

    # Count resource names
    name_count[name] = name_count.get(name, 0) + 1

    # Count resource types
    type_count[resource_type] = type_count.get(resource_type, 0) + 1

    # Group resources by environment
    if environment not in environment_groups:
        environment_groups[environment] = []

    environment_groups[environment].append(name)


print(name_count,'\n',type_count,'\n',environment_groups)

# 1. Find duplicate resource names
print("Duplicate resource names:")
for name, count in name_count.items():
    if count > 1:
        print(name)


# 2. Group resources by environment
print("\nResources grouped by environment:")
print(environment_groups)


# 3. Environment with maximum resources
max_environment = max(
    environment_groups,
    key=lambda env: len(environment_groups[env])
)

print("\nEnvironment with maximum resources:")
print(max_environment, len(environment_groups[max_environment]))


# 4. Resource type with maximum count
max_type = max(type_count, key=type_count.get)

print("\nResource type with maximum count:")
print(max_type, type_count[max_type])
