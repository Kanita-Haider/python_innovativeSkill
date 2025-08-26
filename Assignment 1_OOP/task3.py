class Database:
    def __init__(self, serverAddress, portNum):
        self.server = serverAddress
        self.port = portNum

    def connect(self):
        print(f"Connecting to {self.server}:{self.port}...")
        

class OrdersDatabase(Database):
    def connect(self):
        print(f"Connecting to OrdersDatabase {self.server}:{self.port}...")
        
class CacheDatabase(Database):
    def connect(self):
        print(f"Connecting to CacheDatabase {self.server}:{self.port}...")
        
class AnalyticsDatabase(Database):
    def connect(self):
        print(f"Connecting to AnalyticsDatabase {self.server}:{self.port}...")

# a = OrdersDatabase("127.0.0.1", 5432)
# b = CacheDatabase("127.0.0.1", 5433)
# c = AnalyticsDatabase("127.0.0.1", 5434)

dbs = [ OrdersDatabase("127.0.0.1", 5432), CacheDatabase("127.0.0.1", 5433), AnalyticsDatabase("127.0.0.1", 5434)]

for i in dbs:
    i.connect()