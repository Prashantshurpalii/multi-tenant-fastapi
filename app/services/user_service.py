from app.repository import user_repo, org_repo
from app.core.security import hash_password ,  verify_password, create_access_token

def register_user(db, email, password, org_name):
    
    org = org_repo.get_org_by_name(db, org_name)

    if not org:
        org = org_repo.create_org(db, org_name)

    hashed = hash_password(password)

    return user_repo.create_user(
        db,
        email=email,
        password=hashed,
        org_id=org.id
    )
    
def login_user(db, email: str, password: str):
    user = user_repo.get_user_by_email(db, email)

    if not user:
        raise Exception("User not found")

    if not verify_password(password, user.password):
        raise Exception("Invalid credentials")

    token = create_access_token({
        "sub": user.email,
        "org_id": user.org_id   # 🔥 CRITICAL (multi-tenancy)
    })

    return token    