from models.cloud_resource import CloudResource
from models.virtual_machine import VirtualMachine
from models.aks_cluster import AKSCluster
from models.storage_account import StorageAccount
from inventory.cloud_inventory import CloudInventory

vm = VirtualMachine(
    name="vm-dev-001",
    subscription_id="sub-001",
    resource_group="rg-dev-platform",
    location="centralindia",
    tags={"environment": "dev"},
    vm_size="Standard_D2s_v3",
    os_type="Linux"
)

vm2 = VirtualMachine(
    name="vm-dev-002",
    subscription_id="sub-001",
    resource_group="rg-dev-platform",
    location="centralindia",
    tags={"environment": "dev"},
    vm_size="Standard_D4s_v3",
    os_type="Windows"
)
vm3 = VirtualMachine(
    name="vm-prod-001",
    subscription_id="sub-001",
    resource_group="rg-prod-platform",
    location="centralindia",
    tags={"environment": "prod"},
    vm_size="Standard_D8s_v3",
    os_type="Linux"
)



aks = AKSCluster(name="aks-dev-001",
                kubernetes_version="1.31",
                node_count=3,
                node_pool_name="systempool",
                vm_size="Standard_D4s_v3",
                subscription_id="sub-001",
                resource_group="rg-dev-platform",
                location="centralindia",
                tags={"environment": "dev"}
            )
aks2 = AKSCluster(
    name="aks-prod-001",
    subscription_id="sub-001",
    resource_group="rg-prod-platform",
    location="centralindia",
    tags={"environment": "prod"},
    kubernetes_version="1.31",
    node_count=5,
    node_pool_name="systempool",
    vm_size="Standard_D8s_v3"
)


storage = StorageAccount(
    name="stdevplatform001",
    subscription_id="sub-001",
    resource_group="rg-dev-platform",
    location="centralindia",
    tags={"environment": "dev"},
    storage_account_type="Standard",
    access_tier="Hot",
    replication_type="LRS",
    account_kind="StorageV2"
)



inventory =CloudInventory()

inventory.add_resource(vm)
inventory.add_resource(vm2)
inventory.add_resource(vm3)
inventory.add_resource(aks)
inventory.add_resource(aks2)
inventory.add_resource(storage)

print(inventory.resources)

print(len(inventory.resources))

inventory.list_resources()

total = inventory.count_resources()
print("Total resources:",total)

resource = inventory.get_resource("aks-dev-001")
print(resource)

dev_resource = inventory.filter_by_environment('dev')
for dev in dev_resource:
    print(dev)


vm.start()
vm2.start()
vm3.stop()

status_resources = inventory.filter_by_status("running")

for resource in status_resources:
    print(resource.name)


resource_counts = inventory.count_by_type()
print(resource_counts)