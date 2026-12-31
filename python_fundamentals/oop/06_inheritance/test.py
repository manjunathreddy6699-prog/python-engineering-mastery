class CloudResource():
    pass

class AzureResource(CloudResource):
    pass

class AKSCluster(AzureResource):
    pass

class Employee():
    pass

def validate_resource_instance(resource):
        return isinstance(resource,CloudResource)

def validate_resource_class(resource):
        return issubclass(resource,CloudResource)


print(validate_resource_instance(AKSCluster()))
print(validate_resource_instance(Employee()))

print(validate_resource_class(AKSCluster))
print(validate_resource_class(Employee))
print(validate_resource_class(AzureResource))