class CloudResourceManager:
    def __init__(self):
        self.__resources = [
            {"name": "vm-dev-001", "status": "running"},
            {"name": "aks-dev-001", "status": "stopped"}
        ]


    def get_resources(self):
        return self.__resources.copy()





manager = CloudResourceManager()

resource = manager.get_resources()

resource.clear()

print(manager.get_resources())

print("External list:", resource)
print("Internal list:", manager.get_resources())