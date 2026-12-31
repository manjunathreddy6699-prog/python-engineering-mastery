from models.cloud_resource import CloudResource
class VirtualMachine(CloudResource):

    def __init__(self,name,subscription_id,resource_group,location,tags,vm_size,os_type):
        super().__init__(name, subscription_id, resource_group, location, tags)
        self.vm_size = vm_size
        self.os_type= os_type

    def start(self):
        self.status= 'running'
        print(f'{self.name} is {self.status}')

    def stop(self):
        self.status= 'stopped'
        print(f'{self.name} is {self.status}')