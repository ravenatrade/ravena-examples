# Publish a RAVENA study to GitHub

This server-side helper copies a reviewed article to [research](../../research/). It does not run backtests or generate metrics. Use only approved public Markdown from RAVENA, including the rules, data source, dates, fees, sample size, limitations and a public rerun link. Never include private code, account details or credentials.

1. Download [publish_research.py](publish_research.py) to your backend. Use Python 3.9 or later.
2. In [GitHub token settings](https://github.com/settings/personal-access-tokens/new), choose ravenatrade, only ravena-examples, Contents read and write, and an expiration. Keep RAVENA_GITHUB_TOKEN in the backend secret manager. Restart the service after changing secrets.
3. After the administrator approves a public study, send its Markdown to the script on standard input. Run without --publish to preview the destination offline.

```sh
python3 publish_research.py my-study < approved.md
python3 publish_research.py my-study --publish < approved.md
```

For a Python backend, call this in a trusted server-side publication job after checking author, admin approval and public visibility. Never take approval directly from a client request.

```python
from publish_research import publish
github_url = publish(article.slug, article.public_markdown, approved=True)
```

Store the returned URL with the article. A repeated identical submission returns the same URL. Different content at the same path is rejected. Review revisions and use a new slug such as my-study-v2. Retry transient network failures in the job queue. This helper does not modify the repository homepage or upload attachments.
