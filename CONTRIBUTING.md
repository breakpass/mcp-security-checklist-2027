# Contributing

Thank you for helping. Corrections matter most, so please open an issue if a test doesn't work, a fix is out of date or a source says something different from what we wrote.

## Adding or changing a check

A new check should describe an attack that isn't already covered, on an MCP server, an MCP client or an agent that uses tools. Please include:

1. What the attacker does and what they gain, in a few plain sentences.
2. A test that someone can run on their own system. Say what a good result looks like.
3. A fix.
4. At least one primary source, such as the MCP specification, an OWASP page, a vendor's advisory, a CVE record or the original research. A news article is fine as a second source.

Give the affected and fixed versions when you mention a vulnerability. Please leave out numbers and incidents that you can't link to.

If you used the test on a real implementation, say which one and which version.

## What we won't accept

- Tests aimed at someone else's live system
- Working exploit code for a vulnerability that has no fix yet
- Adverts, including product links that aren't the source for a claim

## Reporting a vulnerability

Please don't use issues here to report a vulnerability in someone's product. Contact its maintainers in private. Most GitHub projects accept reports under the Security tab.

## License

By contributing you agree that your text is shared under CC BY 4.0 and any code in `examples/` under the MIT license.
