from django.test import TestCase
from datetime import datetime
from .models import Social_Links
# Create your tests here.
class Social_linksModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.social = Social_Links.objects.create(
            Twitter = 'https//:dhgfdjhdfgj',
            LinkedIn = 'https//:dhgfdjhdfgj',
            Github = 'https//:dhgfdjhdfgj',
            Instagram = 'https//:dhgfdjhdfgj',
            Facebook = 'https//:dhgfdjhdfgj',
        )
        
    def test_fields(self):
        self.assertIsInstance(self.social.Twitter, str)
        self.assertIsInstance(self.social.LinkedIn, str)
        self.assertIsInstance(self.social.Github, str)
        self.assertIsInstance(self.social.Instagram, str)
        self.assertIsInstance(self.social.Facebook, str)
        
    def test_timestamps(self):
        self.assertIsInstance(datetime)