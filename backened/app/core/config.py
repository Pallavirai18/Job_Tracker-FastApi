from pydantic_settings import BaseSettings,SettingsConfigDict
from sqlalchemy import URL
#dialect+driver://username:password@host:port/database
#postgresql+asyncpg://jobtracker_user:qWerty@123@localhost:5432/jobtracker_db

class Setting(BaseSettings):
   # model_config=SettingsConfigDict(env_file=".env")
    model_config=SettingsConfigDict(env_file=".env", extra="ignore")

    app_name:str="Job Tracker"

    # database details

    postgress_usr:str
    postgress_password:str
    postgress_db:str
    postgress_host:str="localhost"
    postgress_port:int=5432

    gemini_api_key:str
 
    @property
    def database_url(self)->URL:
        database_url=URL.create(
            drivername="postgresql+asyncpg",
            username=self.postgress_usr,
            password=self. postgress_password,
            host=self. postgress_host,
            port=self.postgress_port,
            database=self. postgress_db,
        )
        return database_url
settings=Setting()


