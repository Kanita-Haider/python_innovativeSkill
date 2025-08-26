class Database:
    def connect(self):
        print("Connecting to database...")
        
class OrdersDatabase(Database):
    def connect(self):
        print("Connecting to Orders database...")
        
class CacheDatabase(Database):
    def connect(self):
        print("Connecting to Cache database...")
        
class AnalyticsDatabase(Database):
    def connect(self):
        print("Connecting to Analytics database...")
        
# a = OrdersDatabase()
# b = CacheDatabase()
# c = AnalyticsDatabase()

dbs = [ OrdersDatabase(), CacheDatabase(), AnalyticsDatabase()]

for i in dbs:
    i.connect()