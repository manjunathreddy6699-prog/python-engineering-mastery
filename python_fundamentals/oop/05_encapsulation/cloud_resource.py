class CloudResource:

    def __init__(self,name,status,budget_limit,monthly_cost,resource_id):
        self.name = name
        self.status = status
        self.__resource_id = resource_id
        self.__budget_limit = budget_limit
        self.monthly_cost = monthly_cost
        

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status):
        if new_status not in ['running', 'stopped']:
            raise ValueError('Invalid resource status')

        self._status = new_status

    @property
    def resource_id(self):
        return self.__resource_id

    @property
    def budget_limit(self):
        return self.__budget_limit

    @property
    def monthly_cost(self):
        return self._monthly_cost

    @monthly_cost.setter
    def monthly_cost(self,latest_cost):
        if latest_cost > self.__budget_limit:
            raise ValueError('Invalid value')

        self._monthly_cost = latest_cost



    


vm_obj = CloudResource('vm-dev-001','running',10000,8000,"/subscriptions/123/resourceGroups/dev/providers/Microsoft.Compute/virtualMachines/vm-dev-001" )

result = vm_obj.budget_limit
print(result)

result = vm_obj.monthly_cost
print(result)

vm_obj.monthly_cost= 9000
result = vm_obj.monthly_cost
print(result)
try:
    vm_obj.monthly_cost=15000
except ValueError as error:
    print(error)
result = vm_obj.monthly_cost

print("Monthly cost after failed update:", vm_obj.monthly_cost)
