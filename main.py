from gen_config import gen_CONFIG, is_configured

# Importing configs creates config.json, so the setup has to run before it.
if __name__ == "__main__" and not is_configured():
    gen_CONFIG()

from configs import logger_init, TIMEZONE
from instagram import Instagram, InstagramError
from utils import Json

from asyncio import new_event_loop, set_event_loop_policy, WindowsSelectorEventLoopPolicy
from datetime import datetime
from logging import getLogger
from os import makedirs
from os.path import isdir
from platform import system

async def main():
    # 抓取資料
    users = await Instagram.get_user_data(10)
    data = await Instagram.get_info(users.keys())

    # 檢查資料夾是否存在
    if not isdir("results"):
        makedirs("results")
    
    # 輸出至檔案
    await Json.dump(
        f"results/{datetime.now(TIMEZONE).isoformat().replace(':', '-')} InstaStory__output__.json",
        data
    )

if __name__ == "__main__":
    if system() == "Windows":
        set_event_loop_policy(WindowsSelectorEventLoopPolicy())
     
    logger_init()
    loop = new_event_loop()
    try:
        loop.run_until_complete(main())
    except InstagramError as exc:
        getLogger("main").error(exc)
        raise SystemExit(1)
    finally:
        loop.close()