import redis

conn=redis.Redis(host='localhost', port=6379, db=0,password=None,decode_responses=True)

conn.sadd("user1friends",'tom','frank','open')
conn.sadd("user2friends",'tom','frank','open11')

print(conn.smembers('user1friends'))
