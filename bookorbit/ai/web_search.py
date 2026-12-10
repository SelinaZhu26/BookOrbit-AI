from ddgs import DDGS


def search_web(question: str, max_results: int = 5) -> list[dict]:
    try:
        results = DDGS(timeout=15).text(
            question,
            max_results=max_results
        )

        print("Web search results:", results)
        return results

    except Exception as e:
        print("Web search error:", type(e).__name__, str(e))
        return []