from unittest.mock import patch

from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, TestCase

from userscripts.middleware import UserScriptsMiddleware
from userscripts.models import UserScript


class UserScriptsMiddlewareTests(SimpleTestCase):
    def test_injects_only_matching_scripts(self):
        scripts = [
            UserScript(id=1, type='js', code='window.test = true;', match='^/map/', run_at='head_end'),
            UserScript(id=2, type='css', code='body {}', match='^/admin/', run_at='body_end'),
        ]
        middleware = UserScriptsMiddleware(lambda request: HttpResponse('<html><head></head><body></body></html>'))

        with patch.object(UserScript.objects, 'filter', return_value=scripts) as active_scripts:
            response = middleware(RequestFactory().get('/map/1/'))

        active_scripts.assert_called_once_with(is_active=True)
        self.assertIn(b'window.test = true;', response.content)
        self.assertNotIn(b'body {}', response.content)


class UserScriptsDatabaseTests(TestCase):
    def test_injects_only_active_persisted_scripts(self):
        UserScript.objects.create(name='active', code='window.active = true;', type='js')
        UserScript.objects.create(name='inactive', code='window.inactive = true;', type='js', is_active=False)
        middleware = UserScriptsMiddleware(lambda request: HttpResponse('<html><head></head><body></body></html>'))

        response = middleware(RequestFactory().get('/map/1/'))

        self.assertIn(b'window.active = true;', response.content)
        self.assertNotIn(b'window.inactive = true;', response.content)
