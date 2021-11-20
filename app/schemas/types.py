from ipaddress import ip_network
from typing import Optional
import six
from sqlalchemy import types
from sqlalchemy_utils.exceptions import ImproperlyConfigured
from sqlalchemy_utils.types.scalar_coercible import ScalarCoercible


class IPNetworkType(ScalarCoercible, types.TypeDecorator):
    """
    Changes IPNetwork objects to a string representation on the way in and
    changes them back to IPNetwork objects on the way out.

    IPNetworkType uses ipaddress package on Python >= 3
    """

    impl = types.Unicode(50)

    def __init__(self, max_length=50, *args, **kwargs):
        if not ip_network:
            raise ImproperlyConfigured(
                "'ipaddr' package is required to use 'IPNetworkType' "
                "in python 2"
            )

        super(IPNetworkType, self).__init__(*args, **kwargs)
        self.impl = types.Unicode(max_length)

    def process_bind_param(self, value, dialect):
        return six.text_type(value) if value else None

    def process_result_value(self, value, dialect):
        return ip_network(value) if value else None

    def _coerce(self, value):
        return ip_network(value) if value else None

    @property
    def python_type(self):
        return self.impl.type.python_type