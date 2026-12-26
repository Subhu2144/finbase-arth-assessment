import unittest,os
from fastapi.testclient import TestClient
from app import app
class Tests(unittest.TestCase):
    def setUp(self):
        self.client=TestClient(app)
    def test_home(self):
        self.assertIn('FinBase AI',self.client.get('/').text)
    def test_health(self):
        a=self.client.get('/health').json()
        self.assertEqual(a['documents'],6)
        self.assertGreater(a['chunks'],500)
    def test_search(self):
        a=self.client.post('/api/chat',json={'question':'UPI limit after PIN reset'}).json()
        self.assertIn('5,000',a['answer'])
        self.assertEqual(a['sources'][0]['source'],'sample_2.pdf')
        self.assertEqual(self.client.get('/sources/sample_2.pdf').status_code,200)
    def test_unknown(self):
        a=self.client.post('/api/chat',json={'question':'weather in Pune'}).json()
        self.assertEqual(a['mode'],'abstained')
        self.assertFalse(a['sources'])
    def test_validation(self):
        self.assertEqual(self.client.post('/api/chat',json={'question':''}).status_code,422)
    def test_docs(self):
        self.assertEqual(self.client.get('/docs').status_code,200)
if __name__=='__main__': unittest.main()
