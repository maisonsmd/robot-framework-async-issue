from robot.api.deco import keyword, library
from robot.api import logger

@library
class MyLibrary:
    @keyword
    async def my_async_keyword(self):
        logger.info("Executing async keyword")