from functools import singledispatchmethod
class CloudResourceProcessor:

    @singledispatchmethod
    def process_resource(self,data):
        raise TypeError('Unsupported data type')

    @process_resource.register(int)
    def _(self,data):
        return data

    @process_resource.register(list)
    def _(self,data):
        return sum(data)

    @process_resource.register(dict)
    def _(self,data):
        for k,v in data.items():
            print(f"{k}: {v}")
        return sum(data.values())


processor = CloudResourceProcessor()

res1 = processor.process_resource(5000)
print(res1)

res2 = processor.process_resource([5000, 12000, 3000])
print(res2)

res3 = processor.process_resource({
    "Azure VM": 5000,
    "AKS Cluster": 12000,
    "Storage Account": 3000
})
print(res3)

