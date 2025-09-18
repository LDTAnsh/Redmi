# This file is part of Tryton.  The COPYRIGHT file at the top level of
# this repository contains the full copyright notices and license terms.

from trytond.pool import Pool
from .models import users
__all__ = ['register']


def register():
    Pool.register(
        users.User,
        module='users', type_='model')
    Pool.register(
        module='users', type_='wizard')
    Pool.register(
        module='users', type_='report')
