from pydantic_settings import BaseSettings,SecretsSettingsSource

class Settings(BaseSettings):
    secret :str 

    model_config =SettingsConfigDict(env_file =".env", env_file_encoding ="utf-8")


    settings = Settings()