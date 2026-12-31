import re

from behave import given, then, when
from bs4 import BeautifulSoup
from django.http import HttpResponse
from django.test import RequestFactory

from userscripts.middleware import UserScriptsMiddleware
from userscripts.models import UserScript


@given("the following snippets:")
def create_snippets(context):
    context.snippets = {}
    for row in context.table:
        snippet = UserScript.objects.create(
            name=row["name"],
            type=row["type"],
            match=row["match"],
            is_active=row["active"] == "yes",
            code=row["code"],
            run_at="head_end",
        )
        context.snippets[snippet.name] = snippet


@given('a "{snippet_type}" snippet configured for "{position}"')
def create_positioned_snippet(context, snippet_type, position):
    code = {
        "js": "window.example = true;",
        "css": "body { color: red; }",
        "xml": '<div id="snippet-content">Example</div>',
    }[snippet_type]
    context.snippet = UserScript.objects.create(
        name="positioned", type=snippet_type, run_at=position, code=code,
    )


@when('the HTML page "{path}" is returned')
def return_html_page(context, path):
    response = HttpResponse(
        '<html><head><meta name="marker"></head><body><main>Page</main></body></html>'
    )
    middleware = UserScriptsMiddleware(lambda request: response)
    context.response = middleware(RequestFactory().get(path))


@then('only the "{name}" snippet is injected')
def check_matching_snippet(context, name):
    soup = BeautifulSoup(context.response.content, "html.parser")
    tags = soup.find_all(id=re.compile(r"^userscript-"))
    snippet = context.snippets[name]
    assert len(tags) == 1
    assert tags[0].get("id") == f"userscript-{snippet.id}"
    assert snippet.code in tags[0].get_text()


@then('the snippet is inserted at "{position}"')
def check_snippet_position(context, position):
    soup = BeautifulSoup(context.response.content, "html.parser")
    section, edge = position.split("_")
    elements = getattr(soup, section).find_all(recursive=False)
    element = elements[0] if edge == "start" else elements[-1]
    snippet = context.snippet
    if snippet.type == "xml":
        assert element.name == "div"
        assert element.get("id") == "snippet-content"
        assert element.get_text(strip=True) == "Example"
    else:
        assert element.name == {"js": "script", "css": "style"}[snippet.type]
        assert element.get("id") == f"userscript-{snippet.id}"
        assert snippet.code in element.get_text()


@when("a JSON response is returned")
def return_json(context):
    response = HttpResponse('{"ok": true}', content_type="application/json")
    middleware = UserScriptsMiddleware(lambda request: response)
    context.response = middleware(RequestFactory().get("/map/1/"))


@then("the JSON response is unchanged")
def check_json(context):
    assert context.response.content == b'{"ok": true}'
    assert context.response["Content-Type"] == "application/json"
