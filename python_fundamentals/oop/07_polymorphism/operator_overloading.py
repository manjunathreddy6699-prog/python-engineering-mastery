class CloudCost:
    
    def __init__(self, resource_name, monthly_cost):
        self.resource_name = resource_name
        self.monthly_cost = monthly_cost


    def __add__(self, other):
        return self.monthly_cost + other.monthly_cost

    def __gt__(self, other):
        return self.monthly_cost > other.monthly_cost

    def __eq__(self, other):
        return (self.monthly_cost == other.monthly_cost)


vm = CloudCost("Azure VM", 5000)
aks = CloudCost("AKS Cluster", 12000)
another_vm = CloudCost("Test VM", 5000)

total_cost = vm + aks
print(total_cost)

res1 = (vm == aks)
print(res1)
res2 = (aks == vm)
print(res2)
res3 = (vm == another_vm)
print(res3)