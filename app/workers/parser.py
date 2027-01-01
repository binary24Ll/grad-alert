import logging 
import operator 
from contextlib import asynccontextmanager 
from decimal import Decimal 
from typing import Annotated 

from curl_cffi.requests import AsyncSession, RequestsError
from faststream import Context, ContextRepo, FastStream 
from faststream.rabbit import RabbitBroker, RabbitQueue
from price_parser import Price 
from pydantic import BaseModel
from selectolax.lexbor import LexborHTMLParser
from sqlalchemy import select 

from app.core.config import settings
from app.db.session import Session
from app.models.db import TrackingRule
from app.services.broker import RuleCheckMessage


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

OPERATORS = {
    "<": operator.lt, "less": operator.lt, "lower": operator.lt, "above": operator.lt,
    "<=": operator.le, "less_or_equal": operator.le, "below": operator.le,
    ">": operator.gt, "more": operator.gt, "greater": operator.gt,
    ">=": operator.ge, "more_or_equal": operator.ge,
    "==": operator.eq, "=": operator.eq, "equal": operator.eq,
}

@asynccontextmanager
async def lifespan(context: ContextRepo):
    async with AsyncSession(impersonate="chrome", timeout=10.0) as client:
        context.set_global("http_client", client)
        yield

broker = RabbitBroker(settings.RABBITMQ_URL)
app = FastStream(broker, lifespan=lifespan)
rule_queue = RabbitQueue(settings.RULE_CHECK_QUEUE, durable=True)


@broker.subscriber(rule_queue)
async def process_rule(
    msg: RuleCheckMessage,
    http_client: Annotated[AsyncSession, Context()],
) -> None:
    async with Session() as db:
        result = await db.execute(select(TrackingRule).where(TrackingRule.id == msg.rule_id))
        rule = result.scalar_one_or_none()

    if not rule or not rule.is_active:
        logger.info("Rule %s not found or inactive skipping", msg.rule_id)
        return 

    op_func = OPERATORS.get(rule.condition_type)
    if op_func is None:
       logger.warning("Unknown condition type '%s' in rule %s", rule.condition_type, rule.id)
       return 

    try:
        response = await http_client.get(rule.target_url) 
        response.raise_for_status()
    except RequestsError as err:
        logger.warning("Request error for %s (rule %s): %s", rule.target_url, rule.id, err)
        return 

    tree = LexborHTMLParser(response.text)
    try:
        node = tree.css_first(rule.css_selector)
    except Exception as err:
        logger.error("Invalid CSS selector '%s' in rule %s: %s", rule.css_selector, rule.id, err)
        return 

    if node is None:
        logger.warning("Element not found for selector '%s' in rule %s", rule.css_selector, rule.id)
        return  
    
    raw_text = node.text(strip=True)
    parsed = Price.fromstring(raw_text)
    if parsed.amount is None:
        logger.warning("Could not parse price from '%s', (rule %s)", raw_text, rule.id)
        return 

    current_price = parsed.amount
    target_price = Decimal(str(rule.target_value))

    
    if op_func(current_price, target_price):
        logger.info(
            "[ALERT] Rule %s triggered! Current: %s %s Target: %s",
            rule.id,
            current_price,
            rule.condition_type,
            target_price,
        )          
         
    else:
        logger.info("Rule %s: condition not met (%s vs %s)", rule.id, current_price, target_price)
