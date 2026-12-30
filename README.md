# Stainora Patterns — Stained Glass Tools (MCP)

6 read-only MCP tools for stained glass makers, pay-per-call in USDC on
Base via x402. No subscription, no API key for buyers — an agent attaches a
signed USDC payment and gets the tool result.

## Tools & prices
| Tool | Price/call | What it does |
|---|---|---|
| search_patterns | $0.01 | Search 54 free patterns by keyword/category/difficulty/pieces |
| get_pattern_details | $0.02 | One pattern: size, piece count, download page |
| plan_print_tiles | $0.02 | A4/Letter/A3 sheets needed for actual-size print |
| convert_measurements | $0.01 | mm/cm/inches conversion + optional scaling |
| estimate_materials | $0.02 | Glass area + copper foil estimate |
| suggest_palette | $0.02 | Six-colour palette by mood |

Publisher keeps 80% of each payment (MCPize fee 20%); settlement is instant
to the publisher's Base wallet. Minimum price on MCPize is $0.01/call.

## How it works
`src/server.py` is a small streamable-HTTP MCP server (only dependency:
`requests`) that proxies JSON-RPC to the production Stainora MCP
(https://stainora.com/mcp), so the pattern catalogue, schemas and
calculations are identical to the live server (stainora-patterns v1.0.0).
Patterns are digitally validated, not physically test-cut.

## Run locally
```bash
PORT=8080 python3 src/server.py
curl -X POST localhost:8080/mcp -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Publish on MCPize
1. Push this folder to a public GitHub repo.
2. MCPize dashboard → New Server → Public URL → paste repo URL → deploy.
3. Server → Payments → enable x402, network Base mainnet, wallet
   `0x73cf2b2eb72a243602e9dcda9efec6473e5c1741`, enter per-tool prices above.
4. Confirm "Show in marketplace" and publish. No Stripe/KYC needed for x402.

> Building your own MCP server? Free submission checklist from my 4 live servers: https://boosadabhi.gumroad.com/l/rpbygn — full $39 Launch Kit (also mine): https://boosadabhi.gumroad.com/l/mbfjrb — Landing: https://mcp-launch-kit.pages.dev/
