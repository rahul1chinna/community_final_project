from datetime import datetime, timezone
from pymongo import MongoClient


def now_iso():
    return datetime.now(timezone.utc).isoformat()


class Repository:
    def __init__(self, uri: str, database_name: str):
        self.mongo = None
        self.db = None
        self.memory = {"reports": [], "volunteers": [], "actions": []}
        if uri:
            try:
                self.mongo = MongoClient(uri, serverSelectionTimeoutMS=2500)
                self.mongo.admin.command("ping")
                self.db = self.mongo[database_name]
            except Exception as error:
                print(f"MongoDB unavailable; using demo memory store: {error}")
                self.mongo = None

    @property
    def using_mongodb(self):
        return self.db is not None

    def insert(self, collection, document):
        document = {**document, "created_at": now_iso()}
        if self.db is not None:
            result = self.db[collection].insert_one(document)
            document["_id"] = str(result.inserted_id)
        else:
            document["_id"] = f"demo-{len(self.memory[collection]) + 1}"
            self.memory[collection].append(document)
        return self.clean(document)

    def find(self, collection, limit=100):
        if self.db is not None:
            return [self.clean(item) for item in self.db[collection].find().sort("created_at", -1).limit(limit)]
        return [self.clean(item) for item in reversed(self.memory[collection][-limit:])]

    def update_status(self, collection, item_id, status):
        if self.db is not None:
            from bson import ObjectId
            try:
                result = self.db[collection].update_one({"_id": ObjectId(item_id)}, {"$set": {"status": status, "updated_at": now_iso()}})
                return result.modified_count == 1
            except Exception:
                return False
        for item in self.memory[collection]:
            if item["_id"] == item_id:
                item["status"] = status
                item["updated_at"] = now_iso()
                return True
        return False

    def clean(self, item):
        item = dict(item)
        if "_id" in item:
            item["_id"] = str(item["_id"])
        return item
