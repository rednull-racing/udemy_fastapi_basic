from fastapi import APIRouter # ルーティング設定用のクラス

router = APIRouter() # インスタンス化

@router.get("/contacts") # 一覧表示
async def get_contact_all():
    pass

@router.post("/contacts") # 保存
async def create_contact():
    pass

@router.get("/contacts/{id}") # 詳細表示
async def get_contact():
    pass

@router.put("/contact/{id}") # 更新
async def update_contact():
    pass

@router.delete("/contact/{id}") # 削除
async def delete_contact():
    pass