from fastapi import APIRouter, Depends, HTTPException, status 
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.db import TrackingRule, User 
from app.schemas.rule import RuleCreate, RuleRead
from sqlalchemy import select 
from app.services.broker import send_msg

router = APIRouter(prefix="/rules", tags=["Rules"])

@router.post(
    "/",
    response_model=RuleRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_rule(
    rule_in: RuleCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TrackingRule:
    
    new_r = TrackingRule(
        **rule_in.model_dump(),
        user_id=current_user.id,
    )

    db.add(new_r)
    await db.commit()
    await db.refresh(new_r)
    await send_msg({
        "id": new_r.id,
        "target_url": new_r.target_url,
        "target_value": new_r.target_value,
        "condition_type": new_r.condition_type,
        "css_selector": new_r.css_selector
    })
    return new_r

@router.get("/", response_model=list[RuleRead])
async def get_rules(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    r = await db.execute(
        select(TrackingRule).where(TrackingRule.user_id == current_user.id)
    )
    return r.scalars().all() 

@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_rule(
    rule_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(TrackingRule).where(
            TrackingRule.id == rule_id,
            TrackingRule.user_id == current_user.id,
        )
    )    
    rule = result.scalar_one_or_none()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    await db.delete(rule)
    await db.commit()


