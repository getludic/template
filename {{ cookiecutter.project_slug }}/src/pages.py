from typing import override

from ludic.attrs import GlobalAttrs
from ludic.catalog.layouts import Center, Stack
from ludic.catalog.pages import Body, Head, HtmlPage
from ludic.components import Component
from ludic.html import link
from ludic.types import AnyChildren


class Page(Component[AnyChildren, GlobalAttrs]):
    @override
    def render(self) -> HtmlPage:
        return HtmlPage(
            Head(
                link(rel="icon", href="/static/favicon.png"),
                title="{{ cookiecutter.project_name }}",
            ),
            Body(
                Center(
                    Stack(*self.children, **self.attrs),
                    style={"padding-block": self.theme.sizes.xl},
                ),
                htmx_enabled=True,
            ),
            lang="en",  # The language of the texts, screen readers need it
        )
