class CloudResource():
    pass


vm_obj = CloudResource()
vm_obj.name ='vm-dev-001'
vm_obj.resource_type = 'Virtual Machine'
print(vm_obj.name,vm_obj.resource_type)