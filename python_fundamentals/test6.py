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

tot_cost_env = {}
tot_cost_res = {}

exp_res_type_env1 = {}
exp_res_type_env = {}
cost_breakdown = {
     
}
resource_count_breakdown = {}

for resource in resources:

    resouce_name= resource['name']
    resouce_environment = resource['environment']
    resouce_type = resource['type']
    resouce_monthly_cost = resource['monthly_cost']

    tot_cost_env[resouce_environment] = tot_cost_env.get(resouce_environment , 0) + resouce_monthly_cost
 
    tot_cost_res[resouce_type] = tot_cost_res.get(resouce_type, 0) + resouce_monthly_cost

    if resouce_environment not in exp_res_type_env1:
        exp_res_type_env1[resouce_environment] = resouce_monthly_cost
        exp_res_type_env[resouce_environment] = resouce_type

    elif resouce_monthly_cost > exp_res_type_env1[resouce_environment]:
        exp_res_type_env1[resouce_environment] = resouce_monthly_cost
        exp_res_type_env[resouce_environment] = resouce_type

    if exp_res_type_env1[resouce_environment] == resouce_monthly_cost:
         exp_res_type_env[resouce_environment] = resouce_type


    if resouce_environment not in cost_breakdown:
        cost_breakdown[resouce_environment] = {}

    cost_breakdown[resouce_environment][resouce_type] = (
        cost_breakdown[resouce_environment].get(resouce_type, 0)
        + resouce_monthly_cost
    )

    if resouce_environment not in resource_count_breakdown:
        resource_count_breakdown[resouce_environment] = {}

    resource_count_breakdown[resouce_environment][resouce_type] = resource_count_breakdown[resouce_environment].get(resouce_type, 0) +1




print(tot_cost_env)
print(tot_cost_res)

print(exp_res_type_env1)
print(exp_res_type_env)
print(cost_breakdown)
print(resource_count_breakdown)