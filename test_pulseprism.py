# test_pulseprism.py
"""
Tests for pulseprism module.
"""

import unittest
from pulseprism import pulseprism

class Testpulseprism(unittest.TestCase):
    """Test cases for pulseprism class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = pulseprism()
        self.assertIsInstance(instance, pulseprism)
        
    def test_run_method(self):
        """Test the run method."""
        instance = pulseprism()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
