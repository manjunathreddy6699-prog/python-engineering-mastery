from infrastructure.azure.aks import create_cluster

resource = {
    "id": "aks-001",
    "name": "aks-dev-001",
    "environment": "dev",
    "status": "running"
}

def main():

    create_cluster(resource)



if __name__ == '__main__' :
    main()

