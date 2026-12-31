from models.virtual_machine import VirtualMachine
from models.aks_cluster import AKSCluster
from models.storage_account import StorageAccount

class CloudInventory:

    def __init__(self):
        self.resources = []

    def add_resource(self,resource):
        self.resources.append(resource)

    def list_resources(self):
        for res in self.resources:
            res.display_details()

    def count_resources(self):
        return len(self.resources)

    def remove_resource(self,resource_name):
        for res in self.resources:
            if res.name == resource_name:
                self.resources.remove(res)
                break

        else:
            raise ValueError("Resource not found")

    def get_resource(self,resource_name):
        for res in self.resources:
            if res.name == resource_name:
                return res
        else:
            raise KeyError(f"Resource '{resource_name}' not found")


    def filter_by_environment(self,env_name):
        res_list = []
        for res in self.resources:
            if res.tags.get('environment') == env_name:
                    res_list.append(res)
        return res_list

    def filter_by_status(self, rstatus):
        st_res_list = []
        for res in self.resources:
            if res.status == rstatus:
                st_res_list.append(res)
        return st_res_list

    def count_by_type(self):
        instance_type_count = {
            'VirtualMachine' : 0,
            'AKSCluster' : 0,
            'StorageAccount': 0

        }
        for res in self.resources:
            if isinstance(res, VirtualMachine):
               instance_type_count['VirtualMachine'] +=1
            elif  isinstance(res, AKSCluster):
                instance_type_count['AKSCluster'] += 1
            elif isinstance(res, StorageAccount):
                instance_type_count['StorageAccount'] +=1


        return instance_type_count