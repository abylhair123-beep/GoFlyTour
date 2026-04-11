from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    app_name: str = 'GoFlyTour'
    api_v1_prefix: str = '/api/v1'

    postgres_db: str = 'goflytour'
    postgres_user: str = 'gofly'
    postgres_password: str = 'gofly'
    postgres_host: str = 'db'
    postgres_port: int = 5432

    redis_host: str = 'redis'
    redis_port: int = 6379

    secret_key: str = 'change_me'
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    frontend_origin: str = 'http://localhost:5173'

    @property
    def database_url(self) -> str:
        return (
            f'postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}'
            f'@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}'
        )

    @property
    def redis_url(self) -> str:
        return f'redis://{self.redis_host}:{self.redis_port}/0'


settings = Settings()
