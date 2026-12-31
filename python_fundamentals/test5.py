resources = [
    {"id": "R001", "name": "aks-dev", "environment": "dev", "type": "AKS", "monthly_cost": 450},
    {"id": "R002", "name": "storage-prod", "environment": "prod", "type": "Storage", "monthly_cost": 120},
    {"id": "R003", "name": "app-test", "environment": "test", "type": "WebApp", "monthly_cost": 80},
    {"id": "R004", "name": "aks-prod", "environment": "prod", "type": "AKS", "monthly_cost": 650},
    {"id": "R005", "name": "sql-prod", "environment": "prod", "type": "SQL", "monthly_cost": 300},
    {"id": "R006", "name": "app-dev", "environment": "dev", "type": "WebApp", "monthly_cost": 100},
    {"id": "R007", "name": "storage-test", "environment": "test", "type": "Storage", "monthly_cost": 50},
    {"id": "R008", "name": "aks-stage", "environment": "stage", "type": "AKS", "monthly_cost": 400},
    {"id": "R009", "name": "sql-dev", "environment": "dev", "type": "SQL", "monthly_cost": 250},
    {"id": "R010", "name": "app-prod", "environment": "prod", "type": "WebApp", "monthly_cost": 150}
]

tot_mon_inf_cost = 0
tot_cost_each_env = {}
tot_cost_each_env1 = {}
tol_cost_res_type = {}
tol_cost_res_type1 = {}

env_list = set()
resouce_type_list = set()
res_list_cost_gt_300 = []

for resouce in resources:
    resouce_id = resouce['id']
    resouce_name= resouce['name']
    resouce_environment = resouce['environment']
    resouce_type = resouce['type']
    resouce_monthly_cost = resouce['monthly_cost']

    tot_mon_inf_cost += resouce_monthly_cost
    env_list.add(resouce_environment)   
    resouce_type_list.add(resouce_type)
    if resouce_monthly_cost > 300:
            res_list_cost_gt_300.append(resouce_name)

    if resouce_environment not in tot_cost_each_env1:
         tot_cost_each_env1[resouce_environment] = 0
    tot_cost_each_env1[resouce_environment] += resouce_monthly_cost

    if resouce_type not in tol_cost_res_type1:
         tol_cost_res_type1[resouce_type] = 0
    tol_cost_res_type1[resouce_type] += resouce_monthly_cost
    


for env in env_list:
    s = 0
    for resouce in resources:
        resouce_monthly_cost = resouce['monthly_cost']
        if env == resouce_environment:
            s += resouce_monthly_cost
        
    tot_cost_each_env[env]= s

for res in resouce_type_list:
    s = 0
    for resouce in resources:
        resouce_type = resouce['type']
        resouce_monthly_cost = resouce['monthly_cost']
        if res == resouce_type:
            s += resouce_monthly_cost
        
    tol_cost_res_type[res]= s


high_cost_env = max(tot_cost_each_env1, key=tot_cost_each_env1.get)
print(tot_mon_inf_cost)
#print(env_list)
#print(resouce_type_list)
print(tot_cost_each_env)
print(tol_cost_res_type)
print(high_cost_env)
print(res_list_cost_gt_300)
print(tot_cost_each_env1)
print(tol_cost_res_type1)




resources = [
    {"id": "R001", "name": "aks-dev", "environment": "dev", "type": "AKS", "monthly_cost": 450},
    {"id": "R002", "name": "storage-prod", "environment": "prod", "type": "Storage", "monthly_cost": 120},
    {"id": "R003", "name": "app-test", "environment": "test", "type": "WebApp", "monthly_cost": 80},
    {"id": "R004", "name": "aks-prod", "environment": "prod", "type": "AKS", "monthly_cost": 650},
    {"id": "R005", "name": "sql-prod", "environment": "prod", "type": "SQL", "monthly_cost": 300},
    {"id": "R006", "name": "app-dev", "environment": "dev", "type": "WebApp", "monthly_cost": 100},
    {"id": "R007", "name": "storage-test", "environment": "test", "type": "Storage", "monthly_cost": 50},
    {"id": "R008", "name": "aks-stage", "environment": "stage", "type": "AKS", "monthly_cost": 400},
    {"id": "R009", "name": "sql-dev", "environment": "dev", "type": "SQL", "monthly_cost": 250},
    {"id": "R010", "name": "app-prod", "environment": "prod", "type": "WebApp", "monthly_cost": 150}
]

total_monthly_cost = 0
cost_by_environment = {}
cost_by_resource_type = {}
high_cost_resources = []

for resource in resources:
    name = resource["name"]
    environment = resource["environment"]
    resource_type = resource["type"]
    monthly_cost = resource["monthly_cost"]

    # Overall cost
    total_monthly_cost += monthly_cost

    # Cost by environment
    cost_by_environment[environment] = (
        cost_by_environment.get(environment, 0) + monthly_cost
    )

    # Cost by resource type
    cost_by_resource_type[resource_type] = (
        cost_by_resource_type.get(resource_type, 0) + monthly_cost
    )

    # Filter expensive resources
    if monthly_cost > 300:
        high_cost_resources.append(name)

# Highest-cost environment
highest_cost_environment = max(
    cost_by_environment,
    key=cost_by_environment.get
)

print("Total cost:", total_monthly_cost)
print("Cost by environment:", cost_by_environment)
print("Cost by resource type:", cost_by_resource_type)
print("Highest-cost environment:", highest_cost_environment)
print("Resources above 300:", high_cost_resources)
