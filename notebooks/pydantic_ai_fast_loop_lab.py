"""
PydanticAI Fast Loop Lab
========================
Interactive marimo notebook for rapid prompt iteration and a mini
Instagram link router project.

Run with:
    marimo edit pydantic_ai_fast_loop_lab.py
"""

import marimo

__generated_with = "0.19.11"
app = marimo.App(width="full")


@app.cell
def _():
    import json
    import os
    import textwrap
    import time
    from typing import Any

    import marimo as mo
    from pydantic import BaseModel, Field, HttpUrl, ValidationError

    try:
        from pydantic_ai import Agent, ModelSettings
        pydantic_ai_import_error = None
    except Exception as exc:
        Agent = None
        ModelSettings = None
        pydantic_ai_import_error = str(exc)

    return (
        Agent,
        Any,
        BaseModel,
        Field,
        HttpUrl,
        ModelSettings,
        ValidationError,
        json,
        mo,
        os,
        pydantic_ai_import_error,
        textwrap,
        time,
    )


@app.cell
def _(mo):
    mo.md(
        r"""
        # PydanticAI Fast Loop Lab

        Build speed with the smallest useful AI loop:
        1. tweak prompt
        2. run
        3. inspect latency + output
        4. iterate

        Then apply the same loop to a practical mini-project:
        a custom `.bit.ly`-style router for multiple Instagram links.
        """
    )
    return


@app.cell
def _(Agent, mo, pydantic_ai_import_error):
    if Agent is None:
        setup_msg = mo.callout(
            mo.md(
                "Install dependencies first:\n\n"
                "```bash\n"
                "uv add marimo pydantic pydantic-ai\n"
                "# or: pip install marimo pydantic pydantic-ai\n"
                "```\n\n"
                f"Import error: `{pydantic_ai_import_error}`"
            ),
            kind="danger",
        )
    else:
        setup_msg = mo.callout(
            mo.md(
                "Dependencies look good. Set your API key below and start iterating."
            ),
            kind="success",
        )
    setup_msg
    return


@app.cell
def _(mo, os):
    env_var_name = mo.ui.text(
        value="OPENAI_API_KEY",
        label="API key environment variable",
        full_width=True,
    )
    api_key_input = mo.ui.text(
        kind="password",
        value=os.getenv("OPENAI_API_KEY", ""),
        label="API key value",
        full_width=True,
        placeholder="paste your key here",
    )
    model_id = mo.ui.text(
        value="openai:gpt-4o-mini",
        label="Model id for Agent(...)",
        full_width=True,
    )
    temperature = mo.ui.slider(
        start=0.0,
        stop=1.0,
        step=0.05,
        value=0.2,
        label="Temperature",
    )
    max_tokens = mo.ui.slider(
        start=64,
        stop=2048,
        step=64,
        value=512,
        label="Max tokens",
    )
    system_prompt = mo.ui.text_area(
        value=(
            "You are a focused coding mentor. "
            "Be concise, concrete, and implementation-first."
        ),
        rows=3,
        label="System prompt (editable)",
        full_width=True,
    )
    user_prompt = mo.ui.text_area(
        value=(
            "Explain one fast way to iterate on prompt quality when building an AI feature."
        ),
        rows=4,
        label="User prompt (editable)",
        full_width=True,
    )

    mo.vstack(
        [
            mo.md("## Track A: Fast Prompt Iteration Loop"),
            mo.hstack([env_var_name, model_id], widths=[1, 2], align="end"),
            api_key_input,
            mo.hstack([temperature, max_tokens], widths=[1, 1], align="end"),
            system_prompt,
            user_prompt,
        ],
        gap=1,
    )
    return (
        api_key_input,
        env_var_name,
        max_tokens,
        model_id,
        system_prompt,
        temperature,
        user_prompt,
    )


@app.cell
def _(api_key_input, env_var_name, max_tokens, model_id, mo, system_prompt, temperature, textwrap, user_prompt):
    loop_code = textwrap.dedent(
        f"""\
        from pydantic_ai import Agent, ModelSettings
        import os, time

        os.environ["{env_var_name.value.strip() or "OPENAI_API_KEY"}"] = "<your-key>"
        agent = Agent(
            "{model_id.value.strip()}",
            system_prompt={system_prompt.value!r},
        )

        t0 = time.perf_counter()
        result = agent.run_sync(
            {user_prompt.value!r},
            model_settings=ModelSettings(
                temperature={float(temperature.value):.2f},
                max_tokens={int(max_tokens.value)},
            ),
        )
        elapsed_ms = (time.perf_counter() - t0) * 1000
        print(round(elapsed_ms, 1), "ms")
        print(result.output)
        """
    )

    mo.vstack(
        [
            mo.md("### Minimal Loop (Current Settings)"),
            mo.callout(
                mo.md(
                    "This is the core loop to memorize: create `Agent`, run once, measure, inspect, adjust."
                ),
                kind="info",
            ),
            mo.plain_text(loop_code),
        ],
        gap=1,
    )
    return


@app.cell
def _(Any, BaseModel, json):
    def extract_result_output(result: Any) -> Any:
        if hasattr(result, "output"):
            return result.output
        if hasattr(result, "data"):
            return result.data
        return result

    def render_output(value: Any) -> str:
        if isinstance(value, BaseModel):
            return value.model_dump_json(indent=2)
        if isinstance(value, (dict, list)):
            return json.dumps(value, indent=2, ensure_ascii=True)
        return str(value)

    return extract_result_output, render_output


@app.cell
def _(
    Agent,
    ModelSettings,
    api_key_input,
    env_var_name,
    max_tokens,
    mo,
    model_id,
    extract_result_output,
    render_output,
    system_prompt,
    temperature,
    time,
    user_prompt,
    os,
):
    def run_fast_loop(_):
        if Agent is None or ModelSettings is None:
            return {"mode": "error", "error": "pydantic_ai is not installed."}

        key_name = env_var_name.value.strip() or "OPENAI_API_KEY"
        key_value = api_key_input.value.strip()
        if not key_value:
            return {
                "mode": "error",
                "error": "Missing API key value. Fill the key input first.",
            }

        os.environ[key_name] = key_value

        try:
            agent = Agent(
                model_id.value.strip(),
                system_prompt=system_prompt.value.strip(),
            )
            start = time.perf_counter()
            result = agent.run_sync(
                user_prompt.value,
                model_settings=ModelSettings(
                    temperature=float(temperature.value),
                    max_tokens=int(max_tokens.value),
                ),
            )
            elapsed_ms = (time.perf_counter() - start) * 1000
            output_text = render_output(extract_result_output(result))

            return {
                "mode": "ok",
                "elapsed_ms": round(elapsed_ms, 1),
                "input_chars": len(user_prompt.value),
                "output_chars": len(output_text),
                "output_text": output_text,
            }
        except Exception as exc:
            return {"mode": "error", "error": str(exc)}

    run_once_btn = mo.ui.button(
        label="Run fast loop",
        kind="success",
        on_click=run_fast_loop,
    )
    run_once_result = run_once_btn.value

    if run_once_result is None:
        run_once_view = mo.callout(
            mo.md("Click **Run fast loop** to execute one prompt iteration."),
            kind="info",
        )
    elif run_once_result.get("mode") == "error":
        run_once_view = mo.callout(
            mo.md(f"Run failed: `{run_once_result.get('error', 'unknown error')}`"),
            kind="danger",
        )
    else:
        rows = [
            {"metric": "latency_ms", "value": run_once_result["elapsed_ms"]},
            {"metric": "input_chars", "value": run_once_result["input_chars"]},
            {"metric": "output_chars", "value": run_once_result["output_chars"]},
        ]
        run_once_view = mo.vstack(
            [
                mo.ui.table(rows, label="Loop metrics"),
                mo.callout(
                    mo.md(run_once_result["output_text"] or "<empty output>"),
                    kind="neutral",
                ),
            ],
            gap=1,
        )

    mo.vstack(
        [
            run_once_btn,
            run_once_view,
        ],
        gap=1,
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ### Streaming Mode
        Use this to estimate **time to first token** and inspect token chunking behavior.
        """
    )
    return


@app.cell
def _(mo):
    stream_prompt = mo.ui.text_area(
        value="Write a compact checklist for testing a URL redirect service.",
        rows=3,
        label="Streaming prompt",
        full_width=True,
    )
    stream_chunk_cap = mo.ui.slider(
        start=20,
        stop=400,
        step=20,
        value=180,
        label="Max chunks to capture",
    )
    mo.vstack([stream_prompt, stream_chunk_cap], gap=1)
    return stream_chunk_cap, stream_prompt


@app.cell
def _(
    Agent,
    ModelSettings,
    api_key_input,
    env_var_name,
    max_tokens,
    mo,
    model_id,
    os,
    stream_chunk_cap,
    stream_prompt,
    system_prompt,
    temperature,
    time,
):
    def run_stream_loop(_):
        if Agent is None or ModelSettings is None:
            return {"mode": "error", "error": "pydantic_ai is not installed."}

        key_name = env_var_name.value.strip() or "OPENAI_API_KEY"
        key_value = api_key_input.value.strip()
        if not key_value:
            return {
                "mode": "error",
                "error": "Missing API key value. Fill the key input first.",
            }
        os.environ[key_name] = key_value

        try:
            agent = Agent(
                model_id.value.strip(),
                system_prompt=system_prompt.value.strip(),
            )

            chunks: list[str] = []
            first_token_ms = None
            start = time.perf_counter()

            with agent.run_stream_sync(
                stream_prompt.value,
                model_settings=ModelSettings(
                    temperature=float(temperature.value),
                    max_tokens=int(max_tokens.value),
                ),
            ) as streamed:
                for delta in streamed.stream_text(delta=True):
                    if not delta:
                        continue
                    chunks.append(delta)
                    if first_token_ms is None:
                        first_token_ms = (time.perf_counter() - start) * 1000
                    if len(chunks) >= int(stream_chunk_cap.value):
                        break

            total_ms = (time.perf_counter() - start) * 1000
            text = "".join(chunks)
            return {
                "mode": "ok",
                "chunk_count": len(chunks),
                "first_token_ms": round(first_token_ms or 0.0, 1),
                "total_ms": round(total_ms, 1),
                "text": text,
            }
        except Exception as exc:
            return {"mode": "error", "error": str(exc)}

    stream_btn = mo.ui.button(
        label="Run streaming loop",
        kind="warn",
        on_click=run_stream_loop,
    )
    stream_result = stream_btn.value

    if stream_result is None:
        stream_view = mo.callout(
            mo.md("Click **Run streaming loop** to capture chunked output."),
            kind="info",
        )
    elif stream_result.get("mode") == "error":
        stream_view = mo.callout(
            mo.md(f"Streaming failed: `{stream_result.get('error', 'unknown error')}`"),
            kind="danger",
        )
    else:
        rows = [
            {"metric": "chunks", "value": stream_result["chunk_count"]},
            {"metric": "ttft_ms", "value": stream_result["first_token_ms"]},
            {"metric": "total_ms", "value": stream_result["total_ms"]},
        ]
        stream_view = mo.vstack(
            [
                mo.ui.table(rows, label="Streaming metrics"),
                mo.callout(
                    mo.md(stream_result["text"] or "<empty stream>"),
                    kind="neutral",
                ),
            ],
            gap=1,
        )

    mo.vstack([stream_btn, stream_view], gap=1)
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ## Track B: Mini Project - Instagram Link Router

        Goal: practice structured output + validation while building a `.bit.ly`-style router.
        The model chooses a slug based on campaign intent, and you preview the redirect URL.
        """
    )
    return


@app.cell
def _(BaseModel, Field, HttpUrl):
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

    return LinkRecord, RoutingDecision


@app.cell
def _(mo):
    links_json = mo.ui.text_area(
        value="""[
  {"slug": "shop", "url": "https://example.com/shop", "label": "Main shop", "tags": ["buy", "products"]},
  {"slug": "drop", "url": "https://example.com/drop", "label": "Latest drop", "tags": ["new", "launch"]},
  {"slug": "story", "url": "https://example.com/story", "label": "Brand story", "tags": ["about", "trust"]},
  {"slug": "faq", "url": "https://example.com/faq", "label": "FAQ", "tags": ["support"]}
]""",
        rows=10,
        label="Link inventory JSON",
        full_width=True,
    )
    campaign_goal = mo.ui.text(
        value="Push traffic to the new spring collection in the next 48h.",
        label="Campaign goal",
        full_width=True,
    )
    instagram_caption = mo.ui.text_area(
        value="Spring is live. Tap to shop and see all colorways.",
        rows=3,
        label="Instagram post caption",
        full_width=True,
    )
    router_base = mo.ui.text(
        value="https://go.yourbrand.com",
        label="Router base URL",
        full_width=True,
    )
    router_system_prompt = mo.ui.text_area(
        value=(
            "You are a growth engineer choosing the best link slug for an Instagram CTA. "
            "Only use slugs from the provided inventory. Prefer intent match over generic links."
        ),
        rows=3,
        label="Router system prompt",
        full_width=True,
    )

    mo.vstack(
        [
            links_json,
            campaign_goal,
            instagram_caption,
            router_base,
            router_system_prompt,
        ],
        gap=1,
    )
    return campaign_goal, instagram_caption, links_json, router_base, router_system_prompt


@app.cell
def _(
    Agent,
    LinkRecord,
    ModelSettings,
    RoutingDecision,
    ValidationError,
    api_key_input,
    campaign_goal,
    env_var_name,
    instagram_caption,
    json,
    links_json,
    max_tokens,
    mo,
    model_id,
    os,
    render_output,
    extract_result_output,
    router_base,
    router_system_prompt,
    temperature,
    time,
):
    def run_router_loop(_):
        if Agent is None or ModelSettings is None:
            return {"mode": "error", "error": "pydantic_ai is not installed."}

        key_name = env_var_name.value.strip() or "OPENAI_API_KEY"
        key_value = api_key_input.value.strip()
        if not key_value:
            return {
                "mode": "error",
                "error": "Missing API key value. Fill the key input first.",
            }
        os.environ[key_name] = key_value

        try:
            raw = json.loads(links_json.value)
            inventory = [LinkRecord.model_validate(item) for item in raw]
        except (json.JSONDecodeError, ValidationError) as exc:
            return {"mode": "error", "error": f"Invalid link inventory JSON: {exc}"}

        slug_to_url = {item.slug: str(item.url) for item in inventory}
        inventory_lines = "\n".join(
            f"- slug={item.slug} | label={item.label} | tags={', '.join(item.tags)} | url={item.url}"
            for item in inventory
        )
        router_prompt = (
            "Choose the best slug for this Instagram post.\n\n"
            f"Campaign goal: {campaign_goal.value}\n"
            f"Post caption: {instagram_caption.value}\n\n"
            "Available links:\n"
            f"{inventory_lines}\n\n"
            "Return the structured output."
        )

        try:
            router_agent = Agent(
                model_id.value.strip(),
                system_prompt=router_system_prompt.value.strip(),
                output_type=RoutingDecision,
            )
            start = time.perf_counter()
            result = router_agent.run_sync(
                router_prompt,
                model_settings=ModelSettings(
                    temperature=float(temperature.value),
                    max_tokens=int(max_tokens.value),
                ),
            )
            elapsed_ms = (time.perf_counter() - start) * 1000
            decision = extract_result_output(result)

            invalid = [slug for slug in [decision.primary_slug, *decision.fallback_slugs] if slug not in slug_to_url]
            if invalid:
                return {
                    "mode": "error",
                    "error": (
                        "Model returned slugs outside inventory: "
                        + ", ".join(invalid)
                    ),
                    "raw_output": render_output(decision),
                }

            primary_url = slug_to_url[decision.primary_slug]
            preview_redirect = f"{router_base.value.rstrip('/')}/{decision.primary_slug}"

            return {
                "mode": "ok",
                "elapsed_ms": round(elapsed_ms, 1),
                "decision": decision.model_dump(),
                "preview_redirect": preview_redirect,
                "target_url": primary_url,
                "inventory_rows": [
                    {"slug": item.slug, "url": str(item.url), "label": item.label}
                    for item in inventory
                ],
            }
        except Exception as exc:
            return {"mode": "error", "error": str(exc)}

    router_btn = mo.ui.button(
        label="Run router decision",
        kind="success",
        on_click=run_router_loop,
    )
    router_result = router_btn.value

    if router_result is None:
        router_view = mo.callout(
            mo.md("Click **Run router decision** to generate a validated redirect choice."),
            kind="info",
        )
    elif router_result.get("mode") == "error":
        detail = router_result.get("raw_output")
        blocks = [
            mo.callout(
                mo.md(f"Router run failed: `{router_result.get('error', 'unknown error')}`"),
                kind="danger",
            )
        ]
        if detail:
            blocks.append(mo.plain_text(detail))
        router_view = mo.vstack(blocks, gap=1)
    else:
        decision = router_result["decision"]
        rows = [
            {"field": "latency_ms", "value": router_result["elapsed_ms"]},
            {"field": "primary_slug", "value": decision["primary_slug"]},
            {"field": "preview_redirect", "value": router_result["preview_redirect"]},
            {"field": "target_url", "value": router_result["target_url"]},
        ]
        router_view = mo.vstack(
            [
                mo.ui.table(rows, label="Router summary"),
                mo.callout(
                    mo.md(
                        "**Reasoning:** "
                        + decision["reasoning"]
                        + "\n\n**CTA:** "
                        + decision["cta_line"]
                    ),
                    kind="neutral",
                ),
                mo.ui.table(
                    router_result["inventory_rows"],
                    label="Inventory used for validation",
                ),
            ],
            gap=1,
        )

    mo.vstack([router_btn, router_view], gap=1)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md("## Practice Roadmap"),
            mo.md(
                """
                1. Reduce prompt size by 30% while keeping output quality.
                2. Lower latency by changing model + `max_tokens`.
                3. Add one new field to `RoutingDecision` and enforce it.
                4. Add a local `dict`-based redirect function and unit tests outside this notebook.
                """
            ),
            mo.callout(
                mo.md(
                    "When this notebook feels easy, move the router logic into a small FastAPI app "
                    "with a `/r/{slug}` endpoint and a persistent store."
                ),
                kind="info",
            ),
        ],
        gap=1,
    )
    return


if __name__ == "__main__":
    app.run()
