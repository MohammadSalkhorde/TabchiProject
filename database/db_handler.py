from database.models import Session, Account, Category

class DBHandler:
    @staticmethod
    def get_all_accounts():
        db = Session()
        accounts = db.query(Account).all()
        db.close()
        return accounts

    @staticmethod
    def update_account_status(phone, status):
        db = Session()
        acc = db.query(Account).filter_by(phone=phone).first()
        if acc:
            acc.status = status
            db.commit()
        db.close()

    @staticmethod
    def add_stats(phone, sends=0, joins=0):
        db = Session()
        acc = db.query(Account).filter_by(phone=phone).first()
        if acc:
            acc.total_sends += sends
            acc.today_sends += sends
            acc.total_joins += joins
            acc.today_joins += joins
            db.commit()
        db.close()

    @staticmethod
    def get_category_accounts(cat_id):
        db = Session()
        accounts = db.query(Account).filter_by(category_id=cat_id).all()
        db.close()
        return accounts