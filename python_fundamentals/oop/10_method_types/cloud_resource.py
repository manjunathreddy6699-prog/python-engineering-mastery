class CloudResource:
    default_provider = "Azure"

    def __init__(self,name,status):
        self.name = name
        self.status = status

    def start_resource(self):
        self.status = 'running'

    @classmethod
    def change_provider(cls,provider):
        cls.default_provider = provider

    @staticmethod
    def validate_environment(environment):
        if environment in ['dev', 'test', 'prod']:
            return True
        else:
            return False


vm = CloudResource('vm-dev-001','stopped')
aks = CloudResource('aks-prod-001', 'stopped')

vm.start_resource()
CloudResource.change_provider('AWS')

print(CloudResource.validate_environment('dev'))
print(CloudResource.validate_environment('prod'))
print(CloudResource.validate_environment('production'))
print(vm.status,aks.status)
print(vm.default_provider, aks.default_provider)


class CloudResource:

    def __init__(self,name,environment,status):
        self.name = name
        self.environment = environment
        self.status = status


    def __str__(self):
        return f'resource name : {self.name} resource, environment: {self.environment} , resource status: {self.status}'

    def __repr__(self):
        return f'(resource name : (name = {self.name} , resource environment: {self.environment} , resource status: {self.status})'


vm = CloudResource("vm-dev-001", "dev", "running")
print(vm)
print(repr(vm))
print([vm])

class CloudInventoryIterator:

    def __init__(self, resources):
        self.resources = resources
        self.index = 0

    def __iter__(self):
            return self

    def __next__(self):

        if self.index >= len(self.resources):
            raise StopIteration

        resource = self.resources[self.index]
        self.index += 1

        return resource


resources = ["VM", "AKS", "Storage"]

iterator = CloudInventoryIterator(resources)

print(next(iterator))
print(next(iterator))
print(next(iterator))


class CloudInventory:
    def __init__(self,resources):
        self.resources = resources

    def __len__(self):
        return len(self.resources)

    def __getitem__(self, index):
        return self.resources[index]

    def __setitem__(self, index, value):
        self.resources[index] = value

    def __contains__(self, item):
        for resource in self.resources:
            if resource['name'] == item :
                return True
        return False


    def __bool__(self):
        return len(self.resources) > 0

    def __call__(self, environment):
        for resource in self.resources:
            if resource["environment"] == environment:
                print(resource)


resources = [
    {"name": "vm-dev-001", "environment": "dev", "type": "VM"},
    {"name": "aks-prod-001", "environment": "prod", "type": "AKS"},
    {"name": "storage-dev-001", "environment": "dev", "type": "Storage"}
]
inventory = CloudInventory(resources)


inventory("dev")

class CloudSession:

    def __enter__(self):
        print("Connecting to Azure...")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing Azure session...")

with CloudSession() as session:
    print(' AKS deployment is happening ...')
    #raise ValueError("AKS deployment failed")


class CloudSession:

    def __init__(self):
        print("Session created")

    def __del__(self):
        print("Session destroyed")


r1 = CloudSession()
r2 = r1

del r1
del r2


class CloudResource:

    def __init__(self,name,environment,status):
        self.name = name
        self.environment = environment
        self.status = status
        

    def __format__(self,format_spec):
        if format_spec == "name" :
            return self.name
        elif format_spec == "environment":
            return self.environment
        elif format_spec == "status":
            return self.status

        return str(self)
resource = CloudResource("aks-dev-001", "dev", "running")

print(f"{resource:name}")
print(f"{resource:environment}")
print(f"{resource:status}")