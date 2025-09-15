#!/usr/bin/python3

import pymongo
from bson.objectid import ObjectId
import sys

if len(sys.argv) < 5:
    host = input('Mongodb Host: ')
    dbname = input('DB Name: ')
    user = input('DB Username: ')
    passwd = input("DB Password: ")
else:
    host, dbname, user, passwd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

dbClient = pymongo.MongoClient(f"mongodb://{user}:{passwd}@{host}:27017/?authSource={dbname}")
leanotedb = dbClient[dbname]

def updateNotebooks():
    for notebook in leanotedb.notebooks.find({"IsDeleted": False}):
        notebookId, userId, parentId = notebook["_id"], notebook["UserId"], notebook.get("ParentNotebookId")
        if parentId is not None:
            parentNotebook =  leanotedb.notebooks.find_one({"_id": parentId, "UserId": userId})
            if parentNotebook is not None:
                childs = parentNotebook.get("ChildNotebookIds", [])
                childs.append(notebookId)
                childs = set([str(c) for c in childs]) # 消除重复
                leanotedb.notebooks.update_one({"_id": parentId, "UserId": userId}, {"$set": {"ChildNotebookIds": [ObjectId(c) for c in childs]}})

def updateNotes():
    for note in leanotedb.notes.find({"IsDeleted": False}):
        cates = []
        noteId = note["_id"] # ObjectId
        i = 0
        notebookId, userId = note["NotebookId"], note["UserId"]
        while i < 10: # 最多10层目录
            i = i + 1
            notebook = leanotedb.notebooks.find_one({"_id": notebookId, "UserId": userId})
            if notebook is not None:
                # print(notebook["Title"])
                cates.append({"Title": notebook["Title"], "UrlTitle": notebook["UrlTitle"], "NotebookId": str(notebookId)})
                notebookId = notebook.get("ParentNotebookId", "")
                if len(str(notebookId)) > 0:
                    continue
                else:
                    break
        cates.reverse()
        # print(cates)
        leanotedb.notes.update_one({"_id": noteId, "UserId": userId}, {"$set": {"Cates": cates}})

if __name__ == '__main__':
    try:
        updateNotebooks()
        updateNotes()
        dbClient.close()
    except Exception as e:
        print(e)
        dbClient.close()