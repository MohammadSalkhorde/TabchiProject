from database.models import Session, Category, Account

class DBHandler:
    # ... متدهای قبلی که نوشتی ...

    @staticmethod
    def create_category(name, cat_type="normal"):
        db = Session()
        new_cat = Category(name=name, type=cat_type)
        db.add(new_cat)
        db.commit()
        db_id = new_cat.id
        db.close()
        return db_id

    @staticmethod
    def delete_category(cat_id):
        db = Session()
        cat = db.query(Category).get(cat_id)
        if cat:
            db.delete(cat)
            db.commit()
        db.close()

    @staticmethod
    def move_account(phone, new_cat_id):
        db = Session()
        acc = db.query(Account).filter_by(phone=phone).first()
        if acc:
            acc.category_id = new_cat_id
            db.commit()
        db.close()