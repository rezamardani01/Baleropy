"""Configure a bot without making any external requests."""

from baleropy import Bot, Dispatcher
from baleropy.client.session.aiohttp import AiohttpSession
from baleropy.metrics import Metrics
from baleropy.webhook import SimpleRequestHandler


TOKEN = "YOUR_BOT_TOKEN"


def configure(token: str = TOKEN):
    session = AiohttpSession(requests_per_second=8, max_network_retries=2)
    bot = Bot(token, session=session)
    dp = Dispatcher()
    metrics = Metrics()
    dp.update.outer_middleware(metrics.update)
    dp.message.middleware(metrics.handler)
    session.middleware(metrics.request)
    hook = SimpleRequestHandler(dp, bot, max_payload_bytes=262144)
    return dp, bot, hook, metrics
