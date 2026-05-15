from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserUpdate

def update_user(
    db: Session,
    user: User,
    data: UserUpdate
) -> User:
    
    if data.nome is not None:
        user.nome = data.nome

    if data.email is not None:
        existing_user = (
            db.query(User)
            .filter(User.email == data.email)
            .first()
        )

        if existing_user and existing_user.id_usuario != user.id_usuario:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already in use"
            )

        user.email = data.email

    db.commit()
    db.refresh(user)

    return user