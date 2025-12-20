# MCBE-RealmAPI
Python Realm API class for Python

How to use

```Python
import asyncio
from RealmAPI import RealmAPI
XBL_TOKEN: str = ""

async def main():
    api = RealmAPI(XBL_TOKEN)
    info = await api.GetLivePlayers()
    print(info)

if __name__ == "__main__":
    asyncio.run(main())
```

Referenced from [this postman](https://www.postman.com/lucienhh/bedrock-realms/documentation/pda92ab/bedrock-realms-api)