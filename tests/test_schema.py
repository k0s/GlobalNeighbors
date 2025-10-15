#!/usr/bin/env python

"""
basic tests for schema
"""

import unittest
from globalneighbors import schema

class SchemaTest(unittest.TestCase):

    def test_conformity(self):
        """basic sanity tests"""

        assert len(schema.descriptions) == len(schema.types)
        assert set(schema.descriptions.keys()) == set(schema.types.keys())

if __name__ == '__main__':
    unittest.main()
