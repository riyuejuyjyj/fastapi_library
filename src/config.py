# 导入 pydantic-settings 中的基础设置类和配置字典
from pydantic_settings import BaseSettings, SettingsConfigDict


# 定义配置类，继承自 BaseSettings 以获得环境变量自动加载功能
class Settings(BaseSettings):
    # 声明 DATABASE_URL 配置项，类型为字符串
    # Pydantic 会自动从环境变量中读取同名变量赋值
    DATABASE_URL: str

    # 配置模型设置
    model_config = SettingsConfigDict(
        env_file=".env",  # 指定环境变量文件为 .env
        extra="ignore",  # 忽略未在模型中定义的额外环境变量
    )


# 创建 Settings 类的实例，用于全局配置访问
# type: ignore 注释告诉类型检查器忽略此行的类型检查
Config = Settings()  # type: ignore
