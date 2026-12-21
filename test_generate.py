import tempfile
import unittest
from pathlib import Path
from generate import prepare,batch_data,generate
class CertificateTests(unittest.TestCase):
    def setUp(self):self.db=prepare()
    def tearDown(self):self.db.close()
    def test_complete(self):
        batch,records=batch_data(self.db,"B-DEMO-001")
        self.assertEqual(len(records),3)
    def test_oos(self):
        with self.assertRaises(ValueError):batch_data(self.db,"B-DEMO-002")
    def test_missing(self):
        with self.assertRaises(ValueError):batch_data(self.db,"B-DEMO-003")
    def test_unknown(self):
        with self.assertRaises(ValueError):batch_data(self.db,"UNKNOWN")
    def test_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"certificate.pdf";generate(self.db,"B-DEMO-001",p)
            self.assertTrue(p.read_bytes().startswith(b"%PDF-"))
