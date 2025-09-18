from trytond.model import ModelSQL, ModelView, fields
from trytond.pool import Pool
from trytond.transaction import Transaction

__all__ = ['User']

class User(ModelView, ModelSQL):
    """Phone User"""
    __name__ = "product.user"
    print("1")

    age = fields.Integer('Age', required=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], 'Gender', required=True)
    print("2")
    user_type = fields.Selection([
        ('regular', 'Regular'),
        ('prime', 'Prime'),
    ], 'User Type')

    def default_user_type():
        return 'regular'
    print("3")

    user = fields.Many2One('res.user', 'User', required=True)
    
    @classmethod
    def create(cls, vlist):
        print("4")
        pool = Pool()
        ResUser = pool.get('res.user')
        print("5")
        new_vlist = []
        for values in vlist:
            print(values) 
            login = values.pop('login', None)
            password = values.pop('password', None)

            if not login or not password:
                raise ValueError("Both login and password are required")

            # create linked res.user
            user, = ResUser.create([{
                'login': login,
                'password': password,
            }])

            values['user'] = user.id
            new_vlist.append(values)

        return super(User, cls).create(new_vlist)
