#!/usr/bin/env python3
"""Publish xindun-power news page 2 in Korean (tag 한국어, category id 124).

The listing has five articles. "Is Battery Necessary for Inverter?" was already
published on page 1 and is recorded as skipped. The other four are published.
Progress advances only after those four succeed.
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from page2_ko_content import ARTICLES, assert_article, assert_no_translate_error
from page2_ko_images import IMAGE_LOG, IMAGE_SOURCES, prepare_all
from wp_ko import CATEGORY_ID, FORBIDDEN_TAG_ID, WPClient

REPO = Path(__file__).resolve().parent.parent
PAGE_NUM = 2
RESULTS_PATH = Path(f"/tmp/page{PAGE_NUM}_ko_results.json")
PROGRESS_PATH = REPO / "progress_ko.json"
SOURCE_LIST = "https://www.xindun-power.com/news/2.html"

SKIPPED = {
    "title_en": "Is Battery Necessary for Inverter?",
    "title_ko": "인버터에 배터리가 필요할까요?",
    "url": "https://www.xindun-power.com/faq/is-battery-necessary-for-inverter.html",
    "status": "published",
    "published_url": (
        "https://www.xindunsolar.com/"
        "%ec%9d%b8%eb%b2%84%ed%84%b0%ec%97%90-%eb%b0%b0%ed%84%b0%eb%a6%ac%ea%b0%80-"
        "%ed%95%84%ec%9a%94%ed%95%a0%ea%b9%8c%ec%9a%94.html"
    ),
    "post_id": 23762,
    "hangugeo_tag": True,
    "category_id": 124,
    "skipped": True,
    "skip_reason": "already published on page 1",
}


def img_tag(src: str, alt: str, title: str) -> str:
    return (
        f'<img src="{html.escape(src, quote=True)}" '
        f'alt="{html.escape(alt, quote=True)}" '
        f'title="{html.escape(title, quote=True)}" />'
    )


def load_progress() -> dict:
    if not PROGRESS_PATH.is_file():
        raise RuntimeError("progress_ko.json is missing")
    return json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))


def already_published_urls(progress: dict) -> set[str]:
    urls = set(progress.get("published_source_urls") or [])
    last_run = progress.get("last_run") or {}
    for item in last_run.get("published") or []:
        if item.get("url"):
            urls.add(item["url"])
    return urls


def main() -> None:
    progress = load_progress()
    if int(progress.get("page") or 0) != PAGE_NUM:
        raise RuntimeError(
            f"progress_ko.json page is {progress.get('page')}, expected {PAGE_NUM}; not publishing"
        )
    if len(ARTICLES) != 4:
        raise RuntimeError(f"expected 4 new articles, got {len(ARTICLES)}")
    if len(IMAGE_SOURCES) != 4:
        raise RuntimeError("image groups must match 4 articles")
    for art in ARTICLES:
        assert_article(art)

    published_urls = already_published_urls(progress)
    if SKIPPED["url"] not in published_urls:
        raise RuntimeError("expected skipped source URL to already be recorded in progress_ko.json")
    for art in ARTICLES:
        if art["source_url"] in published_urls:
            raise RuntimeError(f"source already recorded in progress_ko.json: {art['source_url']}")

    wp = WPClient()
    wp.login()
    if wp.tag_id == FORBIDDEN_TAG_ID:
        raise RuntimeError("refusing KR tag id 71")

    prepared_all = prepare_all()
    if len(prepared_all) != 4:
        raise RuntimeError("image prepare did not return 4 articles")

    results: list[dict] = []
    for article_idx, art in enumerate(ARTICLES):
        print("=" * 70, flush=True)
        print(f"ARTICLE {article_idx}: {art['title_en']}", flush=True)

        body = art["body_html"]
        assert_no_translate_error(body)
        assert_no_translate_error(art["title_ko"])
        assert_no_translate_error(art["description_ko"])

        prepared = prepared_all[article_idx]
        placeholders = [int(x) for x in re.findall(r"\{img(\d+)\}", body)]
        expected = list(range(1, len(prepared)))
        if sorted(placeholders) != expected or 0 in placeholders:
            raise RuntimeError(
                f"article {article_idx} body placeholders {placeholders}; "
                f"expected {expected} (featured image stays out of the body)"
            )

        media_list = []
        for p in prepared:
            media = wp.upload_media(p["local"], p["alt_ko"], p["title_ko"])
            media_list.append(media)

        filled = body
        for i, media in enumerate(media_list):
            if i == 0:
                continue
            filled = filled.replace(
                "{img" + str(i) + "}",
                img_tag(media.get("source_url", ""), prepared[i]["alt_ko"], prepared[i]["title_ko"]),
            )
        if re.search(r"\{img\d+\}", filled):
            raise RuntimeError(f"unreplaced image placeholder in article {article_idx}")
        if "<a " in filled.lower() or "</a>" in filled.lower():
            raise RuntimeError(f"hyperlink remains in article {article_idx}")
        if re.search(r"font-size:\s*18pt", filled, re.I):
            raise RuntimeError(f"Korean body must not include an 18pt title: {article_idx}")

        content = filled
        assert_no_translate_error(content)

        featured = media_list[0]["id"] if media_list else 0
        featured_url = media_list[0].get("source_url", "") if media_list else ""

        post = wp.create_post(art["title_ko"], art["description_ko"], content, featured)
        print(f"[post] created id={post['id']} {post.get('link')}", flush=True)

        updated = wp.set_yoast(
            post["id"],
            art["title_ko"],
            art["seo_title_ko"],
            art["description_ko"],
            art["focuskw_ko"],
            content,
            featured,
            featured_url,
        )
        final_post = updated or post
        tags = [int(t) for t in (final_post.get("tags") or [])]
        cats = [int(c) for c in (final_post.get("categories") or [])]
        tag_ok = wp.tag_id in tags
        cat_ok = cats == [CATEGORY_ID]
        if not tag_ok or not cat_ok:
            raise RuntimeError(
                f"article {article_idx} tag/category mismatch tags={tags} cats={cats}"
            )

        results.append(
            {
                "title_en": art["title_en"],
                "title_ko": art["title_ko"],
                "url": art["source_url"],
                "status": "published",
                "published_url": final_post.get("link") or post.get("link"),
                "post_id": final_post.get("id") or post["id"],
                "hangugeo_tag": tag_ok,
                "tag_id": wp.tag_id,
                "category_id": CATEGORY_ID,
                "category_ok": cat_ok,
                "images": [
                    {
                        "method": p["method"],
                        "duomi_path": p["duomi_path"],
                        "local": str(p["local"]),
                        "orig_wh": list(p["orig_wh"]),
                        "alt_ko": p["alt_ko"],
                    }
                    for p in prepared
                ],
            }
        )
        RESULTS_PATH.write_text(
            json.dumps({"page": PAGE_NUM, "results": results, "images": IMAGE_LOG}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    if len(results) != len(ARTICLES) or any(r["status"] != "published" for r in results):
        raise RuntimeError(
            f"not all {len(ARTICLES)} new articles published; not advancing progress_ko.json"
        )

    ordered = [
        results[0],
        results[1],
        results[2],
        SKIPPED,
        results[3],
    ]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    previous_urls = list(progress.get("published_source_urls") or [])
    new_urls = [r["url"] for r in results]
    merged_urls = previous_urls + [u for u in new_urls if u not in previous_urls]
    progress_out = {
        "page": PAGE_NUM + 1,
        "note": (
            f"page {PAGE_NUM} completed {now}; next pending page is {PAGE_NUM + 1}. "
            "Listing page 1 is https://www.xindun-power.com/news/index.html "
            "(news/1.html returns 404). "
            "Page 2 skipped republishing Is Battery Necessary for Inverter? "
            "because it was already published on page 1."
        ),
        "last_completed_page": PAGE_NUM,
        "published_source_urls": merged_urls,
        "last_run": {
            "date": now,
            "source": SOURCE_LIST,
            "published": [
                {
                    "title_en": r["title_en"],
                    "title_ko": r["title_ko"],
                    "url": r["url"],
                    "status": r["status"],
                    "published_url": r["published_url"],
                    "post_id": r["post_id"],
                    "hangugeo_tag": r["hangugeo_tag"],
                    "category_id": r["category_id"],
                    **({"skipped": True, "skip_reason": r["skip_reason"]} if r.get("skipped") else {}),
                }
                for r in ordered
            ],
        },
    }
    PROGRESS_PATH.write_text(json.dumps(progress_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("DONE", json.dumps(ordered, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
