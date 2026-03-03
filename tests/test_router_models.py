import pytest
from pydantic import BaseModel, Field, HttpUrl, ValidationError


class LinkRecord(BaseModel):
    slug: str = Field(pattern=r"^[a-z0-9-]{3,32}$")
    url: HttpUrl
    label: str
    tags: list[str] = Field(default_factory=list)


class RoutingDecision(BaseModel):
    primary_slug: str = Field(pattern=r"^[a-z0-9-]{3,32}$")
    fallback_slugs: list[str] = Field(default_factory=list, max_length=3)
    reasoning: str = Field(min_length=12, max_length=280)
    cta_line: str = Field(min_length=8, max_length=120)


def test_link_record_accepts_valid_slug_and_url() -> None:
    record = LinkRecord(
        slug="spring-drop",
        url="https://example.com/drop",
        label="Spring drop",
        tags=["launch"],
    )
    assert record.slug == "spring-drop"


def test_link_record_rejects_invalid_slug() -> None:
    with pytest.raises(ValidationError):
        LinkRecord(
            slug="Spring Drop!",
            url="https://example.com/drop",
            label="Spring drop",
        )


def test_routing_decision_rejects_too_many_fallbacks() -> None:
    with pytest.raises(ValidationError):
        RoutingDecision(
            primary_slug="shop",
            fallback_slugs=["one", "two", "three", "four"],
            reasoning="Use the strongest commerce intent path.",
            cta_line="Tap to shop now",
        )
