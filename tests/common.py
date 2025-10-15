"""
common test functionality
"""

import os

here = os.path.dirname(os.path.abspath(__file__))
data = os.path.join(here, 'data')

def datafile(*path):
    """return path to a test data file"""
    return os.path.join(data, *path)
