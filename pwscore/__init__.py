'''Score passwords from stdin without storing them.'''
from .scoring import Score, score_password

__all__ = ['Score', 'score_password']
__version__ = '0.1.0'
