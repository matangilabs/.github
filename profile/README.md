<p>
<a href="https://matangilabs.com"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/hero-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/hero-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/hero-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/hero-light.svg" width="100%" alt="Matangi Labs: open tools that keep developers posted"></picture></a>
</p>

Matangi Labs builds small, open source apps. Each one takes public information that is spread over many sites and puts it in one place. You can use the apps without an account, and read the same data from your own code.

<p>
<a href="https://app.statuswire.foo"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/statuswire-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/statuswire-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/statuswire-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/statuswire-light.svg" width="66.6%" align="top" alt="statuswire: every vendor you depend on, on one screen. The wall shows Claude, Cloudflare, GitHub and OpenAI."></picture></a><a href="https://github.com/boffti/statuswire-feeds/blob/main/docs/api.md"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/feeds-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/feeds-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/feeds-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/feeds-light.svg" width="33.3%" align="top" alt="Many status pages, one feed. GitHub, OpenAI, Claude and more join into current.json: the state of more than 900 services as open data, with no key."></picture></a>
<a href="https://github.com/boffti/statuswire-feeds/blob/main/docs/mcp.md"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ask-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ask-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ask-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ask-light.svg" width="50%" align="top" alt="Ask your AI assistant: is it us, or is OpenAI down? An MCP server gives it the same live status data."></picture></a><a href="https://github.com/boffti/statuswire-action#readme"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ci-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ci-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ci-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/ci-light.svg" width="50%" align="top" alt="Check vendors in CI: stripe, github, npm. A red build tells you if a service it needs had an incident."></picture></a>
<a href="https://starwire.foo/?alt=Notion"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/alternatives-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/alternatives-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/alternatives-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/alternatives-light.svg" width="33.3%" align="top" alt="One paid tool, many open ones. Notion splits into AFFiNE, AppFlowy, SiYuan, Logseq and Outline. Pick a product you pay for and see what can replace it."></picture></a><a href="https://starwire.foo"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/starwire-phone-dark.svg" width="100%"><source media="(max-width: 1199px)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/starwire-phone-light.svg" width="100%"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/starwire-dark.svg"><img src="https://raw.githubusercontent.com/matangilabs/.github/main/profile/images/starwire-light.svg" width="66.6%" align="top" alt="starwire: open source repos worth a look. The list shows the top repo of the day and the ones after it."></picture></a>
</p>

## Use the data

Show a live status badge in your README. Change both addresses to your vendor:

```markdown
[![GitHub status](https://feeds.statuswire.foo/v1/badge/github.svg)](https://www.githubstatus.com)
```

Let Claude Code answer questions about outages:

```bash
claude mcp add --transport http statuswire https://feeds.statuswire.foo/mcp
```

Get every repo on starwire, with its stars, language, license and topics:

```bash
curl -O https://raw.githubusercontent.com/boffti/starwire/main/data/repos.json
```

## How we build

- **Open source.** You can read the code, run it yourself and change it.
- **Your data stays with you.** You do not need an account. Your lists stay in your browser, or on your own server if you run the app with accounts.
- **Show the method.** Each app says where its information comes from and how it was put in order.
- **Useful outside the app.** If an app collects public data, other programs can read that data too.

## Source

| App | Code | License |
| --- | --- | --- |
| [statuswire](https://statuswire.foo) | [Wall](https://github.com/boffti/statuswire), [feed service](https://github.com/boffti/statuswire-feeds), [GitHub Action](https://github.com/boffti/statuswire-action) | MIT |
| [starwire](https://starwire.foo) | [Site and list](https://github.com/boffti/starwire) | MIT for the site, CC0 for the list |

Earlier work: [Kortny](https://github.com/matangilabs/kortny), an open source AI coworker for Slack that runs on your own servers.

Matangi is the goddess of speech, music, knowledge, arts and learning. The four gold strings are from her veena.
