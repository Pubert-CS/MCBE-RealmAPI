import aiohttp
from enum import Enum

class PermissionType(Enum):
    VISITOR = 0,
    MEMBER = 1,
    OPERATOR = 2

class RealmAPI():
    def __init__(self, xbl_token: str):
        self.xbl_token = xbl_token
        self.base_url = "https://pocket.realms.minecraft.net"
        self.session = aiohttp.ClientSession()

        self.session.headers.update({
            "Authorization": self.xbl_token,
            "client-version": "1.18.2",
            "content-type": "application/json",
            "user-agent": "MCPE/UWP"
        })
        
    async def GetAll(self):
        async with self.session.get(f"{self.base_url}/worlds") as r:
            return await r.json()

    async def GetLivePlayers(self):
        async with self.session.get(f"{self.base_url}/activities/live/players") as r:
            body: list[dict] = await r.json()
            return body
        
    async def GetMemberCount(self):
        async with self.session.get(f"{self.base_url}/clubs/membercount") as r:
            return await r.json()
        
    async def GetRealmContent(self, realm_id: any):
        async with self.session.get(f"{self.base_url}/world/{str(realm_id)}/content") as r:
            return await r.json()
        
    async def GetRealmInfo(self, realm_id: any):
        async with self.session.get(f"{self.base_url}/worlds/{str(realm_id)}") as r:
            return await r.json()
        
    async def GetRealmBlocklist(self, realm_id: any):
        async with self.session.get(f"{self.base_url}/worlds/{str(realm_id)}/blocklist") as r:
            return await r.json()
        
    async def AcceptInvite(self, realm_invite: str):
        async with self.session.post(f"{self.base_url}/invites/v1/link/accept/{realm_invite}") as r:
            return await r.json()
        
    async def BlockUser(self, realm_id: str, xuid: str):
        async with self.session.post(f"{self.base_url}/worlds/{realm_id}/blocklist/{xuid}") as r:
            return await r.json()
        
    async def UpdateRealmName(self, realm_id: str, new_realm_name: str, new_realm_description: str):
        async with self.session.post(f"{self.base_url}/worlds/{realm_id}", json = { "name": new_realm_name, "description": new_realm_description }) as r:
            return await r.json()
        
    async def CloseRealm(self, realm_id: any):
        async with self.session.put (f"{self.base_url}/worlds/{str(realm_id)}/close") as r:
            return await r.json()
        
    async def OpenRealm(self, realm_id: any):
        async with self.session.put(f"{self.base_url}/worlds/{str(realm_id)}/open") as r:
            return await r.json()
        
    async def GetRealmConnection(self, realm_id: any):
        async with self.session.get(f"{self.base_url}/worlds/{str(realm_id)}/join") as r:
            return await r.json()
        
    async def GetRealmBackups(self, realm_id: any):
        async with self.session.get(f"{self.base_url}/worlds/{str(realm_id)}/backups") as r:
            return await r.json()
        
    async def RestoreRealmBackup(self, realm_id: any, backup_id: any, client_supports_retries: bool = True):
        async with self.session.put(f"{self.base_url}/worlds/{str(realm_id)}/backups?backupId={str(backup_id)}&clientSupportsRetries={client_supports_retries}") as r:
            return await r.json()
        
    async def ChangeUserPermission(self, realm_id: any, xuid: any, permission: PermissionType):
        async with self.session.put(f"{self.base_url}/worlds/{str(realm_id)}/userPermission", json = { "xuid": str(xuid), "permission": str(permission.name) }) as r:
            return await r.json()