# test_merkleworldnet.py
"""
Tests for MerkleWorldNet module.
"""

import unittest
from merkleworldnet import MerkleWorldNet

class TestMerkleWorldNet(unittest.TestCase):
    """Test cases for MerkleWorldNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MerkleWorldNet()
        self.assertIsInstance(instance, MerkleWorldNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MerkleWorldNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
