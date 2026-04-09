import sqlite3

conn = sqlite3.connect('~/Zotero/zotero.sqlite')
cur = conn.cursor()

cur.execute('''
SELECT i.key, v.value as title, t.typeName
FROM items i
JOIN itemData d1 ON i.itemID = d1.itemID AND d1.fieldID = 1
JOIN itemDataValues v ON d1.valueID = v.valueID
JOIN itemTypes t ON i.itemTypeID = t.itemTypeID
WHERE i.itemTypeID NOT IN (3, 29)
ORDER BY i.itemID DESC
LIMIT 20
''')

for row in cur.fetchall():
    print(f'{row[2]:15} | {row[1][:55]} | key:{row[0]}')
