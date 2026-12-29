from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="automation/.env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    app_secret: str = "development-only-change-me"
    meta_app_id: str = ""
    meta_app_secret: str = ""
    meta_page_id: str = ""
    meta_page_access_token: str = ""
    meta_verify_token: str = ""
    require_post_approval: bool = True
    require_message_approval: bool = True


settings = Settings()
